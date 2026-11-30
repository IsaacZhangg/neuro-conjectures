"""Numerical check of Theorems A and B (target 10, feedback alignment).

Network: L = 3 hidden ReLU layers of width m (four weight layers), NTK
parametrization, He scaling sigma(z) = sqrt(2) max(z, 0), all forward and
feedback weights i.i.d. N(0, 1). Data: n = 12 random unit inputs in R^16,
labels uniform in [-1, 1]. Training: gradient descent on squared loss, a
discretization of the gradient flow in PROOF.md: step 0.1 up to time T = 60
for full training, step 0.05 up to time T = 2 for frozen-readout training.

Widths 256 to 4096, four initializations each. From each initialization:

  ro       readout only (hidden layers fixed): random-features regression
  fa       feedback alignment, all layers trained (Theorem A)
  bp       backpropagation, all layers trained (contrast)
  fa_frz   feedback alignment, readout frozen (Theorem B)
  bp_frz   backpropagation, readout frozen (cited contrast)

Recorded: loss ratios l(T)/l(0); the largest operator norm of the
hidden-layer FA kernel H(t) along fa (every 10 steps) and along fa_frz (every
step); the largest distance, relative to ||e(0)||, between the fa (or bp)
error path and the ro error path from the same initialization. That distance
isolates the hidden-layer FA terms: by Theorem A part 3 and Remark 3 it should
vanish with width for fa and stay of order one for bp.

Pass criteria (full run, all recorded in check-output.json):
  - fa loss ratio below 1e-3 in every run;
  - median fa distance to ro falls by at least half from the smallest to the
    largest width, and at the largest width median bp distance to ro is at
    least four times the fa one;
  - median max ||H|| falls by at least half, along fa and along fa_frz;
  - in every fa_frz run that does not diverge,
    |log l(T)/l(0)| <= 1.25 * 2 T max ||H|| (the bound in Theorem B's proof,
    exp(-2 eps t) <= l(t)/l(0) <= exp(2 eps t) when ||H|| <= eps, with slack
    for the finite step), and the median |log l(T)/l(0)| falls by at least
    half with width;
  - no fa_frz run diverges at width 1024 or more (at small width the
    frozen-readout FA flow can blow up; Theorem B needs large width);
  - bp_frz loss ratio below 1e-2 in every run; no other run diverges.

    python check.py --quick    # seconds: two widths, one seed, smoke test, prints only
    python check.py            # about 15 minutes on one CPU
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


def run(X, y, m, L, seed, mode, T, eta, every, track_H=False, ref=None):
    """Train from the initialization given by seed. mode is fa, bp or ro
    (readout only), with suffix _frz for a frozen readout. Returns the loss
    ratio, the error at every checkpoint, the largest ||H|| over checkpoints
    (if track_H) and the largest distance to the reference error path ref."""
    net = Net(X, m, L, seed)
    fa = mode.startswith("fa")
    readout = not mode.endswith("frz")
    hidden = not mode.startswith("ro")
    steps = int(round(T / eta))
    path, hmax, diverged = [], 0.0, False
    for s in range(steps + 1):
        xs, hs, f = net.forward()
        e = f - y
        if not np.all(np.isfinite(e)) or np.sum(e ** 2) > 1e8:
            diverged = True
            break
        if s % every == 0:
            path.append(e.copy())
            if track_H:
                hmax = max(hmax, H_norm(net, xs, hs))
        if s == steps:
            break
        if hidden:
            net.step(eta, fa, readout, e, xs, hs)
        else:
            net.v -= eta * xs[-1].T @ e / np.sqrt(m)
    e0 = path[0]
    out = {"loss_ratio": float("inf") if diverged else float(np.sum(e ** 2) / np.sum(e0 ** 2)),
           "diverged": diverged}
    if track_H:
        out["max_H"] = hmax
    if ref is not None:
        out["max_dist_to_readout_only"] = max(
            float(np.linalg.norm(a - b) / np.linalg.norm(e0)) for a, b in zip(path, ref))
    return out, path


def med(xs):
    return float(np.median(xs))


def main() -> int:
    quick = "--quick" in sys.argv
    t0 = time.time()
    L, eta, T = 3, 0.1, 60.0
    T_frz, eta_frz = 2.0, 0.05
    X, y = data()
    _, lams = nngp(X, L)
    if quick:
        widths, seeds, T = [128, 512], [0], 20.0
    else:
        widths, seeds = [256, 512, 1024, 2048, 4096], [0, 1, 2, 3]
    rows = []
    for m in widths:
        for sd in seeds:
            seed = 1000 + m + 7919 * sd
            ro, ro_path = run(X, y, m, L, seed, "ro", T, eta, 10)
            row = {"width": m, "seed": seed, "ro": ro}
            row["fa"], _ = run(X, y, m, L, seed, "fa", T, eta, 10, track_H=True, ref=ro_path)
            row["bp"], _ = run(X, y, m, L, seed, "bp", T, eta, 10, ref=ro_path)
            row["fa_frz"], _ = run(X, y, m, L, seed, "fa_frz", T_frz, eta_frz, 1, track_H=True)
            row["bp_frz"], _ = run(X, y, m, L, seed, "bp_frz", T_frz, eta_frz, 10)
            fz = row["fa_frz"]
            fz["abs_log_loss_ratio"] = float("inf") if fz["diverged"] else abs(float(np.log(fz["loss_ratio"])))
            fz["theorem_B_bound_2TmaxH"] = 2 * T_frz * fz["max_H"]
            rows.append(row)
            print(json.dumps(row), flush=True)
    summary = []
    for m in widths:
        rs = [r for r in rows if r["width"] == m]
        summary.append({
            "width": m,
            "median_fa_loss_ratio": med([r["fa"]["loss_ratio"] for r in rs]),
            "median_fa_max_H": med([r["fa"]["max_H"] for r in rs]),
            "median_fa_dist_to_readout_only": med([r["fa"]["max_dist_to_readout_only"] for r in rs]),
            "median_bp_dist_to_readout_only": med([r["bp"]["max_dist_to_readout_only"] for r in rs]),
            "median_frozen_fa_max_H": med([r["fa_frz"]["max_H"] for r in rs]),
            "median_frozen_fa_abs_log_loss_ratio": med([r["fa_frz"]["abs_log_loss_ratio"] for r in rs]),
            "max_frozen_bp_loss_ratio": max(r["bp_frz"]["loss_ratio"] for r in rs),
            "frozen_fa_diverged_runs": sum(r["fa_frz"]["diverged"] for r in rs),
        })
    first, last = summary[0], summary[-1]
    finite = all(not r[k]["diverged"] for r in rows for k in ("ro", "fa", "bp", "bp_frz"))
    if quick:
        checks = {"finite": finite,
                  "fa_loss_falls": all(r["fa"]["loss_ratio"] < 0.1 for r in rows)}
    else:
        checks = {
            # Theorem A: FA reaches (near) zero loss at every width and seed.
            "fa_loss_below_1e-3_every_run": all(r["fa"]["loss_ratio"] < 1e-3 for r in rows),
            # Theorem A part 3 / Remark 3: FA follows readout-only training,
            # more closely as the width grows; backpropagation does not.
            "fa_approaches_readout_only_with_width":
                last["median_fa_dist_to_readout_only"] < 0.5 * first["median_fa_dist_to_readout_only"],
            "bp_stays_away_from_readout_only":
                last["median_bp_dist_to_readout_only"] > 4 * last["median_fa_dist_to_readout_only"],
            # Lemma 7: the hidden-layer FA kernel shrinks with width.
            "max_H_falls_with_width": last["median_fa_max_H"] < 0.5 * first["median_fa_max_H"],
            "frozen_max_H_falls_with_width":
                last["median_frozen_fa_max_H"] < 0.5 * first["median_frozen_fa_max_H"],
            # Theorem B mechanism: with the readout frozen, the loss moves by
            # at most exp(+-2 T max||H||) (up to discretization), in every run.
            "frozen_fa_loss_change_within_H_bound_every_run":
                all(r["fa_frz"]["abs_log_loss_ratio"] <= 1.25 * r["fa_frz"]["theorem_B_bound_2TmaxH"]
                    for r in rows if not r["fa_frz"]["diverged"]),
            "frozen_fa_no_divergence_from_width_1024":
                all(not r["fa_frz"]["diverged"] for r in rows if r["width"] >= 1024),
            "frozen_fa_loss_change_falls_with_width":
                last["median_frozen_fa_abs_log_loss_ratio"] < 0.5 * first["median_frozen_fa_abs_log_loss_ratio"],
            # Contrast: backpropagation with a frozen readout trains.
            "frozen_bp_loss_below_1e-2_every_run": all(r["bp_frz"]["loss_ratio"] < 1e-2 for r in rows),
            "finite": finite,
        }
    ok = all(checks.values())
    out = {"mode": "quick" if quick else "full", "L_hidden": L, "n": int(X.shape[0]), "d": int(X.shape[1]),
           "step": eta, "T": T, "step_frozen_readout": eta_frz, "T_frozen_readout": T_frz,
           "lambda_min_K_layers_1_to_L": lams, "summary": summary, "runs": rows,
           "checks": checks, "pass": ok, "python": platform.python_version(), "numpy": np.__version__,
           "seconds": round(time.time() - t0, 1)}
    if not quick:  # the recorded output is the full run; --quick only prints
        Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("summary", "checks", "pass", "seconds")}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
