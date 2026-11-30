import Mathlib

/-!
# Proper sources die in threshold-linear networks

Curto and Morrison (2023, Open Question 13) asked whether the activity of a
proper source of a combinatorial threshold-linear network (CTLN) always tends
to zero. This file proves it for every graph, every legal parameter choice and
every solution started in the nonnegative orthant
(`ctln_proper_source_dies`), as a corollary of a statement about general
threshold-linear networks (`tln_decay`).

See `results/ctln-proper-sources/` (PROOF.md, Remark 5, and FORMALIZATION.md)
for the written argument this file follows. The key step is that
`V t = log u t - w t / u t + ε t` is nonincreasing once total activity is at
least `θ_j / (1 + δ)`, where `u` is the source and `w` one out-neighbour.
-/

namespace NeuroConjectures.CTLNProperSources

open Set Filter Topology Real

/-- `x` solves the threshold-linear network `dx_k/dt = -x_k + [θ_k + Σ_m W_km x_m]_+`
on `[0, ∞)`. -/
def IsSolution {n : ℕ} (W : Fin n → Fin n → ℝ) (θ : Fin n → ℝ) (x : ℝ → Fin n → ℝ) :
    Prop :=
  ∀ k t, 0 ≤ t → HasDerivWithinAt (fun s => x s k)
    (-x t k + max (θ k + ∑ m, W k m * x t m) 0) (Ici 0) t

