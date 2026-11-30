# Lean scope for the spherical exponential memory basin boundary

**Status: partial for the statement in CLAIM.md.**
Lean checks the deterministic steps of PROOF.md that hold for any finite
family of patterns: the energy descent of the softmax update (Lemma 3) and
the Gibbs inequality behind it, the energy bound near the pattern (Lemma 4)
and the conclusion of Theorem B1 that a start below that energy never comes
near the pattern, the invariant ball of Theorem A, and the slope bound that
starts Lemma 7. The probabilistic estimates (Lemmas 1, 2 and 6, equation
(2.1), Proposition 5) and the assembly of Theorems A, B1 and B2 stay in the
written proof. This earns 🟡.

## Modules

- [SphericalExpEnergy](../../lean/NeuroConjectures/SphericalExpEnergy.lean):
  defines the partition function Z, the free energy F = log Z, the softmax
  weights w_μ, the update T, the energy E(x) = ½‖x‖² − F(x)/λ, the partial
  sum Z₁ over the patterns other than ξ¹ and G(z) = log Σ_μ exp⟪z, ξ^μ⟫, and
  proves the statements below.

## Main theorems

All in the namespace `NeuroConjectures.SphericalExpEnergy`, for a finite
nonempty family ξ : ι → E in a real inner product space E (in PROOF.md,
ι = {1, …, P} and E = ℝᴺ), with ξ^{i₁} playing the role of ξ¹.

- `gibbs`: F(y) ≥ F(x) + λ⟪T(x), y − x⟫ for all x, y and every real λ.
  Proved from Jensen's inequality for exp (`exp_sum_le`, from
  exp(t) ≥ 1 + t) and Z(y) = Z(x) Σ_μ w_μ(x) e^{λ⟪y − x, ξ^μ⟫}.
- `energy_update_le` (Lemma 3): for λ > 0,
  E(T(x)) ≤ E(x) − ½‖T(x) − x‖². `energy_iterate_le`:
  E(Tⁿ(x)) ≤ E(x) for every n.
- `energy_ge_near_pattern` (Lemma 4): if λ > 0, ‖ξ^μ‖² = N for every μ,
  Z₁(ξ¹) ≤ e^{λN(φ+δ)} and δ + 2η ≤ 1 − φ, then
  E(x) ≥ −N/2 − (log 2)/λ for every x with ‖x − ξ¹‖ ≤ η√N.
- `iterates_stay_away` (the step of Theorem B1 for t ≥ t₀): under the same
  hypotheses, if E(x) < −N/2 − (log 2)/λ then ‖Tⁿ(x) − ξ¹‖ > η√N for
  every n ≥ 0. PROOF.md applies it to x = x_{t₀}; the finitely many earlier
  steps t < t₀ are handled there through Proposition 5, not in Lean.
- `update_near_pattern` (the invariant ball of Theorem A): if λ > 0,
  ‖ξ^μ‖² = N for every μ and Z₁(ξ¹) ≤ e^{λN(φ+δ)}, then
  ‖x − ξ¹‖ ≤ ε√N gives ‖T(x) − ξ¹‖ ≤ 2√N e^{−λN(1−φ−δ−2ε)}.
  `iterate_near_pattern`: if moreover that radius is at most ε√N, every
  iterate Tⁿ⁺¹(x) of a start in the ball stays within it.
- `inner_update_le_slope` (the first display in the proof of Lemma 7): for
  λ > 0 and θ > 0, ⟪T(x), y⟫ ≤ (G(λx + θy) − G(λx))/θ.

Also the helper steps used in PROOF.md: `norm_update_le` (‖T(x)‖ ≤ R when
every ‖ξ^μ‖ ≤ R), `one_sub_weight_le` (1 − w₁(x) ≤ Z₁(x) e^{−λ⟪x, ξ¹⟫}),
`norm_update_sub_le` (‖T(x) − ξ¹‖ ≤ 2R(1 − w₁(x))), `rest_le`
(Z₁(x) ≤ e^{ληN} Z₁(ξ¹) when ‖x − ξ¹‖ ≤ η√N) and `abs_inner_sub_le`.

## Differences from the source

- The patterns are an arbitrary finite family with ‖ξ^μ‖² = N, not random
  points of the sphere, and the bound Z₁(ξ¹) ≤ e^{λN(φ+δ)} of equation
  (2.1), which PROOF.md proves holds with high probability, is a hypothesis.
  φ and δ are arbitrary reals here; nothing ties φ to the formula
  max_{|s|≤b} {s + h(s)/λ}.
- Lemma 4 is stated with the hypothesis Z₁(ξ¹) ≤ e^{λN(φ+δ)} directly, as in
  PROOF.md, rather than with a bound on log Z₁, so it also covers a family
  with a single pattern (Z₁ = 0). The proof differs slightly from the
  written one: it bounds Z(x) ≤ 2 e^{λ(½‖x‖² + N/2)} instead of using
  log(a + b) ≤ log 2 + max(log a, log b), and it needs no condition η ≤ 1.
- Theorem A's invariance step is stated for a fixed ε; PROOF.md's choice of
  δ and ε and its "for N large" condition become the hypothesis that
  2√N e^{−λN(1−φ−δ−2ε)} ≤ ε√N.
- Lemma 7's inequality is derived from the Gibbs inequality, so the Lean
  statement needs no differentiability of G; PROOF.md phrases it through
  convexity and the derivative of θ ↦ G(λx + θy).

## What stays outside Lean

- Lemma 1 (the facts about φ and g), the overlap statistics (1.1), Lemma 2,
  equation (2.1), Proposition 5 (the ray approximation), Lemma 6 (the
  uniform free energy near the origin) and the rest of Lemma 7, and the
  probabilistic assembly of Theorems A, B1 and B2: PROOF.md and check.py.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
