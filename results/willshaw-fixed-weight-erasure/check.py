"""Numerical checks for the fixed-weight Willshaw erasure threshold.

Model (target 32): N neurons, c = floor(log N), M = floor(alpha N^2/(log N)^2)
independent uniform c-subsets S_1..S_M, J_ij = 1 iff some S_mu holds i and j,
R = S_1 with floor(rho c) elements erased, T(R) = argmax set of
h_i = sum_{j in R} J_ij with ties kept.

Checks:
  1. Lemma 1 (decoder reduction) against a brute-force decoder on small N.
  2. Exact expected number of spurious neurons mu_N (inclusion-exclusion over
     the uncovered part of R, no approximation) against the closed form
     (N - c) q_N^r of Proposition 2, q_N = 1 - exp(-M c (c-1) / N^2).
  3. Monte Carlo at N = 10^4. The mean number of spurious neurons equals
     mu_N exactly, so it tests the sampler and Lemma 1's event (within 4
     standard errors). Pr[T(R) = S_1] is compared with exp(-mu_N), the
     Poisson approximation of Theorem B; at finite N this is approximate, so
     that comparison allows 4 standard errors plus 0.03.
  4. Behaviour at alpha = alpha_rho: exact mu_N against exp(G(f, e)) of
     Corollary C, showing that mu_N stays bounded and oscillates.

Usage: python check.py [--quick]. Writes check-output.json (full run only).
"""
import json
import math
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 160
QUICK = "--quick" in sys.argv


def alpha_rho(rho):
    return -math.log(1 - math.exp(-1 / (1 - rho)))


def params(N, alpha, rho):
    L = math.log(N)
    c = math.floor(L)
    M = math.floor(alpha * N * N / (L * L))
    r = c - math.floor(rho * c)
    return c, M, r


def exact_p_spurious(N, c, M, r):
    """Exact Pr[A_i] for a fixed outside neuron i (fixed-weight messages).

    A_i = every j in R shares some message mu >= 2 with i. With n = M - 1
    i.i.d. uniform c-subsets and T a t-subset of R, Pr[no message holds i and
    meets T] = (1 - pi_t)^n, pi_t = (c/N) (1 - C(N-1-t, c-1)/C(N-1, c-1)).
    Inclusion-exclusion over the uncovered set gives Pr[A_i] exactly.
    """
    N_, c_ = mp.mpf(N), mp.mpf(c)
    n = M - 1
    total = mp.mpf(0)
    for t in range(r + 1):
        avoid = mp.mpf(1)
        for s in range(t):
            avoid *= 1 - (c_ - 1) / (N_ - 1 - s)
        pi_t = c_ / N_ * (1 - avoid)
        total += (-1) ** t * mp.binomial(r, t) * mp.power(1 - pi_t, n)
    return total


def closed_form_mu(N, c, M, r):
    b = mp.mpf(M) * c * (c - 1) / mp.mpf(N) ** 2
    q = 1 - mp.e ** (-b)
    return (N - c) * q ** r


def predicted_G(N, rho):
    """Corollary C at alpha = alpha_rho: log mu_N = G(f, e) + o(1)."""
    a = alpha_rho(rho)
    q = math.exp(-1 / (1 - rho))
    kappa = a * math.exp(-a) / q
    L = math.log(N)
    c = math.floor(L)
    f = L - c
    e = rho * c - math.floor(rho * c)
    return f - e / (1 - rho) - (1 - rho) * kappa * (2 * f + 1)


# ---------------------------------------------------------------- sampling


def sample_messages(rng, N, c, n):
    """n i.i.d. uniform c-subsets of range(N), as an (n, c) int array."""
    out = rng.integers(0, N, size=(n, c))
    while True:
        s = np.sort(out, axis=1)
        bad = np.any(s[:, 1:] == s[:, :-1], axis=1)
        if not bad.any():
            return out
        out[bad] = rng.integers(0, N, size=(int(bad.sum()), c))


