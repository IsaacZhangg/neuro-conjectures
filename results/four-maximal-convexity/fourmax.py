"""Exact combinatorial and geometric checks used by check.py.

Codes are frozensets of frozensets of one-letter neuron names, always with the
empty word. Everything here is exact: set combinatorics, GF(2) homology, and
rational arithmetic for realizations. Standard library only.
"""
from fractions import Fraction as F
from itertools import combinations, product

E = frozenset()


# ------------------------------------------------------------------ basics

def parse(s):
    out = {E}
    for w in s.replace(' ', '').split(','):
        if w not in ('', '0'):
            out.add(frozenset(w))
    return frozenset(out)


def show(c):
    return ''.join(sorted(c)) if c else '0'


def show_code(C):
    return ','.join(sorted((show(c) for c in C), key=lambda s: (-len(s), s)))


def facets(sets):
    sets = [frozenset(s) for s in sets]
    return sorted({s for s in sets if s and not any(s < t for t in sets)}, key=sorted)


def complex_of(C):
    out = {E}
    for f in facets(C):
        for k in range(1, len(f) + 1):
            out.update(frozenset(x) for x in combinations(sorted(f), k))
    return frozenset(out)


def link(Delta, s):
    return frozenset(t - s for t in Delta if s <= t)


def trunk(C, s):
    return frozenset(c for c in C if s <= c)


# --------------------------------------------- local obstructions (exact)

def _rank2(rows):
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)


def reduced_betti(K):
    """Reduced GF(2) Betti numbers of a complex K (faces incl. the empty face)."""
    by = {}
    for f in K:
        by.setdefault(len(f) - 1, []).append(f)
    idx = {d: {f: i for i, f in enumerate(sorted(v, key=sorted))} for d, v in by.items()}
    rk = {}
    for d in range(0, max(by) + 1):
        rows = []
        for f in by.get(d, []):
            m = 0
            for v in f:
                m |= 1 << idx[d - 1][f - {v}]
            rows.append(m)
        rk[d] = _rank2(rows)
    return {d: len(by.get(d, [])) - rk.get(d, 0) - rk.get(d + 1, 0) for d in range(-1, max(by) + 1)}


def collapsible(K):
    """Greedy elementary collapses; True only with a certificate (reduced to a point)."""
    S = {f for f in K if f}
    changed = True
    while changed and len(S) > 1:
        changed = False
        for s in sorted(S, key=lambda f: (-len(f), sorted(f))):
            if s not in S:
                continue
            cof = [t for t in S if len(t) == len(s) + 1 and s < t]
            if len(cof) == 1 and not any(cof[0] < u for u in S):
                S.discard(s); S.discard(cof[0]); changed = True
    return len(S) == 1


def mandatory_faces(Delta):
    """Faces whose link is not contractible (non-facets). Raises if undecided."""
    out = set()
    for s in Delta:
        if not s or s in facets(Delta):
            continue
        L = link(Delta, s)
        if collapsible(L):
            continue
        if any(reduced_betti(L).values()):
            out.add(s)
        else:
            raise RuntimeError('undecided link of ' + show(s))
    return out


def minimal_code(Delta):
    return frozenset(set(facets(Delta)) | mandatory_faces(Delta) | {E})


def is_mic(C):
    """Max-intersection-complete: every intersection of facets is a codeword."""
    M = facets(C)
    for k in range(2, len(M) + 1):
        for T in combinations(M, k):
            if frozenset.intersection(*T) not in C:
                return False
    return True


# ------------------------------------------------------------------ wheels

def pi_holds(C, s1, s2, s3):
    """P(i) of Ruys de Perez, Matusevich and Shiu, Definition 4.2."""
    u = s1 | s2 | s3
    if u not in complex_of(C):
        return False
    tu = trunk(C, u)
    return all(trunk(C, p) == tu for p in (s1 | s2, s1 | s3, s2 | s3))


def partial_wheels(C):
    Delta = complex_of(C)
    faces = sorted(Delta, key=lambda f: (len(f), sorted(f)))
    T = {f: trunk(C, f) for f in Delta}
    out = []
    for s1, s2, s3 in product(faces, repeat=3):
        u = s1 | s2 | s3
        if u not in Delta:
            continue
        if not (T[s1 | s2] == T[u] and T[s1 | s3] == T[u] and T[s2 | s3] == T[u]):
            continue
        for t in faces:
            if (u | t) not in Delta and all((s | t) in Delta for s in (s1, s2, s3)):
                out.append((s1, s2, s3, t))
    return out


