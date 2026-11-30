"""Numerical checks for the strict-saddle analysis of the equilibrated PC energy.

Every theorem here has a written proof in PROOF.md; these checks only test the
formulas and the counterexample numerically. Exit code 0 when every check
passes, 1 otherwise. The full run writes check-output.json next to this file;
quick mode writes nothing.

    python check.py           # full run
    python check.py --quick   # smoke test, under a minute
"""
import json, sys, time, platform, pathlib
import numpy as np
import jax, jax.numpy as jnp
from scipy.optimize import least_squares

jax.config.update("jax_enable_x64", True)
QUICK = "--quick" in sys.argv
SEED = 20261129
HERE = pathlib.Path(__file__).resolve().parent
START = time.time()
results = {}
ok_all = True


def record(name, ok, **info):
    global ok_all
    ok_all &= bool(ok)
    results[name] = {"pass": bool(ok), **info}
    print(("PASS " if ok else "FAIL ") + name, {k: v for k, v in info.items() if not isinstance(v, list)})


# ----------------------------------------------------------------------------
# Equilibrated energy, closed form (Innocenti et al. 2024, Eq. 5)
# F*(θ) = (1/2N) Σ_i r_iᵀ S⁻¹ r_i,  r_i = y_i − W_{L:1} x_i,
# S = I + Σ_{ℓ=2}^{L} W_{L:ℓ} W_{L:ℓ}ᵀ.
# ----------------------------------------------------------------------------
def shapes_of(widths):
    return [(widths[i + 1], widths[i]) for i in range(len(widths) - 1)]


def unpack(t, widths):
    Ws, k = [], 0
    for a, b in shapes_of(widths):
        Ws.append(t[k:k + a * b].reshape(a, b)); k += a * b
    return Ws


def pack(Ws):
    return jnp.concatenate([W.reshape(-1) for W in Ws])


def parts(Ws):
    P = Ws[0]
    for W in Ws[1:]:
        P = W @ P
    dy = Ws[-1].shape[0]
    S, Q = jnp.eye(dy), jnp.eye(dy)
    for l in range(len(Ws) - 1, 0, -1):
        Q = Q @ Ws[l]          # Q = W_{L:l+1} (1-based l+1)
        S = S + Q @ Q.T
    return P, S


def energy_closed(t, widths, X, Y):
    Ws = unpack(t, widths)
    P, S = parts(Ws)
    R = Y - P @ X
    return 0.5 * jnp.trace(jnp.linalg.solve(S, R @ R.T)) / X.shape[1]


def energy_raw_min(Ws, X, Y):
    """Minimise the raw PC energy (1/2N) Σ_i Σ_ℓ ||z_ℓ − W_ℓ z_{ℓ−1}||² over the
    hidden activities exactly (it is a convex quadratic), with z_0 = x, z_L = y."""
    Ws = [np.asarray(W) for W in Ws]
    L = len(Ws); N = X.shape[1]
    hid = [W.shape[0] for W in Ws[:-1]]
    n = sum(hid); off = np.cumsum([0] + hid)
    total = 0.0
    for i in range(N):
        # energy = ½||A z − b||² with z = (z_1..z_{L−1})
        rows = []; rhs = []
        for l in range(L):
            out = Ws[l].shape[0]
            Arow = np.zeros((out, n)); b = np.zeros(out)
            if l < L - 1:
                Arow[:, off[l]:off[l + 1]] = np.eye(out)
            else:
                b -= Y[:, i]   # residual −W_L z_{L−1} + y
            if l > 0:
                Arow[:, off[l - 1]:off[l]] -= Ws[l]
            else:
                b += Ws[0] @ X[:, i]
            rows.append(Arow); rhs.append(b)
        A = np.vstack(rows); b = np.concatenate(rhs)
        z, *_ = np.linalg.lstsq(A, b, rcond=None)
        total += 0.5 * np.sum((A @ z - b) ** 2)
    return total / N


def tools(widths, X, Y):
    f = lambda t: energy_closed(t, widths, X, Y)
    return jax.jit(f), jax.jit(jax.grad(f)), jax.jit(jax.hessian(f))


# ----------------------------------------------------------------------------
# 1. Theorem 1 (closed form) against the raw energy minimised over activities
# ----------------------------------------------------------------------------
rng = np.random.default_rng(SEED)
errs = []
for widths in ([1, 1, 1], [2, 3, 2], [3, 2, 2, 3], [2, 3, 1, 2, 2]):
    X = rng.standard_normal((widths[0], 7)); Y = rng.standard_normal((widths[-1], 7))
    for _ in range(3):
        Ws = [rng.standard_normal(s) for s in shapes_of(widths)]
        errs.append(abs(float(energy_closed(pack([jnp.array(W) for W in Ws]), widths, X, Y)) - energy_raw_min(Ws, X, Y)))
