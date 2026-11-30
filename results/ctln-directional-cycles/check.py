"""Numerical checks for the directional-cycle gluing theorem (PROOF.md).

The proof is analytic; this script tests each step numerically.

1. Lemma 1 (reduction). On random simply-embedded directional cycles, the
   fixed point supports of the whole graph, found by brute force, are exactly
   the unions predicted by the N x N system.
2. Lemma 2. For every directional pair of blocks with at most 2 nodes each
   (quick) or 3 nodes each (full), and every local support,
   alpha_A < r_A and r_B < gamma_B.
3. Lemma 3. Random cyclic matrices with ordered columns 0 <= p < q < w,
   N = 3..12, including near-boundary entries: the matrix is invertible and
   B^{-1} 1 > 0.
4. Theorem 2. Random simply-embedded cycles that need not be directional: when
   every (H_i) holds, the union is a fixed point support (brute force). When
   some (H_i) fails, unions often fail, which shows the hypothesis matters.
5. Theorem 1. Random search over directional cycles for a counterexample.

Exit 0 if every check passes, 1 otherwise. Writes check-output.json.

    python check.py --quick    # under a minute
    python check.py            # several minutes
"""
from __future__ import annotations

import itertools
import json
import platform
import random
import sys
import time
from pathlib import Path

import numpy as np


def W_of(adj, eps, delta):
    n = len(adj)
    W = np.full((n, n), -1.0 - delta)
    for i in range(n):
        for j in range(n):
            if i == j: W[i, j] = 0.0
            elif adj[j][i]: W[i, j] = -1.0 + eps
    return W

def fp_supports(adj, eps, delta, theta=1.0, tol=1e-10):
    """All fixed point supports (as frozensets) with the fixed point vectors (theta-scaled)."""
    n = len(adj)
    W = W_of(adj, eps, delta)
    out = {}
    degenerate = False
    for r in range(1, n + 1):
        for sig in itertools.combinations(range(n), r):
            s = list(sig)
            M = np.eye(r) - W[np.ix_(s, s)]
            if abs(np.linalg.det(M)) < 1e-12:
                degenerate = True; continue
            x = np.linalg.solve(M, theta * np.ones(r))
            if np.min(x) <= tol:
                if np.min(x) > -tol: degenerate = True
                continue
            ok = True
            for k in range(n):
                if k in sig: continue
                y = theta + W[k, s] @ x
                if y >= -tol:
                    if y > -tol and y < tol: degenerate = True
                    ok = False; break
            if ok:
                out[frozenset(sig)] = x
    return out, degenerate

def digraphs(m):
    pairs = [(u, v) for u in range(m) for v in range(m) if u != v]
    for bits in range(1 << len(pairs)):
        adj = [[0] * m for _ in range(m)]
        for t, (u, v) in enumerate(pairs):
            if bits >> t & 1: adj[u][v] = 1
        yield tuple(tuple(r) for r in adj)

def pair_adj(adjA, F, adjB, Bk):
    """Combined adjacency on A (0..a-1) then B (a..a+b-1). F: A-nodes sending to all B;
    Bk: B-nodes sending to all A."""
    a, b = len(adjA), len(adjB)
    n = a + b
    adj = [[0] * n for _ in range(n)]
    for u in range(a):
        for v in range(a): adj[u][v] = adjA[u][v]
        if u in F:
            for v in range(b): adj[u][a + v] = 1
    for u in range(b):
        for v in range(b): adj[a + u][a + v] = adjB[u][v]
        if u in Bk:
            for v in range(a): adj[a + u][v] = 1
    return adj

def dominates(adj, k, j, S):
    """k graphically dominates j w.r.t. S (j in S assumed)."""
    if not adj[j][k]: return False          # j in S needs j -> k
    if k in S and adj[k][j]: return False   # k in S needs k -/-> j
    for l in S:
        if l == j or l == k: continue
        if adj[l][j] and not adj[l][k]: return False
    return True

