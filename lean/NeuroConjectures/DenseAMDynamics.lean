import Mathlib
import NeuroConjectures.SphericalExpEnergy

/-!
# Dense associative memory, Gaussian patterns: deterministic steps of the dynamics

This module checks the deterministic steps of the dynamical part of
`results/dense-am-capacity` (Section 7 of the second version of the note,
"The retrieval dynamics"). The patterns are any finite family `ξ : ι → E` in a
real inner product space, with `‖ξ κ‖ ≤ M` for all `κ` (in the note
`M = √(SN)`), and the update is the softmax average

  `T(x) = Σ_κ a_κ(x) ξ^κ`,  `a_κ(x) = exp(λ⟪x, ξ^κ⟫) / Σ_ν exp(λ⟪x, ξ^ν⟫)`.

The partition function, the weights, the update and the partial sum over the
patterns other than `ξ^μ` are those of `NeuroConjectures.SphericalExpEnergy`
(`partition`, `weight`, `update`, `restPartition`), which are stated for an
arbitrary finite family. The noise term of the note is
`F^μ_λ = (1/λ) log (restPartition ξ λ μ (ξ μ))`, and the static margin
`‖ξ^μ‖² ≥ F^μ_λ + m` is used in the equivalent form
`restPartition ξ λ μ (ξ μ) ≤ exp(λ(‖ξ^μ‖² − m))` (`margin_of_log`).

Proved here, for every finite family and with no probability:

* Lemma 16(a), in exponential form: `partition_le_of_norm`,
  `restPartition_le_of_norm`, `abs_log_partition_sub_le`.
* Lemma 16(c) and Proposition 18(a): `one_sub_weight_le_exp`,
  `one_sub_weight_le_of_margin`, `norm_update_sub_le_of_margin`,
  `iterate_update_near`; for `λ = ∞`, `argmax_of_margin`.
* Proposition 18(b): `update_lipschitz_near` (a contraction estimate with the
  constant `4 λ M² exp(−λ m / 2)`) and `exists_unique_fixedPoint` (a unique
  fixed point in the ball, to which every point of the ball converges).
* Proposition 18(c): `norm_sq_sub_ge_of_margins`, `not_both_near`.
* Lemma 16(d): `log_partition_add_le`, `inner_update_ge_chord`,
  `inner_update_le_chord`.
* Lemma 19: `not_near_of_inner`.
* Lemma 6(d), upper bound, and Lemma 6(c) for `λ < 1`: `phi_sub_le`,
  `lt_of_phi_gt`, for the function `phi` of equation (8).
* Proposition 20, cases (O) and (B), from the noise control (N2) of
  Lemma 10 taken as a hypothesis: `update_leaves_caseO`,
  `update_leaves_caseB`; for `λ = ∞`, `competitor_far_of_gap`. They rest on
  `inner_update_ge_of_bounds`, `inner_update_le_of_bounds`,
  `update_leaves_of_competitor` and `update_leaves_of_bulk`.
* Lemma 14(a): `rate_half_lt`, `rate_half_add`, `h_half_le`, `c3_half`.

Not formalized: every probabilistic statement (Lemmas 8 to 10, Propositions
11, 13 and 15, and with them Theorems 1, 3 and 4 and Corollary 5), case (F)
of Proposition 20 beyond its slope bound, and the rest of Lemma 6. See
`results/dense-am-capacity/FORMALIZATION.md`.
-/

open scoped RealInnerProductSpace
open NeuroConjectures.SphericalExpEnergy

namespace NeuroConjectures.DenseAMDynamics

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} [Fintype ι]

/-! ## Moving the point (Lemma 16(a) and Lemma 17) -/

omit [Fintype ι] in
/-- `⟪x, ξ^κ⟫ − ⟪y, ξ^κ⟫ ≤ M ‖x − y‖` when `‖ξ^κ‖ ≤ M`. -/
theorem inner_sub_inner_le (ξ : ι → E) {M : ℝ} (hM : ∀ κ, ‖ξ κ‖ ≤ M) (x y : E) (κ : ι) :
    ⟪x, ξ κ⟫ - ⟪y, ξ κ⟫ ≤ M * ‖x - y‖ := by
  rw [← inner_sub_left]
  calc ⟪x - y, ξ κ⟫ ≤ ‖x - y‖ * ‖ξ κ‖ := real_inner_le_norm _ _
    _ ≤ ‖x - y‖ * M := mul_le_mul_of_nonneg_left (hM κ) (norm_nonneg _)
    _ = M * ‖x - y‖ := mul_comm _ _

omit [Fintype ι] in
theorem exp_inner_le (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam) (hM : ∀ κ, ‖ξ κ‖ ≤ M)
    (x y : E) (κ : ι) :
    Real.exp (lam * ⟪x, ξ κ⟫) ≤
      Real.exp (lam * (M * ‖x - y‖)) * Real.exp (lam * ⟪y, ξ κ⟫) := by
  rw [← Real.exp_add, Real.exp_le_exp]
  have h := mul_le_mul_of_nonneg_left (inner_sub_inner_le ξ hM x y κ) hlam
  linarith

/-- **Lemma 16(a), exponential form.** `Z_x(λ) ≤ exp(λ M ‖x − y‖) Z_y(λ)`. -/
theorem partition_le_of_norm (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (x y : E) :
    partition ξ lam x ≤ Real.exp (lam * (M * ‖x - y‖)) * partition ξ lam y := by
  unfold partition
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun κ _ => exp_inner_le ξ hlam hM x y κ

/-- **Lemma 17, second bound.** `|log Z_x(β) − log Z_y(β)| ≤ β M ‖x − y‖`. -/
theorem abs_log_partition_sub_le [Nonempty ι] (ξ : ι → E) {β M : ℝ} (hβ : 0 ≤ β)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (x y : E) :
    |Real.log (partition ξ β x) - Real.log (partition ξ β y)| ≤ β * (M * ‖x - y‖) := by
  have hx := partition_pos ξ β x
  have hy := partition_pos ξ β y
  have h1 := Real.log_le_log hx (partition_le_of_norm ξ hβ hM x y)
  have h2 := Real.log_le_log hy (partition_le_of_norm ξ hβ hM y x)
  rw [Real.log_mul (Real.exp_pos _).ne' hy.ne', Real.log_exp] at h1
  rw [Real.log_mul (Real.exp_pos _).ne' hx.ne', Real.log_exp, norm_sub_rev y x] at h2
  rw [abs_le]
  constructor <;> linarith

/-- One term of the partition function: `β⟪x, ξ^κ⟫ ≤ log Z_x(β)`. -/
theorem inner_le_log_partition (ξ : ι → E) (β : ℝ) (x : E) (κ : ι) :
    β * ⟪x, ξ κ⟫ ≤ Real.log (partition ξ β x) := by
  have h1 : Real.exp (β * ⟪x, ξ κ⟫) ≤ partition ξ β x := by
    unfold partition
    exact Finset.single_le_sum (f := fun i => Real.exp (β * ⟪x, ξ i⟫))
      (fun i _ => (Real.exp_pos _).le) (Finset.mem_univ κ)
  have h := Real.log_le_log (Real.exp_pos _) h1
  rwa [Real.log_exp] at h

/-! ## A static margin implies retrieval (Proposition 18) -/

section Margin

variable [DecidableEq ι]

theorem restPartition_le_of_norm (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι) (x y : E) :
    restPartition ξ lam μ x ≤
      Real.exp (lam * (M * ‖x - y‖)) * restPartition ξ lam μ y := by
  unfold restPartition
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun κ _ => exp_inner_le ξ hlam hM x y κ

/-- One term of the partial sum: `exp(β⟪x, ξ^ν⟫) ≤ Σ_{κ≠μ} exp(β⟪x, ξ^κ⟫)` for `ν ≠ μ`. -/
theorem exp_le_restPartition (ξ : ι → E) (β : ℝ) {μ ν : ι} (hne : ν ≠ μ) (x : E) :
    Real.exp (β * ⟪x, ξ ν⟫) ≤ restPartition ξ β μ x := by
  have hmem : ν ∈ Finset.univ.erase μ := Finset.mem_erase.mpr ⟨hne, Finset.mem_univ ν⟩
  unfold restPartition
  exact Finset.single_le_sum (f := fun κ => Real.exp (β * ⟪x, ξ κ⟫))
    (fun κ _ => (Real.exp_pos _).le) hmem

/-- **Lemma 17, third bound (upper).** If the signal and the noise at the pattern are
both at most `exp A`, then `log Z ≤ A + log 2`. -/
theorem log_partition_le_of_le (ξ : ι → E) (β : ℝ) (μ : ι) {A : ℝ}
    (hsig : β * ‖ξ μ‖ ^ 2 ≤ A) (hrest : restPartition ξ β μ (ξ μ) ≤ Real.exp A) :
    Real.log (partition ξ β (ξ μ)) ≤ A + Real.log 2 := by
  have _inst : Nonempty ι := ⟨μ⟩
  have hs := partition_split ξ β μ (ξ μ)
  rw [real_inner_self_eq_norm_sq] at hs
  have h1 : Real.exp (β * ‖ξ μ‖ ^ 2) ≤ Real.exp A := Real.exp_le_exp.mpr hsig
  have h2 : partition ξ β (ξ μ) ≤ 2 * Real.exp A := by rw [hs]; linarith
  calc Real.log (partition ξ β (ξ μ)) ≤ Real.log (2 * Real.exp A) :=
        Real.log_le_log (partition_pos ξ β (ξ μ)) h2
    _ = A + Real.log 2 := by
        rw [Real.log_mul (by norm_num) (Real.exp_pos A).ne', Real.log_exp]; ring

/-- **Lemma 17, third bound (lower).** `log Z` at the pattern is at least the log of the
noise sum. -/
theorem log_rest_le_log_partition (ξ : ι → E) (β : ℝ) (μ : ι)
    (hpos : 0 < restPartition ξ β μ (ξ μ)) :
    Real.log (restPartition ξ β μ (ξ μ)) ≤ Real.log (partition ξ β (ξ μ)) := by
  have hs := partition_split ξ β μ (ξ μ)
  have he := Real.exp_pos (β * ⟪ξ μ, ξ μ⟫)
  exact Real.log_le_log hpos (by rw [hs]; linarith)

/-- The margin `‖ξ^μ‖² ≥ F^μ_λ + m`, with `F^μ_λ = (1/λ) log Σ_{ν≠μ} exp(λ⟪ξ^μ, ξ^ν⟫)`,
in the exponential form used below. -/
theorem margin_of_log (ξ : ι → E) {lam m : ℝ} (hlam : 0 < lam) (μ : ι)
    (hpos : 0 < restPartition ξ lam μ (ξ μ))
    (h : Real.log (restPartition ξ lam μ (ξ μ)) / lam + m ≤ ‖ξ μ‖ ^ 2) :
    restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)) := by
  have h1 : Real.log (restPartition ξ lam μ (ξ μ)) ≤ lam * (‖ξ μ‖ ^ 2 - m) := by
    have h2 : Real.log (restPartition ξ lam μ (ξ μ)) / lam ≤ ‖ξ μ‖ ^ 2 - m := by linarith
    rw [div_le_iff₀ hlam] at h2
    linarith
  calc restPartition ξ lam μ (ξ μ)
      = Real.exp (Real.log (restPartition ξ lam μ (ξ μ))) := (Real.exp_log hpos).symm
    _ ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)) := Real.exp_le_exp.mpr h1

