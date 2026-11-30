# Methods

## How the result was found

The source proves the Bernoulli-coordinate threshold by computing the
probability that an outside neuron reaches the maximal score, using
independence across coordinates. For fixed-weight messages that independence
is missing. The proof here avoids it in three steps (PROOF.md):

1. **Decoder reduction (Lemma 1).** Every neuron of S₁ scores |R|, the
   largest possible score, so the decoder returns S₁ plus the outside neurons
   joined to all of R by other messages. Retrieval fails iff the number W of
   such spurious neurons is at least 1.
2. **Conditioning and Poissonization (Proposition 2).** Given S₁ and R, the
   events A_i depend only on S₂, …, S_M, which are i.i.d. A Poisson number of
   messages makes the counts of messages through each pair {x, j} exactly
   independent; monotonicity of A_I sandwiches the fixed count between two
   Poisson counts. The remaining overlap class costs a factor 1 + o(1).
3. **Moments.** First and second moments of W give Theorem A; all factorial
   moments give the Poisson law of Theorem B; expanding log E[W] exactly at
   α = α_ρ gives Corollary C.

## What check.py checks

Run `python check.py --quick` (CI) or `python check.py` (full run on one core;
it writes check-output.json). Nothing here is
compute-heavy enough to need Colab.

1. Lemma 1 against a brute-force decoder (full J matrix, argmax with ties) on
   600 random small instances (N between 30 and 120): all agree, 449 of them
   with spurious neurons.
2. The exact expected number of spurious neurons, by inclusion–exclusion over
   the uncovered part of R with 160-digit arithmetic, against the closed form
   ν_N = (N − c) q_N^r of Proposition 2, for N = 10³ to 10³⁰ and
   α/α_ρ ∈ {0.8, 1, 1.2}, ρ ∈ {0, 0.25, 0.5}. The ratio is 1.1 to 1.23 at
   N = 10³ and within 2·10⁻⁸ of 1 from N = 10¹² on.
3. Monte Carlo of Pr[T(R) = S₁] at N = 10⁴ (4000 trials per point) against
   exp(−μ_N), for ρ ∈ {0, 0.5} and α/α_ρ from 0.4 to 2. The sampler draws
   exactly the messages that meet R (their number is binomial and their
   intersection with R hypergeometric), which has the same law as the full
   model for this event. The mean number of spurious neurons, which equals
   μ_N exactly, matches within 4 standard errors at every point; the success
   probability matches the Poisson approximation exp(−μ_N) within 4 standard
   errors plus 0.03 (the approximation itself is not exact at N = 10⁴).
4. At α = α_ρ, the exact μ_N against exp G(f, e) of Corollary C for
   c = 20 to 61 and four values of f: within 0.15 in log for c ≥ 40, and the
   success probability keeps moving between about 0.51 and 0.80 as N grows.

## What was not checked

- The proofs are not machine-checked except Lemma 1 and the monotonicity
  used in the Poissonization step (see FORMALIZATION.md).
- Convergence is slow: below the threshold μ_N decays like a small negative
  power of N (about N^{−0.18} at α = 0.8α₀), so simulations at feasible N
  show the limits only as trends. The exact computation reaches N = 10³⁰.

## Deviations from plan

- The quick mode was made smaller than the full run so CI stays under a
  minute; the full run is the one recorded in check-output.json.
- After the agent review the Monte Carlo tolerances were tightened (from 5
  standard errors plus 0.05, and 0.1 + 0.2μ_N for the mean) and the full run
  was repeated.