def hit_count_pmf(N, c, r):
    """Pr[|S n R| = k | S n R nonempty], k = 1..min(r, c), S a uniform c-subset."""
    ks = np.arange(1, min(r, c) + 1)
    logw = np.array([math.lgamma(r + 1) - math.lgamma(k + 1) - math.lgamma(r - k + 1)
                     + math.lgamma(N - r + 1) - math.lgamma(c - k + 1) - math.lgamma(N - r - c + k + 1)
                     for k in ks])
    w = np.exp(logw - logw.max())
    return ks, w / w.sum()


def trial_spurious(rng, N, c, M, r):
    """One draw: S_1 = {0..c-1}, R = {0..r-1}; return the spurious set size.

    By symmetry S_1 and R may be fixed, and only messages mu >= 2 matter for
    outside neurons (Lemma 1). Only messages meeting R can cover anything, so
    they are sampled directly: their number is Binomial(M - 1, pi_R), and given
    that a message meets R, k = |S n R| has the conditional hypergeometric law,
    the k elements of R and the c - k others are uniform. This is exactly the
    law of the messages meeting R.
    """
    log_miss = sum(math.log1p(-r / (N - s)) for s in range(c))
    pi_R = -math.expm1(log_miss)
    h = rng.binomial(M - 1, pi_R)
    ks, pk = hit_count_pmf(N, c, r)
    k = rng.choice(ks, size=h, p=pk)
    full = (1 << r) - 1
    cover = np.zeros(N, dtype=np.int64)
    for kk in np.unique(k):
        rows = int(np.sum(k == kk))
        inside = np.argsort(rng.random((rows, r)), axis=1)[:, :kk]
        rowmask = np.bitwise_or.reduce(np.left_shift(1, inside), axis=1)
        if c - kk > 0:
            others = r + sample_messages(rng, N - r, c - kk, rows)
            for col in range(c - kk):
                np.bitwise_or.at(cover, others[:, col], rowmask)
    spurious = np.flatnonzero(cover[c:] == full)
    return len(spurious)


def brute_force_decoder(rng, N, c, M, rho):
    """Full J matrix and argmax decoder; check T(R) = S_1 u {A_i}."""
    msgs = [rng.choice(N, size=c, replace=False) for _ in range(M)]
    J = np.zeros((N, N), dtype=bool)
    for S in msgs:
        J[np.ix_(S, S)] = True
    S1 = set(msgs[0].tolist())
    erased = rng.choice(sorted(S1), size=math.floor(rho * c), replace=False)
    R = sorted(S1 - set(erased.tolist()))
    h = J[:, R].sum(axis=1)
    T = set(np.flatnonzero(h == h.max()).tolist())
    Jrest = np.zeros((N, N), dtype=bool)
    for S in msgs[1:]:
        Jrest[np.ix_(S, S)] = True
    A = {i for i in range(N) if i not in S1 and Jrest[i, R].all()}
    return T == (S1 | A), len(A)


