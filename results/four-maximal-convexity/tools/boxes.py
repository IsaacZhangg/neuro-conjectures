"""Search for realizations of a neural code by open axis-parallel boxes
(open convex sets) with integer corners, via SAT; and exact checking of a
box realization's code.
"""
from itertools import product
from pysat.solvers import Cadical153
from pysat.formula import IDPool


def box_code(boxes, d):
    """boxes: dict neuron -> list of d (l, r) integer pairs, open intervals.
    Returns the exact code (frozenset of frozensets), computed by evaluating
    every cell of the arrangement at a representative point (half-integers)."""
    coords = set()
    for b in boxes.values():
        for (l, r) in b:
            coords.add(l)
            coords.add(r)
    pts = sorted(coords)
    reps = [2 * pts[0] - 2]
    for i, p in enumerate(pts):
        reps.append(2 * p)
        if i + 1 < len(pts):
            reps.append(p + pts[i + 1])
    reps.append(2 * pts[-1] + 2)
    code = set()
    for cell in product(reps, repeat=d):
        w = frozenset(i for i, b in boxes.items()
                      if all(2 * b[t][0] < cell[t] < 2 * b[t][1] for t in range(d)))
        code.add(w)
    return frozenset(code)


def find_box_realization(D, d=2, K=6, time_limit=None, seed=0, require_empty=False):
    """D: code (frozenset of frozensets of hashable neurons). Returns dict
    neuron -> list of (l, r) or None if UNSAT at this grid size."""
    neurons = sorted(set().union(*D), key=str)
    words = [w for w in D]
    pool = IDPool()
    cl = []

    def Lv(i, t, k):  # l_{i,t} <= k, k = 0..K-1
        return pool.id(('L', i, t, k))

    def Rv(i, t, k):  # r_{i,t} >= k, k = 1..K
        return pool.id(('R', i, t, k))

    for i in neurons:
        for t in range(d):
            cl.append([Lv(i, t, K - 1)])
            cl.append([Rv(i, t, 1)])
            for k in range(K - 1):
                cl.append([-Lv(i, t, k), Lv(i, t, k + 1)])
            for k in range(1, K):
                cl.append([-Rv(i, t, k + 1), Rv(i, t, k)])
            for k in range(K):
                # l<r : for all k: L[k] or R[k+1]  (k in 0..K-1)
                cl.append([Lv(i, t, k), Rv(i, t, k + 1)])

    # axis cells: ('p',k) k=1..K-1 and ('o',k) k=0..K-1
    axis_cells = [('o', 0)]
    for k in range(1, K):
        axis_cells += [('p', k), ('o', k)]

    def m(i, t, c):
        """literal list (conjunction) for membership of neuron i on axis t in cell c"""
        kind, k = c
        if kind == 'o':
            return [Lv(i, t, k), Rv(i, t, k + 1)]
        else:
            return [Lv(i, t, k - 1), Rv(i, t, k + 1)]

    cells = list(product(axis_cells, repeat=d))
    Mvar = {}
    for ci, cell in enumerate(cells):
        for i in neurons:
            v = pool.id(('M', ci, i))
            Mvar[ci, i] = v
            lits = [x for t in range(d) for x in m(i, t, cell[t])]
            for x in lits:
                cl.append([-v, x])
            cl.append([v] + [-x for x in lits])
    Y = {}
    for ci in range(len(cells)):
        ys = []
        for wi, w in enumerate(words):
            y = pool.id(('Y', ci, wi))
            Y[ci, wi] = y
            ys.append(y)
            for i in neurons:
                cl.append([-y, Mvar[ci, i] if i in w else -Mvar[ci, i]])
        cl.append(ys)
    for wi, w in enumerate(words):
        if not w and not require_empty:
            continue
        cl.append([Y[ci, wi] for ci in range(len(cells))])
    s = Cadical153(bootstrap_with=cl)
    ok = s.solve()
    if not ok:
        s.delete()
        return None
    model = set(x for x in s.get_model() if x > 0)
    s.delete()
    boxes = {}
    for i in neurons:
        b = []
        for t in range(d):
            l = min(k for k in range(K) if Lv(i, t, k) in model)
            r = max(k for k in range(1, K + 1) if Rv(i, t, k) in model)
            b.append((l, r))
        boxes[i] = b
    return boxes
