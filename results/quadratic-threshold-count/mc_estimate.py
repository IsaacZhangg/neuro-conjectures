r"""Monte Carlo estimate of q_k = g_k / C(N-1, k) for the degree-two feature
matroid of {-1,1}^n (PROOF.md, Sections 2 to 4).

q_k is the probability that S u {e0} is an NBC set, for S a uniform k-subset of
the cube minus e0 = (1, ..., 1) and the order with e0 first and the other points
in uniformly random order. For each sampled S the script computes, modulo two
primes, whether S u {e0} is independent, the closure of S (the cube points in
the span of the feature vectors of S), the circuit of each extra point, and the
probability over the order that no extra point is the minimum of its circuit:
exactly when there is one extra point, by 4000 random orders when there are
several. A dependency is recorded only when both primes find it, so the
estimate errs only if both primes divide the same nonzero minor.

    python mc_estimate.py n K depth seed
estimates q_k for k = m-1, ..., m-depth from K samples each and writes
mc_n{n}_s{seed}.json.
"""
import numpy as np, itertools, math, sys, json, time
P1, P2 = 2147483647, 2147483629

def feats(n):
    X = 1 - 2*((np.arange(2**n)[:, None] >> np.arange(n)) & 1)
    cols = [np.ones(2**n, dtype=np.int64)] + [X[:, i] for i in range(n)] + \
           [X[:, i]*X[:, j] for i, j in itertools.combinations(range(n), 2)]
    return np.stack(cols, 1).astype(np.int64)

def rref(A, p):
    A = A % p; k, m = A.shape; piv = []; r = 0
    for c in range(m):
        if r == k: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]
        if i != r: A[[r, i]] = A[[i, r]]
        A[r] = A[r] * pow(int(A[r, c]), p-2, p) % p
        f = A[:, c].copy(); f[r] = 0
        A = (A - (f[:, None] * A[r][None, :]) % p) % p
        piv.append(c); r += 1
    return A[:r], piv

def kernel(A, p):
    R, piv = rref(A, p); m = A.shape[1]
    free = [c for c in range(m) if c not in piv]
    V = np.zeros((len(free), m), dtype=np.int64)
    for t, f in enumerate(free):
        V[t, f] = 1
        for i, c in enumerate(piv): V[t, c] = (-R[i, f]) % p
    return V, len(piv)

def solve_coeffs(FS, v, p):
    # find a with a @ FS = v (mod p)
    A = np.concatenate([FS.T, v[:, None]], 1)
    R, piv = rref(A, p); k = FS.shape[0]
    a = np.zeros(k, dtype=np.int64)
    for i, c in enumerate(piv):
        if c < k: a[c] = R[i, k]
    return a

def sample(F, k, rng, nperm=4000):
    N, m = F.shape
    S = 1 + rng.choice(N-1, size=k, replace=False)  # e0 = index 0
    FS = F[S]
    res = {}
    for p in (P1, P2):
        V, rk = kernel(FS, p)
        Z = np.nonzero(((V @ F.T) % p == 0).all(0))[0]
        res[p] = (rk, set(Z.tolist()))
    rk = max(res[P1][0], res[P2][0])
    if rk < k: return 0.0, 'dep', 0
    Z = res[P1][1] & res[P2][1]
    if 0 in Z: return 0.0, 'e0', 0
    extras = sorted(Z - set(S.tolist()))
    if not extras: return 1.0, 'ok', 0
    circs = []
    for e in extras:
        a1 = solve_coeffs(FS, F[e], P1); a2 = solve_coeffs(FS, F[e], P2)
        sup = set(np.nonzero(a1)[0].tolist()) | set(np.nonzero(a2)[0].tolist())
        circs.append([e] + [int(S[i]) for i in sup])
    if len(circs) == 1: return 1 - 1/len(circs[0]), 'x1', len(circs[0])
    U = sorted(set().union(*map(set, circs))); idx = {u: i for i, u in enumerate(U)}
    good = 0
    for _ in range(nperm):
        t = rng.random(len(U))
        if not any(t[idx[c[0]]] < min(t[idx[d]] for d in c[1:]) for c in circs): good += 1
    return good/nperm, 'xmany', min(len(c) for c in circs)

if __name__ == '__main__':
    n = int(sys.argv[1]); K = int(sys.argv[2]); depth = int(sys.argv[3]); seed = int(sys.argv[4])
    F = feats(n); N, m = F.shape; rng = np.random.default_rng(seed)
    out = {'n': n, 'N': N, 'm': m, 'K': K, 'seed': seed, 'levels': {}}
    t0 = time.time()
    for k in range(m-1, m-1-depth, -1):
        vals = []; kinds = {}; csz = {}
        for _ in range(K):
            v, kind, c = sample(F, k, rng); vals.append(v); kinds[kind] = kinds.get(kind, 0)+1
            if c: csz[c] = csz.get(c, 0)+1
        vals = np.array(vals)
        out['levels'][k] = {'q': vals.mean(), 'se': vals.std(ddof=1)/math.sqrt(K), 'kinds': kinds,
                            'circuit_sizes': {str(a): b for a, b in sorted(csz.items())}}
        print(n, k, out['levels'][k], round(time.time()-t0, 1), flush=True)
    json.dump(out, open(f'mc_n{n}_s{seed}.json', 'w'), indent=1)