def chain_cut(C, tau, start, end, block):
    """True if every chain of pairwise-consecutive comparable codewords
    containing tau, from one containing start|tau to one containing end|tau,
    passes through a codeword containing block|tau. Codewords that already
    contain block|tau are removed before the search, so the test is monotone:
    if it holds for C it holds for every subcode with the same facets."""
    blk = block | tau
    W = [c for c in C if tau <= c and not blk <= c]
    src = [c for c in W if (start | tau) <= c]
    tgt = {c for c in W if (end | tau) <= c}
    seen, stack = set(src), list(src)
    while stack:
        u = stack.pop()
        if u in tgt:
            return False
        for v in W:
            if v not in seen and (u <= v or v <= u):
                seen.add(v); stack.append(v)
    return True


def cut_wheels(C, first=False):
    out = []
    for w in partial_wheels(C):
        s1, s2, s3, t = w
        if chain_cut(C, t, s1, s3, s2):
            out.append(w)
            if first:
                break
    return out


def absorption_segment_certificate(C, tau, A, B, M):
    """Certificate of non-convexity (PROOF.md, Lemma 3):
    (1) tau|A and tau|B are faces;
    (2) every chain of codewords containing tau from tau|A to tau|B meets one
        containing tau|M;
    (3) Tk(M|A) = Tk(M|B), nonempty;
    (4) no codeword contains tau|M|A|B."""
    D = complex_of(C)
    if (tau | A) not in D or (tau | B) not in D:
        return False
    if not chain_cut(C, tau, A, B, M):
        return False
    ta, tb = trunk(C, M | A), trunk(C, M | B)
    if not ta or ta != tb:
        return False
    return not trunk(C, tau | M | A | B)


# --------------------------------------------------------- Radon argument

def _side_ok(C, w, labels, faces):
    if not frozenset.intersection(*labels) <= w:
        return False
    subs = [frozenset(m) for k in range(len(w) + 1) for m in combinations(sorted(w), k)]
    for al, be in combinations(faces, 2):
        if not all(al <= s or be <= s for s in labels):
            continue
        for mu in subs:
            ta = trunk(C, mu | al)
            if ta and ta == trunk(C, mu | be) and not (al | be) <= w:
                return False
    return True


