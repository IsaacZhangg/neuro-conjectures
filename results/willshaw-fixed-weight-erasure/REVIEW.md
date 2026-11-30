# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Author self-check | AI agent (the solving agent) | check.py: brute-force decoder, exact inclusion–exclusion to N = 10³⁰, Monte Carlo at N = 10⁴ | All checks pass |
| 2026-11-30 | Independent agent review | AI agent, separate from the author | PROOF.md step by step, check.py, own numerical spot checks | Correct with minor fixes; no fatal error or gap; all points addressed (below) |

No outside review yet.

## Independent agent review

An AI agent that did not write the proof checked Lemma 1, the Poissonization
sandwich, the class decomposition and its independence, the Campbell bound on
the overlap class, the rate λ±σ (including that the error stays 1 + o(1)
after raising to the power mr), Theorems A and B and the expansion in
Corollary C. It re-derived G(f, e), and tested the Monte Carlo sampler of
check.py against a direct sampler of all messages (N = 300, mean 1.995 ±
0.011 against the exact 1.981) and at N = 10⁴, 20,000 trials (0.219 ± 0.003
against 0.2216). Its points, and what changed:

1. "An erasure rule that does not look at S₂, …, S_M" was informal. Fixed:
   PROOF.md §1 now requires R = φ(S₁, U) with U independent of S₂, …, S_M.
2. In the no-limit argument of Corollary C, f₀ was chosen before the
   subsequence for e, so two values of f₀ need not share a limit e₀.
   Fixed: the sequence of c with {ρc} → e₀ is fixed first, then two values of
   f are reached for each c; G is used through its affine extension, so
   e₀ = 1 is allowed.
3. Uniformity in S₁, R, I: now noted to follow from exchangeability.
4. The Poissonization paragraph had a dangling sentence. Fixed with explicit
   Pr_k, Pr_{Π_λ} and the monotone coupling.
5. θ was used for two quantities. Renamed in §5.
6. Lemma 3 stated O(N^{−0.9}) where O((log N)/N) is the natural bound. Fixed.
7. A forward reference for the boundedness of θ. Fixed.
8. The rate remark compared N^{−0.18} with the exact 0.002 without saying
   why they differ. Fixed (the exponent carries o(1)).
9. The remark on other message sizes was stated as if proved. It is now
   labelled a heuristic.
10. README and METHODS were out of date. Rewritten.
11. check.py tolerances were loose. The mean number of spurious neurons,
    which equals μ_N exactly, is now tested within 4 standard errors; the
    Poisson approximation of Pr[T(R) = S₁] at N = 10⁴ within 4 standard
    errors plus 0.03, and the docstring says which is which.