def directional(adj, a):
    """Definition 2.3 with omega = 0..a-1, tau = rest."""
    n = len(adj)
    for mask in range(1, 1 << n):
        S = [i for i in range(n) if mask >> i & 1]
        if not any(i < a for i in S): continue
        Sset = set(S)
        found = False
        for j in S:
            if j >= a: continue
            for k in range(n):
                if k != j and dominates(adj, k, j, Sset):
                    found = True; break
            if found: break
        if not found: return False
    return True

def cycle_adj(blocks):
    """blocks: list of (adj, F, B). Builds the full simply-embedded directional-cycle candidate."""
    N = len(blocks)
    sizes = [len(b[0]) for b in blocks]
    off = np.cumsum([0] + sizes)
    n = off[-1]
    adj = [[0] * n for _ in range(n)]
    for i, (a, F, B) in enumerate(blocks):
        for u in range(sizes[i]):
            for v in range(sizes[i]): adj[off[i] + u][off[i] + v] = a[u][v]
            nxt, prv = (i + 1) % N, (i - 1) % N
            if u in F:
                for v in range(sizes[nxt]): adj[off[i] + u][off[nxt] + v] = 1
            if u in B:
                for v in range(sizes[prv]): adj[off[i] + u][off[prv] + v] = 1
    return adj, off

def reduced_check(blocks, fps, eps, delta, theta=1.0):
    """For each choice of local supports, solve the N x N system. Returns list of failures."""
    N = len(blocks)
    kap = eps + delta
    lists = [list(fps[i].items()) for i in range(N)]
    fails = []
    for choice in itertools.product(*[range(len(l)) for l in lists]):
        s = np.zeros(N); eF = np.zeros(N); eB = np.zeros(N)
        for i, ci in enumerate(choice):
            sig, z = lists[i][ci]
            sl = sorted(sig)
            s[i] = z.sum()
            F, B = blocks[i][1], blocks[i][2]
            eF[i] = sum(z[t] for t, u in enumerate(sl) if u in F)
            eB[i] = sum(z[t] for t, u in enumerate(sl) if u in B)
        G = np.zeros((N, N))
        for i in range(N):
            for l in range(N):
                if l == i: continue
                e = 0.0
                if l == (i - 1) % N: e += eF[l]
                if l == (i + 1) % N: e += eB[l]
                G[i, l] = -(1 + delta) * s[l] + kap * e
        M = np.eye(N) - G
        c = np.linalg.solve(M, theta * np.ones(N))
        if np.min(c) <= 1e-9:
            fails.append((choice, c))
    return fails

def rand_block(m, pe, pF, pB, rng):
    adj = tuple(tuple(1 if (u != v and rng.random() < pe) else 0 for v in range(m)) for u in range(m))
    F = frozenset(u for u in range(m) if rng.random() < pF)
    B = frozenset(u for u in range(m) if rng.random() < pB)
    return (adj, F, B)

def rand_block(m, pe, pF, pB, rng):
    adj = tuple(tuple(1 if (u != v and rng.random() < pe) else 0 for v in range(m)) for u in range(m))
    F = frozenset(u for u in range(m) if rng.random() < pF)
    B = frozenset(u for u in range(m) if rng.random() < pB)
    return (adj, F, B)


def directional_pair(cache, A, B):
    key = (A[0], A[1], B[0], B[2])
    if key not in cache:
        cache[key] = directional(pair_adj(A[0], A[1], B[0], B[2]), len(A[0]))
    return cache[key]


def random_cycle(rng, Ns, maxm, cache):
    N = rng.choice(Ns)
    blocks = [rand_block(rng.randint(1, maxm), rng.random(), rng.uniform(0.3, 1), rng.uniform(0, 0.7), rng)
              for _ in range(N)]
    if all(directional_pair(cache, blocks[i], blocks[(i + 1) % N]) for i in range(N)):
        return blocks
    return None


