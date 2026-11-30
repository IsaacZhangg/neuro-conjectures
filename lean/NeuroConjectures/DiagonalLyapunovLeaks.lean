import Mathlib

/-!
# Diagonal Lyapunov stability with unequal leak rates: the algebraic core

Facts used in `results/diagonal-lyapunov-leaks/PROOF.md` for the network
`ẋ = -D x + clip(W x + u)` on the box `∏ [0, 1/dᵢ]`, with `y = D x`,
`g = (W - D) x + u` and velocity `vᵢ = clip(yᵢ + gᵢ) - yᵢ`.

* `vel_mul_nonneg` (Lemma 1): if `y ∈ [0,1]` then `v (g - v) ≥ 0`.
* `gap_ge_half_sq`, `gap_nonneg` (Lemma 2): the gap term `g v - v²/2` is at
  least `v²/2`.
* `gap_max`: the gap term is the maximum over `z ∈ [0,1]` of
  `g (z - y) - (z - y)²/2`, so it is Fukushima's regularized gap.
* `lyap_derivative_le` (Lemma 3, algebraic part): the expression
  `Σ pᵢ (vᵢ (A v)ᵢ - dᵢ vᵢ (gᵢ - vᵢ))`, which PROOF.md shows is `dV/dt`, is at
  most `Σ pᵢ vᵢ (A v)ᵢ`, hence `≤ 0` when `A` is Lyapunov diagonally stable
  with weights `p`.
* `equilibrium_unique`: two equilibria coincide when `A = W - D` is
  Lyapunov diagonally stable.

The differentiability of `V` and the ODE argument (Lyapunov stability and
LaSalle) are in the written proof only.
-/

namespace NeuroConjectures.DiagonalLyapunovLeaks

open Finset

/-- Clip to `[0, 1]`. -/
noncomputable def clip (s : ℝ) : ℝ := min 1 (max 0 s)

/-- The velocity coordinate `clip(y + g) - y`. -/
noncomputable def vel (y g : ℝ) : ℝ := clip (y + g) - y

/-- The gap term `g v - v²/2`. -/
noncomputable def gap (y g : ℝ) : ℝ := g * vel y g - vel y g ^ 2 / 2

