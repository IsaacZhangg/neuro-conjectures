"""Placeholder check for the fixed-weight Willshaw erasure threshold.

Prints the conjectured threshold alpha_rho for a few rho. Real checks follow.
"""
import json
import math
import sys


def alpha_rho(rho):
    return -math.log(1 - math.exp(-1 / (1 - rho)))


if __name__ == "__main__":
    out = {f"{r:.2f}": alpha_rho(r) for r in (0.0, 0.25, 0.5, 0.75)}
    print(json.dumps({"alpha_rho": out, "quick": "--quick" in sys.argv}, indent=2))
