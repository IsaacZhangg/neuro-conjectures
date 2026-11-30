"""Floating-point illustration (guide only; the proof does not use it)."""
import numpy as np
from scipy.integrate import solve_ivp

W = np.array([[0.9, -2, 0.1], [2, 0.9, -5], [-10, 5, -3]])
d = np.array([1.02, -0.35, -0.5])
xstar = np.array([0.2, 0.5, 0.0])


def rhs(cap):
    def f(t, x):
        u = W @ x + d
        return -x + (np.clip(u, 0, cap) if cap is not None else np.maximum(u, 0))
    return f


def run(cap, x0, T, n=4001):
    sol = solve_ivp(rhs(cap), (0, T), x0, method="LSODA", rtol=1e-10, atol=1e-13,
                    t_eval=np.linspace(0, T, n), max_step=0.01)
    return sol.t, sol.y.T


def summary(cap, T=200.0, seeds=8, eps=1e-6):
    out = {"cap": cap}
    y0 = np.array([1, 2, 0]) + 0.015 * np.array([-3, 0, 10])
    t, X = run(cap, xstar + eps * y0, T)
    dist = np.linalg.norm(X - xstar, axis=1)
    out["cone_start_eps"] = eps
    out["distance_at_t"] = {str(k): float(dist[np.searchsorted(t, k)]) for k in (0, 10, 20, 40, 80, T)}
    rng = np.random.default_rng(0)
    finals = []
    for _ in range(seeds):
        x0 = rng.uniform(0, 1, 3)
        t, X = run(cap, x0, T)
        tail = X[t > T - 40]
        finals.append({"x0": x0.round(4).tolist(),
                       "tail_min_dist_to_xstar": float(np.linalg.norm(tail - xstar, axis=1).min()),
                       "tail_x3_range": [float(tail[:, 2].min()), float(tail[:, 2].max())],
                       "tail_max_norm": float(np.abs(tail).max())})
    out["random_starts"] = finals
    return out


if __name__ == "__main__":
    import json
    print(json.dumps([summary(1.0), summary(None)], indent=1))
