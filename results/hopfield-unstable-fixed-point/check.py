"""Numerical checks for target 36 (uniqueness of Beise's unstable fixed point).

Checks every statement of PROOF.md on random configurations, several seeds each:

  S1  Lemma 2: if every facet of a simplex P is separated, its circumcenter c_J
      lies in relint P (random simplices, no violation); and a tetrahedron with
      c_J in int P whose facets are NOT separated (Beise's hypothesis is
      strictly stronger than what the theorem needs).
  S2  Theorem 1 and 2: for admissible configurations (J and every facet
      separated, checked on a grid), an exhaustive grid-started Newton search
      in the prism P_eta + eps C finds exactly one fixed point for large beta;
      beta*(x - c_J) tends to u*, the off-plane part is exponentially small, and
      Df has exactly dim P eigenvalues above 1.
  S3  Theorem 1(c): J separated, c_J outside P (obtuse triangle): no fixed point
      in any prism for large beta.
  S4  Theorem 3: on the circle (d = 2) the fixed points of f_beta are in
      bijection with the critical points of the distance function (2n + 1 of
      them), found by Newton from a full grid of the disc at spacing 0.3/beta;
      on the sphere (d = 3) the same count with local and random starts.

    python check.py --quick      (a few seeds, smaller beta)
    python check.py              (full run, writes check-output.json)
"""
from __future__ import annotations

import json
import sys

import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp

from fplib import (bary, circumcenter, critical_points, dedupe, facets_of_simplex,
                   newton_batch, sep_margin, softmax_rows)

QUICK = "--quick" in sys.argv


def unit(v):
    return v / np.linalg.norm(v)


def cap_simplex(rng, d, k, cap, jitter):
    """k unit vectors near a regular (k-1)-simplex inscribed in a cap around e0."""
    e0 = np.zeros(d); e0[0] = 1.0
    # regular simplex in span(e1..e_{k-1}) centred at 0, radius 1
    S = np.eye(k) - 1.0 / k
    U, s, Vt = np.linalg.svd(S)
    reg = U[:, : k - 1] * s[: k - 1]
    reg /= np.linalg.norm(reg, axis=1, keepdims=True)
    B = np.linalg.qr(rng.normal(size=(d - 1, d - 1)))[0][:, : k - 1]
    out = []
    for r in reg:
        t = np.zeros(d); t[1:] = B @ r
        t[1:] += jitter * rng.normal(size=d - 1)
        t = unit(t - t[0] * e0)
        out.append(np.cos(cap) * e0 + np.sin(cap) * t)
    return np.array(out)


def far_patterns(rng, d, m, min_angle):
    out = []
    while len(out) < m:
        v = unit(rng.normal(size=d))
        if v[0] < np.cos(min_angle):
            out.append(v)
    return np.array(out).reshape(m, d)


def lbasis(V):
    Q, _ = np.linalg.qr((V[1:] - V[0]).T)
    return Q


def u_star(V, c, Q):
    """Minimiser of Phi(u) = log sum_j exp(<v_j, u>) on L (coordinates in Q)."""
    A = (V - c) @ Q
    r = minimize(lambda u: logsumexp(A @ u), np.zeros(Q.shape[1]),
                 jac=lambda u: A.T @ softmax_rows((A @ u)[None])[0], method="BFGS",
                 options={"gtol": 1e-12})
    return Q @ r.x


def prism_fixed_points(W, J, beta, eta, eps, h_factor=0.3, orth_offsets=(0.0,)):
    """All fixed points found in P_eta + eps*C by Newton from a grid of spacing
    h_factor/beta over P (plus off-plane offsets)."""
    V = W[J]; k = len(J); d = W.shape[1]
    c = circumcenter(V); Q = lbasis(V)
    Nperp = np.linalg.svd(np.eye(d) - Q @ Q.T)[0][:, : d - Q.shape[1]]
    Y = (V - c) @ Q
    lo, hi = Y.min(0), Y.max(0)
    h = h_factor / beta
    axes = [np.arange(lo[i], hi[i] + h, h) for i in range(Q.shape[1])]
    G = np.array(np.meshgrid(*axes)).reshape(Q.shape[1], -1).T
    X0 = c + G @ Q.T
    X0 = X0[(bary(V, X0) >= -1e-9).all(1)]
    starts = [X0 + off * Nperp[:, 0] for off in orth_offsets]
    X0 = np.vstack(starts)
    X, res = newton_batch(W, beta, X0)
    R = dedupe(X[res < 1e-11])
    bP = V.mean(0)
    Vs = bP + eta * (V - bP)
    lam = bary(Vs, R) if len(R) else np.zeros((0, k))
    orth = np.abs((R - c) @ Nperp).sum(1) if len(R) else np.zeros(0)
    inside = (lam >= 0).all(1) & (orth <= eps) if len(R) else np.zeros(0, bool)
    return R[inside], len(X0), len(R)


