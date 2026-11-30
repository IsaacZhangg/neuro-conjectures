"""Rigorous ball-arithmetic certificate (python-flint / Arb) that the local
switching system around x* has an invariant, expanding cone.

Homogeneous system (y = x - x*):  y' = M_on y  if w.y >= 0,  y' = M_off y if w.y <= 0,
with M_on = -I + W, M_off = M_on with row 3 replaced by (0, 0, -1), w = row 3 of W.

Cross-section: S = { u + s v : s in [S_LO, S_HI] }, u = (1,2,0), v = (-3,0,10)
(both satisfy w.u = w.v = 0).  For every s in S we certify:
  1. ON phase: w.e^{M_on t} y > 0 for 0 < t <= a1, and d/dt(w.e^{M_on t} y) < 0
     on [a1, b1] with w.e^{M_on b1} y < 0, so the first return time t1 lies in (a1, b1).
  2. OFF phase from y1 = e^{M_on t1} y: w.e^{M_off t} y1 < 0 for 0 < t <= a2,
     derivative > 0 on [a2, b2], value > 0 at b2, so the return time t2 lies in (a2, b2).
  3. y2 = e^{M_off t2} y1 = lam (u + s' v) with s' in S and lam >= LAM_MIN > 1.
Near t = 0 we use w.e^{Mt} y = t * w.phi1(Mt) M y (valid because w.y = 0),
with phi1 read off the exponential of the augmented matrix [[Mt, tI],[0,0]].
"""
from flint import arb, arb_mat, fmpq, ctx

ctx.prec = 200
F = fmpq
W = [[F(9, 10), F(-2), F(1, 10)], [F(2), F(9, 10), F(-5)], [F(-10), F(5), F(-3)]]
w = W[2]
MON = [[W[i][j] - (1 if i == j else 0) for j in range(3)] for i in range(3)]
MOFF = [row[:] for row in MON]
MOFF[2] = [F(0), F(0), F(-1)]
U = [F(1), F(2), F(0)]
V = [F(-3), F(0), F(10)]
S_LO, S_HI = F(1, 100), F(1, 50)
LAM_MIN = F(13, 10)


def ball(lo, hi):
    lo, hi = F(lo), F(hi)
    return arb((lo + hi) / 2, (hi - lo) / 2)


def amat(M):
    return arb_mat([[arb(x) for x in row] for row in M])


def mv(M, y):
    return [sum((M[i, j] * y[j] for j in range(3)), arb(0)) for i in range(3)]


def dot(a, y):
    return sum((arb(a[i]) * y[i] for i in range(3)), arb(0))


def expm(M, t):
    return (amat(M) * t).exp()


def phi1(M, t):
    A = arb_mat(6, 6)
    for i in range(3):
        for j in range(3):
            A[i, j] = arb(M[i][j]) * t
        A[i, 3 + i] = arb(1)
    E = A.exp()
    return arb_mat([[E[i, 3 + j] for j in range(3)] for i in range(3)])


def gval(M, y, t):
    return dot(w, mv(expm(M, t), y))