/-- **Lemma 16(c) with the margin.** `1 − a_μ(x) ≤ exp(λ(2M‖x − ξ^μ‖ − m))`. -/
theorem one_sub_weight_le_exp (ξ : ι → E) {lam M m : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m))) (x : E) :
    1 - weight ξ lam x μ ≤ Real.exp (lam * (2 * (M * ‖x - ξ μ‖) - m)) := by
  have h2 := one_sub_weight_le ξ lam μ x
  have h3 := restPartition_le_of_norm ξ hlam hM μ x (ξ μ)
  have h4 : ‖ξ μ‖ ^ 2 - M * ‖x - ξ μ‖ ≤ ⟪x, ξ μ⟫ := by
    have h := inner_sub_inner_le ξ hM (ξ μ) x μ
    rw [real_inner_self_eq_norm_sq, norm_sub_rev] at h
    linarith
  refine h2.trans ?_
  rw [div_le_iff₀ (Real.exp_pos _), ← Real.exp_add]
  calc restPartition ξ lam μ x
      ≤ Real.exp (lam * (M * ‖x - ξ μ‖)) * Real.exp (lam * (‖ξ μ‖ ^ 2 - m)) :=
        h3.trans (mul_le_mul_of_nonneg_left hmargin (Real.exp_pos _).le)
    _ = Real.exp (lam * (M * ‖x - ξ μ‖) + lam * (‖ξ μ‖ ^ 2 - m)) := (Real.exp_add _ _).symm
    _ ≤ Real.exp (lam * (2 * (M * ‖x - ξ μ‖) - m) + lam * ⟪x, ξ μ⟫) := by
        rw [Real.exp_le_exp]
        have h5 := mul_le_mul_of_nonneg_left h4 hlam
        linarith

/-- **Proposition 18(a), first bound.** If `‖ξ^μ‖² ≥ F^μ_λ + m`, `‖x − ξ^μ‖ ≤ r` and
`2Mr ≤ m/2`, then `1 − a_μ(x) ≤ exp(−λm/2)`. -/
theorem one_sub_weight_le_of_margin (ξ : ι → E) {lam M m r : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) (hr : 2 * (M * r) ≤ m / 2) :
    1 - weight ξ lam x μ ≤ Real.exp (-(lam * m / 2)) := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  refine (one_sub_weight_le_exp ξ hlam hM μ hmargin x).trans ?_
  rw [Real.exp_le_exp]
  have h1 : M * ‖x - ξ μ‖ ≤ M * r := mul_le_mul_of_nonneg_left hx hM0
  have h2 : 2 * (M * ‖x - ξ μ‖) - m ≤ -(m / 2) := by linarith
  have h3 := mul_le_mul_of_nonneg_left h2 hlam
  linarith

/-- **Proposition 18(a), second bound.** Under the same hypotheses,
`‖T(x) − ξ^μ‖ ≤ 2M exp(−λm/2)`. -/
theorem norm_update_sub_le_of_margin (ξ : ι → E) {lam M m r : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) (hr : 2 * (M * r) ≤ m / 2) :
    ‖update ξ lam x - ξ μ‖ ≤ 2 * M * Real.exp (-(lam * m / 2)) := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  calc ‖update ξ lam x - ξ μ‖ ≤ 2 * M * (1 - weight ξ lam x μ) :=
        norm_update_sub_le ξ lam μ x hM
    _ ≤ 2 * M * Real.exp (-(lam * m / 2)) :=
        mul_le_mul_of_nonneg_left (one_sub_weight_le_of_margin ξ hlam hM μ hmargin hx hr)
          (mul_nonneg (by norm_num) hM0)

/-- **Proposition 18(b), invariance.** If moreover `2M exp(−λm/2) ≤ r`, every iterate
`Tⁿ⁺¹(x)` of a point of the ball is within `2M exp(−λm/2)` of `ξ^μ`. -/
theorem iterate_update_near (ξ : ι → E) {lam M m r : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    (hr : 2 * (M * r) ≤ m / 2) (hsmall : 2 * M * Real.exp (-(lam * m / 2)) ≤ r)
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) (n : ℕ) :
    ‖(update ξ lam)^[n + 1] x - ξ μ‖ ≤ 2 * M * Real.exp (-(lam * m / 2)) := by
  induction n with
  | zero =>
    rw [zero_add, Function.iterate_one]
    exact norm_update_sub_le_of_margin ξ hlam hM μ hmargin hx hr
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact norm_update_sub_le_of_margin ξ hlam hM μ hmargin (ih.trans hsmall) hr

/-- A margin for `μ` bounds every overlap: `⟪ξ^μ, ξ^ν⟫ ≤ ‖ξ^μ‖² − m` for `ν ≠ μ`. -/
theorem inner_le_of_margin (ξ : ι → E) {lam m : ℝ} (hlam : 0 < lam) {μ ν : ι} (hne : ν ≠ μ)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m))) :
    ⟪ξ μ, ξ ν⟫ ≤ ‖ξ μ‖ ^ 2 - m := by
  have h := Real.exp_le_exp.mp ((exp_le_restPartition ξ lam hne (ξ μ)).trans hmargin)
  exact le_of_mul_le_mul_left h hlam

