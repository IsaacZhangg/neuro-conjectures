import Mathlib

/-!
# Feedback alignment in wide deep ReLU networks: deterministic steps

This module checks some deterministic steps of the proof in
`results/feedback-alignment-deep/PROOF.md`. In that proof the training error
`e(t) ∈ ℝⁿ` of feedback alignment obeys `ė = −(G(t) + H(t)) e`, where `G(t)`
is the Gram matrix of the last hidden layer and `H(t)` collects the
hidden-layer feedback-alignment terms (Lemma 1). The random-matrix lemmas
(Lemmas 2 to 7) show that, at the stated width, `G(t)` stays coercive with
constant about `λ` and `‖H(t)‖` stays below `λ / 8`. The steps checked here
turn those bounds into the conclusions:

* `coercive_add`: if `⟪x, G x⟫ ≥ λ ‖x‖²` and `‖H‖ ≤ ε` then
  `⟪x, (G + H) x⟫ ≥ (λ − ε) ‖x‖²`;
* `error_decay` (the convergence step of the bootstrap for Theorem A): along
  `ė = −(G + H) e` with these bounds, `‖e(t)‖² ≤ exp(−2(λ − ε) t) ‖e(0)‖²`;
* `frozen_error_lower` and `frozen_loss_lower` (the core of Theorem B): with
  the readout frozen, `ė = −H e`, and `‖H‖ ≤ ε` gives
  `‖e(t)‖² ≥ exp(−2 ε t) ‖e(0)‖² ≥ (1 − 2 ε t) ‖e(0)‖²`;
* `no_flip` and `flip_count` (Lemma 5): if `|Δh| < |h(0)|` then `h(0) + Δh`
  is nonzero with the sign of `h(0)`, so the ReLU pattern can change only at
  units with `|h_k(0)| ≤ |Δh_k|`, and these number at most
  `#{k : |h_k(0)| ≤ τ} + ‖Δh‖² / τ²`.

The space `F` is any real inner product space (for the proof, `ℝⁿ`), and
`G`, `H` are continuous linear maps that may depend on time. The trajectory
`e` is assumed differentiable at every `t ≥ 0`. In PROOF.md it is only
absolutely continuous, with the error equation holding for almost every `t`,
so these lemmas check the inequality chain of the proof for smooth
trajectories; the step to absolutely continuous ones is not formalized.
-/

open scoped RealInnerProductSpace

namespace NeuroConjectures.FeedbackAlignment