def validate(eps, delta, count, seed):
    rng = random.Random(seed); cache = {}
    checked = mism = 0
    while checked < count:
        blocks = random_cycle(rng, (3, 4), 3, cache)
        if blocks is None:
            continue
        fps = [fp_supports(b[0], eps, delta) for b in blocks]
        if any(d for _, d in fps):
            continue
        adj, off = cycle_adj(blocks)
        full, d = fp_supports(adj, eps, delta)
        if d:
            continue
        menu = set()
        for ch in itertools.product(*[list(f.keys()) for f, _ in fps]):
            menu.add(frozenset(int(off[i]) + u for i, sg in enumerate(ch) for u in sg))
        pred = {frozenset(int(off[i]) + u for i, ci in enumerate(ch) for u in sorted(list(fps[i][0].keys())[ci]))
                for ch in itertools.product(*[range(len(f)) for f, _ in fps])
                if not any(c == ch for c, _ in reduced_check(blocks, [f for f, _ in fps], eps, delta))}
        checked += 1
        if set(full.keys()) != pred:
            mism += 1
    return {"eps": eps, "delta": delta, "cycles_checked": checked, "mismatches": mism}


def search(eps, delta, trials, seed):
    rng = random.Random(seed); cache = {}
    tested = nontriv = 0
    for _ in range(trials):
        blocks = random_cycle(rng, (3, 4, 5), 4, cache)
        if blocks is None:
            continue
        fps = []; deg = False
        for b in blocks:
            f, d = fp_supports(b[0], eps, delta)
            fps.append(f); deg |= d
        if deg:
            continue
        tested += 1
        if all(len(f) == 1 for f in fps):
            continue
        nontriv += 1
        fails = reduced_check(blocks, fps, eps, delta)
        if fails:
            return {"eps": eps, "delta": delta, "seed": seed, "counterexample": repr(blocks),
                    "tested": tested, "nontrivial": nontriv}
    return {"eps": eps, "delta": delta, "seed": seed, "trials": trials, "directional_cycles_tested": tested,
            "with_a_block_of_two_or_more_fixed_points": nontriv, "counterexample": None}



def pair_table(maxm, eps, delta):
    """All directional pairs of blocks with at most maxm nodes; returns the
    smallest values of r_A - alpha_A and gamma_B - r_B over local supports."""
    h = 1 + delta; kap = eps + delta
    subs = lambda m: [frozenset(c) for r in range(m + 1) for c in itertools.combinations(range(m), r)]
    left = [(adj, S) for m in range(1, maxm + 1) for adj in digraphs(m) for S in subs(m)]
    cache = {}
    def fps(adj):
        if adj not in cache:
            cache[adj] = fp_supports(adj, eps, delta)
        return cache[adj]
    npairs = 0; wa = wb = float("inf")
    for aA, F in left:
        fA, dA = fps(aA)
        if dA:
            continue
        for aB, Bk in left:
            fB, dB = fps(aB)
            if dB or not directional(pair_adj(aA, F, aB, Bk), len(aA)):
                continue
            npairs += 1
            for sig, z in fA.items():
                sl = sorted(sig); s = z.sum(); e = sum(z[t] for t, u in enumerate(sl) if u in F)
                wa = min(wa, 1 / s - (h - kap * e / s))
            for sig, z in fB.items():
                sl = sorted(sig); s = z.sum(); e = sum(z[t] for t, u in enumerate(sl) if u in Bk)
                wb = min(wb, (h - kap * e / s) - 1 / s)
    return {"eps": eps, "delta": delta, "max_block": maxm, "directional_pairs": npairs,
            "min_r_minus_alpha": wa, "min_gamma_minus_r": wb, "pass": wa > 0 and wb > 0}


