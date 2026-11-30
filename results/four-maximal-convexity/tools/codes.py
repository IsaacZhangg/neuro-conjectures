"""Combinatorial tools for neural codes: complexes, links, mandatory faces,
trunks, partial wheels, sprockets and split-cover certificates.

A code is a frozenset of frozensets of ints (neurons), always containing the
empty set. All checks are exact and combinatorial.
"""
from itertools import combinations, product
import random

E = frozenset()


def fs(*xs):
    return frozenset(xs)


def parse(s, names=None):
    """Parse '123,1246,0' style code strings (single-character neurons)."""
    out = {E}
    for w in s.replace(' ', '').split(','):
        if w in ('', '0', 'e', '∅'):
            continue
        out.add(frozenset(w))
    return frozenset(out)


def show(c):
    if not c:
        return '∅'
    return ''.join(sorted(str(x) for x in c))


def show_code(C):
    return '{' + ','.join(sorted((show(c) for c in C), key=lambda s: (-len(s), s))) + '}'


def facets_of(sets):
    sets = [frozenset(s) for s in sets]
    return [s for s in set(sets) if s and not any(s < t for t in sets)]


def complex_of(C):
    faces = set()
    for c in facets_of(C):
        for k in range(len(c) + 1):
            for sub in combinations(sorted(c), k):
                faces.add(frozenset(sub))
    faces.add(E)
    return frozenset(faces)


def link(Delta, sigma):
    return frozenset(t - sigma for t in Delta if sigma <= t)


# ---------------------------------------------------------------- topology

def _gf2_rank(rows):
    """rows: list of int bitmasks. Returns rank over GF(2)."""
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)


def reduced_betti_gf2(K):
    """Reduced Betti numbers over GF(2) of a complex K (set of faces incl. ∅)."""
    faces = [f for f in K]
    if not faces:
        return None
    by_dim = {}
    for f in faces:
        by_dim.setdefault(len(f) - 1, []).append(f)
    maxd = max(by_dim)
    index = {d: {f: i for i, f in enumerate(sorted(by_dim[d], key=sorted))} for d in by_dim}
    rank = {}
    for d in range(0, maxd + 1):  # boundary from dim d to d-1 (d-1 may be -1: the empty face)
        rows = []
        for f in by_dim.get(d, []):
            m = 0
            for v in f:
                g = f - {v}
                m |= 1 << index[d - 1][g]
            rows.append(m)
        rank[d] = _gf2_rank(rows)
    betti = {}
    for d in range(-1, maxd + 1):
        nd = len(by_dim.get(d, []))
        betti[d] = nd - rank.get(d, 0) - rank.get(d + 1, 0)
    return betti


def collapses_to_point(K, tries=30, seed=0):
    """Try to find a sequence of elementary collapses reducing K to a point.
    Returns True if found (certificate of contractibility)."""
    base = set(f for f in K if f)
    if not base:
        return False
    rng = random.Random(seed)
    for t in range(tries):
        S = set(base)
        changed = True
        while changed and len(S) > 1:
            changed = False
            # free faces: sigma contained in exactly one other face tau, |tau|=|sigma|+1
            items = list(S)
            rng.shuffle(items)
            for s in items:
                if s not in S:
                    continue
                cof = [t for t in S if len(t) == len(s) + 1 and s < t]
                if len(cof) != 1:
                    continue
                t = cof[0]
                if any(t < u for u in S):
                    continue
                S.discard(s)
                S.discard(t)
                changed = True
        if len(S) == 1:
            return True
    return False


def contractible(K):
    """True / False / None (undetermined). K includes the empty face."""
    nonempty = [f for f in K if f]
    if not nonempty:
        return False  # void or {∅}: the (-1)-sphere
    if collapses_to_point(K):
        return True
    b = reduced_betti_gf2(K)
    if any(v for v in b.values()):
        return False
    return None


_contr_cache = {}


def is_mandatory(Delta, sigma):
    L = link(Delta, sigma)
    key = L
    if key not in _contr_cache:
        _contr_cache[key] = contractible(L)
    r = _contr_cache[key]
    if r is None:
        raise RuntimeError('undetermined contractibility for link of %s' % show(sigma))
    return not r


def mandatory_faces(Delta):
    facets = set(facets_of(Delta))
    return frozenset(s for s in Delta if s and s not in facets and is_mandatory(Delta, s))


def minimal_code(Delta):
    return frozenset(set(facets_of(Delta)) | set(mandatory_faces(Delta)) | {E})


def has_local_obstruction(C):
    D = complex_of(C)
    return not minimal_code(D) <= C