lemma clip_cases (s : ℝ) :
    (0 ≤ s ∧ s ≤ 1 ∧ clip s = s) ∨ (s ≤ 0 ∧ clip s = 0) ∨ (1 ≤ s ∧ clip s = 1) := by
  unfold clip
  rcases le_total s 0 with h | h
  · right; left
    refine ⟨h, ?_⟩
    rw [max_eq_left h]
    exact min_eq_right zero_le_one
  · rcases le_total s 1 with h' | h'
    · left
      exact ⟨h, h', by rw [max_eq_right h, min_eq_right h']⟩
    · right; right
      refine ⟨h', ?_⟩
      rw [max_eq_right h, min_eq_left h']

/-- `clip` is nondecreasing and 1-Lipschitz, in the form used for uniqueness. -/
lemma clip_lip (a b : ℝ) : (clip a - clip b) ^ 2 ≤ (clip a - clip b) * (a - b) := by
  rcases clip_cases a with ⟨h1, h2, h3⟩ | ⟨h1, h3⟩ | ⟨h1, h3⟩ <;>
  rcases clip_cases b with ⟨k1, k2, k3⟩ | ⟨k1, k3⟩ | ⟨k1, k3⟩ <;>
  rw [h3, k3] <;> nlinarith

/-- Lemma 1 of PROOF.md. -/
lemma vel_mul_nonneg {y g : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    0 ≤ vel y g * (g - vel y g) := by
  unfold vel
  rcases clip_cases (y + g) with ⟨h1, h2, h3⟩ | ⟨h1, h3⟩ | ⟨h1, h3⟩ <;>
  rw [h3] <;> nlinarith

/-- Lemma 2 of PROOF.md, one coordinate. -/
lemma gap_ge_half_sq {y g : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1) :
    vel y g ^ 2 / 2 ≤ gap y g := by
  have h := vel_mul_nonneg (g := g) hy0 hy1
  unfold gap
  nlinarith

lemma gap_nonneg {y g : ℝ} (hy0 : 0 ≤ y) (hy1 : y ≤ 1) : 0 ≤ gap y g := by
  have h := gap_ge_half_sq (g := g) hy0 hy1
  have h2 := sq_nonneg (vel y g)
  linarith

/-- The gap term is the maximum of `g (z - y) - (z - y)²/2` over `z ∈ [0,1]`. -/
lemma gap_max {y g z : ℝ} (hz0 : 0 ≤ z) (hz1 : z ≤ 1) :
    g * (z - y) - (z - y) ^ 2 / 2 ≤ gap y g := by
  unfold gap vel
  rcases clip_cases (y + g) with ⟨h1, h2, h3⟩ | ⟨h1, h3⟩ | ⟨h1, h3⟩ <;>
  rw [h3] <;>
  nlinarith [sq_nonneg (g - (z - y)), sq_nonneg z, sq_nonneg (1 - z),
    mul_nonneg hz0 (neg_nonneg.mpr (sub_nonpos.mpr h1)),
    mul_nonneg (sub_nonneg.mpr hz1) (sub_nonneg.mpr h1)]

/-- The velocity vector `vᵢ = clip(yᵢ + gᵢ) - yᵢ`. -/
noncomputable def velVec {n : ℕ} (y g : Fin n → ℝ) : Fin n → ℝ :=
  fun i => vel (y i) (g i)

/-- Lemma 3 of PROOF.md, algebraic part: dropping the leak term can only
increase the derivative, and the rest is a Lyapunov-diagonal quadratic form. -/
theorem lyap_derivative_le {n : ℕ} (p d y g : Fin n → ℝ) (A : Fin n → Fin n → ℝ)
    (hp : ∀ i, 0 < p i) (hd : ∀ i, 0 < d i)
    (hy0 : ∀ i, 0 ≤ y i) (hy1 : ∀ i, y i ≤ 1) :
    ∑ i, p i * (velVec y g i * (∑ j, A i j * velVec y g j)
        - d i * velVec y g i * (g i - velVec y g i))
      ≤ ∑ i, p i * velVec y g i * (∑ j, A i j * velVec y g j) := by
  apply Finset.sum_le_sum
  intro i _
  have h := vel_mul_nonneg (g := g i) (hy0 i) (hy1 i)
  have h2 := mul_nonneg (mul_nonneg (hp i).le (hd i).le) h
  simp only [velVec]
  nlinarith [h2]

/-- With `A` Lyapunov diagonally stable for the weights `p`, the derivative
expression of `lyap_derivative_le` is `≤ 0`. -/
theorem lyap_derivative_nonpos {n : ℕ} (p d y g : Fin n → ℝ) (A : Fin n → Fin n → ℝ)
    (hp : ∀ i, 0 < p i) (hd : ∀ i, 0 < d i)
    (hy0 : ∀ i, 0 ≤ y i) (hy1 : ∀ i, y i ≤ 1)
    (hLDS : ∀ w : Fin n → ℝ, ∑ i, p i * w i * (∑ j, A i j * w j) ≤ 0) :
    ∑ i, p i * (velVec y g i * (∑ j, A i j * velVec y g j)
        - d i * velVec y g i * (g i - velVec y g i)) ≤ 0 :=
  le_trans (lyap_derivative_le p d y g A hp hd hy0 hy1) (hLDS _)

/-- Two equilibria of `ẋ = -D x + clip(W x + u)` coincide when `W - D` is
Lyapunov diagonally stable with positive weights `p`. -/
theorem equilibrium_unique {n : ℕ} (p d u : Fin n → ℝ) (W : Fin n → Fin n → ℝ)
    (hp : ∀ i, 0 < p i) (hd : ∀ i, 0 < d i)
    (hLDS : ∀ w : Fin n → ℝ, w ≠ 0 →
      ∑ i, p i * w i * ((∑ j, W i j * w j) - d i * w i) < 0)
    (x x' : Fin n → ℝ)
    (hx : ∀ i, d i * x i = clip ((∑ j, W i j * x j) + u i))
    (hx' : ∀ i, d i * x' i = clip ((∑ j, W i j * x' j) + u i)) : x = x' := by
  by_contra hne
  have hδ : x - x' ≠ 0 := sub_ne_zero.mpr hne
  have key := hLDS (x - x') hδ
  have hnn : 0 ≤ ∑ i, p i * (x - x') i *
      ((∑ j, W i j * (x - x') j) - d i * (x - x') i) := by
    apply Finset.sum_nonneg
    intro i _
    have hm : (∑ j, W i j * (x - x') j)
        = ((∑ j, W i j * x j) + u i) - ((∑ j, W i j * x' j) + u i) := by
      simp only [Pi.sub_apply, mul_sub, Finset.sum_sub_distrib]
      ring
    have hl := clip_lip ((∑ j, W i j * x j) + u i) ((∑ j, W i j * x' j) + u i)
    rw [← hx i, ← hx' i] at hl
    rw [hm]
    simp only [Pi.sub_apply]
    set a := (∑ j, W i j * x j) + u i
    set b := (∑ j, W i j * x' j) + u i
    have hdi := hd i
    have hpi := hp i
    have h1 : 0 ≤ d i * ((x i - x' i) * (a - b - d i * (x i - x' i))) := by
      nlinarith
    have h2 : 0 ≤ (x i - x' i) * (a - b - d i * (x i - x' i)) := by
      by_contra hneg
      push_neg at hneg
      have := mul_neg_of_pos_of_neg hdi hneg
      linarith
    have h3 := mul_nonneg hpi.le h2
    nlinarith
  linarith

end NeuroConjectures.DiagonalLyapunovLeaks
