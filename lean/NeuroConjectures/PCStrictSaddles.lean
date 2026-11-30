import Mathlib

/-!
# A non-strict saddle of the equilibrated predictive coding energy

Innocenti, Achour, Singh and Buckley (NeurIPS 2024, arXiv:2408.11979)
conjectured that every saddle of the equilibrated predictive coding energy of a
deep linear network is strict. This module checks the counterexample of
`results/pc-strict-saddles/PROOF.md`, Theorem 3.

Network: one input, one hidden unit with activity `z`, one output, weights
`w₁` (input to hidden) and `w₂` (hidden to output). Data: the two samples
`(x, y) = (1, 1)` and `(-1, 1)`. The predictive coding energy, averaged over
the samples, is `energy w₁ w₂ z₁ z₂`. The equilibrated energy `F w₁ w₂` is its
minimum over the hidden activities (`F_isLeast`), and equals the closed form of
Innocenti et al., Eq. 5.

At `(w₁, w₂) = (1, 0)` both first partial derivatives and all four second
partial derivatives vanish (`gradient_eq_zero`, `hessian_eq_zero`), `F` is
smooth (`contDiff_F`), and the point is neither a local minimum nor a local
maximum (`not_isLocalMin`, `not_isLocalMax`). So it is a saddle whose Hessian,
the zero matrix, has no negative eigenvalue.
-/

namespace NeuroConjectures.PCStrictSaddles

open Filter Topology

/-- Predictive coding energy of the network `x → z → y`, averaged over the two
samples `(1, 1)` and `(-1, 1)`, with hidden activities `z₁` and `z₂`. -/
noncomputable def energy (w₁ w₂ z₁ z₂ : ℝ) : ℝ :=
  ((z₁ - w₁ * 1) ^ 2 + (1 - w₂ * z₁) ^ 2 + (z₂ - w₁ * (-1)) ^ 2 + (1 - w₂ * z₂) ^ 2) / 4

/-- The equilibrated energy, in the closed form of Innocenti et al. (2024),
Eq. 5, for this network and data. -/
noncomputable def F (w₁ w₂ : ℝ) : ℝ :=
  (1 + w₁ ^ 2 * w₂ ^ 2) / (2 * (1 + w₂ ^ 2))

/-- The energy exceeds `F` by a sum of squares. -/
theorem energy_sub_F (w₁ w₂ z₁ z₂ : ℝ) :
    energy w₁ w₂ z₁ z₂ - F w₁ w₂ =
      (((1 + w₂ ^ 2) * z₁ - (w₁ + w₂)) ^ 2 + ((1 + w₂ ^ 2) * z₂ - (w₂ - w₁)) ^ 2) /
        (4 * (1 + w₂ ^ 2)) := by
  have hb : (1 + w₂ ^ 2) ≠ 0 := by positivity
  unfold energy F
  first | (field_simp; ring) | field_simp

/-- `F` is the energy minimised over the hidden activities: the equilibrated
energy. -/
theorem F_isLeast (w₁ w₂ : ℝ) :
    IsLeast (Set.range fun z : ℝ × ℝ => energy w₁ w₂ z.1 z.2) (F w₁ w₂) := by
  have hb : (1 + w₂ ^ 2) ≠ 0 := by positivity
  refine ⟨⟨((w₁ + w₂) / (1 + w₂ ^ 2), (w₂ - w₁) / (1 + w₂ ^ 2)), ?_⟩, ?_⟩
  · show energy w₁ w₂ ((w₁ + w₂) / (1 + w₂ ^ 2)) ((w₂ - w₁) / (1 + w₂ ^ 2)) = F w₁ w₂
    have h := energy_sub_F w₁ w₂ ((w₁ + w₂) / (1 + w₂ ^ 2)) ((w₂ - w₁) / (1 + w₂ ^ 2))
    have e1 : (1 + w₂ ^ 2) * ((w₁ + w₂) / (1 + w₂ ^ 2)) - (w₁ + w₂) = 0 := by
      first | (field_simp; ring) | field_simp
    have e2 : (1 + w₂ ^ 2) * ((w₂ - w₁) / (1 + w₂ ^ 2)) - (w₂ - w₁) = 0 := by
      first | (field_simp; ring) | field_simp
    rw [e1, e2] at h
    have h0 : ((0 : ℝ) ^ 2 + 0 ^ 2) / (4 * (1 + w₂ ^ 2)) = 0 := by simp
    exact sub_eq_zero.mp (h.trans h0)
  · rintro e ⟨z, rfl⟩
    show F w₁ w₂ ≤ energy w₁ w₂ z.1 z.2
    have h := energy_sub_F w₁ w₂ z.1 z.2
    have hpos : 0 ≤ (((1 + w₂ ^ 2) * z.1 - (w₁ + w₂)) ^ 2 +
        ((1 + w₂ ^ 2) * z.2 - (w₂ - w₁)) ^ 2) / (4 * (1 + w₂ ^ 2)) := by positivity
    linarith

