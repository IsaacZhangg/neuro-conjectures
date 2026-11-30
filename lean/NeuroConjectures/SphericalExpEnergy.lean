import Mathlib

/-!
# Spherical exponential memory: the softmax energy and its deterministic steps

This module checks the deterministic steps of the proof in
`results/spherical-exp-basin/PROOF.md`. There the patterns `ξ¹, …, ξ^P` lie on
the sphere of radius `√N` in `ℝᴺ` and the update is the softmax average

  `T(x) = Σ_μ w_μ(x) ξ^μ`,  `w_μ(x) = exp(λ⟪x, ξ^μ⟫) / Σ_ν exp(λ⟪x, ξ^ν⟫)`.

With `F(x) = log Σ_μ exp(λ⟪x, ξ^μ⟫)` and `E(x) = ½‖x‖² − F(x)/λ`, the module
proves:

* `gibbs`: the Gibbs (Jensen) inequality `F(y) ≥ F(x) + λ⟪T(x), y − x⟫`,
  the convexity step behind Lemma 3 and Lemma 7;
* `energy_update_le` (Lemma 3): `E(T(x)) ≤ E(x) − ½‖T(x) − x‖²`, and
  `energy_iterate_le`: the energy never increases along the iterates;
* `energy_ge_near_pattern` (Lemma 4): if all `‖ξ^μ‖² = N`, the other
  patterns satisfy `Σ_{μ≠1} exp(λ⟪ξ¹, ξ^μ⟫) ≤ exp(λN(φ + δ))` and
  `1 − φ ≥ δ + 2η`, then `E(x) ≥ −N/2 − (log 2)/λ` whenever
  `‖x − ξ¹‖ ≤ η√N`;
* `iterates_stay_away` (the deterministic end of Theorem B1): under the same
  hypotheses, a start with energy below `−N/2 − (log 2)/λ` never comes within
  `η√N` of `ξ¹`;
* `update_near_pattern` and `iterate_near_pattern` (the invariant ball of
  Theorem A): under the same bound on the other patterns,
  `‖x − ξ¹‖ ≤ ε√N` gives `‖T(x) − ξ¹‖ ≤ 2√N exp(−λN(1 − φ − δ − 2ε))`, and
  if that radius is at most `ε√N` every later iterate stays within it;
* `inner_update_le_slope` (the first inequality of Lemma 7): with
  `G(z) = log Σ_μ exp⟪z, ξ^μ⟫`, `⟪T(x), y⟫ ≤ (G(λx + θy) − G(λx))/θ` for
  `θ > 0`.

The family of patterns is any finite family `ξ : ι → E` in a real inner
product space (`ι = Fin P`, `E = EuclideanSpace ℝ (Fin N)` in the source),
and the bound on the other patterns, which PROOF.md proves holds with high
probability (equation (2.1)), is a hypothesis. Nothing random is formalized.
-/

open scoped RealInnerProductSpace

namespace NeuroConjectures.SphericalExpEnergy

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι : Type*} [Fintype ι]

/-- The partition function `Z(x) = Σ_μ exp(λ⟪x, ξ^μ⟫)`. -/
noncomputable def partition (ξ : ι → E) (lam : ℝ) (x : E) : ℝ :=
  ∑ μ, Real.exp (lam * ⟪x, ξ μ⟫)

/-- The free energy `F(x) = log Z(x)`. -/
noncomputable def freeEnergy (ξ : ι → E) (lam : ℝ) (x : E) : ℝ :=
  Real.log (partition ξ lam x)

/-- The softmax weight `w_μ(x) = exp(λ⟪x, ξ^μ⟫) / Z(x)`. -/
noncomputable def weight (ξ : ι → E) (lam : ℝ) (x : E) (μ : ι) : ℝ :=
  Real.exp (lam * ⟪x, ξ μ⟫) / partition ξ lam x

/-- The update `T(x) = Σ_μ w_μ(x) ξ^μ`. -/
noncomputable def update (ξ : ι → E) (lam : ℝ) (x : E) : E :=
  ∑ μ, weight ξ lam x μ • ξ μ

