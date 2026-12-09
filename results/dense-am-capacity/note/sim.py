"""Monte Carlo for the figure: P(all patterns retrieved) under the static criterion.
lambda = inf : |xi_mu|^2 > max_{nu != mu} xi_mu . xi_nu           for every mu
lambda < inf : |xi_mu|^2 > (1/lam) log sum_{nu != mu} exp(lam xi_mu . xi_nu)
Fixed seed; Wilson 95% intervals.  Output: sim.json
"""
import json, math, time
import numpy as np
from scipy.special import logsumexp

SEED = 20261127
CHUNK = 1500
PMAX = 20000

def all_retrieved(X, lam):
    P = X.shape[0]
    d = np.einsum("ij,ij->i", X, X)
    order = np.argsort(d)              # shortest patterns first: failures show up early
    X, d = X[order], d[order]
    for i in range(0, P, CHUNK):
        idx = np.arange(i, min(i + CHUNK, P))
        G = X[idx] @ X.T
        G[idx - i, idx] = -np.inf
        F = G.max(axis=1) if math.isinf(lam) else logsumexp(lam * G, axis=1) / lam
        if (F >= d[idx]).any():
            return False
    return True

def wilson(k, n, z=1.96):
    p = k / n; den = 1 + z*z/n
    cen = (p + z*z/(2*n)) / den
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return [max(0.0, cen - half), min(1.0, cen + half)]

def run(lam, sizes, alphas, trials, rng):
    out = {}
    for N in sizes:
        rows = []
        for a in alphas:
            P = int(math.floor(math.exp(a * N)))
            if P > PMAX or P < 2:
                continue
            k = sum(all_retrieved(rng.standard_normal((P, N)), lam) for _ in range(trials))
            rows.append({"alpha": round(a, 4), "P": P, "trials": trials, "ok": k, "wilson95": wilson(k, trials)})
            print(f"lam={lam} N={N} alpha={a:.2f} P={P}: {k}/{trials}", flush=True)
        out[str(N)] = rows
    return out

t0 = time.time()
rng = np.random.default_rng(SEED)
res = {"seed": SEED}
res["inf"] = run(math.inf, (16, 24, 32, 40), np.arange(0.08, 0.3001, 0.01), 300, rng)
res["0.3"] = run(0.3, (30, 45, 60), np.arange(0.06, 0.1801, 0.01), 200, rng)
res["runtime_s"] = round(time.time() - t0, 1)
res["versions"] = {"numpy": np.__version__}
json.dump(res, open("sim.json", "w"), indent=1)
print("done", res["runtime_s"], "s")
