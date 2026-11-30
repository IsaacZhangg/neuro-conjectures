import numpy as np
from itertools import combinations

def softmax_rows(Z):
    Z = Z - Z.max(axis=1, keepdims=True); E = np.exp(Z); return E / E.sum(axis=1, keepdims=True)

def newton_batch(W, b, X, iters=80, chunk=20000):
    out, res = [], []
    for s in range(0, len(X), chunk):
        x, r = _newton(W, b, X[s:s+chunk], iters); out.append(x); res.append(r)
    return np.vstack(out), np.concatenate(res)

def _newton(W, b, X, iters):
    d = W.shape[1]; I = np.eye(d)
    for _ in range(iters):
        P = softmax_rows(b * X @ W.T); M = P @ W; G = M - X
        S = np.einsum('mn,ni,nj->mij', P, W, W) - np.einsum('mi,mj->mij', M, M)
        step = np.linalg.solve(b * S - I, -G[..., None])[..., 0]
        nr = np.linalg.norm(step, axis=1, keepdims=True)
        cap = 0.5 / b
        X = X + np.where(nr > cap, step * cap / np.maximum(nr, 1e-300), step)
    P = softmax_rows(b * X @ W.T)
    return X, np.linalg.norm(P @ W - X, axis=1)

def dedupe(X, tol=1e-6):
    out = []
    for x in X:
        if not any(np.linalg.norm(x - y) < tol for y in out): out.append(x)
    return np.array(out).reshape(-1, X.shape[1] if X.ndim == 2 else 0)

def circumcenter(V):
    """Projection of the origin onto aff(rows of V)."""
    a = V[0]
    if len(V) == 1: return a.copy()
    E = (V[1:] - a).T
    t, *_ = np.linalg.lstsq(E, -a, rcond=None)
    return a + E @ t

def bary(V, X):
    """Affine coordinates of points X (projected) w.r.t. affinely independent rows V."""
    A = np.vstack([V.T, np.ones(len(V))])
    return np.linalg.lstsq(A, np.vstack([X.T, np.ones(len(X))]), rcond=None)[0].T

def simplex_grid(k, N):
    """All barycentric points with denominator N on the (k-1)-simplex."""
    pts = []
    def rec(prefix, left, slots):
        if slots == 1: pts.append(prefix + [left]); return
        for i in range(left + 1): rec(prefix + [i], left - i, slots - 1)
    rec([], N, k)
    return np.array(pts, float) / N

def face_circumcenters(W, I):
    """Circumcenters c_H of the faces H of the simplex conv(W[I]) that lie in H."""
    out = []
    for r in range(1, len(I) + 1):
        for H in combinations(I, r):
            c = circumcenter(W[list(H)])
            if r == 1 or bary(W[list(H)], c[None])[0].min() >= -1e-12:
                out.append(c)
    return np.array(out)

def sep_margin(W, I, N=40):
    """min over sample points of conv(W[I]) of max_{I}<w,v> - max_{others}<w,v>
    (Beise's delta_I, estimated from above). Samples: a barycentric grid and the
    circumcenters of the faces of the simplex that lie in their faces."""
    I = list(I); O = [j for j in range(len(W)) if j not in I]
    if not O:
        return float("inf")
    V = np.vstack([simplex_grid(len(I), N) @ W[I], face_circumcenters(W, I)])
    s = V @ W.T
    return float((s[:, I].max(1) - s[:, O].max(1)).min())

def facets_of_simplex(I):
    return [tuple(x for x in I if x != i) for i in I]

def relint_margin(V, c):
    """max t such that c = sum lam_j V_j, sum lam = 1, lam_j >= t (None if c not in conv)."""
    from scipy.optimize import linprog
    k = len(V)
    A_eq = np.vstack([np.hstack([V.T, np.zeros((V.shape[1], 1))]), np.hstack([np.ones(k), [0.0]])])
    b_eq = np.concatenate([c, [1.0]])
    A_ub = np.hstack([-np.eye(k), np.ones((k, 1))]); b_ub = np.zeros(k)
    r = linprog(np.r_[np.zeros(k), -1.0], A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                bounds=[(0, 1)] * k + [(None, 1)], method="highs")
    return None if r.status != 0 else float(-r.fun)

def critical_points(W, tol=1e-9):
    """Critical points of the distance function to the rows of W: c = c_A with nearest
    set exactly A and c in conv(W[A]). Returns list of (A, c, relint margin)."""
    n = len(W); out = []
    for k in range(1, n + 1):
        for A in combinations(range(n), k):
            A = list(A); V = W[A]
            c = circumcenter(V)
            s = W @ c
            if np.ptp(s[A]) > 1e-9: continue
            others = [j for j in range(n) if j not in A]
            if others and s[others].max() >= s[A].max() - tol: continue
            t = relint_margin(V, c) if k > 1 else 1.0
            if t is None or t < -tol: continue
            out.append((tuple(A), c, t))
    return out
