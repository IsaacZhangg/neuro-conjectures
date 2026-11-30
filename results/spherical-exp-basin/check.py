"""Checks for the spherical exponential memory basin boundary (target 33).

The proofs are in PROOF.md and do not depend on this script. It checks:
  1. Lemma 1: closed forms for s*, lambda_c and phi against brute-force
     maximization on a grid.
  2. Section 3.2: the ray map r -> s*(lambda r) from r = 1 converges to
     r_inf = 0 (lambda <= 1) or sqrt(1 - 1/lambda) (lambda > 1), and the
     closed form of e_inf = e_ray(r_inf).
  3. The scalar inequalities used: g(k) > |k| b for |k| < lambda_c,
     ghat(k) <= k^2/2, ghat'(k) = sigma(k) <= k, and positivity of the
     margin m0 of Proposition 5 on a grid of (alpha, lambda, u).
  4. alpha_1 (where lambda_c = 1) equals (1/2) log of the golden ratio, and
     the share of a grid of the retrieval regime covered by the theorems.
  5. Finite-N simulations (illustration only; the theorems are asymptotic):
     success rate against u around phi, the ray approximation of
     Proposition 5 for the first steps, and energy descent (Lemma 3).

Usage: python check.py [--quick]. Writes check-output.json (full run only).
"""
import json
import math
import sys

import numpy as np

QUICK = "--quick" in sys.argv
out = {"quick": QUICK}


def b_of(a):
    return math.sqrt(1 - math.exp(-2 * a))


def lam_c(a):
    return b_of(a) * math.exp(2 * a)


def h(s, a):
    return a + 0.5 * math.log1p(-s * s)


def s_star(lp, a):
    b = b_of(a)
    if lp >= lam_c(a):
        return b
    # (-1 + sqrt(1 + 4 lp^2)) / (2 lp), written stably (and = 0 at lp = 0)
    return 2 * lp / (1 + math.sqrt(1 + 4 * lp * lp))


def phi(a, lp):
    s = s_star(lp, a)
    return s + h(s, a) / lp


def g(k, a):
    s = s_star(abs(k), a)
    return abs(k) * s + h(s, a)


def e_ray(r, a, lam):
    return 0.5 * r * r - g(lam * r, a) / lam


def e_inf_closed(a, lam):
    if lam <= 1:
        return -a / lam
    return -0.5 + (1 - 2 * a + math.log(lam)) / (2 * lam)


def region(a, lam):
    """Return 'none', 'A' (only u > phi proved) or 'AB' (both sides)."""
    if phi(a, lam) >= 1:
        return "none"
    lc = lam_c(a)
    if lam < min(1.0, lc):
        return "AB"
    if 1 <= lam < lc and 1 + math.log(lam) < 2 * a:
        return "AB"
    return "A"


failures = []


def check(name, cond):
    if not cond:
        failures.append(name)


# 1. Lemma 1 against brute force.
worst = 0.0
grid_s = np.linspace(-1, 1, 400001)[1:-1]
for a in [0.05, 0.2, 0.4, 0.8]:
    b = b_of(a)
    mask = np.abs(grid_s) <= b
    for lp in [0.05, 0.3, 0.7, 1.0, 1.5, 3.0, 10.0]:
        vals = grid_s[mask] + (a + 0.5 * np.log1p(-grid_s[mask] ** 2)) / lp
        i = int(np.argmax(vals))
        worst = max(worst, abs(vals[i] - phi(a, lp)))
        check(f"argmax a={a} lp={lp}", abs(grid_s[mask][i] - s_star(lp, a)) < 1e-4)
out["lemma1_max_abs_error_phi"] = worst
check("lemma1 phi", worst < 2e-5)  # grid spacing 5e-6

# phi nonincreasing in lambda, and phi > b below lambda_c.
mono_ok = True
for a in [0.05, 0.2, 0.4, 0.8]:
    ls = np.exp(np.linspace(math.log(0.01), math.log(50), 2000))
    ph = [phi(a, l) for l in ls]
    mono_ok &= all(ph[i + 1] <= ph[i] + 1e-12 for i in range(len(ph) - 1))
    mono_ok &= all(ph[i] > b_of(a) for i, l in enumerate(ls) if l < lam_c(a) * 0.999)
out["phi_nonincreasing_and_above_b"] = bool(mono_ok)
check("phi monotone", mono_ok)

# 2. Ray map and e_inf.
ray = []
ray_ok = True
for a, lam in [(0.2, 0.6), (0.1, 0.25), (0.6, 1.5), (0.8, 1.2), (0.7, 3.0)]:
    if lam >= lam_c(a):
        continue
    r = 1.0
    for _ in range(20000):
        r = s_star(lam * r, a)
    target = 0.0 if lam <= 1 else math.sqrt(1 - 1 / lam)
    e_num = e_ray(r, a, lam)
    ok = abs(r - target) < 1e-3 and abs(e_num - e_inf_closed(a, lam)) < 1e-3
    ray_ok &= ok
    ray.append({"alpha": a, "lambda": lam, "r_inf_iterated": r, "r_inf_closed": target,
                "e_inf_iterated": e_num, "e_inf_closed": e_inf_closed(a, lam)})
out["ray_map"] = ray
check("ray map", ray_ok)

