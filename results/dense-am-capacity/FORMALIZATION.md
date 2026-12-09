# Lean scope for the all-pattern capacity of dense associative memory, Gaussian patterns

**Status: partial, and not for the statement in CLAIM.md.**
Lean checks the deterministic steps of the dynamical extension of this
result: the second version of the write-up
([note/dense_am_capacity_note_v2.pdf](note/dense_am_capacity_note_v2.pdf),
December 2026, Section 7, "The retrieval dynamics"), which relates the static
signal-versus-noise criterion to the update T(x) = Σ_κ a_κ(x) ξ^κ of Ramsauer
et al. That extension is not in PROOF.md, and the lemma and proposition
numbers below are those of the write-up. The threshold theorem in CLAIM.md is
a statement about random patterns, and none of its probabilistic steps is
formalized. The result's mark is 🟡 for this module.

## Modules

- [DenseAMDynamics](../../lean/NeuroConjectures/DenseAMDynamics.lean): reuses
  the partition function Z, the softmax weights, the update T and the partial
  sum over the patterns other than ξ^μ from
  [SphericalExpEnergy](../../lean/NeuroConjectures/SphericalExpEnergy.lean),
  which are defined for any finite family, defines the typical noise level
  `phi` of equation (8), and proves the statements below.

## Main theorems

All in the namespace `NeuroConjectures.DenseAMDynamics`, for a finite family
ξ : ι → E in a real inner product space E with ‖ξ^κ‖ ≤ M for every κ. In the
write-up E = ℝᴺ, M = √(SN), and a margin m, a radius r and a scale n stand for
γN, ρ√N and N. The noise term is F^μ_λ = (1/λ) log Z₁, with
Z₁ = Σ_{ν≠μ} exp(λ⟪ξ^μ, ξ^ν⟫) (`restPartition ξ λ μ (ξ μ)`), and the static
margin ‖ξ^μ‖² ≥ F^μ_λ + m is written Z₁ ≤ exp(λ(‖ξ^μ‖² − m)).

A static margin implies retrieval (Proposition 18):

- `one_sub_weight_le_of_margin`, `norm_update_sub_le_of_margin` (part (a)):
  for λ ≥ 0, if the margin holds, ‖x − ξ^μ‖ ≤ r and 2Mr ≤ m/2, then
  1 − a_μ(x) ≤ e^{−λm/2} and ‖T(x) − ξ^μ‖ ≤ 2M e^{−λm/2}.
  `iterate_update_near`: if moreover 2M e^{−λm/2} ≤ r, every iterate
  Tⁿ⁺¹(x) of a point of the ball is within 2M e^{−λm/2} of ξ^μ.
- `update_lipschitz_near` (part (b)): if the margin holds and 6Mr ≤ m/2, then
  ‖T(x) − T(y)‖ ≤ 4λM² e^{−λm/2} ‖x − y‖ for x, y within r of ξ^μ.
- `exists_unique_fixedPoint` (part (b)): if E is complete, the margin holds,
  r ≥ 0, 6Mr ≤ m/2, 2M e^{−λm/2} ≤ r and 4λM² e^{−λm/2} < 1, then T has a
  fixed point within r of ξ^μ, it is the only fixed point there, and Tⁿ(x)
  converges to it for every x within r of ξ^μ.
- `norm_sq_sub_ge_of_margins`, `not_both_near` (part (c)): two patterns with
  margin m satisfy ‖ξ^μ − ξ^ν‖² ≥ 2m, and if 2r² < m no point is within r of
  both.
- `argmax_of_margin` (part (a), λ = ∞): if ⟪ξ^μ, ξ^ν⟫ ≤ ‖ξ^μ‖² − m for all
  ν ≠ μ and 2Mr < m, then μ strictly maximises ⟪x, ξ^ν⟫ for every x within r
  of ξ^μ.

Static failure implies leaving the neighbourhood (Lemmas 16(d), 17 and 19,
Proposition 20):

- `log_partition_add_le` (Lemma 16(d)): for λ > 0 and every real β,
  log Z_x(λ) + (β − λ)⟪T(x), x⟫ ≤ log Z_x(β). `inner_update_ge_chord` and
  `inner_update_le_chord` are the two chord inequalities.
- `abs_log_partition_sub_le`, `log_partition_le_of_le`,
  `log_rest_le_log_partition`, `inner_le_log_partition` (Lemma 17).
- `not_near_of_inner` (Lemma 19): if ‖p‖ ≤ M, ‖x − p‖ ≤ r and
  |⟪x, y − p⟫| ≥ c > r(M + r), then ‖y − p‖ > r.
- `phi_sub_le` (Lemma 6(d), upper bound): φ_{β'}(s) − φ_β(s) ≤ α(1/β' − 1/β)
  for 0 < β' < β. `lt_of_phi_gt` (Lemma 6(c) for λ < 1): φ_λ(s) > s implies
  λ(2 − λ)s < 2α.