/-- **Proposition 18(c).** Two patterns with margin `m` are at distance at least `√(2m)`. -/
theorem norm_sq_sub_ge_of_margins (ξ : ι → E) {lam m : ℝ} (hlam : 0 < lam) {μ ν : ι}
    (hne : ν ≠ μ)
    (hμ : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    (hν : restPartition ξ lam ν (ξ ν) ≤ Real.exp (lam * (‖ξ ν‖ ^ 2 - m))) :
    2 * m ≤ ‖ξ μ - ξ ν‖ ^ 2 := by
  have h1 := inner_le_of_margin ξ hlam hne hμ
  have h2 := inner_le_of_margin ξ hlam (Ne.symm hne) hν
  rw [real_inner_comm (ξ μ) (ξ ν)] at h2
  have h3 := norm_sub_sq_real (ξ μ) (ξ ν)
  linarith

/-- **Proposition 18(c).** If `2r² < m`, no point is within `r` of both patterns. -/
theorem not_both_near (ξ : ι → E) {lam m r : ℝ} (hlam : 0 < lam) {μ ν : ι} (hne : ν ≠ μ)
    (hμ : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    (hν : restPartition ξ lam ν (ξ ν) ≤ Real.exp (lam * (‖ξ ν‖ ^ 2 - m)))
    (hr : 2 * r ^ 2 < m) (x : E) : ¬(‖x - ξ μ‖ ≤ r ∧ ‖x - ξ ν‖ ≤ r) := by
  rintro ⟨h1, h2⟩
  have h3 : ‖ξ μ - ξ ν‖ ≤ 2 * r := by
    calc ‖ξ μ - ξ ν‖ = ‖(x - ξ ν) - (x - ξ μ)‖ := by congr 1; abel
      _ ≤ ‖x - ξ ν‖ + ‖x - ξ μ‖ := norm_sub_le _ _
      _ ≤ 2 * r := by linarith
  have h4 : ‖ξ μ - ξ ν‖ ^ 2 ≤ (2 * r) ^ 2 := pow_le_pow_left₀ (norm_nonneg _) h3 2
  have h5 := norm_sq_sub_ge_of_margins ξ hlam hne hμ hν
  nlinarith

end Margin

/-! ## The contraction estimate (Proposition 18(b)) -/

theorem weight_le_one [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x : E) (μ : ι) :
    weight ξ lam x μ ≤ 1 :=
  calc weight ξ lam x μ ≤ ∑ κ, weight ξ lam x κ :=
        Finset.single_le_sum (f := fun κ => weight ξ lam x κ)
          (fun κ _ => weight_nonneg ξ lam x κ) (Finset.mem_univ μ)
    _ = 1 := sum_weight ξ lam x

theorem update_sub_eq [Nonempty ι] (ξ : ι → E) (lam : ℝ) (μ : ι) (x : E) :
    update ξ lam x - ξ μ = ∑ κ, weight ξ lam x κ • (ξ κ - ξ μ) := by
  simp only [update, smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, sum_weight,
    one_smul]

/-- `a_κ(x) ≤ exp(2λM‖x − y‖) a_κ(y)`. -/
theorem weight_le_exp_mul_weight [Nonempty ι] (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (x y : E) (κ : ι) :
    weight ξ lam x κ ≤ Real.exp (2 * (lam * (M * ‖x - y‖))) * weight ξ lam y κ := by
  have hZx := partition_pos ξ lam x
  have hZy := partition_pos ξ lam y
  have hnum := exp_inner_le ξ hlam hM x y κ
  have hden := partition_le_of_norm ξ hlam hM y x
  rw [norm_sub_rev y x] at hden
  have he : Real.exp (2 * (lam * (M * ‖x - y‖))) =
      Real.exp (lam * (M * ‖x - y‖)) * Real.exp (lam * (M * ‖x - y‖)) := by
    rw [← Real.exp_add, two_mul]
  have hw : 0 ≤ Real.exp (lam * ⟪y, ξ κ⟫) / partition ξ lam y :=
    div_nonneg (Real.exp_pos _).le hZy.le
  have ht := Real.exp_pos (lam * (M * ‖x - y‖))
  unfold weight
  rw [div_le_iff₀ hZx, he]
  calc Real.exp (lam * ⟪x, ξ κ⟫)
      ≤ Real.exp (lam * (M * ‖x - y‖)) * Real.exp (lam * ⟪y, ξ κ⟫) := hnum
    _ = Real.exp (lam * (M * ‖x - y‖)) *
          (Real.exp (lam * ⟪y, ξ κ⟫) / partition ξ lam y * partition ξ lam y) := by
        rw [div_mul_cancel₀ _ hZy.ne']
    _ ≤ Real.exp (lam * (M * ‖x - y‖)) *
          (Real.exp (lam * ⟪y, ξ κ⟫) / partition ξ lam y *
            (Real.exp (lam * (M * ‖x - y‖)) * partition ξ lam x)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hden hw) ht.le
    _ = Real.exp (lam * (M * ‖x - y‖)) * Real.exp (lam * (M * ‖x - y‖)) *
          (Real.exp (lam * ⟪y, ξ κ⟫) / partition ξ lam y) * partition ξ lam x := by ring

/-- `|a_κ(x) − a_κ(y)| ≤ (exp(2λM‖x − y‖) − 1) a_κ(y)`. -/
theorem abs_weight_sub_le [Nonempty ι] (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (x y : E) (κ : ι) :
    |weight ξ lam x κ - weight ξ lam y κ| ≤
      (Real.exp (2 * (lam * (M * ‖x - y‖))) - 1) * weight ξ lam y κ := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ κ)).trans (hM κ)
  have h1 := weight_le_exp_mul_weight ξ hlam hM x y κ
  have h2 := weight_le_exp_mul_weight ξ hlam hM y x κ
  rw [norm_sub_rev y x] at h2
  have hc1 : 1 ≤ Real.exp (2 * (lam * (M * ‖x - y‖))) :=
    Real.one_le_exp (mul_nonneg (by norm_num) (mul_nonneg hlam (mul_nonneg hM0 (norm_nonneg _))))
  obtain ⟨c, hc⟩ : ∃ c, c = Real.exp (2 * (lam * (M * ‖x - y‖))) := ⟨_, rfl⟩
  rw [← hc] at h1 h2 hc1 ⊢
  have hwy := weight_nonneg ξ lam y κ
  have hpos : 0 < c := lt_of_lt_of_le one_pos hc1
  have key : (2 - c) * weight ξ lam y κ ≤ weight ξ lam x κ := by
    have h3 : (2 - c) * c ≤ 1 := by nlinarith [sq_nonneg (c - 1)]
    have h4 : (2 - c) * c * weight ξ lam y κ ≤ 1 * weight ξ lam y κ :=
      mul_le_mul_of_nonneg_right h3 hwy
    have h5 : (2 - c) * weight ξ lam y κ * c ≤ weight ξ lam x κ * c := by linarith
    exact le_of_mul_le_mul_right h5 hpos
  rw [abs_le]
  constructor <;> linarith

/-- `exp t − 1 ≤ t exp t`. -/
theorem exp_sub_one_le (t : ℝ) : Real.exp t - 1 ≤ t * Real.exp t := by
  have h1 := Real.add_one_le_exp (-t)
  have hpos := Real.exp_pos t
  have hmul : Real.exp t * Real.exp (-t) = 1 := by
    rw [Real.exp_neg, mul_inv_cancel₀ hpos.ne']
  have h2 := mul_le_mul_of_nonneg_left h1 hpos.le
  rw [hmul] at h2
  linarith

section Contraction

variable [DecidableEq ι]

/-- `‖T(x) − T(y)‖ ≤ 2M (exp(2λM‖x − y‖) − 1)(1 − a_μ(y))`, for every `μ`. No
derivative is used. -/
theorem norm_update_sub_update_le (ξ : ι → E) {lam M : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι) (x y : E) :
    ‖update ξ lam x - update ξ lam y‖ ≤
      2 * M * (Real.exp (2 * (lam * (M * ‖x - y‖))) - 1) * (1 - weight ξ lam y μ) := by
  have _inst : Nonempty ι := ⟨μ⟩
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hdiff : update ξ lam x - update ξ lam y =
      ∑ κ, (weight ξ lam x κ - weight ξ lam y κ) • (ξ κ - ξ μ) := by
    have hx := update_sub_eq ξ lam μ x
    have hy := update_sub_eq ξ lam μ y
    calc update ξ lam x - update ξ lam y
        = (update ξ lam x - ξ μ) - (update ξ lam y - ξ μ) := by abel
      _ = ∑ κ, weight ξ lam x κ • (ξ κ - ξ μ) - ∑ κ, weight ξ lam y κ • (ξ κ - ξ μ) := by
          rw [hx, hy]
      _ = ∑ κ, (weight ξ lam x κ - weight ξ lam y κ) • (ξ κ - ξ μ) := by
          rw [← Finset.sum_sub_distrib]
          exact Finset.sum_congr rfl fun κ _ => (sub_smul _ _ _).symm
  have hc1 : 1 ≤ Real.exp (2 * (lam * (M * ‖x - y‖))) :=
    Real.one_le_exp (mul_nonneg (by norm_num) (mul_nonneg hlam (mul_nonneg hM0 (norm_nonneg _))))
  have hwy := weight_nonneg ξ lam y
  rw [hdiff]
  calc ‖∑ κ, (weight ξ lam x κ - weight ξ lam y κ) • (ξ κ - ξ μ)‖
      ≤ ∑ κ, ‖(weight ξ lam x κ - weight ξ lam y κ) • (ξ κ - ξ μ)‖ := norm_sum_le _ _
    _ = ∑ κ, |weight ξ lam x κ - weight ξ lam y κ| * ‖ξ κ - ξ μ‖ := by
        refine Finset.sum_congr rfl fun κ _ => ?_
        rw [norm_smul, Real.norm_eq_abs]
    _ = ∑ κ ∈ Finset.univ.erase μ, |weight ξ lam x κ - weight ξ lam y κ| * ‖ξ κ - ξ μ‖ :=
        (Finset.sum_erase _ (by simp)).symm
    _ ≤ ∑ κ ∈ Finset.univ.erase μ,
          (Real.exp (2 * (lam * (M * ‖x - y‖))) - 1) * weight ξ lam y κ * (2 * M) := by
        refine Finset.sum_le_sum fun κ _ => ?_
        have h1 := abs_weight_sub_le ξ hlam hM x y κ
        have h2 : ‖ξ κ - ξ μ‖ ≤ 2 * M := by
          calc ‖ξ κ - ξ μ‖ ≤ ‖ξ κ‖ + ‖ξ μ‖ := norm_sub_le _ _
            _ ≤ 2 * M := by linarith [hM κ, hM μ]
        exact mul_le_mul h1 h2 (norm_nonneg _) (mul_nonneg (by linarith) (hwy κ))
    _ = 2 * M * (Real.exp (2 * (lam * (M * ‖x - y‖))) - 1) * (1 - weight ξ lam y μ) := by
        rw [← Finset.sum_mul, ← Finset.mul_sum, Finset.sum_erase_eq_sub (Finset.mem_univ μ),
          sum_weight]
        ring

/-- **Proposition 18(b), contraction.** If `‖ξ^μ‖² ≥ F^μ_λ + m` and `6Mr ≤ m/2`, then on
the ball of radius `r` around `ξ^μ` the update is Lipschitz with constant
`4 λ M² exp(−λm/2)`. -/
theorem update_lipschitz_near (ξ : ι → E) {lam M m r : ℝ} (hlam : 0 ≤ lam)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    (hr : 6 * (M * r) ≤ m / 2) {x y : E} (hx : ‖x - ξ μ‖ ≤ r) (hy : ‖y - ξ μ‖ ≤ r) :
    ‖update ξ lam x - update ξ lam y‖ ≤
      4 * lam * M ^ 2 * Real.exp (-(lam * m / 2)) * ‖x - y‖ := by
  have _inst : Nonempty ι := ⟨μ⟩
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have h1 := norm_update_sub_update_le ξ hlam hM μ x y
  have h2 := one_sub_weight_le_exp ξ hlam hM μ hmargin y
  have hw0 : 0 ≤ 1 - weight ξ lam y μ := sub_nonneg.mpr (weight_le_one ξ lam y μ)
  have hxy : ‖x - y‖ ≤ 2 * r := by
    calc ‖x - y‖ = ‖(x - ξ μ) - (y - ξ μ)‖ := by congr 1; abel
      _ ≤ ‖x - ξ μ‖ + ‖y - ξ μ‖ := norm_sub_le _ _
      _ ≤ 2 * r := by linarith
  obtain ⟨t, ht⟩ : ∃ t, t = 2 * (lam * (M * ‖x - y‖)) := ⟨_, rfl⟩
  have ht0 : 0 ≤ t := by
    rw [ht]
    exact mul_nonneg (by norm_num) (mul_nonneg hlam (mul_nonneg hM0 (norm_nonneg _)))
  have htle : t ≤ lam * (4 * (M * r)) := by
    have h3 := mul_le_mul_of_nonneg_left hxy hM0
    have h4 := mul_le_mul_of_nonneg_left h3 hlam
    rw [ht]
    linarith
  have hexp := exp_sub_one_le t
  have hA : 1 - weight ξ lam y μ ≤ Real.exp (lam * (2 * (M * r) - m)) := by
    refine h2.trans ?_
    rw [Real.exp_le_exp]
    have h3 := mul_le_mul_of_nonneg_left hy hM0
    have h4 : 2 * (M * ‖y - ξ μ‖) - m ≤ 2 * (M * r) - m := by linarith
    exact mul_le_mul_of_nonneg_left h4 hlam
  have hB : Real.exp t ≤ Real.exp (lam * (4 * (M * r))) := Real.exp_le_exp.mpr htle
  have hprod : Real.exp (lam * (4 * (M * r))) * Real.exp (lam * (2 * (M * r) - m)) ≤
      Real.exp (-(lam * m / 2)) := by
    rw [← Real.exp_add, Real.exp_le_exp]
    have h3 : 4 * (M * r) + (2 * (M * r) - m) ≤ -(m / 2) := by linarith
    have h4 := mul_le_mul_of_nonneg_left h3 hlam
    linarith
  rw [← ht] at h1
  have hE0 := Real.exp_pos t
  have hstep : (Real.exp t - 1) * (1 - weight ξ lam y μ) ≤ t * Real.exp (-(lam * m / 2)) := by
    calc (Real.exp t - 1) * (1 - weight ξ lam y μ)
        ≤ t * Real.exp t * Real.exp (lam * (2 * (M * r) - m)) :=
          mul_le_mul hexp hA hw0 (mul_nonneg ht0 hE0.le)
      _ ≤ t * Real.exp (lam * (4 * (M * r))) * Real.exp (lam * (2 * (M * r) - m)) :=
          mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hB ht0) (Real.exp_pos _).le
      _ = t * (Real.exp (lam * (4 * (M * r))) * Real.exp (lam * (2 * (M * r) - m))) := by ring
      _ ≤ t * Real.exp (-(lam * m / 2)) := mul_le_mul_of_nonneg_left hprod ht0
  calc ‖update ξ lam x - update ξ lam y‖
      ≤ 2 * M * (Real.exp t - 1) * (1 - weight ξ lam y μ) := h1
    _ = 2 * M * ((Real.exp t - 1) * (1 - weight ξ lam y μ)) := by ring
    _ ≤ 2 * M * (t * Real.exp (-(lam * m / 2))) :=
        mul_le_mul_of_nonneg_left hstep (mul_nonneg (by norm_num) hM0)
    _ = 4 * lam * M ^ 2 * Real.exp (-(lam * m / 2)) * ‖x - y‖ := by rw [ht]; ring

/-- **Proposition 18(b).** If `‖ξ^μ‖² ≥ F^μ_λ + m`, `6Mr ≤ m/2`, `2M exp(−λm/2) ≤ r` and
`4λM² exp(−λm/2) < 1`, then `T` has a fixed point in the closed ball of radius `r`
around `ξ^μ`, it is the only one there, and the iterates of every point of the ball
converge to it. -/
theorem exists_unique_fixedPoint [CompleteSpace E] (ξ : ι → E) {lam M m r : ℝ}
    (hlam : 0 ≤ lam) (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : restPartition ξ lam μ (ξ μ) ≤ Real.exp (lam * (‖ξ μ‖ ^ 2 - m)))
    (hr0 : 0 ≤ r) (hr : 6 * (M * r) ≤ m / 2)
    (hsmall : 2 * M * Real.exp (-(lam * m / 2)) ≤ r)
    (hK : 4 * lam * M ^ 2 * Real.exp (-(lam * m / 2)) < 1) :
    ∃ y : E, ‖y - ξ μ‖ ≤ r ∧ update ξ lam y = y ∧
      (∀ z : E, ‖z - ξ μ‖ ≤ r → update ξ lam z = z → z = y) ∧
      ∀ x : E, ‖x - ξ μ‖ ≤ r →
        Filter.Tendsto (fun n => (update ξ lam)^[n] x) Filter.atTop (nhds y) := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hMr : 0 ≤ M * r := mul_nonneg hM0 hr0
  have hr2 : 2 * (M * r) ≤ m / 2 := by linarith
  obtain ⟨Kr, hKr⟩ : ∃ Kr, Kr = 4 * lam * M ^ 2 * Real.exp (-(lam * m / 2)) := ⟨_, rfl⟩
  have hKr0 : 0 ≤ Kr := by
    rw [hKr]
    exact mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) hlam) (sq_nonneg M))
      (Real.exp_pos _).le
  have hKlt : Kr < 1 := by rw [hKr]; exact hK
  have hLip : ∀ x y : E, ‖x - ξ μ‖ ≤ r → ‖y - ξ μ‖ ≤ r →
      ‖update ξ lam x - update ξ lam y‖ ≤ Kr * ‖x - y‖ := by
    intro x y hx hy
    rw [hKr]
    exact update_lipschitz_near ξ hlam hM μ hmargin hr hx hy
  have hmaps : ∀ x : E, ‖x - ξ μ‖ ≤ r → ‖update ξ lam x - ξ μ‖ ≤ r := fun x hx =>
    (norm_update_sub_le_of_margin ξ hlam hM μ hmargin hx hr2).trans hsmall
  have huniq : ∀ y z : E, ‖y - ξ μ‖ ≤ r → ‖z - ξ μ‖ ≤ r →
      update ξ lam y = y → update ξ lam z = z → z = y := by
    intro y z hy hz hfy hfz
    have h := hLip z y hz hy
    rw [hfz, hfy] at h
    have h1 : (1 - Kr) * ‖z - y‖ ≤ 0 := by linarith
    have h2 : 0 < 1 - Kr := by linarith
    have h3 : ‖z - y‖ ≤ 0 := by
      by_contra hcon
      have h4 := mul_pos h2 (not_le.mp hcon)
      linarith
    have h4 : ‖z - y‖ = 0 := le_antisymm h3 (norm_nonneg _)
    exact sub_eq_zero.mp (norm_eq_zero.mp h4)
  have hmem : ∀ x : E, x ∈ Metric.closedBall (ξ μ) r ↔ ‖x - ξ μ‖ ≤ r := fun x => by
    rw [Metric.mem_closedBall, dist_eq_norm]
  have hsc : IsComplete (Metric.closedBall (ξ μ) r) := Metric.isClosed_closedBall.isComplete
  have hsf : Set.MapsTo (update ξ lam) (Metric.closedBall (ξ μ) r)
      (Metric.closedBall (ξ μ) r) := fun x hx => (hmem _).2 (hmaps x ((hmem x).1 hx))
  obtain ⟨K, hKdef⟩ : ∃ K : NNReal, (K : ℝ) = Kr := ⟨⟨Kr, hKr0⟩, rfl⟩
  have hK1 : K < 1 := by
    rw [← NNReal.coe_lt_coe, hKdef, NNReal.coe_one]
    exact hKlt
  have hcontr : ContractingWith K
      (hsf.restrict (update ξ lam) (Metric.closedBall (ξ μ) r) (Metric.closedBall (ξ μ) r)) := by
    refine ⟨hK1, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
    rw [hKdef]
    have h := hLip x.1 y.1 ((hmem _).1 x.2) ((hmem _).1 y.2)
    rw [← dist_eq_norm, ← dist_eq_norm] at h
    exact h
  have hcenter : ξ μ ∈ Metric.closedBall (ξ μ) r :=
    (hmem _).2 (by rw [sub_self, norm_zero]; exact hr0)
  obtain ⟨y, hys, hfy, -, -⟩ :=
    ContractingWith.exists_fixedPoint' hsc hsf hcontr hcenter (edist_ne_top _ _)
  have hfy' : update ξ lam y = y := hfy
  refine ⟨y, (hmem y).1 hys, hfy', fun z hz hfz => huniq y z ((hmem y).1 hys) hz hfy' hfz,
    fun x hx => ?_⟩
  obtain ⟨y', hys', hfy2, hty, -⟩ :=
    ContractingWith.exists_fixedPoint' hsc hsf hcontr ((hmem x).2 hx) (edist_ne_top _ _)
  have hfy2' : update ξ lam y' = y' := hfy2
  have hyy : y' = y := huniq y y' ((hmem y).1 hys) ((hmem y').1 hys') hfy' hfy2'
  rw [hyy] at hty
  exact hty

end Contraction

/-! ## The case `λ = ∞` (Proposition 18(a)) -/

omit [Fintype ι] in
/-- If `⟪ξ^μ, ξ^ν⟫ ≤ ‖ξ^μ‖² − m` for all `ν ≠ μ` and `2Mr < m`, then for every `x`
within `r` of `ξ^μ` the pattern `μ` is the strict maximiser of `⟪x, ξ^ν⟫`, so the
`λ = ∞` update sends `x` to `ξ^μ`. -/
theorem argmax_of_margin (ξ : ι → E) {M m r : ℝ} (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hmargin : ∀ ν, ν ≠ μ → ⟪ξ μ, ξ ν⟫ ≤ ‖ξ μ‖ ^ 2 - m) (hr : 2 * (M * r) < m)
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) (ν : ι) (hne : ν ≠ μ) : ⟪x, ξ ν⟫ < ⟪x, ξ μ⟫ := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have h1 := inner_sub_inner_le ξ hM x (ξ μ) ν
  have h2 := inner_sub_inner_le ξ hM (ξ μ) x μ
  rw [real_inner_self_eq_norm_sq, norm_sub_rev] at h2
  have h3 := mul_le_mul_of_nonneg_left hx hM0
  have h4 := hmargin ν hne
  linarith