# 3. Scalar inequalities.
ineq_ok = True
for a in [0.05, 0.2, 0.4, 0.8]:
    b = b_of(a)
    for k in np.linspace(0, 0.999 * lam_c(a), 300):
        ineq_ok &= g(k, a) > abs(k) * b
for k in np.linspace(1e-4, 3, 3000):
    sig = 2 * k / (1 + math.sqrt(1 + 4 * k * k))
    ghat = k * sig + 0.5 * math.log1p(-sig * sig)
    ineq_ok &= sig <= k and ghat <= k * k / 2 + 1e-15
out["g_above_kb_and_ghat_bounds"] = bool(ineq_ok)
check("inequalities", ineq_ok)

margin_min = math.inf
for a in np.linspace(0.02, 1.0, 25):
    for lam in np.exp(np.linspace(math.log(0.02), math.log(0.999 * lam_c(a)), 25)):
        ph = phi(a, lam)
        for u in np.linspace(-0.99, ph - 0.01, 15):
            sig = min(1.0, a / (2 * lam))
            for r in np.linspace(-sig, 1, 60):
                margin_min = min(margin_min, g(lam * r, a) - lam * r * u)
out["margin_min_on_grid"] = margin_min
check("margin", margin_min > 0)

# 4. alpha_1 and coverage.
lo, hi = 0.01, 1.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if lam_c(mid) < 1 else (lo, mid)
alpha1 = (lo + hi) / 2
out["alpha_1"] = alpha1
out["half_log_golden_ratio"] = 0.5 * math.log((1 + math.sqrt(5)) / 2)
check("alpha_1", abs(alpha1 - out["half_log_golden_ratio"]) < 1e-9)

cov = {"A_only": 0, "both_sides": 0}
cond = 0
for a in np.linspace(0.01, 1.0, 100):
    for lam in np.exp(np.linspace(math.log(0.02), math.log(20), 400)):
        rg = region(a, lam)
        if rg == "AB":
            cov["both_sides"] += 1
        elif rg == "A":
            cov["A_only"] += 1
            cond += int(lam >= lam_c(a))
cov["A_only_condensed"] = cond
cov["A_only_window"] = cov["A_only"] - cond
cov["grid"] = "alpha in [0.01, 1] (100 values), lambda in [0.02, 20] log-spaced (400)"
out["coverage_of_retrieval_grid"] = cov


# 5. Simulations.
def simulate(N, a, lam, us, trials, seed, steps=400):
    rng = np.random.default_rng(seed)
    P = int(math.exp(a * N))
    X = rng.standard_normal((P, N))
    X *= math.sqrt(N) / np.linalg.norm(X, axis=1, keepdims=True)
    res = []
    descent_ok = True
    for u in us:
        idx = rng.integers(P, size=trials)
        xi = X[idx]
        v = rng.standard_normal((trials, N))
        v -= (np.sum(v * xi, axis=1, keepdims=True) / N) * xi
        v *= math.sqrt(N) / np.linalg.norm(v, axis=1, keepdims=True)
        x = u * xi + math.sqrt(1 - u * u) * v
        x0 = x.copy()
        prev_E = None
        ray_m = []
        for t in range(steps):
            z = lam * (x @ X.T)
            zmax = z.max(axis=1, keepdims=True)
            w = np.exp(z - zmax)
            sw = w.sum(axis=1, keepdims=True)
            E = 0.5 * np.sum(x * x, axis=1) - (np.log(sw[:, 0]) + zmax[:, 0]) / lam
            if prev_E is not None:
                descent_ok &= bool(np.all(E <= prev_E + 1e-7 * N))
            prev_E = E
            x = (w / sw) @ X
            if t < 3:
                ray_m.append(float(np.mean(np.sum(x * x0, axis=1) / N)))
        d = np.linalg.norm(x - xi, axis=1) / math.sqrt(N)
        res.append({"u": round(float(u), 4), "success_rate": float(np.mean(d < 0.2)),
                    "mean_final_norm": float(np.mean(np.linalg.norm(x, axis=1)) / math.sqrt(N)),
                    "mean_m_t_first_steps": ray_m})
    return P, res, descent_ok


sims = []
cases = [(0.2, 0.6), (0.2, 2.0)]
N = 36 if QUICK else 50
trials = 20 if QUICK else 200
for a, lam in cases:
    ph = phi(a, lam)
    us = [ph + d for d in (-0.15, -0.08, 0.08, 0.15) if -1 < ph + d < 1]
    P, res, dok = simulate(N, a, lam, us, trials, seed=1)
    rays = []
    r = 1.0
    for _ in range(3):
        r = s_star(lam * r, a)
        rays.append(r)
    sims.append({"alpha": a, "lambda": lam, "N": N, "P": P, "phi": ph,
                 "region": region(a, lam), "ray_r_t_first_steps": rays,
                 "energy_descent_holds": dok, "results": res})
    check(f"descent {a},{lam}", dok)
out["simulations"] = sims
out["failures"] = failures

print(json.dumps(out, indent=1))
if not QUICK:
    with open("check-output.json", "w") as f:
        json.dump(out, f, indent=1)
if failures:
    print("FAILED:", failures)
    sys.exit(1)
print("all checks passed")
