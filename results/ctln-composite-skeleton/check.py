"""Checks for the composite-graph result (PROOF.md), target 92.

Curto, Geneson & Morrison (arXiv:1804.00794), Conjecture 5.8, backward
direction: if the skeleton and every component of a composite graph are
permitted motifs, the composite graph is a permitted motif. PROOF.md refutes
it and proves it for skeletons with at most 3 vertices. This script tests
every step.

1. Theorem 3 (counterexample), exact rational arithmetic: on many legal
   parameter points, the skeleton H and the component (two isolated nodes)
   have positive full-support fixed points and the 5-node composite G does not.
   Symbolic: the composite's unique solution has x_4 = -theta*eps/(2d^2-2de+4d-e).
2. Nondegeneracy (exact): every principal submatrix of I - W and every Cramer
   matrix is nonsingular for H, the component and G at the standard parameters
   and at random rational legal parameters.
3. Brute force: the full support is not in FP(G); FP(G) is listed.
4. Lemma 1 (reduction), floating point: on random composites built from random
   permitted skeletons and components, the direct solution of the composite
   agrees with the reduced N x N system, and positivity agrees.
5. Corollary 4 (threshold): with a single component C at vertex 1 of H, G is
   permitted iff p = 1/s(C) - 1 < delta^2/(2 delta + eps); tested on every
   permitted graph with <= 4 nodes (quick: <= 3) and on independent sets.
6. Theorem 5 (skeletons with <= 3 vertices): symbolic corner certificate.
   Each Cramer numerator and the determinant of D - W_hat is multilinear in
   d; every corner value is certified to have the common sign on the whole
   legal region by a positive-coefficient test.
7. (full only) Census of permitted 4-vertex skeletons up to isomorphism:
   certified by the corner test, refuted by a component library, or neither.

Exit 0 if every check passes, 1 otherwise. Writes check-output.json.

    python check.py --quick    # under a minute
    python check.py            # a few minutes
"""
from __future__ import annotations

import itertools
import json
import platform
import random
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import sympy as sp

QUICK = "--quick" in sys.argv
T0 = time.time()
OUT: dict = {"mode": "quick" if QUICK else "full", "checks": {}}
FAIL: list[str] = []


def record(name, ok, **info):
    OUT["checks"][name] = {"pass": bool(ok), **info}
    print(("PASS " if ok else "FAIL ") + name, info if len(str(info)) < 300 else "")
    if not ok:
        FAIL.append(name)


# ---------- graphs and weights ----------
# A graph on n nodes is a list of directed edges (i, j) meaning i -> j.
# W[j][i] = -1 + eps if i -> j, -1 - delta otherwise, 0 on the diagonal.

def W_of(n, edges, eps, delta):
    W = [[(-1 - delta) if i != j else 0 for j in range(n)] for i in range(n)]
    for (i, j) in edges:
        W[j][i] = -1 + eps
    return W


def I_minus(W):
    n = len(W)
    return [[(1 if i == j else 0) - W[i][j] for j in range(n)] for i in range(n)]


def det_exact(M):
    """Determinant over Fractions by Gaussian elimination."""
    A = [[F(v) for v in row] for row in M]
    n = len(A)
    det = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            A[c], A[p] = A[p], A[c]
            det = -det
        det *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            if f:
                for k in range(c, n):
                    A[r][k] -= f * A[c][k]
    return det


def solve_exact(M, b):
    n = len(M)
    A = [[F(v) for v in row] + [F(b[i])] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c] / A[c][c]
                for k in range(c, n + 1):
                    A[r][k] -= f * A[c][k]
    return [A[i][n] / A[i][i] for i in range(n)]


def composite(H_edges, comps):
    """comps[i] = (m_i, edges_i). Returns (n, edges, blocks)."""
    blocks, start = [], 0
    for m, _ in comps:
        blocks.append(list(range(start, start + m)))
        start += m
    edges = []
    for i, (m, E) in enumerate(comps):
        edges += [(blocks[i][a], blocks[i][b]) for (a, b) in E]
    for (i, j) in H_edges:
        edges += [(u, v) for u in blocks[i] for v in blocks[j]]
    return start, edges, blocks


H = [(0, 1), (0, 2), (1, 3), (2, 0)]          # skeleton, uniform in-degree 1
C = (2, [])                                    # two isolated nodes
COMPS = [(1, []), C, (1, []), (1, [])]
NG, EG, BLK = composite(H, COMPS)              # 5 nodes


def legal_rationals(k, seed):
    r = random.Random(seed)
    out = []
    for _ in range(k):
        delta = F(r.randint(1, 5000), r.randint(1, 500))
        eps = delta / (1 + delta) * F(r.randint(1, 9999), 10000)
        theta = F(r.randint(1, 100), r.randint(1, 100))
        out.append((eps, delta, theta))
    return out


