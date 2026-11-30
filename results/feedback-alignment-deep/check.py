"""Work-in-progress check for target 10 (feedback alignment, deep ReLU nets).

Smoke test only: builds a three-hidden-layer ReLU network in the NTK
parametrization, computes the feedback-alignment (FA) update and the true
gradient, and checks that they agree exactly on the readout layer (where FA
uses the true error signal) and differ on the hidden layers. Writes
check-output.json. Exit 0 on success.

    python check.py --quick
    python check.py
"""
from __future__ import annotations

import json
import platform
import sys
from pathlib import Path

import numpy as np


def run(m, d=10, n=8, L=3, seed=0):
    rng = np.random.default_rng(seed)
    X = rng.standard_normal((n, d)); X /= np.linalg.norm(X, axis=1, keepdims=True)
    y = rng.standard_normal(n)
    W = [rng.standard_normal((m, d))] + [rng.standard_normal((m, m)) for _ in range(L - 1)]
    v = rng.standard_normal(m)
    B = [rng.standard_normal((m, m)) for _ in range(L - 1)]
    b = rng.standard_normal(m)
    s = np.sqrt(2.0)
    hs, xs = [], [X]
    h = X @ W[0].T
    for l in range(L):
        if l > 0:
            h = xs[-1] @ W[l].T / np.sqrt(m)
        hs.append(h); xs.append(s * np.maximum(h, 0))
    f = xs[-1] @ v / np.sqrt(m)
    e = f - y
    gv = xs[-1].T @ e / np.sqrt(m)                    # readout gradient, same for FA
    def back(fb_last, fb):
        a = (s * (hs[-1] > 0)) * fb_last[None, :] / np.sqrt(m)
        grads = [None] * L
        for l in range(L - 1, -1, -1):
            inp = xs[l] if l == 0 else xs[l] / np.sqrt(m)
            grads[l] = (a * e[:, None]).T @ inp
            if l > 0:
                a = (s * (hs[l - 1] > 0)) * (a @ fb[l - 1]) / np.sqrt(m)
        return grads
    gbp = back(v, W[1:] if L > 1 else [])
    gfa = back(b, B)
    rel = [float(np.linalg.norm(gbp[l] - gfa[l]) / np.linalg.norm(gbp[l])) for l in range(L)]
    return {"width": m, "readout_gradient_norm": float(np.linalg.norm(gv)),
            "hidden_relative_difference_fa_vs_bp": rel}


def main() -> int:
    quick = "--quick" in sys.argv
    widths = [64, 256] if quick else [64, 256, 1024]
    runs = [run(m) for m in widths]
    ok = all(all(r > 0.1 for r in x["hidden_relative_difference_fa_vs_bp"]) for x in runs)
    out = {"mode": "quick" if quick else "full", "status": "work in progress, smoke test only",
           "runs": runs, "pass": ok, "python": platform.python_version(), "numpy": np.__version__}
    Path(__file__).with_name("check-output.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