def lemma3(trials, seed):
    rng = np.random.default_rng(seed)
    worst = float("inf"); singular = 0; tested = 0
    for N in range(3, 13):
        for _ in range(trials):
            x = np.sort(rng.beta(0.2, 0.2, size=(N, 3)), axis=1)
            p, q, w = x[:, 0], x[:, 1], x[:, 2]
            if rng.random() < 0.3:
                p = np.where(rng.random(N) < 0.5, 0.0, p)
            if not (np.all(p < q) and np.all(q < w)):
                continue
            B = np.zeros((N, N))
            for l in range(N):
                B[l, l] = q[l]; B[(l + 1) % N, l] = w[l]; B[(l - 1) % N, l] = p[l]
            tested += 1
            if abs(np.linalg.det(B)) < 1e-14 * np.prod(w):
                singular += 1
                continue
            y = np.linalg.solve(B, np.ones(N))
            worst = min(worst, y.min() / np.abs(y).max())
    return {"matrices": tested, "near_singular_skipped": singular,
            "min_normalized_coordinate": worst, "pass": worst > -1e-9 and singular == 0}


def theorem2(eps, delta, trials, seed):
    rng = random.Random(seed)
    held = held_fail = notheld = notheld_fail = 0
    for _ in range(trials):
        N = rng.choice((3, 4, 5))
        blocks = [rand_block(rng.randint(1, 3), rng.random(), rng.random(), rng.random(), rng) for _ in range(N)]
        fps = [fp_supports(b[0], eps, delta) for b in blocks]
        if any(d for _, d in fps):
            continue
        adj, off = cycle_adj(blocks)
        full, d = fp_supports(adj, eps, delta)
        if d:
            continue
        pairfp = []
        for i in range(N):
            A, B = blocks[i], blocks[(i + 1) % N]
            pf, dd = fp_supports(pair_adj(A[0], A[1], B[0], B[2]), eps, delta)
            if dd:
                break
            pairfp.append(set(pf))
        else:
            for ch in itertools.product(*[list(f.keys()) for f, _ in fps]):
                H = all(frozenset(ch[i]) not in pairfp[i] and
                        frozenset(set(ch[i]) | {len(blocks[i][0]) + u for u in ch[(i + 1) % N]}) not in pairfp[i]
                        for i in range(N))
                U = frozenset(int(off[i]) + u for i, sg in enumerate(ch) for u in sg)
                if H:
                    held += 1; held_fail += U not in full
                else:
                    notheld += 1; notheld_fail += U not in full
    return {"eps": eps, "delta": delta, "unions_with_all_H": held, "failures_with_all_H": held_fail,
            "unions_with_some_H_false": notheld, "failures_with_some_H_false": notheld_fail,
            "pass": held > 0 and held_fail == 0}

def main() -> int:
    quick = "--quick" in sys.argv
    t0 = time.time()
    params = [(0.25, 0.5), (0.01, 0.02), (0.32, 0.5), (0.001, 10.0), (0.6, 2.0), (0.09, 0.1), (0.1, 0.5), (0.74, 3.0)]
    if quick:
        params = params[:2]
    vals = [validate(e, d, 20 if quick else 100, 7) for e, d in params[:2]]
    pairs = [pair_table(2 if quick else 3, e, d) for e, d in (params[:1] if quick else params[:4])]
    lem3 = lemma3(300 if quick else 3000, 5)
    thm2 = [theorem2(e, d, 800 if quick else 6000, 3) for e, d in params[:2]]
    runs = [search(e, d, 4000 if quick else 40000, 100 + k) for k, (e, d) in enumerate(params)]
    ok = (all(v["mismatches"] == 0 for v in vals) and all(p["pass"] for p in pairs) and lem3["pass"]
          and all(x["pass"] for x in thm2) and all(r["counterexample"] is None for r in runs))
    out = {"mode": "quick" if quick else "full", "lemma1_reduction_vs_brute_force": vals,
           "lemma2_pair_inequalities": pairs, "lemma3_cyclic_matrices": lem3,
           "theorem2_hypothesis_test": thm2, "theorem1_random_search": runs,
           "pass": ok, "python": platform.python_version(), "numpy": np.__version__,
           "seconds": round(time.time() - t0, 1)}
    Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2, default=lambda o: o.item()) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, default=lambda o: o.item()))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