def jac_eigs(W, beta, x):
    p = softmax_rows(beta * (W @ x)[None])[0]
    m = W.T @ p
    S = (W.T * p) @ W - np.outer(m, m)
    return np.linalg.eigvalsh(beta * S)


def eta_c(V, c):
    """Smallest eta with c in P_eta (P a simplex)."""
    bP = V.mean(0)
    lam_b = np.full(len(V), 1.0 / len(V))
    lam_c = bary(V, c[None])[0]
    # c = b + eta * sum_j mu_j (w_j - b) with mu in simplex: mu = lam_b + (lam_c - lam_b)/eta >= 0
    t = [(lam_b[j] - lam_c[j]) / lam_b[j] for j in range(len(V))]
    return max(0.0, max(t))


def s1(out):
    rng = np.random.default_rng(101)
    trials = 300 if QUICK else 2000
    sep_all = viol = 0
    for _ in range(trials):
        d = int(rng.integers(3, 6)); k = int(rng.integers(3, min(d, 4) + 1))
        W = np.array([unit(rng.normal(size=d)) for _ in range(k)])
        J = list(range(k))
        facets_ok = all(sep_margin(W, list(F), N=24) > 1e-9 for F in facets_of_simplex(J))
        if not facets_ok:
            continue
        sep_all += 1
        c = circumcenter(W)
        if bary(W, c[None])[0].min() <= 0:
            viol += 1
    # explicit tetrahedron (exact rationals): J = all four patterns, c_J = 0 in int P, but the
    # facet {w1, w2, w4} is not separated: at y = (w1 + w2)/2, w3 is strictly nearer than w1, w2, w4.
    W = np.array([[4, 0, 3], [-4, 0, 3], [0, 3, 4], [0, -1.4, -4.8]]) / 5.0
    lam0 = bary(W, np.zeros((1, 3)))[0]
    y = (W[0] + W[1]) / 2
    d2 = ((W - y) ** 2).sum(1)
    worst = float(np.max(W[[0, 1, 3]] @ y) - W[2] @ y)
    out["S1"] = {"random_simplices_with_separated_facets": sep_all,
                 "circumcenter_outside_relint": viol,
                 "tetrahedron": W.round(6).tolist(),
                 "tetrahedron_barycentric_of_circumcenter": lam0.round(6).tolist(),
                 "tetrahedron_witness_sq_distances": d2.round(6).tolist(),
                 "tetrahedron_facet_124_margin_at_witness": round(worst, 6)}
    print(f"S1 Lemma 2: {sep_all} random simplices with separated facets, {viol} with c_J outside relint P")
    print(f"S1 tetrahedron: barycentric coords of c_J = {lam0.round(4)}, facet {{1,2,4}} margin at (w1+w2)/2 = {worst:.4f} (< 0: not separated)")
    assert viol == 0 and lam0.min() > 0 and worst < 0


def admissible_config(rng, d, k, n):
    for _ in range(200):
        V = cap_simplex(rng, d, k, cap=0.45, jitter=0.25)
        O = far_patterns(rng, d, n - k, 1.1)
        W = np.vstack([V, O]); J = list(range(k))
        mJ = sep_margin(W, J, N=30)
        mF = min(sep_margin(W, list(F), N=30) for F in facets_of_simplex(J))
        if mJ > 0.02 and mF > 0.02:
            return W, J, mJ, mF
    raise RuntimeError("no admissible configuration")


