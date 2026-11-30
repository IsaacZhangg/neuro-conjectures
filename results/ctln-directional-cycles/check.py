"""Work-in-progress checks for target 26 (Parmelee et al., Conjecture 1.6).

The result is open; this script records the search done so far. It
(1) validates the reduction in METHODS.md: for random simply-embedded
directional cycles, the fixed point supports of the full graph, found by brute
force, are exactly the unions predicted by the N x N linear system; and
(2) runs a random search for a directional cycle in which some union of local
fixed point supports is not a fixed point support of the whole graph (a
counterexample to Conjecture 1.6).

Exit 0 if the reduction matches brute force everywhere and no counterexample
is found, 1 otherwise. Writes check-output.json.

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


def main() -> int:
    quick = "--quick" in sys.argv
    t0 = time.time()
    params = [(0.25, 0.5), (0.01, 0.02), (0.32, 0.5), (0.001, 10.0), (0.6, 2.0), (0.09, 0.1), (0.1, 0.5), (0.74, 3.0)]
    if quick:
        params = params[:2]
    vals = [validate(e, d, 20 if quick else 100, 7) for e, d in params[:2]]
    runs = [search(e, d, 4000 if quick else 40000, 100 + k) for k, (e, d) in enumerate(params)]
    ok = all(v["mismatches"] == 0 for v in vals) and all(r["counterexample"] is None for r in runs)
    out = {"mode": "quick" if quick else "full", "reduction_validation": vals, "random_search": runs,
           "pass": ok, "python": platform.python_version(), "numpy": np.__version__,
           "seconds": round(time.time() - t0, 1)}
    Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
