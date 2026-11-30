"""Independent review check for the seven-neuron code K (standard library only).

Written from scratch by the reviewer; does not import codes.py.
Faces are frozensets of ints (neurons 1..7).
"""
from itertools import combinations, permutations
from fractions import Fraction
import random, sys

def W(s):
    return frozenset(int(ch) for ch in s) if s not in ('', '0', 'e') else frozenset()

def name(f):
    return ''.join(str(i) for i in sorted(f)) or 'e'

def code(words):
    return frozenset([frozenset()] + [W(w) for w in words.split(',') if w.strip()])

K = code('23456,1236,1237,1247,1457,123,127,147,236,24,45,2,4')
assert len(K) == 14

def complex_of(C):
    out = set()
    for c in C:
        c = sorted(c)
        for r in range(len(c) + 1):
            for s in combinations(c, r):
                out.add(frozenset(s))
    return out

def maximal(S):
    S = [s for s in S if s]
    return [s for s in S if not any(s < t for t in S)]

def link(D, s):
    return {t - s for t in D if s <= t}

# ---------------- homology (rational rank, GF(p) rank, and integer torsion via SNF)
def boundary_matrix(D, k):
    rows = sorted([f for f in D if len(f) == k], key=lambda f: sorted(f))   # (k-1)-faces
    cols = sorted([f for f in D if len(f) == k + 1], key=lambda f: sorted(f))  # k-faces
    idx = {f: i for i, f in enumerate(rows)}
    M = [[0] * len(cols) for _ in rows]
    for j, c in enumerate(cols):
        cs = sorted(c)
        for pos, v in enumerate(cs):
            M[idx[c - {v}]][j] = (-1) ** pos
    return M, len(rows), len(cols)

def rank_mod(M, p):
    M = [[x % p for x in r] for r in M]
    rk, ncol = 0, len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(M)) if M[r][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c]:
                f = M[r][c]
                M[r] = [(a - f * b) % p for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk

def rank_Q(M):
    M = [[Fraction(x) for x in r] for r in M]
    rk, ncol = 0, len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / M[rk][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[rk])]
        rk += 1
    return rk

def snf_diag(M):
    """Nonzero invariant factors of an integer matrix (Smith normal form)."""
    A = [r[:] for r in M]
    m = len(A); n = len(A[0]) if m else 0
    diag = []
    t = 0
    while t < min(m, n):
        nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, n) if A[i][j]]
        if not nz:
            break
        _, i, j = min(nz)
        A[t], A[i] = A[i], A[t]
        for r in A:
            r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, m):
                if A[i][t]:
                    q = A[i][t] // A[t][t]
                    A[i] = [a - q * b for a, b in zip(A[i], A[t])]
                    if A[i][t]:
                        A[t], A[i] = A[i], A[t]; done = False
            for j in range(t + 1, n):
                if A[t][j]:
                    q = A[t][j] // A[t][t]
                    for r in A:
                        r[j] -= q * r[t]
                    if A[t][j]:
                        for r in A:
                            r[t], r[j] = r[j], r[t]
                        done = False
            if done:
                bad = [(i, j) for i in range(t + 1, m) for j in range(t + 1, n) if A[i][j] % A[t][t]]
                if bad:
                    i, _ = bad[0]
                    A[t] = [a + b for a, b in zip(A[t], A[i])]
                    done = False
        diag.append(abs(A[t][t]))
        t += 1
    return diag

def reduced_homology(D):
    """Reduced homology of complex D (set of faces incl. empty): per dim (Q-betti, GF2, GF3, Z-torsion)."""
    top = max(len(f) for f in D) - 1
    out = {}
    mats = {k: boundary_matrix(D, k) for k in range(0, top + 2)}  # map from k-faces... see below
    # mats[k]: boundary from (k)-dim faces (size k+1) to (k-1)-dim faces (size k); k=0 is augmentation
    for k in range(-1, top + 1):
        nk = sum(1 for f in D if len(f) == k + 1)
        def rk(Mt, f):
            M, r, c = Mt
            return f(M) if r and c else 0
        dk = mats.get(k)          # boundary of k-faces
        dk1 = mats.get(k + 1)     # boundary of (k+1)-faces
        res = []
        for f in (rank_Q, lambda M: rank_mod(M, 2), lambda M: rank_mod(M, 3)):
            a = rk(dk, f) if dk else 0
            b = rk(dk1, f) if dk1 else 0
            res.append(nk - a - b)
        tors = [d for d in (snf_diag(dk1[0]) if dk1 and dk1[1] and dk1[2] else []) if d > 1]
        out[k] = (tuple(res), tors)
    return out