record("closed_form_matches_raw_energy", max(errs) < 1e-10, max_abs_error=max(errs))

# ----------------------------------------------------------------------------
# 2. Counterexample (Theorem 3): 1-1-1 network, data x = (1, −1), y = (1, 1)
#    F*(w1, w2) = (1 + w1² w2²) / (2 (1 + w2²)); point p0 = (1, 0).
# ----------------------------------------------------------------------------
w = [1, 1, 1]
X0 = np.array([[1.0, -1.0]]); Y0 = np.array([[1.0, 1.0]])
f0, g0, h0 = tools(w, X0, Y0)
p0 = jnp.array([1.0, 0.0])
Fp0 = float(f0(p0)); grad0 = np.array(g0(p0)); hess0 = np.array(h0(p0))
formula_err = max(abs(float(f0(jnp.array([a, b]))) - (1 + a * a * b * b) / (2 * (1 + b * b)))
                  for a in np.linspace(-2, 2, 9) for b in np.linspace(-2, 2, 9))
lower = []; higher = []
for e in [1e-1, 1e-2, 1e-3, 1e-4]:
    lower.append(float(f0(p0 + jnp.array([-e, e]))) - 0.5)
    higher.append(float(f0(p0 + jnp.array([e, e]))) - 0.5)
third = jax.jacfwd(jax.hessian(lambda t: energy_closed(t, w, X0, Y0)))(p0)
d3 = float(third[0, 1, 1])  # ∂³F/∂w1∂w2² at p0, expected 2·w1 = 2 → mixed term 1 in Taylor
ok = (abs(Fp0 - 0.5) < 1e-15 and np.abs(grad0).max() < 1e-15 and np.abs(hess0).max() < 1e-15
      and formula_err < 1e-14 and all(v < 0 for v in lower) and all(v > 0 for v in higher)
      and abs(d3 - 2.0) < 1e-12
      and abs(energy_raw_min([np.array([[1.0]]), np.array([[0.0]])], X0, Y0) - 0.5) < 1e-14)
record("counterexample_1_1_1", ok, F=Fp0, grad_max=float(np.abs(grad0).max()),
       hessian_max=float(np.abs(hess0).max()), third_derivative_w1_w2_w2=d3,
       F_minus_half_at_lower_points=lower, F_minus_half_at_higher_points=higher,
       closed_form_vs_formula_error=formula_err)

# ----------------------------------------------------------------------------
# 3. Theorem 4: non-strict saddles for any depth and width profile allowed,
#    data with Σ_xy = 0. Construction from PROOF.md §4.
# ----------------------------------------------------------------------------
def sxy_zero_data(dx, dy, N, rng):
    X = rng.standard_normal((dx, N))
    Y = rng.standard_normal((dy, N))
    Px = X.T @ np.linalg.solve(X @ X.T, X)
    Y = Y - Y @ Px                     # rows of Y orthogonal to rows of X → X Yᵀ = 0
    return X, Y


def nonstrict_point(widths, X, Y, rng):
    Ws = [rng.standard_normal(s) for s in shapes_of(widths)]
    L = len(Ws); N = X.shape[1]
    Sxx = X @ X.T / N; Syy = Y @ Y.T / N
    lam = np.linalg.eigvalsh(Syy).max()
    # A = I + Σ_{ℓ=2}^{L-1} W_{L-1:ℓ} W_{L-1:ℓ}ᵀ  (does not involve W_1, W_L)
    n = widths[-2]; A = np.eye(n); Q = np.eye(n)
    for l in range(L - 2, 0, -1):
        Q = Q @ Ws[l]; A = A + Q @ Q.T
    # want W' = W_{L-1:1} with W' Σxx W'ᵀ = λ A: W' = (λA)^{1/2} V Σxx^{-1/2}
    ev, U = np.linalg.eigh(lam * A); rootA = U @ np.diag(np.sqrt(ev)) @ U.T
    es, Us = np.linalg.eigh(Sxx); isq = Us @ np.diag(es ** -0.5) @ Us.T
    V = np.linalg.qr(rng.standard_normal((widths[0], n)))[0].T
    Wp = rootA @ V @ isq
    M2 = np.eye(n)
    for l in range(L - 2, 0, -1):
        M2 = M2 @ Ws[l]                # W_{L-1:2}
    Ws[0] = np.linalg.pinv(M2) @ Wp     # exact when W_{L-1:2} has full row rank
    Ws[-1] = np.zeros_like(Ws[-1])
    assert np.allclose(M2 @ Ws[0], Wp)
    return Ws


