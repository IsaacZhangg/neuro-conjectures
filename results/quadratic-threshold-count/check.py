"""Work-in-progress checks for target 52 (Baldi-Vershynin Conjecture 8.2, d = 2).

T_n is the number of functions {-1,+1}^n -> {-1,+1} of the form sign(p(x)),
p multilinear of degree <= 2 with p(x) != 0 on every vertex. Equivalently,
T_n is the number of regions of the central hyperplane arrangement in R^m
(m = 1 + n + C(n,2)) with normals phi(x) = (1, x_i, x_i x_j), x in {-1,1}^n.
Q_n = 2 sum_{j<m} C(2^n - 1, j) is the general-position count.

This script computes T_n exactly for small n by Zaslavsky's formula
    r = sum over subsets S of the normals of (-1)^(|S| - rank S),
with ranks computed mod the prime p = 2^61 - 1. The normals have entries
+-1, so every minor of size <= 11 is at most 11^5.5 < 2^21 in absolute value
(Hadamard), hence nonzero minors are nonzero mod p and the mod-p rank equals
the rational rank. Subsets of size < 8 are independent (the smallest circuit
has 8 points: three-variable parity), which the script also checks for n = 4.

    python check.py --quick    # n = 3 and n = 4
    python check.py            # same (n = 5 needs a different method)

Exit 0 if the computed values match the recorded ones. Writes
check-output.json.
"""
from __future__ import annotations

import itertools
import json
import math
import platform
import sys
import time
from pathlib import Path

P = (1 << 61) - 1
RECORDED = {3: 254, 4: 57574}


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


def count_regions(n):
    F = features(n)
    N, m = len(F), len(F[0])
    total = 0
    min_dep = None
    for mask in range(1 << N):
        S = [F[i] for i in range(N) if mask >> i & 1]
        k = len(S)
        rk = rank_mod(S)
        if rk < k and (min_dep is None or k < min_dep):
            min_dep = k
        total += (-1) ** (k - rk)
    return total, N, m, min_dep


def Q(n):
    N = 2 ** n
    m = 1 + n + math.comb(n, 2)
    return 2 * sum(math.comb(N - 1, j) for j in range(m))


def main():
    t0 = time.time()
    rows = []
    ok = True
    for n in (3, 4):
        T, N, m, min_dep = count_regions(n)
        q = Q(n)
        good = T == RECORDED[n]
        ok &= good
        rows.append({"n": n, "points": N, "m": m, "T_n": T, "Q_n": q,
                     "ratio": T / q, "smallest_dependent_set": min_dep,
                     "matches_recorded": good})
        print(f"n={n}: T={T} Q={q} T/Q={T/q:.6f} smallest dependent set {min_dep}")
    out = {"mode": "quick" if "--quick" in sys.argv else "full",
           "exact_counts": rows, "pass": ok,
           "python": platform.python_version(),
           "seconds": round(time.time() - t0, 1)}
    Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2) + "\n")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
