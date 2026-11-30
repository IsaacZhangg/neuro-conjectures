"""Exhaustive pair-directionality table for blocks of size <= 3."""
import itertools, numpy as np, numba, pickle, time
from dc import digraphs, pair_adj

@numba.njit(cache=True)
def directional_nb(adj, a):
    n = adj.shape[0]
    for mask in range(1, 1 << n):
        if mask & ((1 << a) - 1) == 0: continue
        found = False
        for j in range(a):
            if not (mask >> j & 1): continue
            for k in range(n):
                if k == j or not adj[j, k]: continue
                kin = mask >> k & 1
                if kin and adj[k, j]: continue
                ok = True
                for l in range(n):
                    if l == j or l == k or not (mask >> l & 1): continue
                    if adj[l, j] and not adj[l, k]:
                        ok = False; break
                if ok:
                    found = True; break
            if found: break
        if not found: return False
    return True

def subsets(m):
    return [frozenset(c) for r in range(m + 1) for c in itertools.combinations(range(m), r)]

if __name__ == "__main__":
    t0 = time.time()
    left = []   # (adj, F)
    right = []  # (adj, B)
    for m in (1, 2, 3):
        for adj in digraphs(m):
            for S in subsets(m):
                left.append((adj, S)); right.append((adj, S))
    table = {}
    for (aA, F) in left:
        for (aB, Bk) in right:
            M = np.array(pair_adj(aA, F, aB, Bk), dtype=np.int8)
            if directional_nb(M, len(aA)):
                table.setdefault((aA, F), []).append((aB, Bk))
    tot = sum(len(v) for v in table.values())
    print("left types", len(left), "directional pairs", tot, "time", time.time() - t0)
    pickle.dump(table, open("pairs3.pkl", "wb"))