nonstrict = []
for widths in ([1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1, 1, 1], [3, 2, 2], [3, 2, 2, 2], [4, 3, 2, 3], [2, 2, 2, 2, 1]):
    X, Y = sxy_zero_data(widths[0], widths[-1], 9, rng)
    Ws = nonstrict_point(widths, X, Y, rng)
    t0 = pack([jnp.array(W) for W in Ws])
    f, g, h = tools(widths, X, Y)
    F0 = float(f(t0)); gmax = float(jnp.abs(g(t0)).max())
    eig = np.linalg.eigvalsh(np.array(h(t0)))
    # descent: shrink W_1 by (1 − s), then put a small last layer along u hᵀ
    Syy = Y @ Y.T / X.shape[1]; u = np.linalg.eigh(Syy)[1][:, -1]
    drops = []; rises = []
    for s in [1e-2, 1e-3]:
        Wd = [W.copy() for W in Ws]; Wd[0] = (1 - s) * Wd[0]
        Wr = [W.copy() for W in Ws]; Wr[0] = (1 + s) * Wr[0]
        n = widths[-2]
        # best h for the descent: bottom eigenvector of B_s − λA
        best_d, best_r = None, None
        for hv in np.eye(n):
            Wd[-1] = s * np.outer(u, hv); Wr[-1] = s * np.outer(u, hv)
            fd = float(f(pack([jnp.array(W) for W in Wd]))) - F0
            fr = float(f(pack([jnp.array(W) for W in Wr]))) - F0
            best_d = fd if best_d is None else min(best_d, fd)
            best_r = fr if best_r is None else max(best_r, fr)
        drops.append(best_d); rises.append(best_r)
    ok = gmax < 1e-10 and eig.min() > -1e-9 and all(d < 0 for d in drops) and all(r > 0 for r in rises)
    nonstrict.append({"widths": widths, "grad_max": gmax, "hessian_min_eig": float(eig.min()),
                      "hessian_max_eig": float(eig.max()), "lower_values": drops, "higher_values": rises, "pass": bool(ok)})
record("nonstrict_saddles_sxy_zero", all(r["pass"] for r in nonstrict), cases=nonstrict)

# ----------------------------------------------------------------------------
# 4. Critical-point search on noisy and realizable data. Checks Lemma 1
#    (residual ⟂ range W_L), Theorem 2 (noisy data: W_L = 0 at every bounded
#    critical point, all strict) and Proposition 5's curvature formula.
# ----------------------------------------------------------------------------
def search(widths, X, Y, starts, rng):
    f, g, h = tools(widths, X, Y)
    p = sum(a * b for a, b in shapes_of(widths))
    out = []
    for _ in range(starts):
        t0 = 10 ** rng.uniform(-2, 0.5) * rng.standard_normal(p)
        if rng.random() < 0.5:
            t0 = t0 * (rng.random(p) < 0.5)
        r = least_squares(lambda t: np.array(g(t)), t0, jac=lambda t: np.array(h(t)),
                          xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400 if QUICK else 2000)
        t = r.x
        if np.linalg.norm(np.array(g(t))) > 1e-9 or np.linalg.norm(t) > 50:
            continue
        out.append((t, float(f(t)), float(np.linalg.eigvalsh(np.array(h(t))).min())))
    return out, f


def lemma1_residual(t, widths, X, Y):
    Ws = unpack(jnp.array(t), widths); P, S = parts(Ws)
    R = np.array(Y - P @ X); M = R @ R.T / X.shape[1]
    WL = np.array(Ws[-1])
    return float(np.abs(M @ np.linalg.solve(np.array(S), WL)).max())


