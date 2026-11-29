"""The explicit open convex realization of FiveFac127 in R^3, and an exact checker.

Each U_i is an open polyhedron {x in R^3 : a.x < b for every row (a, b)}, so it
is open and convex by construction. All numbers are exact rationals.

Coordinates are (x, y, z) and s = x + y + z.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product

# The target code, with neurons 1..6.
CODE = {frozenset(w) for w in [(2, 3, 4, 6), (1, 4, 5), (4, 5, 6), (1, 2), (1, 3),
                               (4, 5), (4, 6), (1,), (2,), (3,), ()]}


def row(a, b):
    return (tuple(F(v) for v in a), F(b))


# Petal U_4 of the sunflower {U_2, U_3, U_4} around W = {x, y, z > 0, s < 1}.
_U4 = [row((-1, 0, 0), 0), row((0, -1, 0), 0), row((1, 1, 1), 1),
       row((-4, 0, -1), 0), row((0, -4, -1), 0), row((2, 2, -1), 2)]

U = {
    # Thin slab around the triangle with vertices (-1,1/4,1/4), (1/4,-1,1/4), (1/4,1/4,-1).
    1: [row((-1, -1, -1), F(5, 8)), row((1, 1, 1), F(-3, 8)),
        row((1, 0, 0), F(5, 16)), row((0, 1, 0), F(5, 16)), row((0, 0, 1), F(5, 16))],
    # Petal on the facet x = 0 of W (int conv of W and (-1, 1/4, 1/4)).
    2: [row((0, -1, 0), 0), row((0, 0, -1), 0), row((1, 1, 1), 1),
        row((-1, -4, 0), 0), row((-1, 0, -4), 0), row((-1, 2, 2), 2)],
    # Petal on the facet y = 0 of W (int conv of W and (1/4, -1, 1/4)).
    3: [row((-1, 0, 0), 0), row((0, 0, -1), 0), row((1, 1, 1), 1),
        row((-4, -1, 0), 0), row((0, -1, -4), 0), row((2, -1, 2), 2)],
    # Petal on the facet z = 0 of W (int conv of W and (1/4, 1/4, -1)).
    4: _U4,
    # The far part of U_4.
    5: _U4 + [row((0, 0, 1), F(-1, 8))],
    # The near part of U_4.
    6: _U4 + [row((0, 0, -1), F(1, 2))],
}

# One exact witness point for each codeword.
WITNESSES = {
    (2, 3, 4, 6): (F(1, 4), F(1, 4), F(1, 4)),
    (1, 4, 5): (F(31, 128), F(31, 128), F(-15, 16)),
    (4, 5, 6): (F(1, 8), F(1, 8), F(-1, 4)),
    (1, 2): (F(-15, 16), F(31, 128), F(31, 128)),
    (1, 3): (F(31, 128), F(-15, 16), F(31, 128)),
    (4, 5): (F(1, 5), F(1, 5), F(-3, 4)),
    (4, 6): (F(1, 4), F(1, 4), F(-1, 16)),
    (1,): (F(-1, 6), F(-1, 6), F(-1, 6)),
    (2,): (F(-1, 2), F(1, 4), F(1, 4)),
    (3,): (F(1, 4), F(-1, 2), F(1, 4)),
    (): (F(5), F(5), F(5)),
}


def inside(i, p):
    return all(sum(a * x for a, x in zip(r, p)) < b for r, b in U[i])


def codeword(p):
    return frozenset(i for i in U if inside(i, p))


# ---- exact emptiness test for mixed strict / non-strict linear systems ----
# An inequality is (a, b, strict) meaning a.x < b if strict else a.x <= b.

def feasible(system, nvar=3):
    """Fourier-Motzkin elimination with strictness flags. Exact and complete."""
    sysm = list({(tuple(a), b, s) for a, b, s in system})
    for k in range(nvar):
        pos, neg, zero = [], [], []
        for a, b, s in sysm:
            (pos if a[k] > 0 else neg if a[k] < 0 else zero).append((a, b, s))
        new = set(zero)
        for ap, bp, sp in pos:
            for an, bn, sn in neg:
                lp, ln = -an[k], ap[k]  # positive multipliers that cancel x_k
                a = tuple(lp * u + ln * v for u, v in zip(ap, an))
                b = lp * bp + ln * bn
                # normalise to keep numbers small
                m = max([abs(c) for c in a] + [abs(b), F(1)])
                new.add((tuple(c / m for c in a), b / m, sp or sn))
        sysm = list(new)
    for a, b, s in sysm:  # all coefficients are now zero: 0 < b or 0 <= b
        if (s and not b > 0) or (not s and not b >= 0):
            return False
    return True


def atom_nonempty(sigma):
    """Is (cap_{i in sigma} U_i) minus (cup_{j not in sigma} U_j) nonempty?"""
    base = [(a, b, True) for i in sigma for a, b in U[i]]
    if not feasible(base):
        return False
    rest = [j for j in U if j not in sigma]

    def dfs(k, sysm):
        if k == len(rest):
            return True
        for a, b in U[rest[k]]:  # x outside U_j: some row has a.x >= b
            cand = sysm + [(tuple(-c for c in a), -b, False)]
            if feasible(cand) and dfs(k + 1, cand):
                return True
        return False

    return dfs(0, base)


def generated_code():
    out = set()
    for bits in product([0, 1], repeat=6):
        sigma = frozenset(i + 1 for i in range(6) if bits[i])
        if atom_nonempty(sigma):
            out.add(sigma)
    return out
