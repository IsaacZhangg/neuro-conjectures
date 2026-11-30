"""Checks for target 34: majority dynamics on G(n, d/n) from a uniform start.

1. Exact checks on small graphs (all 2^n starts): Lemma 1 (a vertex that is
   -1 after a step had at least half its neighbours at -1), monotonicity,
   oddness, and Theorem C: E[S_t^2 | G] <= sum_i |B_{2t}(i)|, with
   E[y_i(t) y_j(t) | G] = 0 whenever dist(i, j) > 2t.
2. Fixed-degree consensus scan: for fixed d, the fraction of runs whose
   even-time limit is within 5% of unanimity, for growing n, together with
   the standardized initial bias Z = S_0 / sqrt(n) of each run.
3. Damage-spreading gain: from an exactly balanced start, set K random -1
   vertices to +1 in a coupled copy and record G(t) = (S'_t - S_t) / (2K).

--quick runs small sizes (CI); the full run reproduces the tables in
METHODS.md and writes check-output.json.
"""
import itertools
import json
import sys
from collections import deque

import numpy as np


def step_np(src, dst, n, y):
    h = np.bincount(src, weights=y[dst].astype(np.float64), minlength=n)
    return np.where(h > 0, 1, np.where(h < 0, -1, y)).astype(np.int8)


def gnp(n, d, rng):
    m = rng.binomial(n * (n - 1) // 2, d / n)
    keys = np.empty(0, dtype=np.int64)
    while keys.size < m:
        k = int((m - keys.size) * 1.1) + 100
        i = rng.integers(0, n, k)
        j = rng.integers(0, n, k)
        ok = i != j
        a, b = np.minimum(i[ok], j[ok]), np.maximum(i[ok], j[ok])
        keys = np.unique(np.concatenate([keys, a * n + b]))
    keys = rng.permutation(keys)[:m]
    a, b = keys // n, keys % n
    return np.concatenate([a, b]), np.concatenate([b, a])


# ---------- 1. exact small-graph checks ----------

def exact_checks(n, p, tmax, seeds):
    worst_ratio = 0.0
    for seed in range(seeds):
        rng = np.random.default_rng(seed)
        adj = [[] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    adj[i].append(j)
                    adj[j].append(i)
        dist = np.full((n, n), 10**9)
        for s in range(n):
            dist[s, s] = 0
            q = deque([s])
            while q:
                u = q.popleft()
                for w in adj[u]:
                    if dist[s, w] > dist[s, u] + 1:
                        dist[s, w] = dist[s, u] + 1
                        q.append(w)

        def step(y):
            out = []
            for v in range(n):
                h = sum(y[u] for u in adj[v])
                out.append(1 if h > 0 else -1 if h < 0 else y[v])
            return tuple(out)

        configs = list(itertools.product((-1, 1), repeat=n))
        traj = {}
        for y in configs:
            ys = [y]
            for _ in range(tmax):
                nxt = step(ys[-1])
                # Lemma 1
                for v in range(n):
                    if nxt[v] == -1:
                        minus = sum(1 for u in adj[v] if ys[-1][u] == -1)
                        assert 2 * minus >= len(adj[v])
                ys.append(nxt)
            traj[y] = ys
        # oddness and monotonicity of one step
        for y in configs:
            neg = tuple(-a for a in y)
            assert traj[neg][1] == tuple(-a for a in traj[y][1])
        for _ in range(200):
            y = configs[rng.integers(len(configs))]
            yp = tuple(max(a, b) for a, b in zip(y, configs[rng.integers(len(configs))]))
            assert all(a <= b for a, b in zip(traj[y][1], traj[yp][1]))
        for t in range(tmax + 1):
            Y = np.array([traj[y][t] for y in configs], dtype=np.float64)
            C = Y.T @ Y / len(configs)
            far = dist > 2 * t
            assert np.abs(C[far]).max(initial=0.0) < 1e-12
            ES2 = C.sum()
            bound = (dist <= 2 * t).sum()
            assert ES2 <= bound + 1e-9
            worst_ratio = max(worst_ratio, ES2 / bound)
    return {"n": n, "p": p, "tmax": tmax, "graphs": seeds, "max E[S_t^2]/bound": round(worst_ratio, 4)}


# ---------- 2. fixed-degree consensus scan ----------

def run_to_limit(n, d, seed):
    rng = np.random.default_rng(seed)
    src, dst = gnp(n, d, rng)
    y = rng.choice(np.array([-1, 1], dtype=np.int8), n)
    z = float(y.sum()) / np.sqrt(n)
    prev = None
    for t in range(1, 100000):
        new = step_np(src, dst, n, y)
        if prev is not None and np.array_equal(new, prev):
            q = float((new == 1).mean())
            return {"Z": round(z, 4), "T": t, "minq": round(min(q, 1 - q), 4)}
        prev, y = y, new
    raise RuntimeError("no period-2 limit")


def scan(d, ns, runs):
    rows = []
    for n, r in zip(ns, runs):
        res = [run_to_limit(n, d, 1000 * n + s) for s in range(r)]
        cons = sum(x["minq"] < 0.05 for x in res)
        rows.append({"d": d, "n": n, "runs": r, "consensus": cons, "fraction": round(cons / r, 3), "detail": res})
    return rows


# ---------- 3. damage-spreading gain ----------

def damage(n, d, K, seed, tmax):
    rng = np.random.default_rng(seed)
    src, dst = gnp(n, d, rng)
    y = np.full(n, -1, np.int8)
    y[rng.permutation(n)[: n // 2]] = 1
    yp = y.copy()
    yp[rng.choice(np.flatnonzero(y == -1), K, replace=False)] = 1
    gains, maxm = [1.0], 0.0
    for _ in range(tmax):
        y, yp = step_np(src, dst, n, y), step_np(src, dst, n, yp)
        assert (yp >= y).all()  # monotone coupling
        gains.append(float((yp.astype(np.int64) - y).sum()) / (2 * K))
        maxm = max(maxm, abs(float(y.mean())))
    return {"n": n, "d": d, "K": K, "seed": seed, "G": [round(g, 2) for g in gains], "max|m|": round(maxm, 5)}


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    out = {"quick": quick}
    out["exact"] = [exact_checks(9, 0.4, 3, 3 if quick else 10), exact_checks(11, 0.3, 3, 1 if quick else 4)]
    if quick:
        out["scan"] = scan(8, [2000, 20000], [6, 6])
        out["damage"] = [damage(20000, 8, 20, 0, 40)]
    else:
        out["scan"] = scan(8, [10**4, 10**5, 10**6], [96, 64, 32]) + scan(10, [10**4, 10**5, 10**6], [96, 64, 24])
        out["damage"] = [damage(4 * 10**6, d, 400, s, 80) for d in (6, 8, 10, 12) for s in range(2)]
    summary = {k: v for k, v in out.items() if k != "scan"}
    summary["scan"] = [{k: r[k] for k in ("d", "n", "runs", "consensus", "fraction")} for r in out["scan"]]
    summary["damage"] = [dict(r, G={t: r["G"][t] for t in (1, 2, 4, 8, 16, 32, 64) if t < len(r["G"])}) for r in out["damage"]]
    print(json.dumps(summary, indent=1))
    if not quick:
        json.dump(out, open("check-output.json", "w"), indent=1)
