"""Exhaustive N=3 search: all labeled simply-embedded directional 3-cycles with blocks of size <= 3."""
import pickle, sys, time, numpy as np, numba
from dc import fp_supports

@numba.njit(cache=True)
def kernel(indptr, indices, Dd, rs, rc, recs, delta, kap, maxfail):
    n = rs.shape[0]
    tested = 0; nontriv = 0; nfail = 0; minc = 1e9
    fails = np.zeros((maxfail, 6), dtype=np.int64)
    for X in range(n):
        if rc[X] == 0: continue
        for p in range(indptr[X], indptr[X + 1]):
            Y = indices[p]
            if rc[Y] == 0: continue
            for q in range(indptr[Y], indptr[Y + 1]):
                Z = indices[q]
                if rc[Z] == 0 or Dd[Z, X] == 0: continue
                tested += 1
                if rc[X] == 1 and rc[Y] == 1 and rc[Z] == 1: continue
                nontriv += 1
                for a in range(rc[X]):
                    for b in range(rc[Y]):
                        for c in range(rc[Z]):
                            r = (rs[X] + a, rs[Y] + b, rs[Z] + c)
                            G = np.zeros((3, 3))
                            for i in range(3):
                                for l in range(3):
                                    if l == i: continue
                                    s = recs[r[l], 0]
                                    e = 0.0
                                    if l == (i + 2) % 3: e += recs[r[l], 1]  # l = i-1, forward senders
                                    if l == (i + 1) % 3: e += recs[r[l], 2]  # l = i+1, back senders
                                    G[i, l] = -(1 + delta) * s + kap * e
                            M = np.eye(3) - G
                            cc = np.linalg.solve(M, np.ones(3))
                            m = cc.min()
                            if m < minc: minc = m
                            if m <= 1e-9:
                                if nfail < maxfail:
                                    fails[nfail, 0] = X; fails[nfail, 1] = Y; fails[nfail, 2] = Z
                                    fails[nfail, 3] = a; fails[nfail, 4] = b; fails[nfail, 5] = c
                                nfail += 1
    return tested, nontriv, nfail, minc, fails

def build(eps, delta):
    blocks = pickle.load(open("blocks3.pkl", "rb"))
    D = np.load("D.npy")
    cache = {}
    rs = np.zeros(len(blocks), np.int64); rc = np.zeros(len(blocks), np.int64); recs = []; sup = []
    for i, (adj, F, B) in enumerate(blocks):
        if adj not in cache: cache[adj] = fp_supports(adj, eps, delta)
        f, deg = cache[adj]
        rs[i] = len(recs)
        if deg: continue
        for sig, z in f.items():
            sl = sorted(sig)
            recs.append((z.sum(), sum(z[t] for t, u in enumerate(sl) if u in F), sum(z[t] for t, u in enumerate(sl) if u in B)))
            sup.append(sig)
        rc[i] = len(f)
    from scipy.sparse import csr_matrix
    S = csr_matrix(D)
    return blocks, D, S.indptr.astype(np.int64), S.indices.astype(np.int64), rs, rc, np.array(recs), sup

if __name__ == "__main__":
    eps, delta = float(sys.argv[1]), float(sys.argv[2])
    t0 = time.time()
    blocks, D, ip, ix, rs, rc, recs, sup = build(eps, delta)
    tested, nontriv, nfail, minc, fails = kernel(ip, ix, D, rs, rc, recs, delta, eps + delta, 20)
    print(f"eps {eps} delta {delta} cycles {tested} nontrivial {nontriv} failures {nfail} min_c {minc:.3e} time {time.time()-t0:.0f}s", flush=True)
    for row in fails[:min(nfail, 20)]:
        X, Y, Z, a, b, c = row
        print("FAIL", [blocks[X], blocks[Y], blocks[Z]], [sup[rs[X] + a], sup[rs[Y] + b], sup[rs[Z] + c]])