- `update_leaves_caseO` (Proposition 20, case (O), finite λ): with
  ‖ξ^μ‖² = sn, a pattern ν ≠ μ with ⟪ξ^μ, ξ^ν⟫ = Kn,
  K ≥ max{s, φ_λ(s)} + γ, a strength 0 < λ'' < λ with
  α(1/λ'' − 1/λ) ≤ γ/4, the upper bound of the noise control (N2) at λ'',
  Mr ≤ bn, r(M + r) ≤ dn and
  dn + bn + ((λ + λ'')bn + λ''ηn + log 2)/(λ − λ'') < γn,
  every x within r of ξ^μ has ‖T(x) − ξ^μ‖ > r.
- `update_leaves_caseB` (Proposition 20, case (B)): with λ < 1,
  φ_λ(s) ≥ max{s, K} + γ, a strength λ' > λ with λ'² ≤ λ(2 − λ) and
  α(1/λ − 1/λ') ≤ γ/2, the lower bound of (N2) at λ and the upper bound at
  λ', Mr ≤ bn, r(M + r) ≤ dn and
  dn + bn + ((λ + λ')(ηn + bn) + log 2)/(λ' − λ) < (1 − (λ + λ')/2)sn,
  every x within r of ξ^μ has ‖T(x) − ξ^μ‖ > r.
- `competitor_far_of_gap` (case (O), λ = ∞): if ⟪ξ^μ, ξ^ν⟫ ≥ ‖ξ^μ‖² + g and
  r(M + r) < g − 2Mr, then for x within r of ξ^μ every pattern whose overlap
  with x is at least that of ν is farther than r from ξ^μ.
- `inner_update_ge_of_bounds`, `inner_update_le_of_bounds`,
  `update_leaves_of_competitor`, `update_leaves_of_bulk`: the same steps with
  the bounds on log Z at the pattern as hypotheses.

The constants of Lemma 14(a): `rate_half_lt` (I(1/2) < (log 2)/4),
`rate_half_add` (I(1/2) + 1/4 = (log 2)/2), `h_half_le`
((1/2) log(1 − ϱ²) − (1/2)/(1 + ϱ) ≤ −3/8 for every ϱ in (−1, 1)) and
`c3_half` (1/2 − 3/8 < (log 2)/4).

The energy descent of Lemma 16(b), E(T(x)) ≤ E(x) − ½‖T(x) − x‖², is
`NeuroConjectures.SphericalExpEnergy.energy_update_le`, proved there for the
same energy and any finite family.

## Differences from the source

- The patterns are an arbitrary finite family, not Gaussian vectors. The
  static margin, the bound M on the norms and the noise control (N2) of
  Lemma 10, which the write-up proves hold with high probability, are
  hypotheses.
- The margin is stated as Z₁ ≤ exp(λ(‖ξ^μ‖² − m)). `margin_of_log` derives
  this from ‖ξ^μ‖² ≥ F^μ_λ + m when Z₁ > 0, that is, when there is at least
  one other pattern.
- The contraction estimate needs 6Mr ≤ m/2 (ρ ≤ γ/(12√S)), where the
  write-up has 2Mr ≤ m/2 (ρ ≤ γ/(4√S)). The Lean proof uses no derivative:
  it bounds |a_κ(x) − a_κ(y)| by (e^{2λM‖x−y‖} − 1) a_κ(y). The write-up goes
  through the Jacobian, and its Jacobian bound (the third bound of
  Lemma 16(c)) is not formalized. The Lipschitz constant 4λM² e^{−λm/2} is
  the same. The theorems of the write-up only need some ρ > 0, so they are
  not affected.
- In cases (O) and (B) the auxiliary strengths λ'' and λ' are arbitrary
  numbers satisfying the stated inequalities. That the explicit choices of
  the write-up satisfy them is not formalized. The condition "η and ρ small
  and N large" is replaced by the explicit inequality in each statement, and
  s enters directly where the write-up uses the lower bound σ ≤ s.
- In case (O), K is the overlap of the named competitor ν. In the write-up
  it is the largest overlap; the Lean statement covers that case.
- For λ = ∞ the update itself is not defined in Lean. The two statements
  say that μ is the strict maximiser, and that any maximiser is far from
  ξ^μ.
- `h_half_le` bounds the expression for every ϱ; the supremum h(1/2) is not
  defined in Lean.

## What stays outside Lean

- Everything probabilistic: Lemmas 8, 9 and 10 (the noise term), Proposition
  11 (the margin below the threshold), Propositions 13 and 15 (the two
  witnesses above it), and therefore Theorem 1 (the claim of CLAIM.md),
  Proposition 2, Theorems 3 and 4 and Corollary 5 of the write-up.
- Lemma 7 (the closed form of the threshold and the enclosure of λ_x, which
  uses interval arithmetic in check.py), the rest of Lemma 6, Lemma 14(b),
  case (F) of Proposition 20 beyond its slope bound, the limit-point
  statement of Lemma 16(b) and Remark 21.

## Build

The module is part of the shared project in [lean/](../../lean/) and is built
and audited by the Lean workflow: no `sorry`, no `native_decide`, and only the
axioms `propext`, `Classical.choice` and `Quot.sound`.