/-- `F - 1/2` in factored form. -/
theorem F_sub_half (a b : ℝ) : F a b - 1 / 2 = b ^ 2 * (a ^ 2 - 1) / (2 * (1 + b ^ 2)) := by
  have hb : (1 + b ^ 2) ≠ 0 := by positivity
  unfold F
  first | (field_simp; ring) | field_simp

theorem F_one_zero : F 1 0 = 1 / 2 := by
  unfold F
  norm_num

/-- `F` is smooth (in particular twice continuously differentiable), so its
Hessian is the matrix of its second partial derivatives. -/
theorem contDiff_F : ContDiff ℝ 2 (fun p : ℝ × ℝ => F p.1 p.2) := by
  unfold F
  apply ContDiff.div
  · fun_prop
  · fun_prop
  · intro p
    show (2 : ℝ) * (1 + p.2 ^ 2) ≠ 0
    positivity

/-- Partial derivative in `w₁`. -/
theorem hasDerivAt_fst (a b : ℝ) :
    HasDerivAt (fun x => F x b) (a * b ^ 2 / (1 + b ^ 2)) a := by
  have hb : (1 + b ^ 2) ≠ 0 := by positivity
  have hn : HasDerivAt (fun x : ℝ => 1 + x ^ 2 * b ^ 2) (2 * a * b ^ 2) a := by
    refine (((hasDerivAt_pow 2 a).mul_const (b ^ 2)).const_add 1).congr_deriv ?_
    norm_num
  refine (hn.div_const (2 * (1 + b ^ 2))).congr_deriv ?_
  first | (field_simp; ring) | field_simp

/-- Partial derivative in `w₂`. -/
theorem hasDerivAt_snd (a b : ℝ) :
    HasDerivAt (fun y => F a y) (b * (a ^ 2 - 1) / (1 + b ^ 2) ^ 2) b := by
  have hb : (1 + b ^ 2) ≠ 0 := by positivity
  have hn : HasDerivAt (fun y : ℝ => 1 + a ^ 2 * y ^ 2) (a ^ 2 * (2 * b)) b := by
    refine (((hasDerivAt_pow 2 b).const_mul (a ^ 2)).const_add 1).congr_deriv ?_
    norm_num
  have hd : HasDerivAt (fun y : ℝ => 2 * (1 + y ^ 2)) (2 * (2 * b)) b := by
    refine (((hasDerivAt_pow 2 b).const_add 1).const_mul 2).congr_deriv ?_
    norm_num
  refine (hn.div hd (show (2 : ℝ) * (1 + b ^ 2) ≠ 0 by positivity)).congr_deriv ?_
  first | (field_simp; ring) | field_simp

theorem deriv_fst (a b : ℝ) : deriv (fun x => F x b) a = a * b ^ 2 / (1 + b ^ 2) :=
  (hasDerivAt_fst a b).deriv

theorem deriv_snd (a b : ℝ) : deriv (fun y => F a y) b = b * (a ^ 2 - 1) / (1 + b ^ 2) ^ 2 :=
  (hasDerivAt_snd a b).deriv

/-- `(1, 0)` is a critical point: both first partial derivatives vanish. -/
theorem gradient_eq_zero :
    deriv (fun x => F x 0) 1 = 0 ∧ deriv (fun y => F 1 y) 0 = 0 := by
  refine ⟨?_, ?_⟩
  · rw [deriv_fst]
    norm_num
  · rw [deriv_snd]
    norm_num

/-- All four second partial derivatives vanish at `(1, 0)`: the Hessian is the
zero matrix, which has no negative eigenvalue. -/
theorem hessian_eq_zero :
    deriv (fun x => deriv (fun x' => F x' 0) x) 1 = 0 ∧
    deriv (fun y => deriv (fun x' => F x' y) 1) 0 = 0 ∧
    deriv (fun x => deriv (fun y' => F x y') 0) 1 = 0 ∧
    deriv (fun y => deriv (fun y' => F 1 y') y) 0 = 0 := by
  simp only [deriv_fst, deriv_snd]
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp
  · have hnum : HasDerivAt (fun y : ℝ => 1 * y ^ 2) 0 0 := by
      refine ((hasDerivAt_pow 2 (0 : ℝ)).const_mul 1).congr_deriv ?_
      norm_num
    have hden : HasDerivAt (fun y : ℝ => 1 + y ^ 2) 0 0 := by
      refine ((hasDerivAt_pow 2 (0 : ℝ)).const_add 1).congr_deriv ?_
      norm_num
    have h := hnum.div hden (show (1 : ℝ) + 0 ^ 2 ≠ 0 by norm_num)
    refine h.deriv.trans ?_
    norm_num
  · simp
  · simp