def main():
    out = {"quick": QUICK}
    rng = np.random.default_rng(20261130)

    # 1. Lemma 1 against brute force.
    agree, spur = 0, 0
    cases = 60 if QUICK else 600
    for k in range(cases):
        N = int(rng.integers(30, 120))
        c = int(rng.integers(2, 7))
        M = int(rng.integers(5, 400))
        rho = float(rng.choice([0.0, 0.25, 0.5, 0.75]))
        ok, a = brute_force_decoder(rng, N, c, M, rho)
        agree += ok
        spur += a > 0
    out["lemma1_bruteforce"] = {"cases": cases, "agree": agree, "cases_with_spurious": spur}
    assert agree == cases

    # 2. Exact mu_N against the closed form.
    rows = []
    exps = [3, 6, 9, 12] if QUICK else [3, 4, 6, 9, 12, 15, 20, 30]
    for rho in (0.0, 0.25, 0.5):
        ar = alpha_rho(rho)
        for factor in (0.8, 1.0, 1.2):
            for ex in exps:
                N = 10 ** ex
                c, M, r = params(N, factor * ar, rho)
                p = exact_p_spurious(N, c, M, r)
                mu = (N - c) * p
                cf = closed_form_mu(N, c, M, r)
                rows.append({"rho": rho, "alpha/alpha_rho": factor, "N": f"1e{ex}",
                             "c": c, "r": r, "mu_exact": float(mu),
                             "mu_closed_form": float(cf), "ratio": float(mu / cf)})
    out["mu_exact_vs_closed_form"] = rows
    # Ratio tends to 1 (error O(r c^2/N) plus the Q term O(c^3/N)).
    big = [x for x in rows if x["N"] in ("1e12", "1e15", "1e20", "1e30")]
    assert all(abs(x["ratio"] - 1) < 1e-6 for x in big), big

    # 3. Monte Carlo against exp(-mu_N).
    mc = []
    N = 2000 if QUICK else 10000
    trials = 60 if QUICK else 4000
    for rho in (0.0, 0.5):
        ar = alpha_rho(rho)
        for factor in ((0.6, 1.0, 1.6) if QUICK else (0.4, 0.6, 0.8, 1.0, 1.2, 1.6, 2.0)):
            c, M, r = params(N, factor * ar, rho)
            mu = float((N - c) * exact_p_spurious(N, c, M, r))
            counts = [trial_spurious(rng, N, c, M, r) for _ in range(trials)]
            ok = sum(1 for x in counts if x == 0) / trials
            se = math.sqrt(max(ok * (1 - ok), 1e-9) / trials)
            mc.append({"rho": rho, "alpha/alpha_rho": factor, "N": N, "c": c, "r": r,
                       "M": M, "trials": trials, "P_success_MC": ok, "se": se,
                       "exp_minus_mu": math.exp(-mu), "mean_spurious_MC": float(np.mean(counts)),
                       "mean_se": float(np.std(counts, ddof=1) / math.sqrt(trials)),
                       "mu_exact": mu})
    out["monte_carlo"] = mc
    for x in mc:
        assert abs(x["P_success_MC"] - x["exp_minus_mu"]) < 4 * x["se"] + 0.03, x
        # E[number of spurious neurons] = mu_N exactly; checks the sampler.
        tol = 4 * max(x["mean_se"], 1 / trials)
        assert abs(x["mean_spurious_MC"] - x["mu_exact"]) < tol, x

    # 4. At the threshold: exact mu_N against exp(G(f, e)).
    thr = []
    for rho in (0.0, 0.5):
        cvals = [20, 21] if QUICK else [20, 21, 40, 41, 60, 61]
        for c0 in cvals:
            for f in (0.05, 0.35, 0.65, 0.95):
                N = int(round(math.exp(c0 + f)))
                c, M, r = params(N, alpha_rho(rho), rho)
                mu = float((N - c) * exact_p_spurious(N, c, M, r))
                G = predicted_G(N, rho)
                thr.append({"rho": rho, "c": c, "f": f, "mu_exact": mu,
                            "exp_G": math.exp(G), "P_success": math.exp(-mu)})
    out["at_threshold"] = thr
    for x in thr:
        if x["c"] >= 40:
            assert abs(math.log(x["mu_exact"]) - math.log(x["exp_G"])) < 0.15, x
    spread = {}
    for rho in (0.0, 0.5):
        ps = [x["P_success"] for x in thr if x["rho"] == rho]
        spread[str(rho)] = [min(ps), max(ps)]
    out["at_threshold_P_range"] = spread

    print(json.dumps(out, indent=1))
    if not QUICK:
        with open("check-output.json", "w") as fh:
            json.dump(out, fh, indent=1)
            fh.write("\n")


if __name__ == "__main__":
    main()
