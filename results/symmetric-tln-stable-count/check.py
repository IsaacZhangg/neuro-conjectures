"""Checks for the stable-memory count of symmetric threshold-linear networks.

Model: x' = -x + [W x + 1]_+, W symmetric, W_ii = 0, A = I - W (unit
diagonal). Stable supports are the sets s with A_s positive definite,
x_s = A_s^{-1} 1 > 0 and slack (A x)_k - 1 >= 0 off s (PROOF.md, Lemma 1).
The checks:

1. Constructions (exact rational arithmetic). K_{2,3} pairs (n = 5, 6 stable
   supports), K_{3,3} pairs (n = 6, 9) and a zero-diagonal circulant
   (n = 7, 14). Every support is tested exactly, so the counts are exact.
2. Exhaustive search (Theorem 1, and Theorem 3 for n = 6): the largest antichain of nonempty subsets
   of [n] obeying rule T (Lemma 2) and rule L2 (Lemma 3) has size 4 for
   n = 4, 6 for n = 5 and (full mode) 11 for n = 6. With rule T alone the
   n = 5 maximum is 7, so Lemma 3 is needed for M(5) = 6.
3. Integer program (full mode, scipy/HiGHS): the same maximum is 11 for
   n = 6 and 21 for n = 7 (Theorem 3), also with the cited "e + 2f" rule.
4. Level bound (Theorem 2), exact fractions: the bound beats Sperner for
   n = 4 and every 6 <= n <= 200, and its ratio to Sperner falls.
5. Random networks, several seeds: every computed family of stable supports
   is an antichain and obeys rules T and L2; in Lemma 2's setting the sign
   facts on G = A_U^{-1} hold.

Exit 0 if every check passes, 1 otherwise. Writes check-output.json.

    python check.py --quick    # under a minute
    python check.py            # a few minutes
"""
from __future__ import annotations

import itertools
import json
import platform
import sys
import time
from fractions import Fraction as Fr
from math import comb
from pathlib import Path

import numpy as np

QUICK = "--quick" in sys.argv
SEEDS = [0, 1, 2]
results: dict = {}
ok_all = True


def report(name, ok, **info):
    global ok_all
    ok_all &= bool(ok)
    results[name] = {"ok": bool(ok), **info}
    print(("PASS " if ok else "FAIL ") + name, info if info else "")


# ---------- exact stable-support test ----------

def exact_stable(A, s):
    """A: list of lists of Fractions (symmetric). s: tuple of indices.
    Exact test of positive definiteness (all pivots of Gaussian elimination
    positive), x = A_s^{-1} 1 > 0 and slack > 0 off s."""
    n = len(A)
    k = len(s)
    M = [[A[i][j] for j in s] + [Fr(1)] for i in s]
    for c in range(k):
        piv = M[c][c]
        if piv <= 0:
            return False
        for r in range(c + 1, k):
            f = M[r][c] / piv
            for cc in range(c, k + 1):
                M[r][cc] -= f * M[c][cc]
    x = [Fr(0)] * k
    for r in range(k - 1, -1, -1):
        x[r] = (M[r][k] - sum(M[r][cc] * x[cc] for cc in range(r + 1, k))) / M[r][r]
    if min(x) <= 0:
        return False
    for j in range(n):
        if j in s:
            continue
        if sum(A[j][s[t]] * x[t] for t in range(k)) - 1 <= 0:
            return False
    return True


def exact_count(A):
    n = len(A)
    sup = [s for k in range(1, n + 1) for s in itertools.combinations(range(n), k)
           if exact_stable(A, s)]
    return sup


def bipartite(p, q, t=Fr(2)):
    n = p + q
    part = [0] * p + [1] * q
    return [[Fr(1) if i == j else (Fr(0) if part[i] != part[j] else t)
             for j in range(n)] for i in range(n)]


def circulant_from_payoff(n, half):
    """Zero-diagonal circulant payoff B with B_ij = half[d-1], d the cyclic
    distance; A = (cJ - B)/c has unit diagonal and the same stable supports."""
    a = [0] * n
    for d in range(1, n):
        a[d] = half[min(d, n - d) - 1]
    c = 2 * max(abs(v) for v in half) * n + 10
    return [[Fr(c - (0 if i == j else a[(j - i) % n]), c) for j in range(n)]
            for i in range(n)]


def check_constructions():
    for name, A, want in [("K23 pairs, n=5", bipartite(2, 3), 6),
                          ("K33 pairs, n=6", bipartite(3, 3), 9),
                          ("circulant, n=7", circulant_from_payoff(7, [1, 5, 8]), 14)]:
        sup = exact_count(A)
        n = len(A)
        diag_ok = all(A[i][i] == 1 for i in range(n))
        sym_ok = all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
        report("construction " + name, len(sup) == want and diag_ok and sym_ok,
               count=len(sup), supports=[list(s) for s in sup])


