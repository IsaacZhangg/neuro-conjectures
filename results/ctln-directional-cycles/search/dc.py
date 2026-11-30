"""Search for counterexamples to Conjecture 1.6 (simply-embedded directional cycles).

Graph convention: adj[u][v] = 1 means u -> v.  W[i][j] = -1+eps if j -> i, else -1-delta.
"""
import itertools, sys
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
