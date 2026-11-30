"""Numerical check of Theorems A and B (target 10, feedback alignment).

Network: L = 3 hidden ReLU layers of width m (four weight layers), NTK
parametrization, He scaling sigma(z) = sqrt(2) max(z, 0), all forward and
feedback weights i.i.d. N(0, 1). Data: n = 12 random unit inputs in R^16,
labels uniform in [-1, 1]. Training: gradient descent with step 0.1 on
squared loss, a discretization of the gradient flow in PROOF.md, up to time
T = 60 (600 steps) for full training, and step 0.05 up to time T = 2 (40
steps) for the frozen-readout runs. Theorem B is a statement on a bounded time
window whose length may grow only slowly with the width; over long windows the
small hidden-layer FA kernel, which is not positive semidefinite, can make the
frozen-readout FA error grow at finite width.

For each width the script runs four trainings from the same initialization:

  fa       feedback alignment, all layers trained (Theorem A)
  fa_frz   feedback alignment, readout frozen (Theorem B)
  bp       backpropagation, all layers trained (contrast)
  bp_frz   backpropagation, readout frozen (contrast for Theorem B)

and records the final loss ratio l(T)/l(0), the largest operator norm of the
hidden-layer FA kernel H(t) along the FA run, and the largest relative
distance between the FA training error and the readout-only kernel flow
e(t) = exp(-K t) e(0), with K the NNGP kernel of the last layer (Theorem A
part 3). The same distance for backpropagation is recorded for contrast.

Pass criteria (full run): at the largest width the FA loss ratio is below
1e-3 and the frozen-readout FA loss ratio is above 0.8; the frozen-readout
backpropagation loss ratio is below 1e-2 at every width; from the smallest to
the largest width, |1 - frozen-readout FA loss ratio|, max ||H|| and the FA
distance to the kernel flow all fall by at least a factor 2, and the
backpropagation distance to the kernel flow stays above 0.1.

    python check.py --quick    # under a minute, smoke test only
    python check.py            # a few minutes on one CPU
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

import numpy as np

S2 = np.sqrt(2.0)


def kappa1(r):
    r = np.clip(r, -1.0, 1.0)
    return (np.sqrt(1.0 - r * r) + (np.pi - np.arccos(r)) * r) / np.pi


def data(n=12, d=16, seed=1):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((n, d))
    X /= np.linalg.norm(X, axis=1, keepdims=True)
    y = rng.uniform(-1, 1, n)
    return X, y


def nngp(X, L):
    K = X @ X.T
    lams = []
    for _ in range(L):
        K = kappa1(K)
        lams.append(float(np.linalg.eigvalsh(K)[0]))
    return K, lams


class Net:
    def __init__(self, X, m, L, seed):
        rng = np.random.default_rng(seed)
        d = X.shape[1]
        self.m, self.L, self.X = m, L, X
        self.W = [rng.standard_normal((m, d))] + [rng.standard_normal((m, m)) for _ in range(L - 1)]
        self.v = rng.standard_normal(m)
        self.B = [None] + [rng.standard_normal((m, m)) for _ in range(L - 1)]  # B[l] replaces W[l].T
        self.b = rng.standard_normal(m)

    def forward(self):
        m = self.m
        xs, hs = [self.X], []
        for l in range(self.L):
            h = xs[-1] @ self.W[l].T if l == 0 else xs[-1] @ self.W[l].T / np.sqrt(m)
            hs.append(h)
            xs.append(S2 * np.maximum(h, 0.0))
        f = xs[-1] @ self.v / np.sqrt(m)
        return xs, hs, f

    def backward(self, hs, fa):
        """Per-sample backward signals delta_l (n x m), true (fa=False) or FA."""
        m, L = self.m, self.L
        top = self.b if fa else self.v
        dl = (S2 * (hs[-1] > 0)) * top[None, :] / np.sqrt(m)
        out = [None] * L
        out[L - 1] = dl
        for l in range(L - 1, 0, -1):
            M = self.B[l] if fa else self.W[l].T  # maps layer-l signal to layer l-1 (as rows)
            dl = (S2 * (hs[l - 1] > 0)) * (dl @ M.T) / np.sqrt(m)
            out[l - 1] = dl
        return out

    def step(self, eta, fa, train_readout, e, xs, hs):
        m = self.m
        ds = self.backward(hs, fa)
        for l in range(self.L):
            inp = xs[l] if l == 0 else xs[l] / np.sqrt(m)
            self.W[l] -= eta * (ds[l] * e[:, None]).T @ inp
        if train_readout:
            self.v -= eta * xs[-1].T @ e / np.sqrt(m)


def H_norm(net, xs, hs):
    d_true = net.backward(hs, fa=False)
    d_fa = net.backward(hs, fa=True)
    H = np.zeros((net.X.shape[0],) * 2)
    for l in range(net.L):
        q = net.X @ net.X.T if l == 0 else xs[l] @ xs[l].T / net.m
        H += (d_true[l] @ d_fa[l].T) * q
    return float(np.linalg.norm(H, 2))


def train(X, y, K, m, L, seed, mode, T, eta, checkpoints):
    net = Net(X, m, L, seed)
    fa = mode.startswith("fa")
    readout = not mode.endswith("frz")
    xs, hs, f = net.forward()
    e0 = f - y
    w, U = np.linalg.eigh(K)
    steps = int(round(T / eta))
    hmax, dev = 0.0, 0.0
    for s in range(steps + 1):
        xs, hs, f = net.forward()
        e = f - y
        if s % checkpoints == 0 or s == steps:
            t = s * eta
            ref = U @ (np.exp(-w * t) * (U.T @ e0))
            dev = max(dev, float(np.linalg.norm(e - ref) / np.linalg.norm(e0)))
            if mode == "fa":
                hmax = max(hmax, H_norm(net, xs, hs))
        if s == steps:
            break
        net.step(eta, fa, readout, e, xs, hs)
    return {"loss_ratio": float(np.sum(e ** 2) / np.sum(e0 ** 2)), "max_H": hmax, "max_dist_to_kernel_flow": dev}


def main() -> int:
    quick = "--quick" in sys.argv
    t0 = time.time()
    L, eta = 3, 0.1
    X, y = data()
    K, lams = nngp(X, L)
    if quick:
        widths, T = [128, 512], 20.0
    else:
        widths, T = [256, 512, 1024, 2048, 4096], 60.0
    T_frz, eta_frz = 2.0, 0.05
    rows = []
    for m in widths:
        row = {"width": m}
        for mode in ["fa", "bp"]:
            row[mode] = train(X, y, K, m, L, seed=1000 + m, mode=mode, T=T, eta=eta, checkpoints=10)
        for mode in ["fa_frz", "bp_frz"]:
            row[mode] = train(X, y, K, m, L, seed=1000 + m, mode=mode, T=T_frz, eta=eta_frz, checkpoints=10)
        rows.append(row)
        print(json.dumps(row), flush=True)
    first, last = rows[0], rows[-1]
    checks = {
        "fa_loss_small_at_largest_width": last["fa"]["loss_ratio"] < 1e-3,
        "fa_frozen_readout_stalls_at_largest_width": last["fa_frz"]["loss_ratio"] > 0.8,
        "bp_frozen_readout_trains_at_every_width": all(r["bp_frz"]["loss_ratio"] < 1e-2 for r in rows),
        "fa_frozen_readout_change_falls_with_width":
            abs(1 - last["fa_frz"]["loss_ratio"]) < 0.5 * abs(1 - first["fa_frz"]["loss_ratio"]),
        "max_H_falls_with_width": last["fa"]["max_H"] < 0.5 * first["fa"]["max_H"],
        "fa_approaches_kernel_flow": last["fa"]["max_dist_to_kernel_flow"] < 0.5 * first["fa"]["max_dist_to_kernel_flow"],
        "bp_does_not_follow_kernel_flow": last["bp"]["max_dist_to_kernel_flow"] > 0.1,
    }
    ok = True if quick else all(checks.values())
    out = {"mode": "quick" if quick else "full", "L_hidden": L, "n": int(X.shape[0]), "d": int(X.shape[1]),
           "step": eta, "T": T, "step_frozen_readout": eta_frz, "T_frozen_readout": T_frz, "lambda_min_K_layers_1_to_L": lams, "runs": rows,
           "checks": checks, "pass": ok, "python": platform.python_version(), "numpy": np.__version__,
           "seconds": round(time.time() - t0, 1)}
    Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("checks", "pass", "seconds")}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