# ---------- rules and exhaustive search ----------

def pc(m):
    return bin(m).count("1")


def max_family(n, use_L2=True):
    sets = sorted(range(1, 1 << n), key=lambda m: (pc(m), m))
    best = [0, []]

    def ok_add(S, chosen):
        for T in chosen:
            if S & T == S or S & T == T:
                return False
        cs = set(chosen) | {S}
        for x in range(n):
            if not S >> x & 1:
                U = S | (1 << x)
                if sum(1 for y in range(n) if U >> y & 1 and (U ^ (1 << y)) in cs) > 2:
                    return False
        if pc(S) >= 3 and sum(1 for y in range(n) if S >> y & 1 and (S ^ (1 << y)) in cs) > 2:
            return False
        if use_L2:
            pairs = [m for m in cs if pc(m) == 2]
            bad = {p ^ q for p in pairs for q in pairs if p < q and p & q}
            for m in cs:
                for b in bad:
                    if m & b == b:
                        return False
        return True

    def dfs(i, chosen):
        if len(chosen) + (len(sets) - i) <= best[0]:
            return
        if i == len(sets):
            best[0], best[1] = len(chosen), list(chosen)
            return
        S = sets[i]
        if ok_add(S, chosen):
            chosen.append(S)
            dfs(i + 1, chosen)
            chosen.pop()
        dfs(i + 1, chosen)

    dfs(0, [])
    fam = [[b for b in range(n) if m >> b & 1] for m in best[1]]
    return best[0], fam


def check_exhaustive():
    for n, L2, want in [(4, True, 4), (5, True, 6), (5, False, 7)] + ([] if QUICK else [(6, True, 11)]):
        t = time.time()
        m, fam = max_family(n, L2)
        report(f"exhaustive n={n} rules {'T+L2' if L2 else 'T only'}", m == want,
               maximum=m, example=fam, seconds=round(time.time() - t, 1))


def ilp_max(n, e2f=False):
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix
    masks = list(range(1, 1 << n))
    idx = {m: i for i, m in enumerate(masks)}
    rows, ub = [], []
    full = (1 << n) - 1
    for S in masks:  # antichain
        comp = full & ~S
        sub = comp
        while sub:
            rows.append({idx[S]: 1, idx[S | sub]: 1}); ub.append(1)
            sub = (sub - 1) & comp
    for T in masks:  # rule T
        bits = [b for b in range(n) if T >> b & 1]
        if len(bits) >= 3:
            rows.append({idx[T ^ (1 << b)]: 1 for b in bits}); ub.append(2)
    for a in range(n):  # rule L2
        for b, c in itertools.combinations([x for x in range(n) if x != a], 2):
            for T in masks:
                if T >> b & 1 and T >> c & 1 and not T >> a & 1:
                    rows.append({idx[(1 << a) | (1 << b)]: 1, idx[(1 << a) | (1 << c)]: 1,
                                 idx[T]: 1}); ub.append(2)
    if e2f:  # cited rule: in a 4-set U, not all of U-a, U-b and {a, b}
        for U in masks:
            if pc(U) != 4:
                continue
            bits = [b for b in range(n) if U >> b & 1]
            for a, b in itertools.combinations(bits, 2):
                rows.append({idx[U ^ (1 << a)]: 1, idx[U ^ (1 << b)]: 1,
                             idx[(1 << a) | (1 << b)]: 1}); ub.append(2)
    M = lil_matrix((len(rows), len(masks)))
    for r, d in enumerate(rows):
        for k, v in d.items():
            M[r, k] = v
    res = milp(c=-np.ones(len(masks)), constraints=LinearConstraint(M.tocsr(), -np.inf, np.array(ub)),
               integrality=np.ones(len(masks)), bounds=Bounds(0, 1))
    return res.status, round(-res.fun)


def check_ilp():
    if QUICK:
        return
    for n, want, e2f in [(6, 11, False), (7, 21, False), (6, 11, True), (7, 21, True)]:
        t = time.time()
        st, val = ilp_max(n, e2f)
        report(f"integer program n={n} rules T+L2{' + e2f' if e2f else ''}",
               st == 0 and val == want, optimum=val, status=st,
               seconds=round(time.time() - t, 1))


# ---------- Theorem 3 level bound ----------

def level_bound(n):
    caps = {k: min(Fr(comb(n, k)), Fr(2 * comb(n, k), k + 1)) for k in range(1, n)}
    budget, tot = Fr(1), Fr(0)
    for k in sorted(caps, key=lambda k: -comb(n, k)):
        w = Fr(1, comb(n, k))
        take = min(caps[k], budget / w)
        tot += take
        budget -= take * w
        if budget <= 0:
            break
    return tot