# ---------------------------------------------------------------- trunks

class Trunks:
    def __init__(self, C):
        self.C = sorted(C, key=lambda c: (len(c), sorted(c)))
        self.idx = {c: i for i, c in enumerate(self.C)}
        self.full = (1 << len(self.C)) - 1
        self.cache = {}

    def tk(self, phi):
        phi = frozenset(phi)
        r = self.cache.get(phi)
        if r is None:
            r = 0
            for i, c in enumerate(self.C):
                if phi <= c:
                    r |= 1 << i
            self.cache[phi] = r
        return r


def sub(a, b):
    return a & ~b == 0


def partial_wheels(C, Delta=None):
    """All (s1,s2,s3,t) in Delta^4 with P(i), P(ii), P(iii)°."""
    if Delta is None:
        Delta = complex_of(C)
    T = Trunks(C)
    faces = sorted(Delta, key=lambda f: (len(f), sorted(f)))
    out = []
    for s1, s2, s3 in product(faces, repeat=3):
        u = s1 | s2 | s3
        if u not in Delta:
            continue
        tu = T.tk(u)
        if not (T.tk(s1 | s2) == tu and T.tk(s1 | s3) == tu and T.tk(s2 | s3) == tu):
            continue
        for t in faces:
            if (u | t) in Delta:
                continue
            if (s1 | t) in Delta and (s2 | t) in Delta and (s3 | t) in Delta:
                out.append((s1, s2, s3, t))
    return out


def sprockets(C, Delta=None, first=False):
    if Delta is None:
        Delta = complex_of(C)
    T = Trunks(C)
    faces = sorted(Delta, key=lambda f: (len(f), sorted(f)))
    res = []
    for (s1, s2, s3, t) in partial_wheels(C, Delta):
        a1 = T.tk(s1 | t)
        a3 = T.tk(s3 | t)
        tt = T.tk(t)
        ts2 = T.tk(s2)
        r1s = [r for r in faces if sub(a1, T.tk(r))]
        r3s = [r for r in faces if sub(a3, T.tk(r))]
        for r1 in r1s:
            for r3 in r3s:
                if not sub(tt, T.tk(r1) | T.tk(r3)):
                    continue
                if not sub(T.tk(r1 | r3 | t), ts2):
                    continue
                res.append(((s1, s2, s3, t), (r1, r3)))
                if first:
                    return res
    return res


def split_cover_certificates(C, first=False):
    """Definition 7.2 of Prabhakar (2026). Returns list of certificates."""
    T = Trunks(C)
    neurons = sorted(set().union(*C))
    words = [c for c in C]
    res = []
    for r in neurons:
        if frozenset([r]) in C:
            continue  # SC0
        M = [j for j in neurons if j != r and T.tk({r, j})]
        for a, b, e in product(neurons, repeat=3):
            if len({r, a, b, e}) < 4:
                continue
            if a not in M or b not in M:
                continue
            tae, tbe = T.tk({a, e}), T.tk({b, e})
            if not tae or not tbe:
                continue
            if not sub(tae, T.tk({b})) or not sub(tbe, T.tk({a})):
                continue  # SC1
            if not T.tk({a, b, e}):
                continue  # SC2
            # SC6 as a constraint graph: for j,k in M, if some codeword contains {r,j,k}
            # and (lacks e or contains a or b) then j,k must be on the same side.
            others = [m for m in M]
            bad = set()
            for j, k in combinations(others, 2):
                for c in words:
                    if {r, j, k} <= c and (e not in c or a in c or b in c):
                        bad.add((j, k))
                        break
            # also j=k impossible (J,K disjoint). Need 2-colouring where every 'bad' pair same side,
            # a in J, b in K: so a and b must be in different components of the 'bad' graph.
            parent = {m: m for m in others}

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x
            for j, k in bad:
                parent[find(j)] = find(k)
            if find(a) == find(b):
                continue
            comps = {}
            for m in others:
                comps.setdefault(find(m), []).append(m)
            ca, cb = find(a), find(b)
            free = [k for k in comps if k not in (ca, cb)]
            for bits in product([0, 1], repeat=len(free)):
                J = set(comps[ca])
                K = set(comps[cb])
                for k, bit in zip(free, bits):
                    (J if bit == 0 else K).update(comps[k])
                sig = [s for s in words if {r, a} <= s and not (s & K)]
                tau = [t for t in words if {r, b} <= t and not (t & J)]
                if sig and tau:
                    res.append((r, a, b, e, frozenset(J), frozenset(K), sig[0], tau[0]))
                    if first:
                        return res
    return res
