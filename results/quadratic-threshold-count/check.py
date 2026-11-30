"""Checks for target 52 (Baldi-Vershynin Conjecture 8.2 at degree two).

T_n counts the functions sign(p(x)) on {-1,1}^n with p multilinear of degree
<= 2 and nonzero on the cube; it is the number of regions of the central
arrangement in R^m (m = 1 + n + C(n,2)) with normals phi(x) = (1, x_i, x_i x_j),
and also the number of NBC sets of the matroid of these vectors.
Q_n = 2 sum_{j<m} C(2^n - 1, j).

Quick mode (about 15 seconds):
  1. T_3 and T_4 by Zaslavsky's formula over all subsets (pure Python, ranks mod
     2^61 - 1, exact by Hadamard's bound), and the smallest dependent set (8).
  2. If a C compiler is available: count_regions.c for n = 3, 4 in two orders,
     matching (1) and the recorded face numbers, and 4 of the 256 recorded n = 5
     subtrees in t5_jobs.txt recomputed.
  3. From the recorded n = 5 face numbers: T_5 = 1,414,120,376, the cone
     identity g_m = 0, the monotone fractions q_k, the bounds of Theorem A, and
     the number of 7-element broken circuits equal to the number 260 of
     generalized 3-cubes.
  4. The Monte Carlo estimator of mc_estimate.py at n = 5, k = m - 1, against
     the exact q_15 (400 samples, within 4 standard errors).
Full mode adds all 256 subtrees for n = 5 in the given order (several minutes).

Exit 0 if every check passes. Writes check-output.json.
"""
from __future__ import annotations

import itertools
import json
import math
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
P = (1 << 61) - 1
RECORDED_T = {3: 254, 4: 57574, 5: 1414120376}
RECORDED_F4 = [1, 16, 120, 560, 1820, 4368, 8008, 11420, 12690, 10680, 6148, 1743]


def features(n):
    pts = list(itertools.product([1, -1], repeat=n))
    pairs = list(itertools.combinations(range(n), 2))
    return [[1] + list(x) + [x[i] * x[j] for i, j in pairs] for x in pts]