/-- Comparison with a differentiable barrier, for functions with derivatives
within `[0, ∞)`. -/
theorem le_of_boundary {f f' B B' : ℝ → ℝ} {a : ℝ} (ha0 : 0 ≤ a)
    (hf : ∀ t, a ≤ t → HasDerivWithinAt f (f' t) (Ici 0) t)
    (hB : ∀ t, HasDerivAt B (B' t) t) (hfa : f a ≤ B a)
    (bound : ∀ t, a ≤ t → f t = B t → f' t < B' t) :
    ∀ t, a ≤ t → f t ≤ B t := by
  intro t ht
  have hcont : ContinuousOn f (Icc a t) := fun s hs =>
    ((hf s hs.1).continuousWithinAt).mono (fun r hr => Set.mem_Ici.2 (le_trans ha0 hr.1))
  have hf' : ∀ s ∈ Ico a t, HasDerivWithinAt f (f' s) (Ici s) s := fun s hs =>
    (hf s hs.1).mono (fun r hr => Set.mem_Ici.2 (le_trans (le_trans ha0 hs.1) (Set.mem_Ici.1 hr)))
  exact image_le_of_deriv_right_lt_deriv_boundary hcont hf' hfa hB
    (fun s hs => bound s hs.1) ⟨ht, le_rfl⟩

/-- A function with nonpositive derivative on `[a, ∞)` does not increase. -/
theorem le_of_deriv_nonpos {g g' : ℝ → ℝ} {a : ℝ} (ha0 : 0 ≤ a)
    (hg : ∀ t, a ≤ t → HasDerivWithinAt g (g' t) (Ici 0) t)
    (hneg : ∀ t, a ≤ t → g' t ≤ 0) : ∀ t, a ≤ t → g t ≤ g a := by
  intro t ht
  apply le_of_forall_pos_le_add
  intro e he
  have hpos : 0 < t - a + 1 := by linarith
  have hne : t - a + 1 ≠ 0 := hpos.ne'
  obtain ⟨η, hη⟩ : ∃ η : ℝ, η = e / (t - a + 1) := ⟨_, rfl⟩
  have hηpos : 0 < η := by rw [hη]; exact div_pos he hpos
  have key : g t ≤ t * η + (g a + η - a * η) :=
    le_of_boundary (B := fun s => s * η + (g a + η - a * η)) (B' := fun _ => η)
      ha0 hg (fun s => (hasDerivAt_mul_const η).add_const _)
      (by show g a ≤ a * η + (g a + η - a * η); linarith)
      (fun s hs _ => by show g' s < η; linarith [hneg s hs]) t ht
  have h2 : η * (t - a + 1) = e := by rw [hη]; field_simp
  linarith

/-- If `f' ≤ -c f` on `[a, ∞)` then `f t · e^{ct}` does not increase. -/
theorem mul_exp_le {f f' : ℝ → ℝ} {a c : ℝ} (ha0 : 0 ≤ a)
    (hf : ∀ t, a ≤ t → HasDerivWithinAt f (f' t) (Ici 0) t)
    (hb : ∀ t, a ≤ t → f' t ≤ -c * f t) :
    ∀ t, a ≤ t → f t * exp (t * c) ≤ f a * exp (a * c) := by
  refine le_of_deriv_nonpos (g := fun s => f s * exp (s * c))
    (g' := fun s => f' s * exp (s * c) + f s * (exp (s * c) * c)) ha0 ?_ ?_
  · intro t ht
    exact (hf t ht).mul ((hasDerivAt_mul_const c).exp.hasDerivWithinAt)
  · intro t ht
    have h1 := hb t ht
    have h2 := exp_pos (t * c)
    show f' t * exp (t * c) + f t * (exp (t * c) * c) ≤ 0
    nlinarith [mul_le_mul_of_nonneg_right h1 h2.le]

theorem sum_ite_mul {n : ℕ} (k : Fin n) (v : Fin n → ℝ) (a : ℝ) :
    ∑ m, (if m = k then a else 0) * v m = a * v k := by
  simp

/-- **General theorem.** In a threshold-linear network with off-diagonal
weights in `[-1 - δ, 0]`, a node `j` that receives weight `-1 - δ` from every
other node, sends weight at least `-1 + ε` (with `0 < ε ≤ 1`) to some node `i`,
and has the smallest input `θ_j > 0`, has activity tending to zero along every
solution that starts in the nonnegative orthant. -/
theorem tln_decay {n : ℕ} (W : Fin n → Fin n → ℝ) (θ : Fin n → ℝ) (δ ε : ℝ)
    (j i : Fin n) (hδ : 0 < δ) (hε : 0 < ε) (hε1 : ε ≤ 1) (hij : i ≠ j)
    (hWd : ∀ k, W k k = 0)
    (hW : ∀ k m, k ≠ m → -1 - δ ≤ W k m ∧ W k m ≤ 0)
    (hj : ∀ m, m ≠ j → W j m = -1 - δ)
    (hi : -1 + ε ≤ W i j)
    (hθj : 0 < θ j) (hθ : ∀ k, θ j ≤ θ k)
    (x : ℝ → Fin n → ℝ) (hx : IsSolution W θ x) (hx0 : ∀ k, 0 ≤ x 0 k) :
    Tendsto (fun t => x t j) atTop (𝓝 0) := by
  obtain ⟨T, hT⟩ : ∃ T : ℝ → ℝ, T = fun t => ∑ m, x t m := ⟨_, rfl⟩
  have hTt : ∀ t, T t = ∑ m, x t m := fun t => by rw [hT]
  obtain ⟨Y, hY⟩ : ∃ Y : Fin n → ℝ → ℝ, ∀ k t, Y k t = θ k + ∑ m, W k m * x t m :=
    ⟨fun k t => θ k + ∑ m, W k m * x t m, fun _ _ => rfl⟩
  have hder : ∀ k t, 0 ≤ t → HasDerivWithinAt (fun s => x s k)
      (-x t k + max (Y k t) 0) (Ici 0) t := by
    intro k t ht
    rw [hY]
    exact hx k t ht
  -- Step 1: the orthant is forward invariant.
  have hnn : ∀ t, 0 ≤ t → ∀ k, 0 ≤ x t k := by
    intro t ht k
    have h : -x t k * exp (t * 1) ≤ -x 0 k * exp (0 * 1) :=
      mul_exp_le (f := fun s => -x s k) (f' := fun s => -(-x s k + max (Y k s) 0))
        (c := 1) le_rfl (fun s hs => (hder k s hs).neg)
        (fun s _ => by
          show -(-x s k + max (Y k s) 0) ≤ -1 * -x s k
          have := le_max_right (Y k s) 0
          linarith) t ht
    have e0 : exp ((0 : ℝ) * 1) = 1 := by simp
    rw [e0] at h
    by_contra hneg
    push_neg at hneg
    have := mul_pos (show 0 < -x t k by linarith) (exp_pos (t * 1))
    have := hx0 k
    linarith
  -- Step 2: bounds on the inputs.
  have hYlow : ∀ t, 0 ≤ t → ∀ k, θ j - (1 + δ) * (T t - x t k) ≤ Y k t := by
    intro t ht k
    have hterm : ∀ m, -(1 + δ) * x t m + (if m = k then (1 + δ) else 0) * x t m
        ≤ W k m * x t m := by
      intro m
      have h2 := hnn t ht m
      by_cases h : m = k
      · subst h
        rw [if_pos rfl, hWd]
        linarith
      · rw [if_neg h, zero_mul, add_zero]
        have h1 := mul_le_mul_of_nonneg_right (hW k m (fun e => h e.symm)).1 h2
        linarith
    have hsum := Finset.sum_le_sum (fun m (_ : m ∈ Finset.univ) => hterm m)
    rw [Finset.sum_add_distrib, sum_ite_mul, ← Finset.mul_sum] at hsum
    rw [hY, hTt]
    have := hθ k
    linarith
  have hYj : ∀ t, Y j t = θ j - (1 + δ) * (T t - x t j) := by
    intro t
    have hterm : ∀ m, W j m * x t m
        = -(1 + δ) * x t m + (if m = j then (1 + δ) else 0) * x t m := by
      intro m
      by_cases h : m = j
      · rw [h, if_pos rfl, hWd]; ring
      · rw [if_neg h, hj m h]; ring
    rw [hY, hTt, Finset.sum_congr rfl (fun m _ => hterm m), Finset.sum_add_distrib,
      sum_ite_mul, ← Finset.mul_sum]
    ring
  have hYi : ∀ t, 0 ≤ t →
      θ j - (1 + δ) * (T t - x t i) + (δ + ε) * x t j ≤ Y i t := by
    intro t ht
    have hterm : ∀ m, -(1 + δ) * x t m + (if m = i then (1 + δ) else 0) * x t m
        + (if m = j then (δ + ε) else 0) * x t m ≤ W i m * x t m := by
      intro m
      have h2 := hnn t ht m
      by_cases h : m = i
      · rw [h, if_pos rfl, if_neg hij, hWd]
        linarith
      · by_cases h' : m = j
        · rw [h', if_neg (Ne.symm hij), if_pos rfl]
          have h1 := mul_le_mul_of_nonneg_right hi (hnn t ht j)
          linarith
        · rw [if_neg h, if_neg h']
          have h1 := mul_le_mul_of_nonneg_right (hW i m (fun e => h e.symm)).1 h2
          linarith
    have hsum := Finset.sum_le_sum (fun m (_ : m ∈ Finset.univ) => hterm m)
    rw [Finset.sum_add_distrib, Finset.sum_add_distrib, sum_ite_mul, sum_ite_mul,
      ← Finset.mul_sum] at hsum
    rw [hY, hTt]
    have := hθ i
    linarith
  have hYup : ∀ t, 0 ≤ t → ∀ k, Y k t ≤ θ k := by
    intro t ht k
    rw [hY]
    have : ∑ m, W k m * x t m ≤ 0 := Finset.sum_nonpos (fun m _ => by
      by_cases h : m = k
      · rw [h, hWd, zero_mul]
      · have := mul_le_mul_of_nonneg_right (hW k m (fun e => h e.symm)).2 (hnn t ht m)
        linarith)
    linarith
  -- Step 3: total activity eventually stays above θ_j / (1 + δ).
  have hTder : ∀ t, 0 ≤ t →
      HasDerivWithinAt T (∑ k, (-x t k + max (Y k t) 0)) (Ici 0) t := by
    intro t ht
    have h := HasDerivWithinAt.sum (u := Finset.univ) (fun k _ => hder k t ht)
    rw [hT]
    convert h using 1
    ext s
    rw [Finset.sum_apply]
  have hTlow : ∀ t, 0 ≤ t → (n : ℝ) * θ j - (1 + (1 + δ) * ((n : ℝ) - 1)) * T t
      ≤ ∑ k, (-x t k + max (Y k t) 0) := by
    intro t ht
    have h1 : ∀ k ∈ (Finset.univ : Finset (Fin n)),
        (θ j - (1 + δ) * T t) + δ * x t k ≤ -x t k + max (Y k t) 0 := by
      intro k _
      have := hYlow t ht k
      have := le_max_left (Y k t) 0
      linarith
    have h2 := Finset.sum_le_sum h1
    have h3 : ∑ k, ((θ j - (1 + δ) * T t) + δ * x t k)
        = (n : ℝ) * (θ j - (1 + δ) * T t) + δ * T t := by
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul, ← Finset.mul_sum, ← hTt]
    linarith
  have hn1 : (1 : ℝ) ≤ n := by
    have : 1 ≤ n := Nat.one_le_iff_ne_zero.mpr (by rintro rfl; exact Fin.elim0 j)
    exact_mod_cast this
  obtain ⟨C, hC⟩ : ∃ C : ℝ, C = 1 + (1 + δ) * ((n : ℝ) - 1) := ⟨_, rfl⟩
  have hCpos : 0 < C := by rw [hC]; nlinarith
  have hCne : C ≠ 0 := hCpos.ne'
  obtain ⟨L, hL⟩ : ∃ L : ℝ, C * L = n * θ j := ⟨n * θ j / C, by field_simp⟩
  have h1δ : (0 : ℝ) < 1 + δ := by linarith
  have h1δne : (1 : ℝ) + δ ≠ 0 := h1δ.ne'
  obtain ⟨τ, hτ⟩ : ∃ τ : ℝ, (1 + δ) * τ = θ j := ⟨θ j / (1 + δ), by field_simp⟩
  have hLτ : 0 < L - τ := by
    have e : C * (1 + δ) * (L - τ) = θ j * δ := by
      linear_combination (1 + δ) * hL - C * hτ - θ j * hC
    nlinarith [mul_pos hθj hδ, mul_pos hCpos h1δ]
  obtain ⟨t0, ht0⟩ : ∃ t0 : ℝ, t0 = max (L - T 0) 0 / ((L - τ) * C) := ⟨_, rfl⟩
  have ht0nn : 0 ≤ t0 := by
    rw [ht0]; exact div_nonneg (le_max_right _ _) (mul_pos hLτ hCpos).le
  have hfl : ∀ t, t0 ≤ t → τ ≤ T t := by
    intro t ht
    have htnn : 0 ≤ t := le_trans ht0nn ht
    have h : (L - T t) * exp (t * C) ≤ (L - T 0) * exp (0 * C) :=
      mul_exp_le (f := fun s => L - T s) (f' := fun s => -(∑ k, (-x s k + max (Y k s) 0)))
        (c := C) le_rfl (fun s hs => (hTder s hs).const_sub L)
        (fun s hs => by
          show -(∑ k, (-x s k + max (Y k s) 0)) ≤ -C * (L - T s)
          have := hTlow s hs
          rw [← hC] at this
          linarith [hL]) t htnn
    have e0 : exp ((0 : ℝ) * C) = 1 := by simp
    rw [e0, mul_one] at h
    have hE : t * C + 1 ≤ exp (t * C) := Real.add_one_le_exp _
    have e1 : (L - τ) * C * t0 = max (L - T 0) 0 := by
      rw [ht0]
      have : (L - τ) * C ≠ 0 := (mul_pos hLτ hCpos).ne'
      field_simp
    have hA : max (L - T 0) 0 ≤ (L - τ) * exp (t * C) := by
      have h3 := mul_le_mul_of_nonneg_left ht (mul_pos hLτ hCpos).le
      have h4 := mul_le_mul_of_nonneg_left hE hLτ.le
      nlinarith
    have hB : (L - T t) * exp (t * C) ≤ (L - τ) * exp (t * C) :=
      le_trans (le_trans h (le_max_left _ _)) hA
    have := le_of_mul_le_mul_right hB (exp_pos _)
    linarith
  have hYjup : ∀ t, t0 ≤ t → Y j t ≤ (1 + δ) * x t j := by
    intro t ht
    rw [hYj]
    have h1 := mul_le_mul_of_nonneg_left (hfl t ht) h1δ.le
    linarith
  -- Step 4: the out-neighbour stays bounded.
  obtain ⟨M, hM0, hM⟩ : ∃ M : ℝ, 0 ≤ M ∧ ∀ t, 0 ≤ t → x t i ≤ M := by
    refine ⟨θ i + max (x 0 i - θ i) 0, ?_, ?_⟩
    · have := le_max_right (x 0 i - θ i) 0
      have := hθ i
      linarith
    · intro t ht
      have h : (x t i - θ i) * exp (t * 1) ≤ (x 0 i - θ i) * exp (0 * 1) :=
        mul_exp_le (f := fun s => x s i - θ i) (f' := fun s => -x s i + max (Y i s) 0)
          (c := 1) le_rfl (fun s hs => (hder i s hs).sub_const (θ i))
          (fun s hs => by
            show -x s i + max (Y i s) 0 ≤ -1 * (x s i - θ i)
            have := max_le (hYup s hs i) (le_trans hθj.le (hθ i))
            linarith) t ht
      have e0 : exp ((0 : ℝ) * 1) = 1 := by simp
      rw [e0, mul_one] at h
      have hE : t + 1 ≤ exp t := Real.add_one_le_exp t
      by_cases hd : x t i - θ i ≤ 0
      · have := le_max_right (x 0 i - θ i) 0
        linarith
      · push_neg at hd
        have h3 := mul_le_mul_of_nonneg_left hE hd.le
        have h4 := mul_nonneg hd.le ht
        have := le_max_left (x 0 i - θ i) 0
        nlinarith
  -- Step 5: the source is either zero from t0 on, or positive from t0 on.
  by_cases hu0 : x t0 j ≤ 0
  · have hzero : ∀ t, t0 ≤ t → x t j = 0 := by
      intro t ht
      have h : x t j * exp (t * -δ) ≤ x t0 j * exp (t0 * -δ) :=
        mul_exp_le (f := fun s => x s j) (f' := fun s => -x s j + max (Y j s) 0)
          (c := -δ) ht0nn (fun s hs => hder j s (le_trans ht0nn hs))
          (fun s hs => by
            show -x s j + max (Y j s) 0 ≤ - -δ * x s j
            have hpos := hnn s (le_trans ht0nn hs) j
            have := max_le (hYjup s hs) (mul_nonneg h1δ.le hpos)
            linarith) t ht
      have h0 : x t0 j = 0 := le_antisymm hu0 (hnn t0 ht0nn j)
      rw [h0, zero_mul] at h
      have hpos := hnn t (le_trans ht0nn ht) j
      have hE := exp_pos (t * -δ)
      by_contra hne
      have : 0 < x t j := lt_of_le_of_ne hpos (Ne.symm hne)
      have := mul_pos this hE
      linarith
    refine (tendsto_const_nhds : Tendsto (fun _ : ℝ => (0 : ℝ)) atTop (𝓝 0)).congr' ?_
    exact Filter.eventually_atTop.2 ⟨t0, fun t ht => (hzero t ht).symm⟩
  push_neg at hu0
  have hupos : ∀ t, t0 ≤ t → 0 < x t j := by
    intro t ht
    have h : -x t j * exp (t * 1) ≤ -x t0 j * exp (t0 * 1) :=
      mul_exp_le (f := fun s => -x s j) (f' := fun s => -(-x s j + max (Y j s) 0))
        (c := 1) ht0nn (fun s hs => (hder j s (le_trans ht0nn hs)).neg)
        (fun s _ => by
          show -(-x s j + max (Y j s) 0) ≤ -1 * -x s j
          have := le_max_right (Y j s) 0
          linarith) t ht
    have h1 := mul_pos hu0 (exp_pos (t0 * 1))
    by_contra hneg
    push_neg at hneg
    have := mul_nonneg (show 0 ≤ -x t j by linarith) (exp_pos (t * 1)).le
    linarith
  -- Step 6: V = log u - w / u + ε t does not increase from t0 on.
  have hV : ∀ t, t0 ≤ t →
      Real.log (x t j) - x t i / x t j + t * ε
        ≤ Real.log (x t0 j) - x t0 i / x t0 j + t0 * ε := by
    refine le_of_deriv_nonpos (g := fun s => Real.log (x s j) - x s i / x s j + s * ε)
      (g' := fun s => (-x s j + max (Y j s) 0) / x s j
        - ((-x s i + max (Y i s) 0) * x s j - x s i * (-x s j + max (Y j s) 0)) / x s j ^ 2
        + ε) ht0nn ?_ ?_
    · intro t ht
      have htnn : 0 ≤ t := le_trans ht0nn ht
      have hne : x t j ≠ 0 := (hupos t ht).ne'
      exact (((hder j t htnn).log hne).sub ((hder i t htnn).div (hder j t htnn) hne)).add
        (hasDerivAt_mul_const ε).hasDerivWithinAt
    · intro t ht
      have htnn : 0 ≤ t := le_trans ht0nn ht
      have hu := hupos t ht
      have hne : x t j ≠ 0 := hu.ne'
      have hw := hnn t htnn i
      show (-x t j + max (Y j t) 0) / x t j
        - ((-x t i + max (Y i t) 0) * x t j - x t i * (-x t j + max (Y j t) 0)) / x t j ^ 2
        + ε ≤ 0
      have key : (-x t j + max (Y j t) 0) * (x t j + x t i)
          - (-x t i + max (Y i t) 0) * x t j ≤ -ε * x t j ^ 2 := by
        have hb0 : 0 ≤ max (Y i t) 0 := le_max_right _ _
        have hb1 : Y i t ≤ max (Y i t) 0 := le_max_left _ _
        have hsq : 0 ≤ (1 - ε) * x t j ^ 2 :=
          mul_nonneg (by linarith) (sq_nonneg _)
        by_cases hyj : Y j t ≤ 0
        · rw [max_eq_right hyj]
          have := mul_nonneg hb0 hu.le
          nlinarith
        · push_neg at hyj
          rw [max_eq_left hyj.le]
          have hYi' : Y j t + (1 + δ) * x t i - (1 - ε) * x t j ≤ max (Y i t) 0 := by
            have := hYi t htnn
            have := hYj t
            linarith
          have h1 := mul_le_mul_of_nonneg_right hYi' hu.le
          have h2 := mul_le_mul_of_nonneg_left (hYjup t ht) hw
          nlinarith
      have hq : ((-x t j + max (Y j t) 0) / x t j
          - ((-x t i + max (Y i t) 0) * x t j - x t i * (-x t j + max (Y j t) 0)) / x t j ^ 2
          + ε) * x t j ^ 2
          = (-x t j + max (Y j t) 0) * (x t j + x t i)
            - (-x t i + max (Y i t) 0) * x t j + ε * x t j ^ 2 := by
        field_simp <;> ring
      have hu2 : 0 < x t j ^ 2 := by positivity
      nlinarith
  -- Step 7: conclude.
  obtain ⟨R, hR⟩ : ∃ R : ℝ, R = Real.log (x t0 j) - x t0 i / x t0 j + t0 * ε := ⟨_, rfl⟩
  refine tendsto_order.2 ⟨fun a ha => ?_, fun η hη => ?_⟩
  · exact Filter.eventually_atTop.2 ⟨0, fun t ht => lt_of_lt_of_le ha (hnn t ht j)⟩
  · obtain ⟨N, hN⟩ : ∃ N : ℝ, N = max t0 ((R - (Real.log η - M / η)) / ε + 1) := ⟨_, rfl⟩
    refine Filter.eventually_atTop.2 ⟨N, fun t ht => ?_⟩
    have ht0 : t0 ≤ t := le_trans (by rw [hN]; exact le_max_left _ _) ht
    have ht1 : (R - (Real.log η - M / η)) / ε + 1 ≤ t :=
      le_trans (by rw [hN]; exact le_max_right _ _) ht
    have htnn : 0 ≤ t := le_trans ht0nn ht0
    by_contra hge
    push_neg at hge
    have hu := hupos t ht0
    have hlog : Real.log η ≤ Real.log (x t j) := Real.log_le_log hη hge
    have hune : x t j ≠ 0 := hu.ne'
    have hηne : η ≠ 0 := hη.ne'
    have hεne : ε ≠ 0 := hε.ne'
    have hq1 : x t i / x t j * x t j = x t i := by field_simp
    have hq2 : M / η * η = M := by field_simp
    have hq0 : 0 ≤ M / η := div_nonneg hM0 hη.le
    have hratio : x t i / x t j ≤ M / η := by
      have h3 := mul_le_mul_of_nonneg_left hge hq0
      have h4 := hM t htnn
      have h5 : x t i / x t j * x t j ≤ M / η * x t j := by nlinarith
      exact le_of_mul_le_mul_right h5 hu
    have hVt := hV t ht0
    rw [← hR] at hVt
    have h6 : (R - (Real.log η - M / η)) / ε * ε = R - (Real.log η - M / η) := by
      field_simp
    have h7 := mul_le_mul_of_nonneg_right ht1 hε.le
    nlinarith

/-- CTLN weights on a directed graph: `G m k` means an edge `m → k`. -/
def ctlnW {n : ℕ} (G : Fin n → Fin n → Prop) [DecidableRel G] (ε δ : ℝ) (k m : Fin n) : ℝ :=
  if k = m then 0 else if G m k then -1 + ε else -1 - δ

/-- **Curto–Morrison Open Question 13.** In a CTLN with legal parameters
(`δ > 0`, `θ > 0`, `0 < ε < δ / (1 + δ)`), the activity of a proper source `j`
(no incoming edge, at least one outgoing edge) tends to zero along every
solution that starts in the nonnegative orthant. -/
theorem ctln_proper_source_dies {n : ℕ} (G : Fin n → Fin n → Prop) [DecidableRel G]
    (ε δ θ : ℝ) (hδ : 0 < δ) (hθ : 0 < θ) (hε : 0 < ε) (hεδ : ε < δ / (1 + δ))
    (j : Fin n) (hsrc : ∀ m, ¬ G m j) (hout : ∃ i, G j i)
    (x : ℝ → Fin n → ℝ) (hx : IsSolution (ctlnW G ε δ) (fun _ => θ) x)
    (hx0 : ∀ k, 0 ≤ x 0 k) :
    Tendsto (fun t => x t j) atTop (𝓝 0) := by
  obtain ⟨i, hi⟩ := hout
  have hij : i ≠ j := by
    rintro rfl
    exact hsrc i hi
  have hε1 : ε < 1 := lt_trans hεδ ((div_lt_one (by linarith)).2 (by linarith))
  refine tln_decay (ctlnW G ε δ) (fun _ => θ) δ ε j i hδ hε hε1.le hij ?_ ?_ ?_ ?_ hθ
    (fun _ => le_rfl) x hx hx0
  · intro k
    simp [ctlnW]
  · intro k m hkm
    unfold ctlnW
    rw [if_neg hkm]
    split_ifs <;> constructor <;> linarith
  · intro m hm
    unfold ctlnW
    rw [if_neg (Ne.symm hm), if_neg (hsrc m)]
  · unfold ctlnW
    rw [if_neg hij, if_pos hi]

end NeuroConjectures.CTLNProperSources