def root_estimate(M, ymid, sign, lo, hi):
    """Point estimate of the first sign change of sign*w.e^{Mt}ymid in [lo, hi] (not rigorous;
    only used to choose the window that is then certified)."""
    lo, hi = F(lo), F(hi)
    for _ in range(45):
        m = (lo + hi) / 2
        if (gval(M, ymid, arb(m)) * sign).mid() > 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def phase(M, y, ymid, sign, guess_lo, guess_hi, chunk, eta):
    """Certify sign*w.e^{Mt}y > 0 on (0,a], sign*d/dt < 0 on [a,b], sign*value(b) < 0, for
    every y in the box.  Then the first return time t* lies in (a,b) and is unique there.
    Returns an enclosure of the crossing point e^{Mt*}y (projected mean-value form), a point
    estimate of it for the next phase, and the window."""
    tc = root_estimate(M, ymid, sign, guess_lo, guess_hi)
    tc = F(round(float(tc) * 10**7), 10**7)
    a, b = tc - eta, tc + eta
    My = mv(amat(M), y)
    stack = [(F(0), a)]          # adaptive subdivision of (0, a]
    nbox = 0
    while stack:
        lo, hi = stack.pop()
        nbox += 1
        h = dot(w, mv(phi1(M, ball(lo, hi)), My)) * sign
        if h > 0:
            continue
        if hi - lo < F(1, 10**6) or nbox > 20000:
            return None, None, f"positivity failed on [{float(lo)},{float(hi)}]"
        m = (lo + hi) / 2
        stack += [(lo, m), (m, hi)]
    T = ball(a, b)
    ET = expm(M, T)
    D = mv(amat(M), mv(ET, y))          # encloses Y'(xi) for all xi in [a,b]
    if not dot(w, D) * sign < 0:
        return None, None, "derivative sign not certified"
    if not gval(M, y, arb(b)) * sign < 0:
        return None, None, "endpoint sign not certified"
    Yc = mv(expm(M, arb(tc)), y)
    d = [x.mid() for x in mv(amat(M), [z.mid() for z in Yc])]
    wd = dot(w, d)
    def proj(z):
        c = dot(w, z) / wd
        return [z[i] - c * d[i] for i in range(3)]
    PY, PD = proj(Yc), proj(D)
    dt = T - arb(tc)
    ycross = [PY[i] + dt * PD[i] for i in range(3)]
    ymid_next = [x.mid() for x in mv(expm(M, arb(tc)), ymid)]
    return ycross, ymid_next, (float(a), float(b))


def certify(n_pieces=100, chunk=F(1, 50), eta=F(1, 2000), eta2=F(1, 200)):
    worst_lam, s_img_lo, s_img_hi, t1s, t2s = None, None, None, [], []
    for k in range(n_pieces):
        slo = S_LO + (S_HI - S_LO) * k / n_pieces
        shi = S_LO + (S_HI - S_LO) * (k + 1) / n_pieces
        s = ball(slo, shi)
        y = [arb(U[i]) + s * arb(V[i]) for i in range(3)]
        sm = (slo + shi) / 2
        ymid = [arb(U[i] + sm * V[i]) for i in range(3)]
        y1, y1m, info = phase(MON, y, ymid, 1, F(1, 10), F(1), chunk, eta)
        if y1 is None:
            return False, f"piece {k}: ON phase: {info}"
        t1s.append(info)
        y2, _, info = phase(MOFF, y1, y1m, -1, F(1, 2), F(3), chunk, eta2)
        if y2 is None:
            return False, f"piece {k}: OFF phase: {info}"
        t2s.append(info)
        if not y2[1] > 0:
            return False, f"piece {k}: second coordinate not positive"
        lam = y2[1] / 2
        sp = y2[2] / (5 * y2[1])
        if not (lam > arb(LAM_MIN)):
            return False, f"piece {k}: expansion {lam} not above {LAM_MIN}"
        if not (sp > arb(S_LO) and sp < arb(S_HI)):
            return False, f"piece {k}: image s' = {sp} leaves the section"
        worst_lam = lam.lower() if worst_lam is None else min(worst_lam, lam.lower())
        s_img_lo = sp.lower() if s_img_lo is None else min(s_img_lo, sp.lower())
        s_img_hi = sp.upper() if s_img_hi is None else max(s_img_hi, sp.upper())
    return True, {"pieces": n_pieces, "lambda_lower_bound": float(worst_lam),
                  "image_s_range": [float(s_img_lo), float(s_img_hi)],
                  "section_s_range": [float(S_LO), float(S_HI)], "lambda_min_claimed": float(LAM_MIN),
                  "t_on_windows": [min(a for a, _ in t1s), max(b for _, b in t1s)],
                  "t_off_windows": [min(a for a, _ in t2s), max(b for _, b in t2s)]}


if __name__ == "__main__":
    import time
    t0 = time.time()
    ok, info = certify()
    print(ok, info, f"{time.time()-t0:.1f}s")
