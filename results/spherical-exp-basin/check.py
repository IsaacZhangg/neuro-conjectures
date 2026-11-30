"""Placeholder check for the spherical exponential-memory basin boundary.

Prints the one-step boundary phi(alpha, lambda) for a few parameters.
Real checks follow.
"""
import json
import math
import sys


def phi(alpha, lam, grid=200000):
    b = math.sqrt(1 - math.exp(-2 * alpha))
    best = -1e9
    for i in range(grid + 1):
        s = -b + 2 * b * i / grid
        val = s + (alpha + 0.5 * math.log(max(1 - s * s, 1e-300))) / lam
        best = max(best, val)
    return best


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    grid = 20000 if quick else 200000
    out = {f"alpha={a},lambda={l}": phi(a, l, grid) for a, l in ((0.2, 0.8), (0.3, 1.1), (0.6, 1.2))}
    print(json.dumps({"phi": out, "quick": quick}, indent=2))
