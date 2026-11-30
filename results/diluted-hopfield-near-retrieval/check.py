"""Placeholder check for target 34: majority dynamics on G(n, d/n).

Runs the dynamics from a uniform start on a few small graphs and prints the
final fraction of +1 vertices. Real checks follow.
"""
import json
import sys

import numpy as np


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
    return keys // n, keys % n


def run(n, d, seed):
    rng = np.random.default_rng(seed)
    a, b = gnp(n, d, rng)
    src, dst = np.concatenate([a, b]), np.concatenate([b, a])
    prev = None
    y = rng.choice(np.array([-1, 1], dtype=np.int8), n)
    for t in range(1, 10000):
        h = np.bincount(src, weights=y[dst].astype(np.float64), minlength=n)
        new = np.where(h > 0, 1, np.where(h < 0, -1, y)).astype(np.int8)
        if prev is not None and np.array_equal(new, prev):
            return t, float((new == 1).mean())
        prev, y = y, new
    raise RuntimeError("no period-2 limit within 10000 steps")


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    n = 20000 if quick else 200000
    out = []
    for d in (8, 16, 32):
        for s in range(3):
            t, q = run(n, d, s)
            out.append({"n": n, "d": d, "seed": s, "steps": t, "q": round(q, 4)})
    print(json.dumps({"runs": out, "quick": quick}, indent=2))
