"""Exact finite checks for codes on a few neurons (standard library only).

A code is a frozenset of int bitmasks (bit i = neuron i), always containing 0.
"""
from itertools import combinations, permutations


def bits(m):
    i = 0
    while m:
        if m & 1:
            yield i
        m >>= 1
        i += 1


def parse(s, names):
    """parse('123,12,1', '12345') -> code; names maps characters to bits."""
    out = {0}
    for w in s.replace(' ', '').split(','):
        if w in ('', '0'):
            continue
        m = 0
        for ch in w:
            m |= 1 << names.index(ch)
        out.add(m)
    return frozenset(out)


def show(m, names):
    return ''.join(names[i] for i in bits(m)) or '0'


def show_code(C, names):
    return ','.join(sorted((show(c, names) for c in C), key=lambda s: (-len(s), s)))


def facets(S):
    S = [s for s in S if s]
    return sorted({s for s in S if not any(s != t and s & t == s for t in S)})


def downclose(S):
    out = {0}
    for f in facets(S):
        sub = f
        while True:
            out.add(sub)
            if sub == 0:
                break
            sub = (sub - 1) & f
    return frozenset(out)


def link(D, s):
    return frozenset(t & ~s for t in D if t & s == s)


def restrict(C, mask):
    return frozenset(c & mask for c in C)


def relabel(C, perm):
    """perm: dict old bit -> new bit."""
    out = set()
    for c in C:
        m = 0
        for i in bits(c):
            m |= 1 << perm[i]
        out.add(m)
    return frozenset(out)


def popcount(m):
    return bin(m).count('1')


def _rank2(rows):
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)


def reduced_betti(K):
    """Reduced GF(2) Betti numbers of the complex K (a set of faces incl. 0)."""
    by = {}
    for f in K:
        by.setdefault(popcount(f) - 1, []).append(f)
    top = max(by)
    idx = {d: {f: i for i, f in enumerate(sorted(v))} for d, v in by.items()}
    rk = {}
    for d in range(0, top + 1):
        rows = []
        for f in by.get(d, []):
            m = 0
            for v in bits(f):
                m |= 1 << idx[d - 1][f & ~(1 << v)]
            rows.append(m)
        rk[d] = _rank2(rows)
    return {d: len(by.get(d, [])) - rk.get(d, 0) - rk.get(d + 1, 0)
            for d in range(-1, top + 1)}


def collapse_certificate(K):
    """Greedy elementary collapses of K down to one vertex.

    Returns the list of (free face, coface) pairs, or None if greedy fails.
    A successful list proves K collapsible, hence contractible.
    """
    S = {f for f in K if f}
    steps = []
    changed = True
    while changed and len(S) > 1:
        changed = False
        for s in sorted(S, key=lambda f: (-popcount(f), f)):
            if s not in S:
                continue
            cof = [t for t in S if t != s and t & s == s]
            if len(cof) == 1 and popcount(cof[0]) == popcount(s) + 1:
                S.discard(s)
                S.discard(cof[0])
                steps.append((s, cof[0]))
                changed = True
    return steps if len(S) == 1 else None


def link_status(D, s):
    """'contractible' (collapsible), 'noncontractible' (homology) or 'undecided'."""
    L = link(D, s)
    if collapse_certificate(L) is not None:
        return 'contractible'
    if any(reduced_betti(L).values()):
        return 'noncontractible'
    return 'undecided'


def facet_intersections(D):
    F = facets(D)
    out = set()
    for k in range(2, len(F) + 1):
        for T in combinations(F, k):
            m = T[0]
            for t in T[1:]:
                m &= t
            if m:
                out.add(m)
    return out


def local_obstructions(C):
    """Nonempty faces missing from C whose link in Delta(C) is not contractible.

    By Curto et al. (2017), every such face is an intersection of facets, so
    only those are tested. Returns (obstructions, undecided).
    """
    D = downclose(C)
    obs, und = [], []
    for s in sorted(facet_intersections(D)):
        if s in C:
            continue
        st = link_status(D, s)
        if st == 'noncontractible':
            obs.append(s)
        elif st == 'undecided':
            und.append(s)
    return obs, und


def locally_good(C):
    obs, und = local_obstructions(C)
    if und:
        raise RuntimeError('undecided link')
    return not obs


# ------------------------------------------------ closed obstruction certificate

def in_face(D, s):
    return s in D


def covered_by(C, sigma, i, j):
    """Every codeword of C containing sigma contains neuron i or neuron j."""
    return all(c & ((1 << i) | (1 << j)) for c in C if c & sigma == sigma)


def descent_certificates(C):
    """Distance-descent certificates against closed convex realizations.

    A certificate (tau, alpha, beta, i, j, k, l) for codewords tau, alpha, beta
    of C encodes the argument of Goldrup and Phillipson (Theorem 4.1):
      x in U_tau nearest to the segment M=[p,q], p in U_alpha, q in U_beta;
      w on [x,q] in U_i and U_j (i in tau, j in beta);
      y on [p,w] in U_k and U_l (k in alpha, l in the label of w), y in U_tau.
    Conditions (all on C itself):
      (0) tau | (alpha & beta) is not a face, so dist(U_tau, M) > 0;
      (1) every codeword containing s1 = tau & beta contains i or j,
          with i in tau, j in beta, and tau | {j} not a face (so w != x);
      (2) with s2 = alpha & (s1 | {i,j}), every codeword containing s2
          contains k or l, with k in alpha, l in s1 | {i,j}, and
          alpha | {l} not a face (so y != p);
      (3) s2 | {k,l} contains tau, so y lies in U_tau.
    Then y = (1-t)p + t((1-s)x + s q) with s, t > 0, hence
    dist(y, M) <= t(1-s) dist(x, M) < dist(x, M), contradicting the choice of x.
    """
    D = downclose(C)
    words = [c for c in C if c]
    n = max(D).bit_length()
    out = []
    for tau in words:
        for alpha in words:
            for beta in words:
                if alpha == beta or (tau | (alpha & beta)) in D:
                    continue
                s1 = tau & beta
                for i in bits(tau):
                    for j in bits(beta):
                        if (tau | (1 << j)) in D or not covered_by(C, s1, i, j):
                            continue
                        lw = s1 | (1 << i) | (1 << j)
                        s2 = alpha & lw
                        for k in bits(alpha):
                            for l in bits(lw):
                                if (alpha | (1 << l)) in D:
                                    continue
                                if not covered_by(C, s2, k, l):
                                    continue
                                if (s2 | (1 << k) | (1 << l)) & tau == tau:
                                    out.append((tau, alpha, beta, i, j, k, l))
    return out


def verify_collapse(K, steps):
    """Replay elementary collapses (free face s of the unique coface t)."""
    S = {f for f in K if f}
    for s, t in steps:
        if s not in S or t not in S:
            return False
        if t & s != s or popcount(t) != popcount(s) + 1:
            return False
        if any(u != s and u & s == s for u in S if u != t):
            return False
        S.discard(s)
        S.discard(t)
    return len(S) == 1 and popcount(next(iter(S))) == 1