def s2(out):
    seeds = range(3) if QUICK else range(10)
    betas = [40, 80] if QUICK else [40, 80, 160, 320]
    rows = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        d = 3 if seed % 2 == 0 else 4
        W, J, mJ, mF = admissible_config(rng, d, 3, 7)
        V = W[J]; c = circumcenter(V); Q = lbasis(V)
        ec = eta_c(V, c); eta = (1 + ec) / 2; eps = 0.05
        us = u_star(V, c, Q)
        for beta in betas:
            R, nstart, nroot = prism_fixed_points(W, J, beta, eta, eps, orth_offsets=(0.0, 0.03, -0.03))
            row = {"seed": seed, "d": d, "beta": beta, "eta": round(eta, 4), "eps": eps,
                   "margin_J": round(mJ, 4), "margin_facets": round(mF, 4),
                   "starts": nstart, "distinct_fixed_points_found": nroot,
                   "fixed_points_in_prism": len(R)}
            if len(R) == 1:
                x = R[0]
                ev = jac_eigs(W, beta, x)
                row.update({
                    "beta_dev_from_ustar": float(np.linalg.norm(beta * (x - c) - us)),
                    "offplane_norm": float(np.linalg.norm((np.eye(d) - Q @ Q.T) @ (x - c))),
                    "eigs_above_1": int((ev > 1).sum()),
                    "largest_small_eig": float(np.sort(ev)[d - 3]) if d > 2 else 0.0})
            rows.append(row)
            print("S2", {k: row[k] for k in ("seed", "d", "beta", "fixed_points_in_prism")},
                  {k: (round(row[k], 6) if isinstance(row[k], float) else row[k])
                   for k in ("beta_dev_from_ustar", "offplane_norm", "eigs_above_1") if k in row})
    out["S2"] = rows
    top = [r for r in rows if r["beta"] == betas[-1]]
    assert all(r["fixed_points_in_prism"] == 1 for r in top)
    assert all(r["eigs_above_1"] == 2 for r in top)


def s3(out):
    rows = []
    for seed in (range(2) if QUICK else range(5)):
        rng = np.random.default_rng(1000 + seed)
        d = 3
        # obtuse triangle on a cap: two points far apart, one between them pulled off the arc
        e0 = np.array([1.0, 0, 0])
        a = 0.5 + 0.1 * rng.uniform()
        V = np.array([unit(np.cos(a) * e0 + np.sin(a) * np.array([0, 1, 0])),
                      unit(np.cos(a) * e0 - np.sin(a) * np.array([0, 1, 0])),
                      unit(np.cos(0.12) * e0 + np.sin(0.12) * unit(np.array([0, 0.2 * rng.uniform(-1, 1), 1])))])
        O = far_patterns(rng, d, 4, 1.4)
        W = np.vstack([V, O]); J = [0, 1, 2]
        c = circumcenter(V)
        lam = bary(V, c[None])[0]
        mJ = sep_margin(W, J, N=30)
        for eta in (0.5, 0.9, 0.99):
            for beta in ([80] if QUICK else [80, 160]):
                R, nstart, nroot = prism_fixed_points(W, J, beta, eta, 0.05)
                rows.append({"seed": seed, "eta": eta, "beta": beta, "margin_J": round(mJ, 4),
                             "min_barycentric_of_c": round(float(lam.min()), 4),
                             "fixed_points_in_prism": len(R), "starts": nstart})
        print(f"S3 seed {seed}: margin_J {mJ:.3f}, min bary(c_J) {lam.min():.3f}, "
              f"prism counts {[r['fixed_points_in_prism'] for r in rows if r['seed'] == seed]}")
        assert mJ > 0 and lam.min() < 0
    out["S3"] = rows
    assert all(r["fixed_points_in_prism"] == 0 for r in rows)


def cp_conditioning(W, cps):
    """Smallest relint margin and smallest gap to the next-nearest pattern over all critical points."""
    gaps = []
    for A, c, t in cps:
        sc = W @ c
        o = [j for j in range(len(W)) if j not in A]
        gaps.append(sc[list(A)].max() - sc[o].max() if o else 1.0)
    return min(t for _, _, t in cps), min(gaps)


def index_ok(W, beta, R, cps):
    ok = []
    for x in R:
        i = int(np.argmin([np.linalg.norm(x - c) for _, c, _ in cps]))
        A = list(cps[i][0])
        dim = int(np.linalg.matrix_rank(W[A][1:] - W[A][0])) if len(A) > 1 else 0
        ok.append(int((jac_eigs(W, beta, x) > 1).sum()) == dim)
    return bool(all(ok))