def acyclic(D):
    h = reduced_homology(D)
    return all(v == ((0, 0, 0), []) for v in h.values())

# ---------------- collapsibility: exhaustive DFS search (memoised)
def collapsible(D):
    S0 = frozenset(f for f in D if f)
    seen = set()
    def rec(S):
        if len(S) == 1:
            return []
        if S in seen:
            return None
        seen.add(S)
        for s in S:
            cof = [t for t in S if s < t]
            if len(cof) == 1 and len(cof[0]) == len(s) + 1:
                r = rec(S - {s, cof[0]})
                if r is not None:
                    return [(s, cof[0])] + r
        return None
    return rec(S0)

def replay(D, steps):
    S = set(f for f in D if f)
    for s, t in steps:
        if s not in S or t not in S or not (s < t) or len(t) != len(s) + 1:
            return False
        if [u for u in S if s < u] != [t]:
            return False
        S -= {s, t}
    return len(S) == 1 and len(next(iter(S))) == 1

def is_cone(L):
    verts = set().union(*L) if L else set()
    return [v for v in verts if all((f | {v}) in L for f in L)]

# ======================================================== checks
ok = True
def need(c, msg):
    global ok
    print(('ok   ' if c else 'FAIL ') + msg)
    ok &= bool(c)

D = complex_of(K)
F = maximal(D)
print('facets:', sorted(name(f) for f in F))
need(sorted(name(f) for f in F) == sorted(['23456', '1236', '1237', '1247', '1457']), 'facets as in PROOF.md')
print('|Delta| =', len(D))

# facet intersections
FI = set()
for r in range(1, len(F) + 1):
    for T in combinations(F, r):
        FI.add(frozenset.intersection(*T))
print('facet intersections:', sorted(name(f) for f in FI))

missing = sorted([s for s in D if s and s not in K], key=lambda f: (len(f), sorted(f)))
print('nonempty faces of Delta not in K:', len(missing))
mand = []
for s in missing:
    L = link(D, s)
    cone = is_cone(L)
    col = collapsible(L)
    acy = acyclic(L)
    ok_s = (col is not None and replay(L, col)) or bool(cone)
    need(ok_s and acy, 'face %s: link contractible (cone apex %s, collapsible %s, acyclic Z/Q/GF2/GF3 %s)'
         % (name(s), ''.join(map(str, sorted(cone))) or '-', col is not None, acy))
    if s in FI:
        mand.append(s)
        print('      facet-intersection face %s, link facets %s' % (name(s), sorted(name(f) for f in maximal(L))))
    else:
        need(bool(cone), '   non-facet-intersection %s has cone link' % name(s))
need(sorted(name(s) for s in mand) == ['1', '12', '17', '23'], 'non-codeword facet intersections are exactly 1,12,17,23')

# Links table in PROOF.md, and replay the printed collapses
table = {
 '1': (['236', '237', '247', '457'], '24,247 45,457 26,236 27,237 2,23 4,47 5,57 6,36 7,37'),
 '12': (['36', '37', '47'], '4,47 6,36 7,37'),
 '23': (['16', '456', '17'], '45,456 4,46 5,56 6,16 7,17'),
 '17': (['23', '24', '45'], '3,23 5,45 2,24'),
}
for s, (fac, steps) in table.items():
    L = link(D, W(s))
    need(sorted(name(f) for f in maximal(L)) == sorted(fac), 'Lk(%s) facets as printed' % s)
    st = [(W(a), W(b)) for a, b in (p.split(',') for p in steps.split())]
    need(replay(L, st), 'printed collapse of Lk(%s) replays' % s)

# Restriction to 12345 equals C4 (GP labels) and LSW code after swapping 2<->3
def restrict(C, S):
    return frozenset(c & S for c in C)