STANDARD = (F(1, 4), F(1, 2), F(1))

# ---------- 1. counterexample ----------
pts = [STANDARD] + legal_rationals(40 if QUICK else 1500, seed=1) \
    + [(F(1, 10**6), F(1, 10**3), F(1)), (F(999, 2000), F(10**4), F(3)),
       (F(1, 3) - F(1, 10**6), F(1, 2), F(1)), (F(10**-3), F(10**6), F(1))]
bad = 0
for (eps, delta, theta) in pts:
    xh = solve_exact(I_minus(W_of(4, H, eps, delta)), [theta] * 4)
    xc = solve_exact(I_minus(W_of(2, [], eps, delta)), [theta] * 2)
    xg = solve_exact(I_minus(W_of(NG, EG, eps, delta)), [theta] * NG)
    q = 2 * delta**2 - 2 * delta * eps + 4 * delta - eps
    expect = [theta * delta / q] * 4 + [-theta * eps / q]
    if not (min(xh) > 0 and min(xc) > 0 and min(xg[:4]) > 0 and xg[4] < 0 and xg == expect):
        bad += 1
record("1a_counterexample_exact", bad == 0, points=len(pts), failures=bad)

e, d, th = sp.symbols("epsilon delta theta", positive=True)


def W_sym(n, edges):
    M = sp.Matrix(n, n, lambda i, j: 0 if i == j else -1 - d)
    for (i, j) in edges:
        M[j, i] = -1 + e
    return M


A = sp.eye(NG) - W_sym(NG, EG)
detG = sp.factor(A.det(method="berkowitz"))
nums = []
for k in range(NG):
    B = A.copy()
    B[:, k] = sp.ones(NG, 1)
    nums.append(sp.factor(B.det(method="berkowitz")))
xs = [sp.simplify(th * nk / detG) for nk in nums]
q = 2 * d**2 - 2 * d * e + 4 * d - e
ok = all(sp.simplify(xs[k] - th * d / q) == 0 for k in range(4)) and sp.simplify(xs[4] + th * e / q) == 0
record("1b_counterexample_symbolic", ok, det=str(detG), cramer=[str(v) for v in nums])

# ---------- 2. nondegeneracy ----------
def nondegenerate(n, edges, eps, delta):
    W = W_of(n, edges, eps, delta)
    for r in range(1, n + 1):
        for sig in itertools.combinations(range(n), r):
            M = [[(1 if a == b else 0) - W[a][b] for b in sig] for a in sig]
            if det_exact(M) == 0:
                return False
            for c in range(r):
                Mc = [row[:c] + [1] + row[c + 1:] for row in M]
                if det_exact(Mc) == 0:
                    return False
    return True


nd_pts = [STANDARD] + legal_rationals(5 if QUICK else 60, seed=2)
nd_ok = all(nondegenerate(4, H, a, b) and nondegenerate(2, [], a, b) and nondegenerate(NG, EG, a, b)
            for (a, b, _) in nd_pts)
record("2_nondegenerate", nd_ok, points=len(nd_pts))

# ---------- 3. brute-force FP(G) ----------
def fp_supports(n, edges, eps, delta):
    W = W_of(n, edges, eps, delta)
    out = []
    for r in range(1, n + 1):
        for sig in itertools.combinations(range(n), r):
            M = [[(1 if a == b else 0) - W[a][b] for b in sig] for a in sig]
            x = solve_exact(M, [1] * r)
            if min(x) <= 0:
                continue
            if all(sum(W[k][sig[i]] * x[i] for i in range(r)) + 1 <= 0 for k in range(n) if k not in sig):
                out.append(sig)
    return out


fps = {}
fp_ok = True
for (a, b, _) in [STANDARD] + legal_rationals(3 if QUICK else 30, seed=3):
    S = fp_supports(NG, EG, a, b)
    fps[f"eps={a},delta={b}"] = [list(s) for s in S]
    fp_ok &= tuple(range(NG)) not in S
record("3_full_support_not_in_FP", fp_ok, FP_at_standard=fps[f"eps={STANDARD[0]},delta={STANDARD[1]}"])

# ---------- 4. reduction lemma ----------
def Wf(n, edges, eps, delta):
    W = np.full((n, n), -1.0 - delta)
    np.fill_diagonal(W, 0.0)
    for (i, j) in edges:
        W[j, i] = -1.0 + eps
    return W


def rand_graph(rng, m, p):
    return [(i, j) for i in range(m) for j in range(m) if i != j and rng.random() < p]


