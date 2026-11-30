"""Checks for target 35 (Angel-Bubeck-Peres-Wei Conjecture 1.7).

Part A runs the explicit construction of Theorem 1 (PROOF.md) with sampled
noise and checks that every one of its flips strictly lowers the energy
E(s) = sum_{i<j} X_ij s_i s_j, i.e. strictly raises the X-weighted cut.
It uses the theorem's own parameters (s from the Hoeffding radius Lambda), so
it checks the stated path, not a tuned one.

Part B (numerical evidence only, not used in the proof): reluctant descent
(always flip the improving vertex with the smallest gain) on K_n with i.i.d.
Uniform[-1,1] weights, the phi = 1/2 case that Theorem 1 does not cover.

Usage: python check.py [--quick]   (writes check-output[-quick].json)
"""
import json
import math
import sys
import time

import numpy as np


def params(n, phi, practical=False):
    w = 1.0 / (2.0 * phi)
    beta = 1.0 - w
    omega = beta / 2.0
    f = b = n // 3
    a_tot = n - 2 * (n // 3)
    lam = w * math.sqrt(6.0 * n * math.log(n))
    if practical:
        # smaller block size, not covered by the union bound; every flip is still checked
        lam = 5.0 * w * math.sqrt(n)
    s = int(math.floor(lam / omega)) + 1
    m = 2 * (a_tot // (2 * s))
    return dict(w=w, beta=beta, omega=omega, f=f, b=b, a_tot=a_tot, lam=lam, s=s, m=m)


def construction(n, phi, seed, practical=False):
    p = params(n, phi, practical)
    w, beta, omega, f, b, s, m = (p[k] for k in ("w", "beta", "omega", "f", "b", "s", "m"))
    assert m >= 2, "n too small for the construction"
    if not practical:
        # conditions (1) and the mean constraint of PROOF.md, Section 1
        assert beta * f - omega * b > p["lam"], "condition (1) fails"
        assert omega * s <= beta * f
        assert p["lam"] >= omega
    # vertex layout: F = [0,f), B = [f, f+b), A_i = blocks after that, R = rest
    F = np.arange(0, f)
    B = np.arange(f, f + b)
    A = [np.arange(f + b + i * s, f + b + (i + 1) * s) for i in range(m)]
    rng = np.random.default_rng(seed)
    xi = np.triu(rng.uniform(-w, w, size=(n, n)), 1)
    xi = xi + xi.T
    X = xi.copy()

    def add_mean(I, J, v):
        X[np.ix_(I, J)] += v
        X[np.ix_(J, I)] += v

    for i, Ai in enumerate(A, start=1):
        add_mean(F, Ai, beta)
        add_mean(Ai, B, omega * (-1) ** i)
    add_mean(F, B, -omega * s / f)
    assert np.all(np.abs(X) <= 1.0 + 1e-12)
    sigma = np.ones(n)
    steps = 0
    min_gain = math.inf
    max_noise = 0.0

    def flip_block(idx):
        nonlocal steps, min_gain, max_noise
        # sequential flips in the given order; field of the k-th vertex sees
        # the first k-1 already flipped
        Xb = X[np.ix_(idx, idx)]
        h0 = X[idx] @ sigma  # fields before the block starts
        corr = np.tril(Xb, -1) @ sigma[idx]  # contribution of earlier block members
        h = h0 - 2.0 * corr  # earlier members flipped sign
        gains = 2.0 * sigma[idx] * h  # E decreases by this amount
        noise_mat = xi[idx]
        nh0 = noise_mat @ sigma - 2.0 * (np.tril(xi[np.ix_(idx, idx)], -1) @ sigma[idx])
        max_noise = max(max_noise, float(np.max(np.abs(nh0))))
        min_gain = min(min_gain, float(gains.min()))
        if gains.min() <= 0:
            raise AssertionError("non-improving flip")
        sigma[idx] *= -1
        steps += len(idx)

    E0 = 0.5 * sigma @ X @ sigma
    for Ai in A:
        flip_block(Ai)
        flip_block(B)
    E1 = 0.5 * sigma @ X @ sigma
    return dict(n=n, phi=phi, seed=seed, block_size="practical 5w*sqrt(n)/omega" if practical else "theorem", s=s, m=m, lambda_used=round(p["lam"], 3),
                theorem_bound=(None if practical else round((2 * phi - 1) / (72 * math.sqrt(6)) * n ** 1.5 / math.sqrt(math.log(n)), 1)),
                steps=steps, steps_over_n=round(steps / n, 3),
                steps_over_n15_sqrtlog=round(steps / (n ** 1.5 / math.sqrt(math.log(n))), 4),
                lower_bound_m_times_b=m * b,
                min_gain=round(min_gain, 4), max_noise=round(max_noise, 3),
                margin_b=round(omega * s, 3), margin_a=round(beta * f - omega * b, 3),
                energy_drop=round(float(E0 - E1), 2), all_improving=True)


def reluctant(n, seed):
    rng = np.random.default_rng(seed)
    X = np.triu(rng.uniform(-1, 1, size=(n, n)), 1)
    X = X + X.T
    sigma = rng.choice([-1.0, 1.0], size=n)
    u = sigma * (X @ sigma)  # flipping i lowers E by 2u_i when u_i > 0
    steps = 0
    while True:
        cand = np.flatnonzero(u > 0)
        if cand.size == 0:
            break
        i = cand[np.argmin(u[cand])]
        u -= 2.0 * sigma * X[:, i] * sigma[i]
        u[i] = -u[i]
        sigma[i] = -sigma[i]
        steps += 1
    E = 0.5 * sigma @ X @ sigma
    return dict(n=n, seed=seed, steps=steps, steps_over_n2=round(steps / n ** 2, 4),
                energy_per_n15=round(float(E) / n ** 1.5, 4))


def main():
    quick = "--quick" in sys.argv
    t0 = time.time()
    out = {"quick": quick}
    cfgA = [(1500, 5.0, False), (1500, 2.0, True)] if quick else [
        (1500, 5.0, False), (3000, 5.0, False), (6000, 5.0, False),
        (3000, 10.0, False), (6000, 10.0, False),
        (3000, 2.0, True), (6000, 2.0, True), (6000, 1.0, True)]
    seeds = [1, 2] if quick else [1, 2, 3, 4]
    out["construction"] = [construction(n, phi, sd, pr) for n, phi, pr in cfgA for sd in seeds]
    nsB = [100, 200] if quick else [100, 200, 400, 800]
    out["reluctant_iid"] = [reluctant(n, sd) for n in nsB for sd in seeds]
    ok = all(r["all_improving"] and r["min_gain"] > 0 for r in out["construction"])
    thm = [r for r in out["construction"] if r["block_size"] == "theorem"]
    out["theorem_runs_all_improving"] = all(r["all_improving"] and r["max_noise"] < r["lambda_used"] for r in thm)
    out["theorem_runs_meet_length_bound"] = all(r["steps"] >= r["theorem_bound"] for r in thm)
    out["practical_runs_all_improving"] = all(r["all_improving"] for r in out["construction"] if r["block_size"] != "theorem")
    ok = ok and out["theorem_runs_all_improving"] and out["theorem_runs_meet_length_bound"]
    # fit the reluctant exponent on the per-n means (evidence only)
    ns = sorted(set(r["n"] for r in out["reluctant_iid"]))
    means = [np.mean([r["steps"] for r in out["reluctant_iid"] if r["n"] == k]) for k in ns]
    out["reluctant_fit_exponent"] = round(float(np.polyfit(np.log(ns), np.log(means), 1)[0]), 3)
    out["all_construction_steps_improving"] = ok
    out["note"] = ("Only the theorem runs use the parameters of PROOF.md; the practical runs use a smaller "
                   "block size not covered by the union bound (every flip still checked) and are too small "
                   "to show superlinear growth.")
    out["seconds"] = round(time.time() - t0, 1)
    with open("check-output-quick.json" if quick else "check-output.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: out[k] for k in ("all_construction_steps_improving", "theorem_runs_all_improving",
                                          "theorem_runs_meet_length_bound", "reluctant_fit_exponent", "seconds")}))
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