variable {F : Type*} [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The quadratic form of an operator of norm at most `ε` is at most `ε ‖x‖²`
in absolute value. -/
theorem abs_inner_le_of_opNorm_le (H : F →L[ℝ] F) {ε : ℝ} (hH : ‖H‖ ≤ ε) (x : F) :
    |⟪x, H x⟫| ≤ ε * ‖x‖ ^ 2 := by
  have h1 : |⟪x, H x⟫| ≤ ‖x‖ * ‖H x‖ := abs_real_inner_le_norm x (H x)
  have h2 : ‖H x‖ ≤ ε * ‖x‖ :=
    (H.le_opNorm x).trans (mul_le_mul_of_nonneg_right hH (norm_nonneg x))
  have h3 : ‖x‖ * ‖H x‖ ≤ ‖x‖ * (ε * ‖x‖) := mul_le_mul_of_nonneg_left h2 (norm_nonneg x)
  nlinarith [h1, h3]

/-- A coercive operator stays coercive after a small perturbation. -/
theorem coercive_add (G H : F →L[ℝ] F) {lam ε : ℝ}
    (hG : ∀ x, lam * ‖x‖ ^ 2 ≤ ⟪x, G x⟫) (hH : ‖H‖ ≤ ε) (x : F) :
    (lam - ε) * ‖x‖ ^ 2 ≤ ⟪x, (G + H) x⟫ := by
  have h1 := abs_inner_le_of_opNorm_le H hH x
  have h2 := neg_abs_le ⟪x, H x⟫
  rw [ContinuousLinearMap.add_apply, inner_add_right]
  nlinarith [hG x, h1, h2]

/-- The derivative of `exp(2κs) ‖e s‖²`. -/
theorem hasDerivAt_weighted {e : ℝ → F} {e' : F} {κ s : ℝ} (he : HasDerivAt e e' s) :
    HasDerivAt (fun s => Real.exp (2 * κ * s) * ‖e s‖ ^ 2)
      (2 * Real.exp (2 * κ * s) * (κ * ‖e s‖ ^ 2 + ⟪e s, e'⟫)) s := by
  have h0 : HasDerivAt (fun s : ℝ => 2 * κ * s) (2 * κ) s := by
    simpa using (hasDerivAt_id s).const_mul (2 * κ)
  have h1 := h0.exp
  have h2 := he.norm_sq
  exact (h1.mul h2).congr_deriv (by ring)

/-- Exponential decay of `‖e‖²` under the dissipation inequality
`⟪e, ė⟫ ≤ −κ ‖e‖²` on `[0, ∞)`. -/
theorem norm_sq_decay {e e' : ℝ → F} {κ : ℝ}
    (he : ∀ t, 0 ≤ t → HasDerivAt e (e' t) t)
    (hdiss : ∀ t, 0 ≤ t → ⟪e t, e' t⟫ ≤ -κ * ‖e t‖ ^ 2) {t : ℝ} (ht : 0 ≤ t) :
    ‖e t‖ ^ 2 ≤ Real.exp (-(2 * κ) * t) * ‖e 0‖ ^ 2 := by
  have hanti : AntitoneOn (fun s => Real.exp (2 * κ * s) * ‖e s‖ ^ 2) (Set.Ici 0) := by
    apply antitoneOn_of_deriv_nonpos (convex_Ici 0)
    · intro s hs
      exact (hasDerivAt_weighted (κ := κ) (he s hs)).continuousAt.continuousWithinAt
    · intro s hs
      rw [interior_Ici] at hs
      exact (hasDerivAt_weighted (κ := κ)
        (he s (Set.mem_Ioi.mp hs).le)).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [interior_Ici] at hs
      have hs0 : 0 ≤ s := (Set.mem_Ioi.mp hs).le
      rw [(hasDerivAt_weighted (κ := κ) (he s hs0)).deriv]
      have hd := hdiss s hs0
      have hpos := Real.exp_pos (2 * κ * s)
      have hm : 2 * Real.exp (2 * κ * s) * (κ * ‖e s‖ ^ 2 + ⟪e s, e' s⟫) ≤
          2 * Real.exp (2 * κ * s) * 0 :=
        mul_le_mul_of_nonneg_left (by linarith) (by positivity)
      linarith
  have hg := hanti (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr ht) ht
  simp only [mul_zero, Real.exp_zero, one_mul] at hg
  have hexp : Real.exp (-(2 * κ) * t) * Real.exp (2 * κ * t) = 1 := by
    rw [← Real.exp_add, show -(2 * κ) * t + 2 * κ * t = 0 by ring, Real.exp_zero]
  calc ‖e t‖ ^ 2 = Real.exp (-(2 * κ) * t) * (Real.exp (2 * κ * t) * ‖e t‖ ^ 2) := by
        rw [← mul_assoc, hexp, one_mul]
    _ ≤ Real.exp (-(2 * κ) * t) * ‖e 0‖ ^ 2 :=
        mul_le_mul_of_nonneg_left hg (Real.exp_pos _).le

/-- Exponential lower bound on `‖e‖²` under `⟪e, ė⟫ ≥ −κ ‖e‖²` on `[0, ∞)`. -/
theorem norm_sq_lower {e e' : ℝ → F} {κ : ℝ}
    (he : ∀ t, 0 ≤ t → HasDerivAt e (e' t) t)
    (hgr : ∀ t, 0 ≤ t → -κ * ‖e t‖ ^ 2 ≤ ⟪e t, e' t⟫) {t : ℝ} (ht : 0 ≤ t) :
    Real.exp (-(2 * κ) * t) * ‖e 0‖ ^ 2 ≤ ‖e t‖ ^ 2 := by
  have hmono : MonotoneOn (fun s => Real.exp (2 * κ * s) * ‖e s‖ ^ 2) (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · intro s hs
      exact (hasDerivAt_weighted (κ := κ) (he s hs)).continuousAt.continuousWithinAt
    · intro s hs
      rw [interior_Ici] at hs
      exact (hasDerivAt_weighted (κ := κ)
        (he s (Set.mem_Ioi.mp hs).le)).differentiableAt.differentiableWithinAt
    · intro s hs
      rw [interior_Ici] at hs
      have hs0 : 0 ≤ s := (Set.mem_Ioi.mp hs).le
      rw [(hasDerivAt_weighted (κ := κ) (he s hs0)).deriv]
      have hd := hgr s hs0
      have hpos := Real.exp_pos (2 * κ * s)
      have hm : 2 * Real.exp (2 * κ * s) * 0 ≤
          2 * Real.exp (2 * κ * s) * (κ * ‖e s‖ ^ 2 + ⟪e s, e' s⟫) :=
        mul_le_mul_of_nonneg_left (by linarith) (by positivity)
      linarith
  have hg := hmono (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr ht) ht
  simp only [mul_zero, Real.exp_zero, one_mul] at hg
  have hexp : Real.exp (-(2 * κ) * t) * Real.exp (2 * κ * t) = 1 := by
    rw [← Real.exp_add, show -(2 * κ) * t + 2 * κ * t = 0 by ring, Real.exp_zero]
  calc Real.exp (-(2 * κ) * t) * ‖e 0‖ ^ 2
      ≤ Real.exp (-(2 * κ) * t) * (Real.exp (2 * κ * t) * ‖e t‖ ^ 2) :=
        mul_le_mul_of_nonneg_left hg (Real.exp_pos _).le
    _ = ‖e t‖ ^ 2 := by rw [← mul_assoc, hexp, one_mul]

/-- **Convergence step of Theorem A.** Along `ė = −(G(t) + H(t)) e`, if every
`G(t)` is coercive with constant `λ` and every `‖H(t)‖ ≤ ε`, then
`‖e(t)‖² ≤ exp(−2(λ − ε) t) ‖e(0)‖²`. In PROOF.md, λ is `3λ/4` and ε is
`λ/8` for the λ there, which gives `ℓ(t) ≤ e^(−5λt/4) ℓ(0) ≤ e^(−λt) ℓ(0)`. -/
theorem error_decay (G H : ℝ → F →L[ℝ] F) {e : ℝ → F} {lam ε : ℝ}
    (he : ∀ t, 0 ≤ t → HasDerivAt e (-((G t + H t) (e t))) t)
    (hG : ∀ t, 0 ≤ t → ∀ x, lam * ‖x‖ ^ 2 ≤ ⟪x, G t x⟫)
    (hH : ∀ t, 0 ≤ t → ‖H t‖ ≤ ε) {t : ℝ} (ht : 0 ≤ t) :
    ‖e t‖ ^ 2 ≤ Real.exp (-(2 * (lam - ε)) * t) * ‖e 0‖ ^ 2 := by
  refine norm_sq_decay he (fun s hs => ?_) ht
  rw [inner_neg_right]
  have h := coercive_add (G s) (H s) (hG s hs) (hH s hs) (e s)
  linarith

/-- **Core of Theorem B.** With the readout frozen, `ė = −H(t) e`; if every
`‖H(t)‖ ≤ ε`, then `‖e(t)‖² ≥ exp(−2 ε t) ‖e(0)‖²`. -/
theorem frozen_error_lower (H : ℝ → F →L[ℝ] F) {e : ℝ → F} {ε : ℝ}
    (he : ∀ t, 0 ≤ t → HasDerivAt e (-(H t (e t))) t)
    (hH : ∀ t, 0 ≤ t → ‖H t‖ ≤ ε) {t : ℝ} (ht : 0 ≤ t) :
    Real.exp (-(2 * ε) * t) * ‖e 0‖ ^ 2 ≤ ‖e t‖ ^ 2 := by
  refine norm_sq_lower he (fun s hs => ?_) ht
  rw [inner_neg_right]
  have h := abs_inner_le_of_opNorm_le (H s) (hH s hs) (e s)
  have h2 := le_abs_self ⟪e s, H s (e s)⟫
  linarith

/-- The loss form of Theorem B: `ℓ(t) ≥ (1 − 2εt) ℓ(0)`, so the loss stays
within a factor `1 − γ` of its initial value up to time `γ / (2ε)`. -/
theorem frozen_loss_lower (H : ℝ → F →L[ℝ] F) {e : ℝ → F} {ε : ℝ}
    (he : ∀ t, 0 ≤ t → HasDerivAt e (-(H t (e t))) t)
    (hH : ∀ t, 0 ≤ t → ‖H t‖ ≤ ε) {t : ℝ} (ht : 0 ≤ t) :
    (1 - 2 * ε * t) * ‖e 0‖ ^ 2 ≤ ‖e t‖ ^ 2 := by
  have h := frozen_error_lower H he hH ht
  have hexp : 1 - 2 * ε * t ≤ Real.exp (-(2 * ε) * t) := by
    have := Real.add_one_le_exp (-(2 * ε) * t)
    linarith
  have hsq := sq_nonneg ‖e 0‖
  nlinarith [mul_le_mul_of_nonneg_right hexp hsq]

/-- A perturbation smaller than the preactivation keeps it nonzero and keeps
its sign, so the ReLU pattern (every admissible value of `σ′`) is unchanged. -/
theorem no_flip {h d : ℝ} (hd : |d| < |h|) :
    (0 < h ∧ 0 < h + d) ∨ (h < 0 ∧ h + d < 0) := by
  rcases lt_trichotomy h 0 with h1 | h1 | h1
  · right
    refine ⟨h1, ?_⟩
    rw [abs_of_neg h1] at hd
    have := le_abs_self d
    linarith
  · rw [h1, abs_zero] at hd
    exact absurd hd (not_lt.mpr (abs_nonneg d))
  · left
    refine ⟨h1, ?_⟩
    rw [abs_of_pos h1] at hd
    have := neg_abs_le d
    linarith

/-- **Counting step of Lemma 5.** The units with `|h_k| ≤ |Δ_k|` number at
most `#{k : |h_k| ≤ τ} + ‖Δ‖² / τ²`, for every `τ > 0`. -/
theorem flip_count {ι : Type*} [Fintype ι] [DecidableEq ι] (h d : ι → ℝ) {τ : ℝ} (hτ : 0 < τ) :
    ((Finset.univ.filter fun k => |h k| ≤ |d k|).card : ℝ) ≤
      ((Finset.univ.filter fun k => |h k| ≤ τ).card : ℝ) + (∑ k, d k ^ 2) / τ ^ 2 := by
  have hsub : (Finset.univ.filter fun k => |h k| ≤ |d k|) ⊆
      (Finset.univ.filter fun k => |h k| ≤ τ) ∪ (Finset.univ.filter fun k => τ < |d k|) := by
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hc : |h k| ≤ τ
    · exact Or.inl hc
    · exact Or.inr (lt_of_lt_of_le (not_le.mp hc) hk)
  have hcard : ((Finset.univ.filter fun k => |h k| ≤ |d k|).card : ℝ) ≤
      ((Finset.univ.filter fun k => |h k| ≤ τ).card : ℝ) +
        ((Finset.univ.filter fun k => τ < |d k|).card : ℝ) := by
    exact_mod_cast (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  have hB : ((Finset.univ.filter fun k => τ < |d k|).card : ℝ) * τ ^ 2 ≤ ∑ k, d k ^ 2 := by
    calc ((Finset.univ.filter fun k => τ < |d k|).card : ℝ) * τ ^ 2
        = ∑ k ∈ Finset.univ.filter (fun k => τ < |d k|), τ ^ 2 := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ k ∈ Finset.univ.filter (fun k => τ < |d k|), d k ^ 2 := by
          apply Finset.sum_le_sum
          intro k hk
          simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hk
          nlinarith [sq_abs (d k), abs_nonneg (d k)]
      _ ≤ ∑ k, d k ^ 2 :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _)
            (fun k _ _ => sq_nonneg (d k))
  have hτ2 : 0 < τ ^ 2 := by positivity
  have hdiv : ((Finset.univ.filter fun k => τ < |d k|).card : ℝ) ≤ (∑ k, d k ^ 2) / τ ^ 2 := by
    rw [le_div_iff₀ hτ2]
    exact hB
  linarith

end NeuroConjectures.FeedbackAlignment