/-! ## Leaving the neighbourhood (Lemma 16(d), Lemma 19, Proposition 20) -/

/-- **Lemma 19.** If `‖p‖ ≤ M`, `‖x − p‖ ≤ r` and `|⟪x, y − p⟫| ≥ c > r(M + r)`, then
`‖y − p‖ > r`. -/
theorem not_near_of_inner {p x y : E} {M c r : ℝ} (hp : ‖p‖ ≤ M) (hx : ‖x - p‖ ≤ r)
    (hinner : c ≤ |⟪x, y - p⟫|) (hc : r * (M + r) < c) : r < ‖y - p‖ := by
  by_contra hneg
  have hcon : ‖y - p‖ ≤ r := not_lt.mp hneg
  have hxn : ‖x‖ ≤ M + r := by
    calc ‖x‖ = ‖p + (x - p)‖ := by congr 1; abel
      _ ≤ ‖p‖ + ‖x - p‖ := norm_add_le _ _
      _ ≤ M + r := add_le_add hp hx
  have h1 := abs_real_inner_le_norm x (y - p)
  have h2 : ‖x‖ * ‖y - p‖ ≤ (M + r) * r :=
    mul_le_mul hxn hcon (norm_nonneg _) ((norm_nonneg _).trans hxn)
  linarith