def check_level_bound():
    table = {}
    ok = True
    prev = None
    for n in range(3, 201):
        lb = level_bound(n)
        ok &= lb >= 1
        sp = comb(n, n // 2)
        plain = Fr(2 * (2 ** (n + 1) - n - 3), n + 1)
        table[n] = (int(lb), sp)
        if n == 4 or n >= 6:
            ok &= lb < sp
        ok &= lb <= plain
        ok &= plain < Fr(2 ** (n + 2), n + 1)
    ratios = [float(level_bound(n) / comb(n, n // 2)) for n in (50, 100, 200)]
    ok &= ratios[0] > ratios[1] > ratios[2]
    report("level bound below Sperner for n=4 and 6..200", ok,
           small={n: table[n] for n in range(3, 13)},
           ratio_to_sperner_at_50_100_200=[round(r, 4) for r in ratios])


# ---------- random networks ----------

def stable_supports(A, tol=1e-9):
    n = A.shape[0]
    out = []
    for k in range(1, n + 1):
        for s in itertools.combinations(range(n), k):
            idx = list(s)
            As = A[np.ix_(idx, idx)]
            if np.linalg.eigvalsh(As)[0] <= tol:
                continue
            x = np.linalg.solve(As, np.ones(k))
            if x.min() <= tol:
                continue
            rest = [j for j in range(n) if j not in s]
            if rest and (A[np.ix_(rest, idx)] @ x - 1).min() <= tol:
                continue
            out.append(frozenset(s))
    return out


def rules_hold(fam, n):
    F = set(fam)
    for S, T in itertools.combinations(fam, 2):
        if S <= T or T <= S:
            return "antichain"
    for S in fam:  # rule T: windows U = S + x
        for x in range(n):
            if x in S:
                continue
            U = S | {x}
            if sum(1 for y in U if (U - {y}) in F) > 2:
                return "rule T"
    pairs = [S for S in fam if len(S) == 2]
    for P, Q in itertools.combinations(pairs, 2):
        if len(P & Q) == 1:
            bc = P ^ Q
            if any(bc <= S for S in fam):
                return "rule L2"
    return None


def sign_facts(A, fam):
    """Lemma 2 setting: windows U with two facets U-a, U-b stable. Check
    G_aa, G_bb < 0 and G_ab > sqrt(G_aa G_bb) for G = A_U^{-1}."""
    F = set(fam)
    bad = 0
    tested = 0
    n = A.shape[0]
    for k in range(3, n + 1):
        for U in itertools.combinations(range(n), k):
            Us = frozenset(U)
            facets = [a for a in U if (Us - {a}) in F]
            for a, b in itertools.combinations(facets, 2):
                G = np.linalg.inv(A[np.ix_(U, U)])
                ia, ib = U.index(a), U.index(b)
                tested += 1
                if not (G[ia, ia] < 0 and G[ib, ib] < 0 and
                        G[ia, ib] > np.sqrt(G[ia, ia] * G[ib, ib])):
                    bad += 1
    return tested, bad


def check_random():
    trials = 150 if QUICK else 1500
    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        viol, maxc, tested, bad = None, 0, 0, 0
        for t in range(trials):
            n = int(rng.integers(3, 7))
            M = rng.normal(size=(n, n)) * rng.uniform(0.3, 2.0)
            if t % 2:  # sparse, CTLN-like structure gives many pair supports
                M = np.where(rng.random((n, n)) < 0.5, 0.0, rng.uniform(0.8, 3.0, (n, n)))
            A = (M + M.T) / 2
            np.fill_diagonal(A, 1.0)
            fam = stable_supports(A)
            maxc = max(maxc, len(fam))
            r = rules_hold(fam, n)
            if r:
                viol = r
            tt, bb = sign_facts(A, fam)
            tested += tt
            bad += bb
        report(f"random networks seed {seed}", viol is None and bad == 0, trials=trials,
               largest_family=maxc, lemma2_windows_tested=tested, violation=viol)


def main():
    t0 = time.time()
    check_constructions()
    check_exhaustive()
    check_ilp()
    check_level_bound()
    check_random()
    out = {"quick": QUICK, "seeds": SEEDS, "python": platform.python_version(),
           "numpy": np.__version__, "seconds": round(time.time() - t0, 1),
           "all_ok": ok_all, "checks": results}
    if not QUICK:
        Path(__file__).with_name("check-output.json").write_text(
            json.dumps(out, indent=1, default=str) + "\n")
    print("ALL PASS" if ok_all else "SOME CHECKS FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