def permitted_f(m, edges, eps, delta):
    x = np.linalg.solve(np.eye(m) - Wf(m, edges, eps, delta), np.ones(m))
    return x.min() > 1e-9, x


red_trials, red_bad, agree = 0, 0, 0
for seed in range(5):
    rng = random.Random(100 + seed)
    for _ in range(60 if QUICK else 600):
        dl = rng.uniform(0.05, 3.0)
        ep = dl / (1 + dl) * rng.uniform(0.02, 0.98)
        N = rng.randint(2, 5)
        Hs = rand_graph(rng, N, rng.random())
        comps = []
        for _ in range(N):
            m = rng.randint(1, 4)
            comps.append((m, rand_graph(rng, m, rng.random())))
        n, E, blocks = composite(Hs, comps)
        WG = Wf(n, E, ep, dl)
        if abs(np.linalg.det(np.eye(n) - WG)) < 1e-9:
            continue
        x = np.linalg.solve(np.eye(n) - WG, np.ones(n))
        ys = [np.linalg.solve(np.eye(m) - Wf(m, Ec, ep, dl), np.ones(m)) for (m, Ec) in comps]
        s = np.array([y.sum() for y in ys])
        Wh = Wf(N, Hs, ep, dl)
        t = np.linalg.solve(np.eye(N) - Wh @ np.diag(s), np.ones(N))
        xr = np.concatenate([t[i] * ys[i] for i in range(N)])
        red_trials += 1
        if not np.allclose(x, xr, atol=1e-7 * (1 + np.abs(x).max())):
            red_bad += 1
        allperm = all(y.min() > 1e-9 for y in ys)
        if allperm:
            X = np.linalg.solve(np.diag(1 / s) - Wh, np.ones(N))
            agree += int((x.min() > 0) == (X.min() > 0))
            if (x.min() > 0) != (X.min() > 0):
                red_bad += 1
record("4_reduction_lemma", red_bad == 0, trials=red_trials, positivity_comparisons=agree, mismatches=red_bad)

# ---------- 5. threshold at vertex 1 of H ----------
def all_permitted(maxm, eps, delta):
    out = []
    for m in range(1, maxm + 1):
        pairs = [(i, j) for i in range(m) for j in range(m) if i != j]
        for mask in range(1 << len(pairs)):
            E = [p for b, p in enumerate(pairs) if mask >> b & 1]
            ok, x = permitted_f(m, E, eps, delta)
            if ok:
                out.append((m, E, x.sum()))
    return out


th_bad, th_n, th_fail = 0, 0, 0
for (ep, dl) in [(0.25, 0.5), (0.1, 2.0), (0.01, 0.05), (0.4, 3.0)]:
    lib = all_permitted(3 if QUICK else 4, ep, dl)
    lib += [(m, [], m / (m + dl * (m - 1))) for m in range(2, 12)]
    for (m, Ec, s) in lib:
        n, E, _ = composite(H, [(1, []), (m, Ec), (1, []), (1, [])])
        x = np.linalg.solve(np.eye(n) - Wf(n, E, ep, dl), np.ones(n))
        p = 1 / s - 1
        pred = p < dl**2 / (2 * dl + ep)
        if abs(p - dl**2 / (2 * dl + ep)) < 1e-9:
            continue
        th_n += 1
        th_fail += int(not pred)
        th_bad += int((x.min() > 0) != pred)
record("5_threshold_vertex1", th_bad == 0, components_tested=th_n, of_which_composite_not_permitted=th_fail, mismatches=th_bad)

# ---------- 6. skeletons with <= 3 vertices ----------
Dv, u = sp.symbols("D u", positive=True)
SUBS = {d: Dv, e: Dv * u / ((1 + Dv) * (1 + u))}   # onto the legal region


def certified_sign(expr):
    """+1 / -1 if expr has that sign on the whole legal region by the
    positive-coefficient test, 0 if identically zero, None if not certified."""
    expr = sp.together(sp.expand(expr).subs(SUBS))
    if expr == 0:
        return 0
    num, den = sp.fraction(sp.factor(expr))
    sg = []
    for part in (num, den):
        P = sp.Poly(sp.expand(part), Dv, u)
        cs = P.coeffs()
        if all(c > 0 for c in cs):
            sg.append(1)
        elif all(c < 0 for c in cs):
            sg.append(-1)
        else:
            return None
    return sg[0] * sg[1]


def corner_certificate(N, Hs):
    a = sp.symbols(f"a0:{N}")
    L = e + d
    Ah = sp.diag(*[1 - e + a[i] for i in range(N)]) - W_sym(N, Hs)
    polys = [sp.expand(Ah.det(method="berkowitz"))]
    for k in range(N):
        B = Ah.copy()
        B[:, k] = sp.ones(N, 1)
        polys.append(sp.expand(B.det(method="berkowitz")))
    common = None
    for P in polys:
        strict = False
        for c in itertools.product([0, 1], repeat=N):
            v = certified_sign(P.subs({a[i]: c[i] * L for i in range(N)}))
            if v is None:
                return False
            if v != 0:
                if common is None:
                    common = v
                if v != common:
                    return False
                strict = True
        if not strict:
            return False
    return True