/-- The energy `E(x) = ½‖x‖² − F(x)/λ`. -/
noncomputable def energy (ξ : ι → E) (lam : ℝ) (x : E) : ℝ :=
  ‖x‖ ^ 2 / 2 - freeEnergy ξ lam x / lam

/-- The contribution `Z₁(x) = Σ_{μ ≠ i₁} exp(λ⟪x, ξ^μ⟫)` of the patterns other
than `ξ^{i₁}`. -/
noncomputable def restPartition [DecidableEq ι] (ξ : ι → E) (lam : ℝ) (i₁ : ι) (x : E) : ℝ :=
  ∑ μ ∈ Finset.univ.erase i₁, Real.exp (lam * ⟪x, ξ μ⟫)

/-- `G(z) = log Σ_μ exp⟪z, ξ^μ⟫`, so that `F(x) = G(λx)`. -/
noncomputable def logPartition (ξ : ι → E) (z : E) : ℝ :=
  Real.log (∑ μ, Real.exp ⟪z, ξ μ⟫)

/-! ## Weights -/

theorem partition_pos [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x : E) : 0 < partition ξ lam x := by
  unfold partition
  exact Finset.sum_pos (fun μ _ => Real.exp_pos _) Finset.univ_nonempty

theorem weight_nonneg (ξ : ι → E) (lam : ℝ) (x : E) (μ : ι) : 0 ≤ weight ξ lam x μ := by
  unfold weight partition
  exact div_nonneg (Real.exp_pos _).le (Finset.sum_nonneg fun ν _ => (Real.exp_pos _).le)

theorem sum_weight [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x : E) : ∑ μ, weight ξ lam x μ = 1 := by
  unfold weight
  rw [← Finset.sum_div]
  exact div_self (partition_pos ξ lam x).ne'

theorem inner_update (ξ : ι → E) (lam : ℝ) (x v : E) :
    ⟪update ξ lam x, v⟫ = ∑ μ, weight ξ lam x μ * ⟪ξ μ, v⟫ := by
  simp only [update, sum_inner, real_inner_smul_left]

/-- `T(x)` is a convex combination of the patterns, so `‖T(x)‖ ≤ max_μ ‖ξ^μ‖`. -/
theorem norm_update_le [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x : E) {R : ℝ}
    (hR : ∀ μ, ‖ξ μ‖ ≤ R) : ‖update ξ lam x‖ ≤ R := by
  have hw := weight_nonneg ξ lam x
  calc ‖update ξ lam x‖ ≤ ∑ μ, ‖weight ξ lam x μ • ξ μ‖ := norm_sum_le _ _
    _ = ∑ μ, weight ξ lam x μ * ‖ξ μ‖ := by
        refine Finset.sum_congr rfl fun μ _ => ?_
        rw [norm_smul, Real.norm_of_nonneg (hw μ)]
    _ ≤ ∑ μ, weight ξ lam x μ * R :=
        Finset.sum_le_sum fun μ _ => mul_le_mul_of_nonneg_left (hR μ) (hw μ)
    _ = R := by rw [← Finset.sum_mul, sum_weight, one_mul]

/-! ## The Gibbs inequality and energy descent (Lemma 3) -/

/-- Jensen's inequality for `exp`: `exp(Σ w a) ≤ Σ w exp(a)` for probability
weights `w`. -/
theorem exp_sum_le {w a : ι → ℝ} (hw : ∀ μ, 0 ≤ w μ) (hsum : ∑ μ, w μ = 1) :
    Real.exp (∑ μ, w μ * a μ) ≤ ∑ μ, w μ * Real.exp (a μ) := by
  obtain ⟨m, hm⟩ : ∃ m, m = ∑ μ, w μ * a μ := ⟨_, rfl⟩
  rw [← hm]
  have key : ∀ μ, Real.exp m * (w μ * a μ) + Real.exp m * (1 - m) * w μ ≤
      w μ * Real.exp (a μ) := by
    intro μ
    have h1 : a μ - m + 1 ≤ Real.exp (a μ - m) := Real.add_one_le_exp _
    have h2 : Real.exp (a μ) = Real.exp m * Real.exp (a μ - m) := by
      rw [← Real.exp_add]; congr 1; ring
    have h3 : 0 ≤ w μ * Real.exp m := mul_nonneg (hw μ) (Real.exp_pos m).le
    have h4 := mul_le_mul_of_nonneg_left h1 h3
    rw [h2]
    linarith
  have hsum2 := Finset.sum_le_sum fun μ (_ : μ ∈ Finset.univ) => key μ
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← hm, hsum] at hsum2
  linarith