omit [Fintype ι] in
/-- **`λ = ∞`, case (O) of Proposition 20.** If a competitor `ν` has
`⟪ξ^μ, ξ^ν⟫ ≥ ‖ξ^μ‖² + g`, then for `x` within `r` of `ξ^μ` every pattern `κ` whose
overlap with `x` is at least that of `ν`, in particular the maximiser, is farther than
`r` from `ξ^μ`. -/
theorem competitor_far_of_gap (ξ : ι → E) {M g r : ℝ} (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ ν κ : ι)
    (hgap : ‖ξ μ‖ ^ 2 + g ≤ ⟪ξ μ, ξ ν⟫) (hc : r * (M + r) < g - 2 * (M * r))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) (hκ : ⟪x, ξ ν⟫ ≤ ⟪x, ξ κ⟫) : r < ‖ξ κ - ξ μ‖ := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have h1 := inner_sub_inner_le ξ hM (ξ μ) x ν
  rw [norm_sub_rev] at h1
  have h2 := inner_sub_inner_le ξ hM x (ξ μ) μ
  rw [real_inner_self_eq_norm_sq] at h2
  have h3 := mul_le_mul_of_nonneg_left hx hM0
  refine not_near_of_inner (hM μ) hx ?_ hc
  rw [inner_sub_right]
  exact le_trans (by linarith) (le_abs_self _)