def euler(W, cps):
    """Signed count of critical points by face dimension; Morse theory on R^d gives 1."""
    tot = 0
    for A, _, _ in cps:
        A = list(A)
        dim = int(np.linalg.matrix_rank(W[A][1:] - W[A][0])) if len(A) > 1 else 0
        tot += (-1) ** dim
    return tot


def s4(out):
    rows = []
    # circle, full grid of the unit disc
    for seed in (range(2) if QUICK else range(6)):
        rng = np.random.default_rng(2000 + seed)
        n = int(rng.integers(4, 8))
        while True:
            th = np.sort(rng.uniform(0, 2 * np.pi, n))
            gaps = np.diff(np.r_[th, th[0] + 2 * np.pi])
            if gaps.max() < np.pi - 0.3 and gaps.min() > 0.35:
                break
        W = np.c_[np.cos(th), np.sin(th)]
        cps = critical_points(W)
        nondeg = all(t > 1e-6 for _, _, t in cps)
        beta = 60 if QUICK else 120
        h = 0.3 / beta
        g = np.arange(-1, 1 + h, h)
        G = np.array(np.meshgrid(g, g)).reshape(2, -1).T
        G = G[np.linalg.norm(G, axis=1) <= 1]
        X, res = newton_batch(W, beta, G)
        R = dedupe(X[res < 1e-11])
        matched = sorted(int(np.argmin([np.linalg.norm(x - c) for _, c, _ in cps])) for x in R)
        idx_ok = index_ok(W, beta, R, cps)
        tmin, gmin = cp_conditioning(W, cps)
        rows.append({"d": 2, "seed": seed, "n": n, "beta": beta, "starts": len(G),
                     "critical_points": len(cps), "euler_sum": euler(W, cps), "nondegenerate": nondeg,
                     "min_relint_margin": round(tmin, 4), "min_gap": round(float(gmin), 4), "fixed_points": len(R),
                     "bijective": matched == list(range(len(cps))), "index_matches": idx_ok})
        print("S4", rows[-1])
    # sphere: local fine grids around critical points plus random global starts
    for seed in (range(1) if QUICK else range(4)):
        rng = np.random.default_rng(3000 + seed)
        n = 5
        while True:
            W = np.array([unit(rng.normal(size=3)) for _ in range(n)])
            Gm = W @ W.T - 2 * np.eye(n)
            if Gm.max() < np.cos(0.5):
                cps = critical_points(W)
                tmin, gmin = cp_conditioning(W, cps)
                if tmin > 0.1 and gmin > 0.1:
                    break
        nondeg = all(t > 1e-6 for _, _, t in cps)
        beta = 60 if QUICK else 120
        starts = [rng.uniform(-1, 1, size=(100000 if QUICK else 400000, 3))]
        h = 0.5 / beta
        for _, c, _ in cps:
            g = np.arange(-8 / beta, 8 / beta + h, h)
            G = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T
            starts.append(c + G)
        X0 = np.vstack(starts)
        X, res = newton_batch(W, beta, X0)
        R = dedupe(X[res < 1e-11])
        matched = sorted(int(np.argmin([np.linalg.norm(x - c) for _, c, _ in cps])) for x in R)
        idx_ok = index_ok(W, beta, R, cps)
        rows.append({"d": 3, "seed": seed, "n": n, "beta": beta, "starts": len(X0),
                     "critical_points": len(cps), "euler_sum": euler(W, cps), "nondegenerate": nondeg,
                     "min_relint_margin": round(tmin, 4), "min_gap": round(float(gmin), 4), "fixed_points": len(R),
                     "bijective": matched == list(range(len(cps))), "index_matches": idx_ok})
        print("S4", rows[-1])
    out["S4"] = rows
    assert all(r["bijective"] and r["index_matches"] for r in rows if r["nondegenerate"])
    assert all(r["euler_sum"] == 1 for r in rows if r["nondegenerate"])


def main():
    out = {"quick": QUICK}
    s1(out); s2(out); s3(out); s4(out)
    if not QUICK:
        with open("check-output.json", "w") as fh:
            json.dump(out, fh, indent=1)
    print("all checks passed")


if __name__ == "__main__":
    main()