/-- `Z(y) = Z(x) Σ_μ w_μ(x) exp(λ⟪y − x, ξ^μ⟫)`. -/
theorem partition_eq [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x y : E) :
    partition ξ lam y =
      partition ξ lam x * ∑ μ, weight ξ lam x μ * Real.exp (lam * ⟪y - x, ξ μ⟫) := by
  have hZ := (partition_pos ξ lam x).ne'
  rw [show partition ξ lam y = ∑ μ, Real.exp (lam * ⟪y, ξ μ⟫) from rfl, Finset.mul_sum]
  refine Finset.sum_congr rfl fun μ _ => ?_
  have he := (Real.exp_pos (lam * ⟪x, ξ μ⟫)).ne'
  rw [weight, inner_sub_left, mul_sub, Real.exp_sub]
  field_simp

/-- The Gibbs inequality `F(y) ≥ F(x) + λ⟪T(x), y − x⟫`: `F` is convex and
`λ T(x)` is its gradient at `x`. -/
theorem gibbs [Nonempty ι] (ξ : ι → E) (lam : ℝ) (x y : E) :
    freeEnergy ξ lam x + lam * ⟪update ξ lam x, y - x⟫ ≤ freeEnergy ξ lam y := by
  have hZ := partition_pos ξ lam x
  have hJ : Real.exp (∑ μ, weight ξ lam x μ * (lam * ⟪y - x, ξ μ⟫)) ≤
      ∑ μ, weight ξ lam x μ * Real.exp (lam * ⟪y - x, ξ μ⟫) :=
    exp_sum_le (weight_nonneg ξ lam x) (sum_weight ξ lam x)
  have hS : 0 < ∑ μ, weight ξ lam x μ * Real.exp (lam * ⟪y - x, ξ μ⟫) :=
    lt_of_lt_of_le (Real.exp_pos _) hJ
  have hin : lam * ⟪update ξ lam x, y - x⟫ =
      ∑ μ, weight ξ lam x μ * (lam * ⟪y - x, ξ μ⟫) := by
    rw [inner_update, Finset.mul_sum]
    refine Finset.sum_congr rfl fun μ _ => ?_
    rw [real_inner_comm (ξ μ) (y - x)]
    ring
  have hlog := Real.log_le_log (Real.exp_pos _) hJ
  rw [Real.log_exp] at hlog
  unfold freeEnergy
  rw [partition_eq ξ lam x y, Real.log_mul hZ.ne' hS.ne', hin]
  linarith

