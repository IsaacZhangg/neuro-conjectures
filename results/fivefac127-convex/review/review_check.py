# Independent exact check of the FiveFac127 realization (stdlib only, Fractions).
# Sets typed in afresh from PROOF.md's table (not imported from realization.py).
from fractions import Fraction as F
from itertools import product

def h(a, b):  # strict half-space a.x < b
    return (tuple(F(v) for v in a), F(b))

U4 = [h((-1,0,0),0), h((0,-1,0),0), h((1,1,1),1), h((-4,0,-1),0), h((0,-4,-1),0), h((2,2,-1),2)]
U = {
 1: [h((-1,-1,-1),F(5,8)), h((1,1,1),F(-3,8)), h((1,0,0),F(5,16)), h((0,1,0),F(5,16)), h((0,0,1),F(5,16))],
 2: [h((0,-1,0),0), h((0,0,-1),0), h((1,1,1),1), h((-1,-4,0),0), h((-1,0,-4),0), h((-1,2,2),2)],
 3: [h((-1,0,0),0), h((0,0,-1),0), h((1,1,1),1), h((-4,-1,0),0), h((0,-1,-4),0), h((2,-1,2),2)],
 4: U4,
 5: U4 + [h((0,0,1),F(-1,8))],
 6: U4 + [h((0,0,-1),F(1,2))],
}
C = {frozenset(map(int, w)) for w in ["2346","145","456","12","13","45","46","1","2","3"]} | {frozenset()}

def inU(i, p): return all(sum(x*y for x, y in zip(a, p)) < b for a, b in U[i])
def cw(p): return frozenset(i for i in U if inU(i, p))

# ---------- exact two-phase simplex (Bland's rule) ----------
def simplex(T, basis, cost, cols):
    m = len(T)
    while True:
        enter = None
        for j in cols:
            rc = cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(m))
            if rc > 0: enter = j; break
        if enter is None: return 'opt'
        best = None
        for i in range(m):
            if T[i][enter] > 0:
                r = T[i][-1] / T[i][enter]
                if best is None or r < best[0] or (r == best[0] and basis[i] < basis[best[1]]):
                    best = (r, i)
        if best is None: return 'unb'
        piv(T, best[1], enter); basis[best[1]] = enter

def piv(T, r, c):
    pv = T[r][c]; T[r] = [v / pv for v in T[r]]
    for i in range(len(T)):
        if i != r and T[i][c] != 0:
            f = T[i][c]; T[i] = [a - f * b for a, b in zip(T[i], T[r])]

def lp_max(A, b, c):
    """max c.v s.t. A v <= b, v >= 0. Returns (None,None) if infeasible else (val, v)."""
    m, n = len(A), len(A[0])
    arts = [i for i in range(m) if b[i] < 0]
    N = n + m + len(arts)
    T, basis = [], []
    for i in range(m):
        row = [F(0)] * (N + 1)
        sg = -1 if b[i] < 0 else 1
        for j in range(n): row[j] = sg * A[i][j]
        row[n + i] = F(sg); row[-1] = sg * b[i]
        if sg < 0:
            k = n + m + arts.index(i); row[k] = F(1); basis.append(k)
        else: basis.append(n + i)
        T.append(row)
    if arts:
        cost1 = [F(0)] * N
        for k in range(n + m, N): cost1[k] = F(-1)
        simplex(T, basis, cost1, list(range(N)))
        if sum(T[i][-1] for i in range(m) if basis[i] >= n + m) > 0: return None, None
        # drive artificials out
        i = 0
        while i < len(T):
            if basis[i] >= n + m:
                j = next((j for j in range(n + m) if T[i][j] != 0), None)
                if j is None: T.pop(i); basis.pop(i); continue
                piv(T, i, j); basis[i] = j
            i += 1
    cost = list(c) + [F(0)] * (N - n)
    st = simplex(T, basis, cost, list(range(n + m)))
    assert st == 'opt'
    v = [F(0)] * N
    for i, bi in enumerate(basis): v[bi] = T[i][-1]
    return sum(c[j] * v[j] for j in range(n)), v[:n]

def feas_point(strict, nonstrict):
    """Return x satisfying strict rows strictly and nonstrict rows, or None."""
    # vars: x+(3), x-(3), t+, t-  ; maximize t, t <= 1
    A, b = [], []
    def r(a, extra): return [F(v) for v in a] + [-F(v) for v in a] + [F(extra), F(-extra)]
    for a, bb in strict: A.append(r(a, 1)); b.append(bb)
    for a, bb in nonstrict: A.append(r(a, 0)); b.append(bb)
    A.append([F(0)] * 6 + [F(1), F(-1)]); b.append(F(1))
    val, v = lp_max(A, b, [F(0)] * 6 + [F(1), F(-1)])
    if val is None: return None
    if strict and val <= 0: return None
    return tuple(v[k] - v[k + 3] for k in range(3))

# ---------- independent Fourier-Motzkin (second opinion for empties) ----------
def fm(sys_):  # list of (a, b, strict): a.x < b or <= b
    S = list(sys_)
    for k in range(3):
        P = [s for s in S if s[0][k] > 0]; Nn = [s for s in S if s[0][k] < 0]
        R = [s for s in S if s[0][k] == 0]
        for (a1, b1, s1) in P:
            for (a2, b2, s2) in Nn:
                l1, l2 = -a2[k], a1[k]
                R.append((tuple(l1*u + l2*w for u, w in zip(a1, a2)), l1*b1 + l2*b2, s1 or s2))
        S = list(set(R))
    return all((b > 0) if s else (b >= 0) for _, b, s in S)

def atom(sigma, use_fm=False):
    base = [r for i in sigma for r in U[i]]
    rest = [j for j in U if j not in sigma]
    def go(k, ns):
        if use_fm:
            if not fm([(a, b, True) for a, b in base] + [(a, b, False) for a, b in ns]): return None
            if k == len(rest): return True
        else:
            p = feas_point(base, ns)
            if p is None: return None
            if k == len(rest): return p
        for a, b in U[rest[k]]:
            res = go(k + 1, ns + [(tuple(-v for v in a), -b)])
            if res is not None: return res
        return None
    return go(0, [])

gen, ok = set(), True
for bits in product([0, 1], repeat=6):
    s = frozenset(i + 1 for i in range(6) if bits[i])
    p = atom(s)
    if p is not None:
        got = cw(p)
        if got != s: print("CERT MISMATCH", sorted(s), p, sorted(got)); ok = False
        gen.add(s)
    else:
        if atom(s, use_fm=True) is not None: print("LP/FM disagree", sorted(s)); ok = False
name = lambda s: "".join(map(str, sorted(s))) or "∅"
print("nonempty atoms:", sorted(map(name, gen)))
print("generated == C:", gen == C, "| all certs ok:", ok)
W = {"2346":(F(1,4),F(1,4),F(1,4)),"145":(F(31,128),F(31,128),F(-15,16)),"456":(F(1,8),F(1,8),F(-1,4)),
     "12":(F(-15,16),F(31,128),F(31,128)),"13":(F(31,128),F(-15,16),F(31,128)),"45":(F(1,5),F(1,5),F(-3,4)),
     "46":(F(1,4),F(1,4),F(-1,16)),"1":(F(-1,6),)*3,"2":(F(-1,2),F(1,4),F(1,4)),"3":(F(1,4),F(-1,2),F(1,4)),"":(F(5),)*3}
print("PROOF.md witnesses:", all(cw(p) == frozenset(map(int, k)) for k, p in W.items()))
