"""Numerical checks for PROOF.md (diagonal Lyapunov stability, unequal leaks).

Draws random networks with W - D Lyapunov diagonally stable and D far from a
multiple of the identity, then checks:

1. Lemma 1: v_i (g_i - v_i) >= 0 at random points of X.
2. Lemma 2: V >= (1/2) sum p_i v_i^2.
3. Lemma 3: the formula (1) for dV/dt matches a central finite difference of V
   along f, and dV/dt <= -v^T M v.
4. Theorem: high-accuracy simulations from several corners and random points
   of X all reach the same zero of f, and V decreases along each of them.

Writes check-output.json. Run: python check.py
"""

import json
import sys

import numpy as np
from scipy.integrate import solve_ivp

RNG = np.random.default_rng(20261130)


def random_network(n, rng):
    """Return W, d, p with P(W - D) + (W - D)^T P = -2M, M positive definite."""
    p = np.exp(rng.normal(0, 1.5, n))
    K = rng.normal(0, 4, (n, n))
    K = K - K.T
    L = np.tril(rng.normal(0, 1, (n, n)))
    M = L @ L.T + 1e-3 * np.eye(n)
    A = np.diag(1 / p) @ (K - M)
    d = np.exp(rng.normal(0, 1.5, n))
    W = A + np.diag(d)
    s = max(np.abs(W).max(), d.max())
    # Scaling W and D together rescales time; P and the LDS property survive.
    return W / s, d / s, p


def clip(s):
    return np.clip(s, 0.0, 1.0)


def parts(W, d, u, x):
    A = W - np.diag(d)
    y = d * x
    g = A @ x + u
    v = clip(y + g) - y
    return A, y, g, v


def V(W, d, p, u, x):
    _, _, g, v = parts(W, d, u, x)
    return float(p @ (g * v - 0.5 * v * v))


def main():
    out = {"networks": 0, "points": 0, "simulations": 0}
    worst_sign = np.inf
    worst_lower = np.inf
    worst_formula = 0.0
    worst_decrease = -np.inf
    worst_spread = 0.0
    worst_residual = 0.0
    worst_V_increase = -np.inf
    min_aniso = np.inf
    for trial in range(400):
        n = int(RNG.integers(2, 7))
        W, d, p = random_network(n, RNG)
        A = W - np.diag(d)
        M = -0.5 * (np.diag(p) @ A + A.T @ np.diag(p))
        assert np.linalg.eigvalsh(M).min() > 0
        min_aniso = min(min_aniso, d.max() / d.min())
        u = RNG.normal(0, 2, n)
        out["networks"] += 1
        for _ in range(50):
            x = RNG.uniform(0, 1, n) / d
            _, y, g, v = parts(W, d, u, x)
            worst_sign = min(worst_sign, float((v * (g - v)).min()))
            worst_lower = min(worst_lower, V(W, d, p, u, x) - 0.5 * float(p @ (v * v)))
            formula = -v @ M @ v - float(np.sum(p * d * v * (g - v)))
            h = 1e-6
            fd = (V(W, d, p, u, x + h * v) - V(W, d, p, u, x - h * v)) / (2 * h)
            scale = 1 + abs(formula)
            worst_formula = max(worst_formula, abs(fd - formula) / scale)
            worst_decrease = max(worst_decrease, formula + v @ M @ v)
            out["points"] += 1
        if trial < 120:
            f = lambda t, z: -d * z + clip(W @ z + u)
            T = 300.0 / d.min()
            starts = [np.zeros(n), 1 / d] + [RNG.uniform(0, 1, n) / d for _ in range(2)]
            ends = []
            for z0 in starts:
                sol = solve_ivp(f, (0, T), z0, method="LSODA", rtol=1e-10,
                                atol=1e-13, dense_output=True)
                ts = np.linspace(0, T, 400)
                Vs = np.array([V(W, d, p, u, sol.sol(t)) for t in ts])
                worst_V_increase = max(worst_V_increase, float(np.diff(Vs).max()))
                ends.append(sol.y[:, -1])
                out["simulations"] += 1
            worst_spread = max(worst_spread, max(
                float(np.abs(a - b).max() * d.max()) for a in ends for b in ends))
            worst_residual = max(worst_residual,
                                 max(float(np.abs(f(0, e)).max()) for e in ends))
    out.update({
        "min over points of v_i (g_i - v_i) (Lemma 1, must be >= 0)": worst_sign,
        "min of V - (1/2) sum p_i v_i^2 (Lemma 2, must be >= 0)": worst_lower,
        "max relative error of formula (1) vs finite difference": worst_formula,
        "max of dV/dt + v^T M v (Lemma 3, must be <= 0)": worst_decrease,
        "max increase of V between samples along simulations": worst_V_increase,
        "max spread of end points (scaled by max d)": worst_spread,
        "max |f| at end points": worst_residual,
        "smallest max(d)/min(d) among networks": min_aniso,
    })
    ok = (worst_sign >= -1e-12 and worst_lower >= -1e-12
          and worst_formula < 1e-4 and worst_decrease <= 1e-12
          and worst_V_increase <= 1e-8 and worst_spread < 1e-6
          and worst_residual < 1e-7)
    out["all checks pass"] = bool(ok)
    with open("check-output.json", "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(out, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