/-- **Lemma 3 (descent).** `E(T(x)) ≤ E(x) − ½‖T(x) − x‖²`. -/
theorem energy_update_le [Nonempty ι] (ξ : ι → E) {lam : ℝ} (hlam : 0 < lam) (x : E) :
    energy ξ lam (update ξ lam x) ≤ energy ξ lam x - ‖update ξ lam x - x‖ ^ 2 / 2 := by
  have hg := gibbs ξ lam x (update ξ lam x)
  set T := update ξ lam x
  have h1 : freeEnergy ξ lam x / lam + ⟪T, T - x⟫ ≤ freeEnergy ξ lam T / lam := by
    rw [le_div_iff₀ hlam, add_mul, div_mul_cancel₀ _ hlam.ne']
    linarith
  have h2 : ‖T - x‖ ^ 2 = ‖T‖ ^ 2 - 2 * ⟪T, x⟫ + ‖x‖ ^ 2 := norm_sub_sq_real T x
  have h3 : ⟪T, T - x⟫ = ‖T‖ ^ 2 - ⟪T, x⟫ := by
    rw [inner_sub_right, real_inner_self_eq_norm_sq]
  unfold energy
  linarith

/-- The energy never increases along the iterates `Tⁿ(x)`. -/
theorem energy_iterate_le [Nonempty ι] (ξ : ι → E) {lam : ℝ} (hlam : 0 < lam) (x : E)
    (n : ℕ) : energy ξ lam ((update ξ lam)^[n] x) ≤ energy ξ lam x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    have h := energy_update_le ξ hlam ((update ξ lam)^[n] x)
    have h' := sq_nonneg ‖update ξ lam ((update ξ lam)^[n] x) - (update ξ lam)^[n] x‖
    linarith

/-! ## Near the pattern (Lemma 4 and Theorem A) -/

section NearPattern

variable [DecidableEq ι]

theorem partition_split (ξ : ι → E) (lam : ℝ) (i₁ : ι) (x : E) :
    partition ξ lam x = Real.exp (lam * ⟪x, ξ i₁⟫) + restPartition ξ lam i₁ x :=
  (Finset.add_sum_erase Finset.univ (fun μ => Real.exp (lam * ⟪x, ξ μ⟫))
    (Finset.mem_univ i₁)).symm

theorem restPartition_nonneg (ξ : ι → E) (lam : ℝ) (i₁ : ι) (x : E) :
    0 ≤ restPartition ξ lam i₁ x :=
  Finset.sum_nonneg fun _ _ => (Real.exp_pos _).le

/-- On the sphere, a point within `η√N` of `ξ^{i₁}` has every overlap within
`ηN` of that of `ξ^{i₁}`. -/
theorem abs_inner_sub_le (ξ : ι → E) {N η : ℝ} (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N) (i₁ : ι)
    {x : E} (hx : ‖x - ξ i₁‖ ≤ η * Real.sqrt N) (μ : ι) :
    |⟪x, ξ μ⟫ - ⟪ξ i₁, ξ μ⟫| ≤ η * N := by
  have hN : 0 ≤ N := by rw [← hnorm i₁]; positivity
  have hs : ‖ξ μ‖ = Real.sqrt N := by rw [← hnorm μ, Real.sqrt_sq (norm_nonneg _)]
  rw [← inner_sub_left]
  calc |⟪x - ξ i₁, ξ μ⟫| ≤ ‖x - ξ i₁‖ * ‖ξ μ‖ := abs_real_inner_le_norm _ _
    _ ≤ η * Real.sqrt N * Real.sqrt N := by
        rw [hs]; exact mul_le_mul_of_nonneg_right hx (Real.sqrt_nonneg N)
    _ = η * N := by rw [mul_assoc, Real.mul_self_sqrt hN]

/-- `Z₁(x) ≤ exp(ληN) Z₁(ξ^{i₁})` for `‖x − ξ^{i₁}‖ ≤ η√N`. -/
theorem rest_le (ξ : ι → E) {lam N η : ℝ} (hlam : 0 ≤ lam) (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N)
    (i₁ : ι) {x : E} (hx : ‖x - ξ i₁‖ ≤ η * Real.sqrt N) :
    restPartition ξ lam i₁ x ≤ Real.exp (lam * (η * N)) * restPartition ξ lam i₁ (ξ i₁) := by
  unfold restPartition
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun μ _ => ?_
  rw [← Real.exp_add, Real.exp_le_exp]
  have h := (abs_le.mp (abs_inner_sub_le ξ hnorm i₁ hx μ)).2
  have h' := mul_le_mul_of_nonneg_left h hlam
  linarith

/-- **Lemma 4 (the pattern sits at energy `−N/2`).** If every pattern has
`‖ξ^μ‖² = N`, the other patterns satisfy `Z₁(ξ^{i₁}) ≤ exp(λN(φ + δ))` and
`1 − φ ≥ δ + 2η`, then `E(x) ≥ −N/2 − (log 2)/λ` for `‖x − ξ^{i₁}‖ ≤ η√N`. -/
theorem energy_ge_near_pattern (ξ : ι → E) {lam N η φ δ : ℝ} (i₁ : ι) (hlam : 0 < lam)
    (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N)
    (hrest : restPartition ξ lam i₁ (ξ i₁) ≤ Real.exp (lam * N * (φ + δ)))
    (hgap : δ + 2 * η ≤ 1 - φ) {x : E} (hx : ‖x - ξ i₁‖ ≤ η * Real.sqrt N) :
    -(N / 2) - Real.log 2 / lam ≤ energy ξ lam x := by
  haveI : Nonempty ι := ⟨i₁⟩
  have hN : 0 ≤ N := by rw [← hnorm i₁]; positivity
  have hsN : ‖ξ i₁‖ = Real.sqrt N := by rw [← hnorm i₁, Real.sqrt_sq (norm_nonneg _)]
  obtain ⟨M, hM⟩ : ∃ M, M = lam * (‖x‖ ^ 2 / 2 + N / 2) := ⟨_, rfl⟩
  -- the term of the pattern itself
  have hA : Real.exp (lam * ⟪x, ξ i₁⟫) ≤ Real.exp M := by
    rw [Real.exp_le_exp, hM]
    have h0 := norm_sub_sq_real x (ξ i₁)
    rw [hnorm i₁] at h0
    have h1 : ⟪x, ξ i₁⟫ ≤ ‖x‖ ^ 2 / 2 + N / 2 := by
      have := sq_nonneg ‖x - ξ i₁‖
      linarith
    exact mul_le_mul_of_nonneg_left h1 hlam.le
  -- `‖x‖² ≥ (1 − 2η) N`
  have hxsq : (1 - 2 * η) * N ≤ ‖x‖ ^ 2 := by
    have h1 : ‖ξ i₁‖ - ‖x‖ ≤ ‖x - ξ i₁‖ := by
      rw [norm_sub_rev x]; exact norm_sub_norm_le _ _
    rw [hsN] at h1
    have hs0 := Real.sqrt_nonneg N
    rcases le_or_lt η 1 with h | h
    · have h2 : (1 - η) * Real.sqrt N ≤ ‖x‖ := by linarith
      have h3 : 0 ≤ (1 - η) * Real.sqrt N := mul_nonneg (by linarith) hs0
      have h4 : ((1 - η) * Real.sqrt N) * ((1 - η) * Real.sqrt N) = (1 - η) ^ 2 * N := by
        rw [show ((1 - η) * Real.sqrt N) * ((1 - η) * Real.sqrt N) =
          (1 - η) ^ 2 * (Real.sqrt N * Real.sqrt N) by ring, Real.mul_self_sqrt hN]
      have h5 := mul_le_mul h2 h2 h3 (norm_nonneg x)
      have h6 := mul_nonneg (sq_nonneg η) hN
      nlinarith
    · have h6 := mul_nonneg (by linarith : (0 : ℝ) ≤ 2 * η - 1) hN
      nlinarith [sq_nonneg ‖x‖]
  -- the other patterns
  have hB : restPartition ξ lam i₁ x ≤ Real.exp M := by
    calc restPartition ξ lam i₁ x
        ≤ Real.exp (lam * (η * N)) * restPartition ξ lam i₁ (ξ i₁) :=
          rest_le ξ hlam.le hnorm i₁ hx
      _ ≤ Real.exp (lam * (η * N)) * Real.exp (lam * N * (φ + δ)) :=
          mul_le_mul_of_nonneg_left hrest (Real.exp_pos _).le
      _ = Real.exp (lam * (η * N) + lam * N * (φ + δ)) := (Real.exp_add _ _).symm
      _ ≤ Real.exp M := by
          rw [Real.exp_le_exp, hM]
          have h1 := mul_le_mul_of_nonneg_left hgap hN
          have h2 : η * N + N * (φ + δ) ≤ ‖x‖ ^ 2 / 2 + N / 2 := by linarith
          have h3 := mul_le_mul_of_nonneg_left h2 hlam.le
          linarith
  have hZ : partition ξ lam x ≤ 2 * Real.exp M := by
    rw [partition_split ξ lam i₁ x]; linarith
  have hF : freeEnergy ξ lam x ≤ Real.log 2 + M := by
    unfold freeEnergy
    calc Real.log (partition ξ lam x) ≤ Real.log (2 * Real.exp M) :=
          Real.log_le_log (partition_pos ξ lam x) hZ
      _ = Real.log 2 + M := by
          rw [Real.log_mul (by norm_num) (Real.exp_pos M).ne', Real.log_exp]
  have hF' : freeEnergy ξ lam x / lam ≤ Real.log 2 / lam + (‖x‖ ^ 2 / 2 + N / 2) := by
    rw [div_le_iff₀ hlam]
    have h : (Real.log 2 / lam + (‖x‖ ^ 2 / 2 + N / 2)) * lam = Real.log 2 + M := by
      rw [add_mul, div_mul_cancel₀ _ hlam.ne', hM]; ring
    rw [h]; exact hF
  unfold energy
  linarith

/-- **The deterministic end of Theorem B1.** Under the hypotheses of Lemma 4,
if `E(x) < −N/2 − (log 2)/λ` then no iterate `Tⁿ(x)` comes within `η√N` of
`ξ^{i₁}`. -/
theorem iterates_stay_away (ξ : ι → E) {lam N η φ δ : ℝ} (i₁ : ι) (hlam : 0 < lam)
    (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N)
    (hrest : restPartition ξ lam i₁ (ξ i₁) ≤ Real.exp (lam * N * (φ + δ)))
    (hgap : δ + 2 * η ≤ 1 - φ) {x : E}
    (hx : energy ξ lam x < -(N / 2) - Real.log 2 / lam) (n : ℕ) :
    η * Real.sqrt N < ‖(update ξ lam)^[n] x - ξ i₁‖ := by
  haveI : Nonempty ι := ⟨i₁⟩
  by_contra h
  push_neg at h
  have h1 := energy_ge_near_pattern ξ i₁ hlam hnorm hrest hgap h
  have h2 := energy_iterate_le ξ hlam x n
  linarith

/-- `1 − w_{i₁}(x) ≤ Z₁(x) exp(−λ⟪x, ξ^{i₁}⟫)`. -/
theorem one_sub_weight_le (ξ : ι → E) (lam : ℝ) (i₁ : ι) (x : E) :
    1 - weight ξ lam x i₁ ≤ restPartition ξ lam i₁ x / Real.exp (lam * ⟪x, ξ i₁⟫) := by
  have hsplit := partition_split ξ lam i₁ x
  have hr := restPartition_nonneg ξ lam i₁ x
  have he := Real.exp_pos (lam * ⟪x, ξ i₁⟫)
  have hZ : 0 < partition ξ lam x := by rw [hsplit]; linarith
  have h1 : 1 - weight ξ lam x i₁ = restPartition ξ lam i₁ x / partition ξ lam x := by
    rw [eq_div_iff hZ.ne', sub_mul, one_mul, weight, div_mul_cancel₀ _ hZ.ne', hsplit]
    ring
  rw [h1]
  exact div_le_div_of_nonneg_left hr he (by rw [hsplit]; linarith)

/-- `‖T(x) − ξ^{i₁}‖ ≤ 2R (1 − w_{i₁}(x))` when every `‖ξ^μ‖ ≤ R`. -/
theorem norm_update_sub_le (ξ : ι → E) (lam : ℝ) (i₁ : ι) (x : E) {R : ℝ}
    (hR : ∀ μ, ‖ξ μ‖ ≤ R) :
    ‖update ξ lam x - ξ i₁‖ ≤ 2 * R * (1 - weight ξ lam x i₁) := by
  haveI : Nonempty ι := ⟨i₁⟩
  have hw := weight_nonneg ξ lam x
  have hdiff : update ξ lam x - ξ i₁ = ∑ μ, weight ξ lam x μ • (ξ μ - ξ i₁) := by
    simp only [update, smul_sub, Finset.sum_sub_distrib, ← Finset.sum_smul, sum_weight,
      one_smul]
  rw [hdiff]
  calc ‖∑ μ, weight ξ lam x μ • (ξ μ - ξ i₁)‖
      ≤ ∑ μ, ‖weight ξ lam x μ • (ξ μ - ξ i₁)‖ := norm_sum_le _ _
    _ = ∑ μ, weight ξ lam x μ * ‖ξ μ - ξ i₁‖ := by
        refine Finset.sum_congr rfl fun μ _ => ?_
        rw [norm_smul, Real.norm_of_nonneg (hw μ)]
    _ = ∑ μ ∈ Finset.univ.erase i₁, weight ξ lam x μ * ‖ξ μ - ξ i₁‖ :=
        (Finset.sum_erase _ (by simp)).symm
    _ ≤ ∑ μ ∈ Finset.univ.erase i₁, weight ξ lam x μ * (2 * R) := by
        refine Finset.sum_le_sum fun μ _ => mul_le_mul_of_nonneg_left ?_ (hw μ)
        calc ‖ξ μ - ξ i₁‖ ≤ ‖ξ μ‖ + ‖ξ i₁‖ := norm_sub_le _ _
          _ ≤ 2 * R := by linarith [hR μ, hR i₁]
    _ = 2 * R * (1 - weight ξ lam x i₁) := by
        rw [← Finset.sum_mul, Finset.sum_erase_eq_sub (Finset.mem_univ i₁), sum_weight]
        ring

/-- **The invariant ball of Theorem A.** If every `‖ξ^μ‖² = N` and
`Z₁(ξ^{i₁}) ≤ exp(λN(φ + δ))`, then `‖x − ξ^{i₁}‖ ≤ ε√N` gives
`‖T(x) − ξ^{i₁}‖ ≤ 2√N exp(−λN(1 − φ − δ − 2ε))`. -/
theorem update_near_pattern (ξ : ι → E) {lam N ε φ δ : ℝ} (i₁ : ι) (hlam : 0 < lam)
    (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N)
    (hrest : restPartition ξ lam i₁ (ξ i₁) ≤ Real.exp (lam * N * (φ + δ)))
    {x : E} (hx : ‖x - ξ i₁‖ ≤ ε * Real.sqrt N) :
    ‖update ξ lam x - ξ i₁‖ ≤
      2 * Real.sqrt N * Real.exp (-(lam * N * (1 - φ - δ - 2 * ε))) := by
  have hs : ∀ μ, ‖ξ μ‖ = Real.sqrt N := fun μ => by
    rw [← hnorm μ, Real.sqrt_sq (norm_nonneg _)]
  have h1 := norm_update_sub_le ξ lam i₁ x (fun μ => (hs μ).le)
  have h2 := one_sub_weight_le ξ lam i₁ x
  have h3 := rest_le ξ hlam.le hnorm i₁ hx
  have h4 : N - ε * N ≤ ⟪x, ξ i₁⟫ := by
    have h := (abs_le.mp (abs_inner_sub_le ξ hnorm i₁ hx i₁)).1
    rw [real_inner_self_eq_norm_sq, hnorm i₁] at h
    linarith
  have h5 : restPartition ξ lam i₁ x / Real.exp (lam * ⟪x, ξ i₁⟫) ≤
      Real.exp (-(lam * N * (1 - φ - δ - 2 * ε))) := by
    rw [div_le_iff₀ (Real.exp_pos _), ← Real.exp_add]
    calc restPartition ξ lam i₁ x
        ≤ Real.exp (lam * (ε * N)) * Real.exp (lam * N * (φ + δ)) :=
          h3.trans (mul_le_mul_of_nonneg_left hrest (Real.exp_pos _).le)
      _ = Real.exp (lam * (ε * N) + lam * N * (φ + δ)) := (Real.exp_add _ _).symm
      _ ≤ _ := by
          rw [Real.exp_le_exp]
          have h6 := mul_le_mul_of_nonneg_left h4 hlam.le
          linarith
  have h6 : 0 ≤ 2 * Real.sqrt N := by positivity
  calc ‖update ξ lam x - ξ i₁‖ ≤ 2 * Real.sqrt N * (1 - weight ξ lam x i₁) := h1
    _ ≤ 2 * Real.sqrt N * Real.exp (-(lam * N * (1 - φ - δ - 2 * ε))) :=
        mul_le_mul_of_nonneg_left (h2.trans h5) h6

/-- **Theorem A, deterministic part.** Under the hypotheses of
`update_near_pattern`, if the radius `2√N exp(−λN(1 − φ − δ − 2ε))` is at most
`ε√N`, then from any start in the ball `‖x − ξ^{i₁}‖ ≤ ε√N` every iterate
`Tⁿ⁺¹(x)` lies within that radius of `ξ^{i₁}`. -/
theorem iterate_near_pattern (ξ : ι → E) {lam N ε φ δ : ℝ} (i₁ : ι) (hlam : 0 < lam)
    (hnorm : ∀ μ, ‖ξ μ‖ ^ 2 = N)
    (hrest : restPartition ξ lam i₁ (ξ i₁) ≤ Real.exp (lam * N * (φ + δ)))
    (hsmall : 2 * Real.sqrt N * Real.exp (-(lam * N * (1 - φ - δ - 2 * ε))) ≤
      ε * Real.sqrt N)
    {x : E} (hx : ‖x - ξ i₁‖ ≤ ε * Real.sqrt N) (n : ℕ) :
    ‖(update ξ lam)^[n + 1] x - ξ i₁‖ ≤
      2 * Real.sqrt N * Real.exp (-(lam * N * (1 - φ - δ - 2 * ε))) := by
  induction n with
  | zero =>
    rw [zero_add, Function.iterate_one]
    exact update_near_pattern ξ i₁ hlam hnorm hrest hx
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    exact update_near_pattern ξ i₁ hlam hnorm hrest (ih.trans hsmall)

end NearPattern

/-! ## The slope bound of Lemma 7 -/

theorem freeEnergy_eq_logPartition (ξ : ι → E) (lam : ℝ) (x : E) :
    freeEnergy ξ lam x = logPartition ξ (lam • x) := by
  simp only [freeEnergy, partition, logPartition, real_inner_smul_left]

/-- **The first inequality of Lemma 7.** With `G(z) = log Σ_μ exp⟪z, ξ^μ⟫`,
`⟪T(x), y⟫ ≤ (G(λx + θy) − G(λx))/θ` for `θ > 0`. This follows from the Gibbs
inequality; no differentiability is needed. -/
theorem inner_update_le_slope [Nonempty ι] (ξ : ι → E) {lam θ : ℝ} (hlam : 0 < lam)
    (hθ : 0 < θ) (x y : E) :
    ⟪update ξ lam x, y⟫ ≤
      (logPartition ξ (lam • x + θ • y) - logPartition ξ (lam • x)) / θ := by
  have hg := gibbs ξ lam x (x + (θ / lam) • y)
  have hc : lam * (θ / lam) = θ := by
    rw [mul_div_assoc']; exact mul_div_cancel_left₀ θ hlam.ne'
  rw [add_sub_cancel_left, real_inner_smul_right, freeEnergy_eq_logPartition,
    freeEnergy_eq_logPartition, smul_add, smul_smul, hc] at hg
  rw [le_div_iff₀ hθ]
  have h : lam * (θ / lam * ⟪update ξ lam x, y⟫) = θ * ⟪update ξ lam x, y⟫ := by
    rw [← mul_assoc, hc]
  linarith

end NeuroConjectures.SphericalExpEnergy