small_ok, small_n = True, 0
for N in (1, 2, 3):
    pairs = [(i, j) for i in range(N) for j in range(N) if i != j]
    for mask in range(1 << len(pairs)):
        Hs = [p for b, p in enumerate(pairs) if mask >> b & 1]
        # permitted for all legal parameters? (CGM Theorem 4.1: parameter independent for n <= 4)
        Ah = sp.eye(N) - W_sym(N, Hs)
        sol = Ah.LUsolve(sp.ones(N, 1))
        if not all(float(v.subs({e: 0.25, d: 0.5})) > 0 for v in sol):
            continue
        small_n += 1
        if not corner_certificate(N, Hs):
            small_ok = False
record("6_skeletons_up_to_3_vertices_certified", small_ok, labelled_permitted_skeletons=small_n)

# ---------- 7. census of permitted 4-vertex skeletons (full only) ----------
if not QUICK:
    def canon(n, E):
        best = None
        for perm in itertools.permutations(range(n)):
            key = tuple(sorted((perm[i], perm[j]) for (i, j) in E))
            if best is None or key < best:
                best = key
        return best

    pairs4 = [(i, j) for i in range(4) for j in range(4) if i != j]
    classes = {}
    for mask in range(1 << 12):
        E = [p for b, p in enumerate(pairs4) if mask >> b & 1]
        classes.setdefault(canon(4, E), E)
    census = {"certified": [], "refuted": [], "neither": []}
    ep, dl = 0.25, 0.5
    lib = []   # (name, size, edges, d)
    for (m, Ec, s) in all_permitted(3, ep, dl):
        lib.append((f"G{m}{Ec}", m, Ec, 1 / s))
    for m in range(2, 9):
        lib.append((f"I{m}", m, [], (m + dl * (m - 1)) / m))
        lib.append((f"K{m}", m, [(i, j) for i in range(m) for j in range(m) if i != j],
                    (ep + (1 - ep) * m) / m))
    combos = np.array(list(itertools.product(range(len(lib)), repeat=4)))
    sizes = np.array([g[1] for g in lib])[combos].sum(1)
    order = np.argsort(sizes, kind="stable")
    combos, sizes = combos[order], sizes[order]
    Dm = np.array([g[3] for g in lib])[combos]
    for key, E in sorted(classes.items()):
        sol = (sp.eye(4) - W_sym(4, E)).LUsolve(sp.ones(4, 1))
        if not all(float(v.subs({e: 0.25, d: 0.5})) > 0 for v in sol):
            continue
        if corner_certificate(4, E):
            census["certified"].append(E)
            continue
        Wh = Wf(4, E, ep, dl)
        M = np.einsum("ai,ij->aij", Dm, np.eye(4)) - Wh[None]
        X = np.linalg.solve(M, np.ones((len(Dm), 4, 1)))[..., 0]
        badidx = np.where(X.min(1) < -1e-9)[0]
        if len(badidx):
            a = badidx[0]
            comps = [(lib[k][1], lib[k][2]) for k in combos[a]]
            n, EG4, _ = composite(E, comps)
            xg = np.linalg.solve(np.eye(n) - Wf(n, EG4, ep, dl), np.ones(n))
            direct_ok = bool(xg.min() < -1e-9)
            census["refuted"].append({"skeleton": E, "components": [lib[k][0] for k in combos[a]],
                                      "composite_nodes": int(n), "direct_check": direct_ok})
            if not direct_ok:
                FAIL.append("7_direct")
        else:
            census["neither"].append(E)
    record("7_census_4_vertex_skeletons", True,
           certified=len(census["certified"]), refuted=len(census["refuted"]),
           neither=len(census["neither"]), neither_list=census["neither"],
           refuted_list=census["refuted"])

OUT["runtime_s"] = round(time.time() - T0, 1)
OUT["software"] = {"python": platform.python_version(), "numpy": np.__version__, "sympy": sp.__version__}
OUT["seeds"] = "random.Random(1),(2),(3),(100..104)"
OUT["all_pass"] = not FAIL
Path(__file__).with_name("check-output.json").write_text(json.dumps(OUT, indent=1, default=str) + "\n")
print("ALL PASS" if not FAIL else f"FAILED: {FAIL}", f"({OUT['runtime_s']} s)")
sys.exit(1 if FAIL else 0)
