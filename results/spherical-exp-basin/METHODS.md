# Methods

## Model or data

The spherical exponential dense associative memory of CLAIM.md. No data.

## Approach

Written proofs ([PROOF.md](PROOF.md)).

- The overlap of a fixed point of the sphere with a uniform pattern has
  density ∝ (1 − s²)^{(N−3)/2}. First-moment bounds with truncation at the
  maximal overlap b give the free energy of the other patterns at any
  inverse temperature (Theorem A), and a second-moment count gives the
  matching lower bound below condensation (Lemma 2).
- Theorem A: one step from x₀ and invariance of a small ball around ξ¹.
- Theorem B: decompose every pattern along x₀. Given the overlaps, the
  orthogonal parts are independent and centred, so the noise in the update
  is exponentially small uniformly over the ray parameter (a net in one
  variable). This gives the ray approximation for any fixed number of
  steps (Proposition 5). Then either the softmax energy, which decreases
  along the iteration (concave-convex procedure), is below that of the
  pattern, or, for λ < 1, a uniform free-energy estimate on a ball around
  the origin (Bernstein's inequality with doubly exponential failure
  probability, and a net in ℝᴺ) makes a small ball invariant.

## Checks

[check.py](check.py) (`--quick` in CI, full run recorded in
check-output.json) verifies the closed forms of Lemma 1 against brute-force
maximization, the ray limits and e_∞, the scalar inequalities used in the
proof, that the root of λ_c = 1 is ½ log of the golden ratio, the coverage
of a grid of the retrieval regime, and the energy descent along simulated
trajectories. The proofs do not depend on these checks.

## Simulations

Finite-N runs (N = 50 in the full run, N = 36 in quick mode), with Gaussian
patterns normalized to the sphere, ξ¹ one of the stored patterns, v uniform
on the sphere of (ξ¹)⊥, up to 400 steps, success if the final distance to
ξ¹ is below 0.2√N. Two cases: α = 0.2, λ = 0.6 (in R_B) and α = 0.2,
λ = 2 (condensed, only Theorem A applies), with u = φ ± 0.08 and φ ± 0.15.
These are illustrations: P = e^{αN} limits N, and finite-size effects are
visible (at N = 36 and λ = 0.6 the first steps are already partly
condensed, λN being only about 22). The decision rule is only that the
energy descends along every trajectory; success rates are recorded, not
tested.

## Outcome of the full run (check-output.json)

At N = 50 (P = 22026): for α = 0.2, λ = 0.6, success rates 0 and 0.02 at
u = φ − 0.15 and φ − 0.08, and 1.0 at u = φ + 0.08 and φ + 0.15 (200 starts
each). For α = 0.2, λ = 2 (condensed): 0, 0.075, 0.995 and 1.0. So the
boundary is near φ in both cases, consistent with the theorems and the
conjecture. Energy descended along every trajectory.

The ray approximation of Proposition 5 is not yet visible at this size for
λ = 0.6: the mean overlap with x₀ after two steps is 0.36 against r₂ = 0.26,
and failed runs end at norm about 0.55√N, not near 0. The reason is the
rate c₀ of Lemma 2(d), which controls the noise: here
½ min_{κ≤λ}(g(κ) − κb) ≈ 0.006 (at κ = λ, g − κb ≈ 0.357 − 0.344; this
is the range Proposition 5 uses; Lemma 2(d) as written takes the minimum
over the larger range |κ| ≤ (λ + λ_c)/2, which gives about 0.0015),
so the noise factor e^{−c₀N/2} is about 0.85 at N = 50, and the asymptotic
regime needs N in the hundreds, with P = e^{αN} patterns. The finite-size
runs fail for another reason (the iterates settle on a mixture of
patterns). This does not test Proposition 5, and the decision rule did not
use it. The independent review (REVIEW.md) ran a case where the rate is
larger, α = 0.04, λ = 0.15, N = 300 (P = 162 754), and there the ray
approximation is visible: m_t = 0.150, 0.023, 0.0035 against
r_t = 0.147, 0.022, 0.0033, and failed starts settle near the origin.

## Deviations from plan

None. The plan committed with NOVELTY.md was written proofs plus moderate-N
simulation.