def radon_obstruction(C, labels):
    """PROOF.md, Lemma 5. True if every bipartition I|J of the labels forces a
    contradiction at a common point of conv(x_I) and conv(x_J). Then C has no
    convex realization in R^(len(labels)-2)."""
    faces = [f for f in complex_of(C) if f]
    n = len(labels)
    for r in range(1, n // 2 + 1):
        for I in combinations(range(n), r):
            if 2 * r == n and 0 not in I:
                continue
            J = [j for j in range(n) if j not in I]
            LI, LJ = [labels[i] for i in I], [labels[j] for j in J]
            if any(_side_ok(C, w, LI, faces) and _side_ok(C, w, LJ, faces) for w in C):
                return False
    return True


# ------------------------------------------------ exact codes of realizations

def hull2(pts):
    pts = sorted(set(pts))
    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def _mids(vals):
    v = sorted(set(vals))
    if not v:
        return [F(0)]
    out = [v[0] - 1]
    for i, x in enumerate(v):
        out.append(x)
        if i + 1 < len(v):
            out.append((x + v[i + 1]) / 2)
    out.append(v[-1] + 1)
    return out


def code2(polys):
    """Exact code of open convex polygons (name -> list of rational points;
    the polygon is the interior of their convex hull). Every face of the line
    arrangement is met by a sample point: slices at all vertex x-coordinates
    and midpoints, and on each slice all breakpoints and midpoints."""
    H = {}
    for n, P in polys.items():
        V = hull2([(F(x), F(y)) for x, y in P])
        assert len(V) >= 3
        hs = []
        for i in range(len(V)):
            (x1, y1), (x2, y2) = V[i], V[(i + 1) % len(V)]
            a, b = -(y2 - y1), x2 - x1          # interior: a x + b y > a x1 + b y1
            hs.append(((-a, -b), -(a * x1 + b * y1)))   # as  (-a,-b).p < -(a x1 + b y1)
        H[n] = hs
    return _code_ineq(H, 2)


def code3(sets):
    """Exact code of open polyhedra in R^3 given by strict inequalities a.x < b."""
    H = {n: [(tuple(F(t) for t in a), F(b)) for a, b in v] for n, v in sets.items()}
    return _code_ineq(H, 3)


def _solve(rows):
    n = len(rows)
    M = [list(a) + [b] for a, b in rows]
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return None
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return tuple(M[i][n] / M[i][i] for i in range(n))


def _rank(vecs):
    rows = [list(v) for v in vecs]
    r = 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c] / rows[r][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def _code_ineq(H, d):
    """Exact code of an arrangement of open polyhedra {x : a.x < b for all rows}.

    Soundness: at every level of the recursion the remaining normals span the
    remaining space (asserted below), so the closure of every face of the
    arrangement is a pointed polyhedron, and the extreme values of the first
    remaining coordinate on a face are attained at vertices of the arrangement.
    So every face meets a slice at a vertex coordinate or strictly between two
    consecutive ones (or beyond the extreme ones). A face meets a slice in a
    face of the sliced arrangement, so recursion reaches every face."""
    planes = sorted({h for v in H.values() for h in v})

    def word(pt):
        return frozenset(n for n, hs in H.items()
                         if all(sum(ai * xi for ai, xi in zip(a, pt)) < b for a, b in hs))
    code = set()

    def rec(fixed, planes_):
        k = len(fixed)
        if k == d:
            code.add(word(tuple(fixed)))
            return
        # restrict planes to the remaining coordinates
        rest = []
        for a, b in planes_:
            b2 = b - sum(a[i] * fixed[i] for i in range(k))
            a2 = a[k:]
            if any(a2):
                rest.append((a2, b2))
        m = d - k
        assert _rank([a for a, _ in rest]) == m, 'normals do not span'
        crit = []
        for T in combinations(rest, m):
            p = _solve(T)
            if p is not None:
                crit.append(p[0])
        if m == 1:
            crit = [b / a[0] for a, b in rest]
        for x in _mids(crit):
            rec(fixed + [x], planes_)
    rec([], planes)
    return frozenset(code)


def box_code_rel(boxes, d, K):
    """Code, relative to X = (0,K)^d, of open integer boxes {name: [(l,r)]*d}."""
    reps = []
    for k in range(K):
        reps.append(2 * k + 1)
        if k:
            reps.append(2 * k)
    code = set()
    for cell in product(reps, repeat=d):
        code.add(frozenset(i for i, b in boxes.items()
                           if all(2 * b[t][0] < cell[t] < 2 * b[t][1] for t in range(d))))
    return frozenset(code)


# ------------------------------------- published wheel types (for comparison)

def sprockets(C, first=False):
    """Sprockets, Ruys de Perez, Matusevich and Shiu, Definition 4.4: a partial
    wheel with faces r1, r3 such that Tk(s1|t) <= Tk(r1), Tk(s3|t) <= Tk(r3),
    Tk(t) <= Tk(r1) | Tk(r3) and Tk(r1|r3|t) <= Tk(s2)."""
    D = complex_of(C)
    faces = sorted(D, key=lambda f: (len(f), sorted(f)))
    T = {f: trunk(C, f) for f in D}
    out = []
    for s1, s2, s3, t in partial_wheels(C):
        a1, a3, tt, ts2 = T[s1 | t], T[s3 | t], T[t], T[s2]
        r1s = [r for r in faces if a1 <= T[r]]
        r3s = [r for r in faces if a3 <= T[r]]
        for r1 in r1s:
            for r3 in r3s:
                if tt <= (T[r1] | T[r3]) and trunk(C, r1 | r3 | t) <= ts2:
                    out.append(((s1, s2, s3, t), (r1, r3)))
                    if first:
                        return out
    return out


def _tree(L):
    if any(len(f) > 2 for f in L):
        return None
    V = [next(iter(f)) for f in L if len(f) == 1]
    Ed = [tuple(f) for f in L if len(f) == 2]
    if len(Ed) != len(V) - 1:
        return None
    adj = {v: set() for v in V}
    for x, y in Ed:
        adj[x].add(y); adj[y].add(x)
    seen, st = {V[0]}, [V[0]]
    while st:
        u = st.pop()
        for v in adj[u] - seen:
            seen.add(v); st.append(v)
    return adj if len(seen) == len(V) else None


def _path(adj, a, b):
    prev, st = {a: None}, [a]
    while st:
        u = st.pop()
        for v in adj[u]:
            if v not in prev:
                prev[v] = u; st.append(v)
    p, x = [], b
    while x is not None:
        p.append(x); x = prev[x]
    return p


def wire_wheels(C):
    """Wire wheels, Ruys de Perez, Matusevich and Shiu, Definition 4.8."""
    D = complex_of(C)
    out = []
    for t in D:
        if not t or t in C:
            continue
        adj = _tree(link(D, t))
        if adj is None:
            continue
        for s1, s2, s3 in product(D, repeat=3):
            if not all(len(s - t) == 1 and next(iter(s - t)) in adj for s in (s1, s2, s3)):
                continue
            u = s1 | s2 | s3
            if u not in D or (u | t) in D:
                continue
            tu = trunk(C, u)
            if not all(trunk(C, p) == tu for p in (s1 | s2, s1 | s3, s2 | s3)):
                continue
            v = [next(iter(s - t)) for s in (s1, s2, s3)]
            if v[1] in _path(adj, v[0], v[2]):
                out.append((s1, s2, s3, t))
    return out