/-- `(1, 0)` is not a local minimum: `F (1 - t) t < 1/2` for `0 < t < 1`. -/
theorem not_isLocalMin : ¬ IsLocalMin (fun p : ℝ × ℝ => F p.1 p.2) ((1, 0) : ℝ × ℝ) := by
  intro h
  have h' : ∀ᶠ p in 𝓝 ((1, 0) : ℝ × ℝ), F 1 0 ≤ F p.1 p.2 := h
  have hc : Continuous (fun t : ℝ => ((1 - t, t) : ℝ × ℝ)) := by fun_prop
  have hT : Tendsto (fun t : ℝ => ((1 - t, t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝 ((1, 0) : ℝ × ℝ)) := by
    have := (hc.tendsto 0).mono_left nhdsWithin_le_nhds
    simpa using this
  have h1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), F 1 0 ≤ F (1 - t) t := hT.eventually h'
  have h2 : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t := self_mem_nhdsWithin
  have h3 : ∀ᶠ t in 𝓝[>] (0 : ℝ), t < 1 :=
    (eventually_lt_nhds (show (0 : ℝ) < 1 by norm_num)).filter_mono nhdsWithin_le_nhds
  obtain ⟨t, ht, ht0, ht1⟩ := (h1.and (h2.and h3)).exists
  have e := F_sub_half (1 - t) t
  have hneg : t ^ 2 * ((1 - t) ^ 2 - 1) / (2 * (1 + t ^ 2)) < 0 := by
    apply div_neg_of_neg_of_pos
    · have hq : (1 - t) ^ 2 - 1 < 0 := by nlinarith [mul_pos ht0 (show (0 : ℝ) < 2 - t by linarith)]
      exact mul_neg_of_pos_of_neg (pow_pos ht0 2) hq
    · positivity
  rw [F_one_zero] at ht
  linarith

/-- `(1, 0)` is not a local maximum: `F (1 + t) t > 1/2` for `t > 0`. -/
theorem not_isLocalMax : ¬ IsLocalMax (fun p : ℝ × ℝ => F p.1 p.2) ((1, 0) : ℝ × ℝ) := by
  intro h
  have h' : ∀ᶠ p in 𝓝 ((1, 0) : ℝ × ℝ), F p.1 p.2 ≤ F 1 0 := h
  have hc : Continuous (fun t : ℝ => ((1 + t, t) : ℝ × ℝ)) := by fun_prop
  have hT : Tendsto (fun t : ℝ => ((1 + t, t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝 ((1, 0) : ℝ × ℝ)) := by
    have := (hc.tendsto 0).mono_left nhdsWithin_le_nhds
    simpa using this
  have h1 : ∀ᶠ t in 𝓝[>] (0 : ℝ), F (1 + t) t ≤ F 1 0 := hT.eventually h'
  have h2 : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t := self_mem_nhdsWithin
  obtain ⟨t, ht, ht0⟩ := (h1.and h2).exists
  have e := F_sub_half (1 + t) t
  have hpos : 0 < t ^ 2 * ((1 + t) ^ 2 - 1) / (2 * (1 + t ^ 2)) := by
    apply div_pos
    · have hq : 0 < (1 + t) ^ 2 - 1 := by nlinarith [sq_nonneg t]
      exact mul_pos (pow_pos ht0 2) hq
    · positivity
  rw [F_one_zero] at ht
  linarith

/-- The counterexample to the strict-saddle conjecture: `(1, 0)` is a saddle
of the equilibrated energy (a critical point that is neither a local minimum
nor a local maximum) at which every second partial derivative vanishes. -/
theorem nonstrict_saddle :
    (deriv (fun x => F x 0) 1 = 0 ∧ deriv (fun y => F 1 y) 0 = 0) ∧
    (deriv (fun x => deriv (fun x' => F x' 0) x) 1 = 0 ∧
      deriv (fun y => deriv (fun x' => F x' y) 1) 0 = 0 ∧
      deriv (fun x => deriv (fun y' => F x y') 0) 1 = 0 ∧
      deriv (fun y => deriv (fun y' => F 1 y') y) 0 = 0) ∧
    ¬ IsLocalMin (fun p : ℝ × ℝ => F p.1 p.2) ((1, 0) : ℝ × ℝ) ∧
    ¬ IsLocalMax (fun p : ℝ × ℝ => F p.1 p.2) ((1, 0) : ℝ × ℝ) :=
  ⟨gradient_eq_zero, hessian_eq_zero, not_isLocalMin, not_isLocalMax⟩

end NeuroConjectures.PCStrictSaddles