starts = 15 if QUICK else 120
archs = [[2, 1, 2], [2, 2, 2, 2], [3, 2, 2, 3]] if QUICK else [[1, 1, 1, 1], [2, 1, 2], [3, 2, 3], [2, 2, 2, 2], [3, 2, 2, 3], [2, 3, 2, 3, 2], [3, 1, 2, 3]]
noisy, realiz = [], []
for widths in archs:
    for kind, noise in (("noisy", 0.5), ("realizable", 0.0)):
        X = rng.standard_normal((widths[0], 20))
        Y = rng.standard_normal((widths[-1], widths[0])) @ X + noise * rng.standard_normal((widths[-1], 20))
        pts, f = search(widths, X, Y, starts, rng)
        Fmin = min([v for _, v, _ in pts], default=np.nan)
        L1 = max([lemma1_residual(t, widths, X, Y) for t, _, _ in pts], default=0.0)
        WLmax = max([float(np.abs(unpack(jnp.array(t), widths)[-1]).max()) for t, _, _ in pts], default=0.0)
        n_crit = len(pts)
        # a critical point at the lowest value with PSD Hessian is a minimum; any other with PSD Hessian is suspicious
        sus = [(v, lm) for _, v, lm in pts if lm > -1e-7 and v > Fmin + 1e-7]
        rec = {"widths": widths, "critical_points": n_crit, "values": sorted(set(round(v, 6) for _, v, _ in pts)),
               "lemma1_max_|M S^-1 W_L|": L1, "max_|W_L|": WLmax, "nonstrict_suspects": sus}
        (noisy if kind == "noisy" else realiz).append(rec)
ok_noisy = all(r["lemma1_max_|M S^-1 W_L|"] < 1e-6 and r["max_|W_L|"] < 1e-6 and not r["nonstrict_suspects"]
               and r["critical_points"] > 0 for r in noisy)
record("noisy_data_all_critical_points_W_L_zero_and_strict", ok_noisy, cases=noisy)
ok_real = all(r["lemma1_max_|M S^-1 W_L|"] < 1e-6 and not r["nonstrict_suspects"] and r["critical_points"] > 0 for r in realiz)
record("realizable_data_lemma1_and_no_nonstrict_found", ok_real, cases=realiz)

# Proposition 5 curvature formula F2(h) = ½[hᵀΓΣxxΓᵀh − μ hᵀ(A'⁻¹ + W_LᵀW_L)⁻¹h]
# against the autodiff second directional derivative along W_L → W_L + δ u hᵀ.
errs = []
for widths in ([2, 1, 2], [3, 2, 3], [3, 2, 2, 3]):
    X = rng.standard_normal((widths[0], 20)); Y = rng.standard_normal((widths[-1], widths[0])) @ X
    pts, f = search(widths, X, Y, 10 if QUICK else 40, rng)
    for t, v, _ in pts[:8]:
        Ws = [np.array(W) for W in unpack(jnp.array(t), widths)]
        P, S = map(np.array, parts([jnp.array(W) for W in Ws]))
        N = X.shape[1]; R = Y - P @ X; M = R @ R.T / N
        mu, U = np.linalg.eigh(M)
        if mu[-1] < 1e-8:
            continue
        u = U[:, -1]; mu = mu[-1]
        G = np.eye(widths[-2]) if len(Ws) == 1 else Ws[0]
        for W in Ws[1:-1]:
            G = W @ G
        n = widths[-2]; Ap = np.eye(n); Q = np.eye(n)
        for l in range(len(Ws) - 2, 0, -1):
            Q = Q @ Ws[l]; Ap = Ap + Q @ Q.T
        WL = Ws[-1]; Sxx = X @ X.T / N
        for _ in range(3):
            hv = rng.standard_normal(n)
            pred = 0.5 * (hv @ G @ Sxx @ G.T @ hv - mu * hv @ np.linalg.solve(np.linalg.inv(Ap) + WL.T @ WL, hv))
            dirn = [np.zeros_like(W) for W in Ws]; dirn[-1] = np.outer(u, hv)
            dv = pack([jnp.array(D) for D in dirn])
            num = 0.5 * float(dv @ (jax.hessian(f)(jnp.array(t)) @ dv))
            errs.append(abs(pred - num))
record("prop5_second_derivative_formula", len(errs) > 0 and max(errs) < 1e-8, n_tests=len(errs),
       max_abs_error=max(errs) if errs else None)

out = {"pass": ok_all, "quick": QUICK, "seed": SEED, "checks": results,
       "versions": {"python": platform.python_version(), "numpy": np.__version__, "jax": jax.__version__,
                    "scipy": __import__("scipy").__version__}}
out["runtime_seconds"] = round(time.time() - START, 1)
if not QUICK:
    (HERE / "check-output.json").write_text(json.dumps(out, indent=1, default=float))
print("ALL PASS" if ok_all else "SOME CHECKS FAILED")
sys.exit(0 if ok_all else 1)