/-- **Lemma 16(d).** For every real `β`,
`log Z_x(λ) + (β − λ)⟪T(x), x⟫ ≤ log Z_x(β)`: the function `β ↦ log Z_x(β)` lies above
its tangent at `λ`, whose slope is `⟪T(x), x⟫`. -/
theorem log_partition_add_le [Nonempty ι] (ξ : ι → E) {lam : ℝ} (hlam : 0 < lam) (β : ℝ)
    (x : E) :
    Real.log (partition ξ lam x) + (β - lam) * ⟪update ξ lam x, x⟫ ≤
      Real.log (partition ξ β x) := by
  have hc : lam * (β / lam) = β := by
    rw [mul_div_assoc']; exact mul_div_cancel_left₀ β hlam.ne'
  have hg := gibbs ξ lam x ((β / lam) • x)
  have hpart : partition ξ lam ((β / lam) • x) = partition ξ β x := by
    unfold partition
    refine Finset.sum_congr rfl fun κ _ => ?_
    rw [real_inner_smul_left, ← mul_assoc, hc]
  have hin : lam * ⟪update ξ lam x, (β / lam) • x - x⟫ =
      (β - lam) * ⟪update ξ lam x, x⟫ := by
    rw [inner_sub_right, real_inner_smul_right, mul_sub, ← mul_assoc, hc]
    ring
  unfold freeEnergy at hg
  rw [hpart] at hg
  linarith

/-- **Lemma 16(d), lower chord.** -/
theorem inner_update_ge_chord [Nonempty ι] (ξ : ι → E) {lam lam'' : ℝ} (hlam : 0 < lam)
    (hlt : lam'' < lam) (x : E) :
    (Real.log (partition ξ lam x) - Real.log (partition ξ lam'' x)) / (lam - lam'') ≤
      ⟪update ξ lam x, x⟫ := by
  have h := log_partition_add_le ξ hlam lam'' x
  rw [div_le_iff₀ (sub_pos.mpr hlt)]
  linarith

/-- **Lemma 16(d), upper chord.** -/
theorem inner_update_le_chord [Nonempty ι] (ξ : ι → E) {lam lam' : ℝ} (hlam : 0 < lam)
    (hlt : lam < lam') (x : E) :
    ⟪update ξ lam x, x⟫ ≤
      (Real.log (partition ξ lam' x) - Real.log (partition ξ lam x)) / (lam' - lam) := by
  have h := log_partition_add_le ξ hlam lam' x
  rw [le_div_iff₀ (sub_pos.mpr hlt)]
  linarith

/-- **The lower slope bound behind cases (O) and (F) of Proposition 20.** A lower bound
`L` on `log Z` at the pattern at strength `λ` and an upper bound `U` at a smaller strength
`λ''` bound `⟪T(x), x⟫` from below on the ball of radius `r`. -/
theorem inner_update_ge_of_bounds (ξ : ι → E) {lam lam'' M r B L U : ℝ}
    (hlam'' : 0 ≤ lam'') (hlt : lam'' < lam) (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι) {x : E}
    (hx : ‖x - ξ μ‖ ≤ r) (hB : M * r ≤ B)
    (hL : L ≤ Real.log (partition ξ lam (ξ μ)))
    (hU : Real.log (partition ξ lam'' (ξ μ)) ≤ U) :
    (L - U - (lam + lam'') * B) / (lam - lam'') ≤ ⟪update ξ lam x, x⟫ := by
  have _inst : Nonempty ι := ⟨μ⟩
  have hlam : 0 < lam := lt_of_le_of_lt hlam'' hlt
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hd : 0 < lam - lam'' := sub_pos.mpr hlt
  have h1 := inner_update_ge_chord ξ hlam hlt x
  rw [div_le_iff₀ hd] at h1
  have h2 := (abs_le.mp (abs_log_partition_sub_le ξ hlam.le hM x (ξ μ))).1
  have h3 := (abs_le.mp (abs_log_partition_sub_le ξ hlam'' hM x (ξ μ))).2
  have h4 : M * ‖x - ξ μ‖ ≤ B := (mul_le_mul_of_nonneg_left hx hM0).trans hB
  have h5 := mul_le_mul_of_nonneg_left h4 hlam.le
  have h6 := mul_le_mul_of_nonneg_left h4 hlam''
  rw [div_le_iff₀ hd]
  linarith

/-- **The upper slope bound behind case (B) of Proposition 20.** -/
theorem inner_update_le_of_bounds (ξ : ι → E) {lam lam' M r B L U : ℝ} (hlam : 0 < lam)
    (hlt : lam < lam') (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι) {x : E} (hx : ‖x - ξ μ‖ ≤ r)
    (hB : M * r ≤ B)
    (hL : L ≤ Real.log (partition ξ lam (ξ μ)))
    (hU : Real.log (partition ξ lam' (ξ μ)) ≤ U) :
    ⟪update ξ lam x, x⟫ ≤ (U - L + (lam + lam') * B) / (lam' - lam) := by
  have _inst : Nonempty ι := ⟨μ⟩
  have hlam' : 0 < lam' := hlam.trans hlt
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hd : 0 < lam' - lam := sub_pos.mpr hlt
  have h1 := inner_update_le_chord ξ hlam hlt x
  rw [le_div_iff₀ hd] at h1
  have h2 := (abs_le.mp (abs_log_partition_sub_le ξ hlam.le hM x (ξ μ))).1
  have h3 := (abs_le.mp (abs_log_partition_sub_le ξ hlam'.le hM x (ξ μ))).2
  have h4 : M * ‖x - ξ μ‖ ≤ B := (mul_le_mul_of_nonneg_left hx hM0).trans hB
  have h5 := mul_le_mul_of_nonneg_left h4 hlam.le
  have h6 := mul_le_mul_of_nonneg_left h4 hlam'.le
  rw [le_div_iff₀ hd]
  linarith

/-- **Proposition 20, case (O), finite `λ`, in terms of the partition function.** Suppose
a competitor `ν` has `⟪ξ^μ, ξ^ν⟫ ≥ ‖ξ^μ‖² + g`, and at a smaller strength `λ''` the
partition function at the pattern satisfies `log Z ≤ λ''(⟪ξ^μ, ξ^ν⟫ + e) + log 2`. If
`Mr ≤ B`, `r(M + r) ≤ D` and `D` is below the displayed constant, then `T` maps the ball
of radius `r` around `ξ^μ` outside itself. -/
theorem update_leaves_of_competitor (ξ : ι → E) {lam lam'' M r B D e g : ℝ}
    (hlam'' : 0 ≤ lam'') (hlt : lam'' < lam) (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ ν : ι)
    (hgap : ‖ξ μ‖ ^ 2 + g ≤ ⟪ξ μ, ξ ν⟫)
    (hU : Real.log (partition ξ lam'' (ξ μ)) ≤ lam'' * (⟪ξ μ, ξ ν⟫ + e) + Real.log 2)
    (hB : M * r ≤ B) (hD : r * (M + r) ≤ D)
    (hc : D < g - B - ((lam + lam'') * B + lam'' * e + Real.log 2) / (lam - lam''))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) : r < ‖update ξ lam x - ξ μ‖ := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hd : 0 < lam - lam'' := sub_pos.mpr hlt
  have hL := inner_le_log_partition ξ lam (ξ μ) ν
  have h1 := inner_update_ge_of_bounds ξ hlam'' hlt hM μ hx hB hL hU
  rw [div_le_iff₀ hd] at h1
  obtain ⟨Q, hQ⟩ : ∃ Q,
      Q = ((lam + lam'') * B + lam'' * e + Real.log 2) / (lam - lam'') := ⟨_, rfl⟩
  have hQm : Q * (lam - lam'') = (lam + lam'') * B + lam'' * e + Real.log 2 := by
    rw [hQ]; exact div_mul_cancel₀ _ hd.ne'
  rw [← hQ] at hc
  have h3 : ⟪ξ μ, ξ ν⟫ - Q ≤ ⟪update ξ lam x, x⟫ := by
    have h : (⟪ξ μ, ξ ν⟫ - Q) * (lam - lam'') ≤ ⟪update ξ lam x, x⟫ * (lam - lam'') := by
      linarith
    exact le_of_mul_le_mul_right h hd
  have h2 := inner_sub_inner_le ξ hM x (ξ μ) μ
  rw [real_inner_self_eq_norm_sq] at h2
  have h4 : M * ‖x - ξ μ‖ ≤ B := (mul_le_mul_of_nonneg_left hx hM0).trans hB
  refine not_near_of_inner (hM μ) hx ?_ (lt_of_le_of_lt hD hc)
  rw [inner_sub_right, real_inner_comm (update ξ lam x) x]
  exact le_trans (by linarith) (le_abs_self _)

/-- **Proposition 20, case (B), in terms of the partition function.** Suppose that at the
pattern `log Z ≥ a + λ²‖ξ^μ‖²/2 − λe` at strength `λ` and
`log Z ≤ a + λ'²‖ξ^μ‖²/2 + λ'e + log 2` at a larger strength `λ'`. Then
`⟪T(x), x⟫ ≤ ((λ + λ')/2)‖ξ^μ‖² + error`, and `T` maps the ball of radius `r` around
`ξ^μ` outside itself as soon as `D ≥ r(M + r)` is below the displayed constant. -/
theorem update_leaves_of_bulk (ξ : ι → E) {lam lam' M r B D e a : ℝ} (hlam : 0 < lam)
    (hlt : lam < lam') (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ : ι)
    (hL : a + lam ^ 2 * ‖ξ μ‖ ^ 2 / 2 - lam * e ≤ Real.log (partition ξ lam (ξ μ)))
    (hU : Real.log (partition ξ lam' (ξ μ)) ≤
      a + lam' ^ 2 * ‖ξ μ‖ ^ 2 / 2 + lam' * e + Real.log 2)
    (hB : M * r ≤ B) (hD : r * (M + r) ≤ D)
    (hc : D <
      (1 - (lam + lam') / 2) * ‖ξ μ‖ ^ 2 - B -
        ((lam + lam') * (e + B) + Real.log 2) / (lam' - lam))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) : r < ‖update ξ lam x - ξ μ‖ := by
  have hM0 : 0 ≤ M := (norm_nonneg (ξ μ)).trans (hM μ)
  have hd : 0 < lam' - lam := sub_pos.mpr hlt
  have h1 := inner_update_le_of_bounds ξ hlam hlt hM μ hx hB hL hU
  rw [le_div_iff₀ hd] at h1
  obtain ⟨Q, hQ⟩ : ∃ Q,
      Q = ((lam + lam') * (e + B) + Real.log 2) / (lam' - lam) := ⟨_, rfl⟩
  have hQm : Q * (lam' - lam) = (lam + lam') * (e + B) + Real.log 2 := by
    rw [hQ]; exact div_mul_cancel₀ _ hd.ne'
  rw [← hQ] at hc
  have h3 : ⟪update ξ lam x, x⟫ ≤ (lam + lam') / 2 * ‖ξ μ‖ ^ 2 + Q := by
    have h : ⟪update ξ lam x, x⟫ * (lam' - lam) ≤
        ((lam + lam') / 2 * ‖ξ μ‖ ^ 2 + Q) * (lam' - lam) := by
      linarith
    exact le_of_mul_le_mul_right h hd
  have h2 := inner_sub_inner_le ξ hM (ξ μ) x μ
  rw [real_inner_self_eq_norm_sq, norm_sub_rev] at h2
  have h4 : M * ‖x - ξ μ‖ ≤ B := (mul_le_mul_of_nonneg_left hx hM0).trans hB
  refine not_near_of_inner (hM μ) hx ?_ (lt_of_le_of_lt hD hc)
  rw [inner_sub_right, real_inner_comm (update ξ lam x) x, abs_sub_comm]
  exact le_trans (by linarith) (le_abs_self _)

/-! ## The typical noise level `φ` and cases (O) and (B) of Proposition 20 -/

/-- The typical noise level of the note, equation (8):
`φ_{α,β}(s) = α/β + βs/2` if `β²s < 2α`, and `√(2αs)` otherwise. -/
noncomputable def phi (α β s : ℝ) : ℝ :=
  if β ^ 2 * s < 2 * α then α / β + β * s / 2 else Real.sqrt (2 * α * s)

/-- **Lemma 6(d), upper bound.** For `0 < β' < β`,
`φ_{β'}(s) − φ_β(s) ≤ α(1/β' − 1/β)`. -/
theorem phi_sub_le {α β' β s : ℝ} (hα : 0 < α) (hs : 0 < s) (hβ' : 0 < β') (hlt : β' < β) :
    phi α β' s - phi α β s ≤ α * (1 / β' - 1 / β) := by
  have hβ : 0 < β := hβ'.trans hlt
  have e : α * (1 / β' - 1 / β) = α / β' - α / β := by ring
  have hinv : 1 / β ≤ 1 / β' := one_div_le_one_div_of_le hβ' hlt.le
  unfold phi
  by_cases h1 : β' ^ 2 * s < 2 * α
  · by_cases h2 : β ^ 2 * s < 2 * α
    · rw [ite_eq_left h1, ite_eq_left h2, e]
      have h3 := mul_lt_mul_of_pos_right hlt hs
      linarith
    · rw [ite_eq_left h1, ite_eq_right h2, e]
      have h2' : 2 * α ≤ β ^ 2 * s := not_lt.mp h2
      have hu1 : β' * s < Real.sqrt (2 * α * s) := by
        rw [Real.lt_sqrt (mul_pos hβ' hs).le]
        have h3 := mul_lt_mul_of_pos_right h1 hs
        have e2 : (β' * s) ^ 2 = β' ^ 2 * s * s := by ring
        rw [e2]
        exact h3
      have hu2 : 2 * α / β ≤ Real.sqrt (2 * α * s) := by
        apply Real.le_sqrt_of_sq_le
        rw [div_pow, div_le_iff₀ (pow_pos hβ 2)]
        nlinarith [mul_le_mul_of_nonneg_left h2' (mul_pos (by norm_num : (0 : ℝ) < 2) hα).le]
      have e3 : α / β = 2 * α / β / 2 := by ring
      linarith
  · by_cases h2 : β ^ 2 * s < 2 * α
    · exfalso
      have h3 : β' ^ 2 < β ^ 2 := by
        nlinarith [mul_pos (sub_pos.mpr hlt) (add_pos hβ hβ')]
      have h4 := mul_lt_mul_of_pos_right h3 hs
      linarith [not_lt.mp h1]
    · rw [ite_eq_right h1, ite_eq_right h2, sub_self]
      exact mul_nonneg hα.le (sub_nonneg.mpr hinv)

/-- **Lemma 6(c), for `λ < 1`.** If `φ_λ(s) > s` then `λ(2 − λ)s < 2α`, that is,
`s < s₀ = α/(λ(1 − λ/2))`. -/
theorem lt_of_phi_gt {α lam s : ℝ} (hs : 0 < s) (hlam : 0 < lam) (hlam1 : lam < 1)
    (h : s < phi α lam s) : lam * (2 - lam) * s < 2 * α := by
  unfold phi at h
  by_cases hc : lam ^ 2 * s < 2 * α
  · rw [ite_eq_left hc] at h
    have h1 := mul_lt_mul_of_pos_left h hlam
    have e : lam * (α / lam + lam * s / 2) = lam * (α / lam) + lam ^ 2 * s / 2 := by ring
    have e1 : lam * (α / lam) = α := by
      rw [mul_div_assoc']; exact mul_div_cancel_left₀ α hlam.ne'
    rw [e, e1] at h1
    linarith
  · rw [ite_eq_right hc] at h
    exfalso
    have hsq : s ^ 2 < 2 * α * s := (Real.lt_sqrt hs.le).mp h
    have h1 : s < 2 * α := by nlinarith
    have h2 : lam ^ 2 < 1 := by nlinarith [mul_pos hlam (sub_pos.mpr hlam1)]
    have h3 : lam ^ 2 * s < 1 * s := mul_lt_mul_of_pos_right h2 hs
    linarith [not_lt.mp hc]

section Cases

variable [DecidableEq ι]

/-- **Proposition 20, case (O), finite `λ`.** Write `‖ξ^μ‖² = s n` and let `ν ≠ μ` have
overlap `⟪ξ^μ, ξ^ν⟫ = K n` with `K ≥ max{s, φ_λ(s)} + γ`. Let `0 < λ'' < λ` with
`α(1/λ'' − 1/λ) ≤ γ/4`, and assume the upper bound of the noise control (N2) at `λ''`:
`log Σ_{κ≠μ} exp(λ''⟪ξ^μ, ξ^κ⟫) ≤ λ'' n (max{φ_{λ''}(s), K} + η)`. If `Mr ≤ bn`,
`r(M + r) ≤ dn` and the displayed smallness condition holds, then `T` maps the ball of
radius `r` around `ξ^μ` outside itself. -/
theorem update_leaves_caseO (ξ : ι → E) {α lam lam'' M r n s K η γ b d : ℝ}
    (hα : 0 < α) (hn : 0 < n) (hs0 : 0 < s) (hγ : 0 < γ) (hη : 0 ≤ η)
    (hlam'' : 0 < lam'') (hlt : lam'' < lam)
    (hchoice : α * (1 / lam'' - 1 / lam) ≤ γ / 4)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ ν : ι) (hne : ν ≠ μ)
    (hs : ‖ξ μ‖ ^ 2 = s * n) (hK : ⟪ξ μ, ξ ν⟫ = K * n)
    (hO : max s (phi α lam s) + γ ≤ K)
    (hN2 : Real.log (restPartition ξ lam'' μ (ξ μ)) ≤
      lam'' * n * (max (phi α lam'' s) K + η))
    (hB : M * r ≤ b * n) (hD : r * (M + r) ≤ d * n)
    (hsmall : d * n + b * n +
      ((lam + lam'') * (b * n) + lam'' * (η * n) + Real.log 2) / (lam - lam'') < γ * n)
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) : r < ‖update ξ lam x - ξ μ‖ := by
  have hsK : s + γ ≤ K := by linarith [le_max_left s (phi α lam s)]
  have hφK : phi α lam s + γ ≤ K := by linarith [le_max_right s (phi α lam s)]
  have hφ'' : phi α lam'' s ≤ K := by
    have h := phi_sub_le hα hs0 hlam'' hlt
    linarith
  rw [max_eq_right hφ''] at hN2
  have hpos : 0 < restPartition ξ lam'' μ (ξ μ) :=
    lt_of_lt_of_le (Real.exp_pos _) (exp_le_restPartition ξ lam'' hne (ξ μ))
  have hrest : restPartition ξ lam'' μ (ξ μ) ≤ Real.exp (lam'' * n * (K + η)) := by
    calc restPartition ξ lam'' μ (ξ μ)
        = Real.exp (Real.log (restPartition ξ lam'' μ (ξ μ))) := (Real.exp_log hpos).symm
      _ ≤ Real.exp (lam'' * n * (K + η)) := Real.exp_le_exp.mpr hN2
  have hsig : lam'' * ‖ξ μ‖ ^ 2 ≤ lam'' * n * (K + η) := by
    rw [hs]
    have h1 : s ≤ K + η := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 (mul_pos hlam'' hn).le
    linarith
  have hU0 := log_partition_le_of_le ξ lam'' μ hsig hrest
  have hU : Real.log (partition ξ lam'' (ξ μ)) ≤
      lam'' * (⟪ξ μ, ξ ν⟫ + η * n) + Real.log 2 := by
    rw [hK]
    linarith
  have hgap : ‖ξ μ‖ ^ 2 + γ * n ≤ ⟪ξ μ, ξ ν⟫ := by
    rw [hs, hK]
    have h1 := mul_le_mul_of_nonneg_right hsK hn.le
    linarith
  have hc : d * n < γ * n - b * n -
      ((lam + lam'') * (b * n) + lam'' * (η * n) + Real.log 2) / (lam - lam'') := by
    linarith
  exact update_leaves_of_competitor ξ hlam''.le hlt hM μ ν hgap hU hB hD hc hx

/-- **Proposition 20, case (B).** Let `λ < 1`, write `‖ξ^μ‖² = s n`, and suppose
`φ_λ(s) ≥ max{s, K} + γ`. Let `λ < λ'` with `λ'² ≤ λ(2 − λ)` and
`α(1/λ − 1/λ') ≤ γ/2`, and assume the noise control (N2): the lower bound at `λ` and the
upper bound at `λ'`. If `Mr ≤ bn`, `r(M + r) ≤ dn` and the displayed smallness condition
holds, then `T` maps the ball of radius `r` around `ξ^μ` outside itself. The pattern `ν`
only serves to make the noise sum nonempty. -/
theorem update_leaves_caseB (ξ : ι → E) {α lam lam' M r n s K η γ b d : ℝ}
    (hα : 0 < α) (hn : 0 < n) (hs0 : 0 < s) (hγ : 0 < γ) (hη : 0 ≤ η)
    (hlam : 0 < lam) (hlam1 : lam < 1) (hlt : lam < lam')
    (hlam' : lam' ^ 2 ≤ lam * (2 - lam))
    (hchoice : α * (1 / lam - 1 / lam') ≤ γ / 2)
    (hM : ∀ κ, ‖ξ κ‖ ≤ M) (μ ν : ι) (hne : ν ≠ μ)
    (hs : ‖ξ μ‖ ^ 2 = s * n)
    (hBulk : max s K + γ ≤ phi α lam s)
    (hN2lo : lam * n * (max (phi α lam s) K - η) ≤
      Real.log (restPartition ξ lam μ (ξ μ)))
    (hN2up : Real.log (restPartition ξ lam' μ (ξ μ)) ≤
      lam' * n * (max (phi α lam' s) K + η))
    (hB : M * r ≤ b * n) (hD : r * (M + r) ≤ d * n)
    (hsmall : d * n + b * n +
      ((lam + lam') * (η * n + b * n) + Real.log 2) / (lam' - lam) <
        (1 - (lam + lam') / 2) * (s * n))
    {x : E} (hx : ‖x - ξ μ‖ ≤ r) : r < ‖update ξ lam x - ξ μ‖ := by
  have hlam'0 : 0 < lam' := hlam.trans hlt
  have hsφ : s + γ ≤ phi α lam s := by linarith [le_max_left s K]
  have hKφ : K + γ ≤ phi α lam s := by linarith [le_max_right s K]
  have hs_lt : lam * (2 - lam) * s < 2 * α := lt_of_phi_gt hs0 hlam hlam1 (by linarith)
  have hunc' : lam' ^ 2 * s < 2 * α :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_right hlam' hs0.le) hs_lt
  have hsq : lam ^ 2 ≤ lam' ^ 2 := pow_le_pow_left₀ hlam.le hlt.le 2
  have hunc : lam ^ 2 * s < 2 * α :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_right hsq hs0.le) hunc'
  have hφ : phi α lam s = α / lam + lam * s / 2 := by unfold phi; rw [ite_eq_left hunc]
  have hφ' : phi α lam' s = α / lam' + lam' * s / 2 := by unfold phi; rw [ite_eq_left hunc']
  have hmono := phi_sub_le hα hs0 hlam hlt
  have hsφ' : s ≤ phi α lam' s := by linarith
  have hKφ' : K ≤ phi α lam' s := by linarith
  have hKφ0 : K ≤ phi α lam s := by linarith
  rw [max_eq_left hKφ0] at hN2lo
  rw [max_eq_left hKφ'] at hN2up
  have e1 : lam * (α / lam) = α := by
    rw [mul_div_assoc']; exact mul_div_cancel_left₀ α hlam.ne'
  have e1' : lam' * (α / lam') = α := by
    rw [mul_div_assoc']; exact mul_div_cancel_left₀ α hlam'0.ne'
  -- the upper bound at `λ'`
  have hposU : 0 < restPartition ξ lam' μ (ξ μ) :=
    lt_of_lt_of_le (Real.exp_pos _) (exp_le_restPartition ξ lam' hne (ξ μ))
  have hrestU : restPartition ξ lam' μ (ξ μ) ≤
      Real.exp (lam' * n * (phi α lam' s + η)) := by
    calc restPartition ξ lam' μ (ξ μ)
        = Real.exp (Real.log (restPartition ξ lam' μ (ξ μ))) := (Real.exp_log hposU).symm
      _ ≤ Real.exp (lam' * n * (phi α lam' s + η)) := Real.exp_le_exp.mpr hN2up
  have hsigU : lam' * ‖ξ μ‖ ^ 2 ≤ lam' * n * (phi α lam' s + η) := by
    rw [hs]
    have h1 : s ≤ phi α lam' s + η := by linarith
    have h2 := mul_le_mul_of_nonneg_left h1 (mul_pos hlam'0 hn).le
    linarith
  have hU0 := log_partition_le_of_le ξ lam' μ hsigU hrestU
  have hAU : lam' * n * (phi α lam' s + η) =
      α * n + lam' ^ 2 * (s * n) / 2 + lam' * (η * n) := by
    rw [hφ']
    have h1 : lam' * n * (α / lam' + lam' * s / 2 + η) =
        n * (lam' * (α / lam')) + lam' ^ 2 * (s * n) / 2 + lam' * (η * n) := by ring
    rw [h1, e1']
    ring
  have hU : Real.log (partition ξ lam' (ξ μ)) ≤
      α * n + lam' ^ 2 * ‖ξ μ‖ ^ 2 / 2 + lam' * (η * n) + Real.log 2 := by
    rw [hs]
    linarith
  -- the lower bound at `λ`
  have hposL : 0 < restPartition ξ lam μ (ξ μ) :=
    lt_of_lt_of_le (Real.exp_pos _) (exp_le_restPartition ξ lam hne (ξ μ))
  have hL0 := log_rest_le_log_partition ξ lam μ hposL
  have hAL : lam * n * (phi α lam s - η) =
      α * n + lam ^ 2 * (s * n) / 2 - lam * (η * n) := by
    rw [hφ]
    have h1 : lam * n * (α / lam + lam * s / 2 - η) =
        n * (lam * (α / lam)) + lam ^ 2 * (s * n) / 2 - lam * (η * n) := by ring
    rw [h1, e1]
    ring
  have hL : α * n + lam ^ 2 * ‖ξ μ‖ ^ 2 / 2 - lam * (η * n) ≤
      Real.log (partition ξ lam (ξ μ)) := by
    rw [hs]
    linarith
  have hc : d * n < (1 - (lam + lam') / 2) * ‖ξ μ‖ ^ 2 - b * n -
      ((lam + lam') * (η * n + b * n) + Real.log 2) / (lam' - lam) := by
    rw [hs]
    linarith
  exact update_leaves_of_bulk ξ hlam hlt hM μ hL hU hB hD hc hx

end Cases

/-! ## The constants of Lemma 14(a) -/

/-- (C1) at `r₀ = 1/2`: `I(1/2) < (log 2)/4`, with `I(s) = (s − 1 − log s)/2`. -/
theorem rate_half_lt : (1 / 2 : ℝ) * (1 / 2 - 1 - Real.log (1 / 2)) < Real.log 2 / 4 := by
  have h2 : Real.log 2 < 1 := lt_trans Real.log_two_lt_d9 (by norm_num)
  have h : Real.log (1 / 2 : ℝ) = -Real.log 2 := by rw [one_div, Real.log_inv]
  rw [h]
  linarith

/-- (C2) at `r₀ = 1/2`: `I(1/2) + 1/4 = (log 2)/2`, which is `2α_b`. -/
theorem rate_half_add :
    (1 / 2 : ℝ) * (1 / 2 - 1 - Real.log (1 / 2)) + 1 / 4 = Real.log 2 / 2 := by
  have h : Real.log (1 / 2 : ℝ) = -Real.log 2 := by rw [one_div, Real.log_inv]
  rw [h]
  ring

/-- The bound `h(1/2) ≤ −3/8`: for every `ϱ ∈ (−1, 1)`,
`(1/2) log(1 − ϱ²) − (1/2)/(1 + ϱ) ≤ −3/8`. -/
theorem h_half_le {ϱ : ℝ} (h1 : -1 < ϱ) (h2 : ϱ < 1) :
    (1 / 2 : ℝ) * Real.log (1 - ϱ ^ 2) - (1 / 2) / (1 + ϱ) ≤ -(3 / 8) := by
  have hden : 0 < 1 + ϱ := by linarith
  have hprod := mul_pos (sub_pos.mpr h2) hden
  have hpos : 0 < 1 - ϱ ^ 2 := by nlinarith
  have hlog := Real.log_le_sub_one_of_pos hpos
  have hinv : 1 - ϱ ≤ 1 / (1 + ϱ) := by
    rw [le_div_iff₀ hden]
    nlinarith [sq_nonneg ϱ]
  have hdiv : (1 / 2 : ℝ) / (1 + ϱ) = 1 / 2 * (1 / (1 + ϱ)) := by ring
  rw [hdiv]
  nlinarith [sq_nonneg (ϱ - 1 / 2)]

/-- (C3) at `r₀ = 1/2`: `1/2 + h(1/2) ≤ 1/8 < (log 2)/4`. -/
theorem c3_half : (1 / 2 : ℝ) + -(3 / 8) < Real.log 2 / 4 := by
  have h : (1 / 2 : ℝ) < Real.log 2 := lt_trans (by norm_num) Real.log_two_gt_d9
  linarith

end NeuroConjectures.DenseAMDynamics