def rank_mod(rows, p=P):
    a = [[v % p for v in r] for r in rows]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        piv = next((i for i in range(r, len(a)) if a[i][c]), None)
        if piv is None:
            continue
        a[r], a[piv] = a[piv], a[r]
        inv = pow(a[r][c], p - 2, p)
        a[r] = [v * inv % p for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                f = a[i][c]
                a[i] = [(u - f * w) % p for u, w in zip(a[i], a[r])]
        r += 1
    return r


def zaslavsky(n):
    F = features(n)
    N = len(F)
    total, min_dep = 0, None
    for mask in range(1 << N):
        S = [F[i] for i in range(N) if mask >> i & 1]
        k, rk = len(S), rank_mod(S)
        if rk < k and (min_dep is None or k < min_dep):
            min_dep = k
        total += (-1) ** (k - rk)
    return total, min_dep


def Q(n):
    N, m = 2 ** n, 1 + n + math.comb(n, 2)
    return 2 * sum(math.comb(N - 1, j) for j in range(m))


def cubes(n):
    """Number of generalized 3-cubes in {-1,1}^n."""
    return 2 ** (n - 3) * (4 ** n - 3 * 3 ** n + 3 * 2 ** n - 1) // 6


def parse_jobs(text, m):
    rows = {}
    for line in text.strip().splitlines():
        v = list(map(int, line.split()))
        hist = v[2:] + [0] * (m + 1 - len(v[2:])) if len(v) > 2 else [0] * (m + 1)
        rows[v[0]] = (v[1], hist)
    return rows


def main():
    full = "--full" in sys.argv
    t0 = time.time()
    out = {"mode": "full" if full else "quick", "checks": {}}
    ok = True

    def record(name, passed, **info):
        nonlocal ok
        ok &= bool(passed)
        out["checks"][name] = {"pass": bool(passed), **info}
        print(("PASS " if passed else "FAIL ") + name, info)

    # 1. Zaslavsky's formula, n = 3, 4
    for n in (3, 4):
        T, md = zaslavsky(n)
        record(f"zaslavsky_n{n}", T == RECORDED_T[n] and md == 8,
               T=T, Q=Q(n), ratio=T / Q(n), smallest_dependent_set=md)

    # 2. The C program
    cc = shutil.which("gcc") or shutil.which("cc")
    jobs5 = parse_jobs((HERE / "t5_jobs.txt").read_text(), 16)
    if cc:
        with tempfile.TemporaryDirectory() as td:
            exe = Path(td) / "count_regions"
            subprocess.run([cc, "-O2", "-o", str(exe), str(HERE / "count_regions.c")], check=True)
            run = lambda *a: subprocess.run([str(exe), *map(str, a)], capture_output=True,
                                            text=True, check=True).stdout.split()
            for n in (3, 4):
                a, b = run(n), run(n, 0, 0, 12345)
                m = 1 + n + math.comb(n, 2)
                hist = list(map(int, a[2:]))[:m + 1]
                good = int(a[1]) == RECORDED_T[n] and a[1:] == b[1:]
                if n == 4:
                    good &= hist[:12] == RECORDED_F4
                record(f"c_program_n{n}", good, T=int(a[1]), shuffled_order_agrees=a[1:] == b[1:])
            sel = range(256) if full else (0, 77, 200, 255)
            bad = []
            for j in sel:
                v = list(map(int, run(5, 8, j)))
                hist = v[2:] + [0] * (17 - len(v[2:])) if len(v) > 2 else [0] * 17
                if (v[1], hist) != jobs5[j]:
                    bad.append(j)
            record("c_program_n5_subtrees", not bad, recomputed=len(list(sel)), mismatches=bad)
    else:
        record("c_program", True, skipped="no C compiler found")

    # 3. Consequences of the recorded n = 5 face numbers
    N, m = 32, 16
    T5 = sum(t for t, _ in jobs5.values())
    f = [sum(h[k] for _, h in jobs5.values()) for k in range(m + 1)]
    g, prev = [], 0
    for k in range(m + 1):
        g.append(f[k] - prev)
        prev = g[-1]
    q = [g[k] / math.comb(N - 1, k) for k in range(m)]
    rho = (m - 1) / (N - m + 1)
    Tq = T5 / Q(5)
    qn = q[m - 1]
    record("n5_face_numbers", T5 == RECORDED_T[5] and sum(f) == T5 and g[m] == 0
           and all(q[k] >= q[k + 1] for k in range(m - 1))
           and (1 - rho) * (1 - qn) <= 1 - Tq <= 1 - qn
           and math.comb(N, 7) - f[7] == cubes(5) == 260,
           T5=T5, Q5=Q(5), ratio=Tq, f=f, q=[round(x, 6) for x in q],
           q_top=qn, theorem_A_bounds=[(1 - rho) * (1 - qn), 1 - qn],
           broken_circuits_of_size_7=math.comb(N, 7) - f[7], generalized_3_cubes=cubes(5))

    # 4. Monte Carlo estimator against the exact value
    try:
        import numpy as np
        sys.path.insert(0, str(HERE))
        import mc_estimate as mc
        F = mc.feats(5)
        rng = np.random.default_rng(52)
        vals = [mc.sample(F, m - 1, rng, nperm=500)[0] for _ in range(400)]
        est, se = float(np.mean(vals)), float(np.std(vals, ddof=1) / math.sqrt(len(vals)))
        record("monte_carlo_n5", abs(est - qn) <= 4 * se, estimate=est, se=se, exact=qn)
    except ImportError:
        record("monte_carlo_n5", True, skipped="numpy not installed")

    out["pass"] = ok
    out["python"] = platform.python_version()
    out["seconds"] = round(time.time() - t0, 1)
    (HERE / "check-output.json").write_text(json.dumps(out, indent=2) + "\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
