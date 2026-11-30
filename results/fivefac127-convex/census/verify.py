#!/usr/bin/env python3
"""Standalone EXACT verifier for open convex realizations of neural codes.

Reads realizations.json.  Each entry gives, for every neuron i, an open
polyhedron  U_i = { x in R^d : a . x < b  for every listed row (a, b) }  with
rational data (strings such as "3/8").  The verifier recomputes the code

    code(U) = { sigma : (cap_{i in sigma} U_i) minus (cup_{j not in sigma} U_j) != empty }

over all 2^n subsets sigma, using only fractions.Fraction arithmetic, and
checks that it equals the claimed code exactly.

How an atom is decided.  x lies outside the open polyhedron U_j iff some row
(a, b) of U_j has a . x >= b.  So atom(sigma) is non-empty iff for some choice
of one row per j not in sigma the mixed system

    a . x < b   (all rows of all U_i, i in sigma)        [strict]
    a . x >= b  (the chosen rows)                        [non-strict]

is feasible.  A depth-first search over the choices decides this.  Each
mixed system is decided by an exact rational simplex method on

    max t  s.t.  a.x + t <= b (strict rows),  -a.x <= -b (chosen rows),  t <= 1,

which is feasible with t > 0 iff the mixed system is feasible.  Every answer
is independently certified, so a bug in the simplex code cannot produce a
false acceptance:
  * feasible   -> an explicit rational point x, checked directly against every
                  strict and non-strict row (and, for the final atom witness,
                  checked directly for membership in each U_i);
  * infeasible -> a Motzkin/Farkas certificate y >= 0 with G^T y = e_t and
                  h . y <= 0  (or a ray G^T y = 0, h . y < 0), checked exactly.
By weak duality such a y proves every feasible (x, t) has t <= 0, i.e. the
strict system has no solution.

Usage:  python3 verify.py [realizations.json] [--quick] [--id ID ...]
Exit status 0 iff every checked realization is exact and correct.
"""
import json
import sys
import time
from fractions import Fraction as F
from itertools import combinations

ZERO = F(0)
ONE = F(1)