C4 = code('2345,123,124,145,12,14,23,24,45,2,4')
LSW = code('2345,123,134,145,13,14,23,34,45,3,4')
swap = {1: 1, 2: 3, 3: 2, 4: 4, 5: 5}
relab = lambda C, p: frozenset(frozenset(p[i] for i in c) for c in C)
need(restrict(K, frozenset(range(1, 6))) == C4, 'K|12345 == C4 (GP labels)')
need(relab(LSW, swap) == C4, 'LSW (as transcribed) == C4 after swapping 2,3')
C6 = code('125,234,145,123,4,23,15,12')
K13467 = restrict(K, W('13467'))
print('K|13467 =', sorted(name(c) for c in K13467))
p6 = {1: 1, 2: 3, 3: 6, 4: 4, 5: 7}
need(relab(C6, p6) == K13467, 'K|13467 == C6 with 1,2,3,4,5 -> 1,3,6,4,7')

# Facts F0-F3 read off the codeword list
def U(sig):  # codewords containing sigma
    return [c for c in K if W(sig) <= c]
need(not U('12347'), 'F0: no codeword contains 12347')
need(not U('12367'), 'F0: no codeword contains 12367')
need(sorted(name(c) for c in U('23')) == sorted(['23456', '1236', '1237', '123', '236']), 'F1 list')
need(all(c & {1, 6} for c in U('23')), 'F1: codewords containing 23 contain 1 or 6')
need(sorted(name(c) for c in U('12')) == sorted(['1236', '1237', '1247', '123', '127']), 'F2 list')
need(all(c & {3, 7} for c in U('12')), 'F2: codewords containing 12 contain 3 or 7')
need(all(W(w) in K for w in ['1247', '23456', '1237']), 'F3 codewords present')
need(W('24') <= W('1247') and W('24') <= W('23456'), 'p,q both in U_24')
need(W('1') <= W('1236') and W('3') <= W('1236'), 'w in U_1236 gives w in U_3 and U_1')
need(7 in W('1247'), 'p in U_7')

# Fiber product description
C6p = relab(C6, p6)
S = W('134')
FP = frozenset(a | b for a in C4 for b in C6p if a & S == b & S)
need(FP == K, 'K is the fiber product of C4 and C6 over 1,3,4')

# Numeric sanity check of the Step 3 identity with random rationals
for _ in range(1000):
    d = 3
    p = [Fraction(random.randint(-9, 9)) for _ in range(d)]
    q = [Fraction(random.randint(-9, 9)) for _ in range(d)]
    x = [Fraction(random.randint(-9, 9)) for _ in range(d)]
    lam = Fraction(random.randint(0, 10), 10)
    m = [(1 - lam) * a + lam * b for a, b in zip(p, q)]
    s = Fraction(random.randint(1, 10), 10); t = Fraction(random.randint(0, 10), 10)
    w = [(1 - s) * a + s * b for a, b in zip(x, q)]
    y = [(1 - t) * a + t * b for a, b in zip(p, w)]
    mp = [(1 - t) * a + t * ((1 - s) * b + s * c) for a, b, c in zip(p, m, q)]
    assert all(yy - mm == t * (1 - s) * (xx - m0) for yy, mm, xx, m0 in zip(y, mp, x, m))
    # m' on segment [p,q]: m' = (1-mu)p + mu q with mu = t((1-s)lam + s) in [0,1]
    mu = t * ((1 - s) * lam + s)
    assert 0 <= mu <= 1 and all(mm == (1 - mu) * a + mu * b for mm, a, b in zip(mp, p, q))
need(True, 'Step 3 identity y - m\' = t(1-s)(x-m) and m\' in [p,q] (1000 random rational instances)')

# Second example K10
K10 = code('23456,1237,1247,1457,2367,126,127,147,236,237,12,24,26,45,2,4,6')
D10 = complex_of(K10)
bad = [name(s) for s in D10 if s and s not in K10 and not (collapsible(link(D10, s)) or is_cone(link(D10, s)))]
need(not bad, 'K10 locally good (all non-codeword faces, collapse or cone) ' + str(bad))
need(restrict(K10, frozenset(range(1, 6))) == C4, 'K10|12345 == C4')

C10 = code('134,245,234,135,12,1,5,34,13,2,24')
R = restrict(K10, W('13467'))
targets = [1, 3, 4, 6, 7]
hits = [pm for pm in permutations(targets) if relab(C10, dict(zip(range(1, 6), pm))) == R]
need(bool(hits), 'K10|13467 is a relabelled C10 (maps 1..5 -> %s)' % (''.join(map(str, hits[0])) if hits else '-'))

print('ALL OK' if ok else 'SOME CHECK FAILED')
sys.exit(0 if ok else 1)