# --------------------------------------------------------------------------
# exact LP:  max t  s.t.  G w <= h,  w = (x_1..x_d, t),  via the dual
#            min h.y  s.t.  G^T y = e_t,  y >= 0   (revised simplex, Bland)
# --------------------------------------------------------------------------
def _inv(M):
    n = len(M)
    A = [list(row) + [ONE if i == j else ZERO for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [v / pv for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * b for a, b in zip(A[r], A[c])]
    return [row[n:] for row in A]


def lp_max_t(G, h):
    """Return ('feas', w) with G w <= h and w[-1] > 0, or ('infeas', ('opt'|'ray', y))."""
    m = len(G)
    n = len(G[0])
    # columns of the equality system  G^T y + I a = e_t
    cols = [[G[k][r] for r in range(n)] for k in range(m)]
    for r in range(n):
        cols.append([ONE if q == r else ZERO for q in range(n)])
    rhs = [ZERO] * (n - 1) + [ONE]
    N = m + n
    basis = list(range(m, m + n))
    Binv = [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]

    def run(cost, allowed):
        nonlocal Binv
        while True:
            cB = [cost[b] for b in basis]
            pi = [sum(cB[i] * Binv[i][r] for i in range(n)) for r in range(n)]
            enter = -1
            for j in range(N):
                if not allowed[j] or j in basis:
                    continue
                cj = cols[j]
                rc = cost[j] - sum(pi[r] * cj[r] for r in range(n) if cj[r] != 0)
                if rc < 0:
                    enter = j
                    break
            if enter < 0:
                return 'opt', pi
            cj = cols[enter]
            u = [sum(Binv[i][r] * cj[r] for r in range(n) if cj[r] != 0) for i in range(n)]
            yB = [sum(Binv[i][r] * rhs[r] for r in range(n)) for i in range(n)]
            best = None
            for i in range(n):
                if u[i] > 0:
                    ratio = yB[i] / u[i]
                    key = (ratio, basis[i])
                    if best is None or key < best[0]:
                        best = (key, i)
            if best is None:
                # unbounded ray: y_enter = 1, y_B = -u
                ray = [ZERO] * N
                ray[enter] = ONE
                for i in range(n):
                    ray[basis[i]] -= u[i]
                return 'ray', ray
            i = best[1]
            basis[i] = enter
            Bm = [[cols[b][r] for b in basis] for r in range(n)]
            Binv = _inv(Bm)

    # phase 1
    cost1 = [ZERO] * m + [ONE] * n
    run(cost1, [True] * N)
    # drive artificials out of the basis where possible
    for i in range(n):
        if basis[i] >= m:
            for j in range(m):
                if j in basis:
                    continue
                cj = cols[j]
                ui = sum(Binv[i][r] * cj[r] for r in range(n) if cj[r] != 0)
                if ui != 0:
                    basis[i] = j
                    Binv = _inv([[cols[b][r] for b in basis] for r in range(n)])
                    break
    yB = [sum(Binv[i][r] * rhs[r] for r in range(n)) for i in range(n)]
    for i in range(n):
        if basis[i] >= m and yB[i] != 0:
            raise RuntimeError('phase 1 failed (cannot happen: t<=1 row is dual feasible)')
    cost2 = [h[k] for k in range(m)] + [ZERO] * n
    allowed = [True] * m + [False] * n
    status, val = run(cost2, allowed)
    if status == 'ray':
        return 'infeas', ('ray', val[:m])
    pi = val  # primal candidate
    yB = [sum(Binv[i][r] * rhs[r] for r in range(n)) for i in range(n)]
    y = [ZERO] * m
    for i in range(n):
        if basis[i] < m:
            y[basis[i]] = yB[i]
    obj = sum(h[k] * y[k] for k in range(m))
    if obj > 0:
        return 'feas', pi
    return 'infeas', ('opt', y)


def check_cert(G, h, cert):
    kind, y = cert
    m, n = len(G), len(G[0])
    if any(v < 0 for v in y):
        return False
    s = [sum(y[k] * G[k][r] for k in range(m)) for r in range(n)]
    hy = sum(y[k] * h[k] for k in range(m))
    if kind == 'opt':
        return s == [ZERO] * (n - 1) + [ONE] and hy <= 0
    return s == [ZERO] * n and hy < 0


def mixed_feasible(strict, nonstrict, d):
    """strict, nonstrict: lists of (a, b).  Decide {a.x<b} & {c.x>=e} exactly.
    Returns a certified witness point x or None (certified infeasible)."""
    G, h = [], []
    for a, b in strict:
        G.append(list(a) + [ONE]); h.append(b)
    for a, b in nonstrict:
        G.append([-v for v in a] + [ZERO]); h.append(-b)
    G.append([ZERO] * d + [ONE]); h.append(ONE)
    status, res = lp_max_t(G, h)
    if status == 'feas':
        x = res[:d]
        for a, b in strict:
            if not sum(ai * xi for ai, xi in zip(a, x)) < b:
                raise RuntimeError('witness check failed (strict)')
        for a, b in nonstrict:
            if not sum(ai * xi for ai, xi in zip(a, x)) >= b:
                raise RuntimeError('witness check failed (non-strict)')
        return x
    if not check_cert(G, h, res):
        raise RuntimeError('infeasibility certificate check failed')
    return None


def inside(x, rows):
    return all(sum(ai * xi for ai, xi in zip(a, x)) < b for a, b in rows)


def atom_witness(sigma, U, d, stats):
    """Exact: return a point of atom(sigma) or None.

    Search state: R = (cap_{i in sigma} U_i) cap {chosen closed halfspaces
    a.x >= b}, and the neurons j not yet handled.  At every node: (1) a
    neuron j with U_j cap R empty (certified) is dropped, since every point of
    R is already outside U_j; (2) for each remaining j its 'domain' (rows of U_j
    whose closed outer halfspace meets R, each certified) is computed; an
    empty domain prunes the node; (3) branch on the smallest domain."""
    n = len(U)
    strict = [r for i in sigma for r in U[i]]
    if sigma:
        stats['lp'] += 1
        x0 = mixed_feasible(strict, [], d)
        if x0 is None:
            return None
    else:
        x0 = None

    def dot(a, x):
        return sum(ai * xi for ai, xi in zip(a, x))

    def dfs(chosen, remaining, x):
        rem = []
        for j in remaining:
            if x is not None and inside(x, U[j]):
                rem.append(j)
                continue
            stats['lp'] += 1
            if mixed_feasible(strict + U[j], chosen, d) is not None:
                rem.append(j)
        if not rem:
            return x if x is not None else [ZERO] * d
        if x is not None and all(not inside(x, U[j]) for j in rem):
            return x
        best = None
        for j in rem:
            dom = []
            for (a, b) in U[j]:
                if x is not None and dot(a, x) >= b:
                    dom.append(((a, b), x))
                    continue
                stats['lp'] += 1
                y = mixed_feasible(strict, chosen + [(a, b)], d)
                if y is not None:
                    dom.append(((a, b), y))
            if not dom:
                return None
            if best is None or len(dom) < len(best[1]):
                best = (j, dom)
        j, dom = best
        others = [q for q in rem if q != j]
        for row, y in dom:
            r = dfs(chosen + [row], others, y)
            if r is not None:
                return r
        return None

    return dfs([], [j for j in range(n) if j not in sigma], x0)


def monte_carlo_check(e, U, d, n, claimed, N=40000, seed=12345):
    import random
    pts = [[float(F(v)) for v in x] for i in range(n) for x in e["U"][str(i + 1)].get("vertices", [])]
    pts += [[float(F(v)) for v in x] for x in e.get("witnesses", {}).values()]
    if not pts:
        return True
    lo = [min(p[k] for p in pts) for k in range(d)]
    hi = [max(p[k] for p in pts) for k in range(d)]
    span = [h - l for l, h in zip(lo, hi)]
    lo = [l - 0.1 * s for l, s in zip(lo, span)]
    hi = [h + 0.1 * s for h, s in zip(hi, span)]
    Uf = [[([float(a) for a in A], float(b), sum(float(a) ** 2 for a in A) ** 0.5) for A, b in rows] for rows in U]
    rnd = random.Random(seed)
    # include points near every vertex, where thin atoms live
    base = [[rnd.uniform(l, h) for l, h in zip(lo, hi)] for _ in range(N)]
    for p in pts:
        for _ in range(20):
            base.append([v + rnd.gauss(0, 0.02 * max(span)) for v in p])
    for x in base:
        mem = []
        amb = False
        for i in range(n):
            mx = max((sum(a * v for a, v in zip(A, x)) - b) / nr for A, b, nr in Uf[i])
            if abs(mx) < 1e-9:
                amb = True
                break
            if mx < 0:
                mem.append(i + 1)
        if amb:
            continue
        if frozenset(mem) not in claimed:
            print('  Monte-Carlo cross-check found a point with pattern', sorted(mem))
            return False
    return True


def parse_rows(lst, d):
    rows = []
    for row in lst:
        vals = [F(v) for v in row]
        assert len(vals) == d + 1, 'halfspace row must have d+1 entries'
        rows.append((vals[:d], vals[d]))
    return rows


def code_key(c):
    return frozenset(int(v) for v in c)


def verify_entry(e, verbose=True):
    t0 = time.time()
    d = int(e['d'])
    n = int(e.get('n', 6))
    U = [parse_rows(e['U'][str(i + 1)]['halfspaces'], d) for i in range(n)]
    claimed = set(code_key(c) for c in e['code'])
    claimed.add(frozenset())
    stats = {'lp': 0}
    found = {}
    empty_cap = set()   # sigma whose intersection is (certified) empty
    for k in range(n + 1):
        for sig in combinations(range(n), k):
            # a superset of a set with empty intersection has empty intersection
            if any(frozenset(sig) - {i} in empty_cap for i in sig):
                empty_cap.add(frozenset(sig))
                continue
            if sig:
                stats['lp'] += 1
                if mixed_feasible([r for i in sig for r in U[i]], [], d) is None:
                    empty_cap.add(frozenset(sig))
                    continue
            x = atom_witness(sig, U, d, stats)
            if x is not None:
                found[frozenset(i + 1 for i in sig)] = x
    # independent direct re-check of every witness
    for s, x in found.items():
        for i in range(n):
            if inside(x, U[i]) != ((i + 1) in s):
                raise RuntimeError('final witness membership check failed')
    got = set(found)
    ok = got == claimed
    # independent floating-point cross-check by random sampling (a safety net
    # for the search logic; the proof is the exact computation above)
    ok_mc = monte_carlo_check(e, U, d, n, claimed)
    ok = ok and ok_mc
    # check the witnesses stored in the file, if any
    wit_ok = True
    for cw, pt in e.get('witnesses', {}).items():
        s = frozenset(int(ch) for ch in cw) if cw not in ('', 'empty') else frozenset()
        x = [F(v) for v in pt]
        mem = frozenset(i + 1 for i in range(n) if inside(x, U[i]))
        if mem != s:
            wit_ok = False
    if verbose:
        extra = sorted(''.join(map(str, sorted(s))) for s in got - claimed)
        miss = sorted(''.join(map(str, sorted(s))) for s in claimed - got)
        print(f"{e['id']}: d={d} exact code {'MATCHES' if ok else 'DIFFERS'}"
              f" (stored witnesses {'ok' if wit_ok else 'BAD'}; {stats['lp']} exact LPs,"
              f" {time.time() - t0:.1f}s)" + (f" extra={extra} missing={miss}" if not ok else ''))
    return ok and wit_ok, found


def main():
    args = sys.argv[1:]
    path = 'realizations.json'
    quick = '--quick' in args
    ids = []
    if '--id' in args:
        ids = args[args.index('--id') + 1:]
        args = args[:args.index('--id')]
    pos = [a for a in args if not a.startswith('--')]
    if pos:
        path = pos[0]
    with open(path) as f:
        data = json.load(f)
    entries = data['realizations'] if isinstance(data, dict) else data
    if ids:
        entries = [e for e in entries if e['id'] in ids]
    if quick:
        entries = sorted(entries, key=lambda e: e.get('verify_seconds', 1e9))[:3]
    if not entries:
        print('no realizations to check')
        sys.exit(1)
    bad = 0
    for e in entries:
        try:
            ok, _ = verify_entry(e)
        except Exception as ex:  # any internal check failure is a rejection
            print(f"{e['id']}: ERROR {ex}")
            ok = False
        bad += (not ok)
    print(f'{len(entries) - bad}/{len(entries)} realizations verified exactly')
    sys.exit(0 if bad == 0 else 1)


if __name__ == '__main__':
    main()
