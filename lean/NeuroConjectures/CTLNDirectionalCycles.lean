import Mathlib

/-!
# Gluing fixed points around a directional cycle: the algebraic core

This module checks the algebraic steps of
`results/ctln-directional-cycles/PROOF.md` for three components.

* `pair_ineq` is Lemma 2, part 2: from the 2 × 2 system of an adjacent pair,
  the failure of the union to be a fixed point support forces `r < γ`.
* `pair_ineq_one` is Lemma 2, part 1, in the form `1 - s α > 0 → α < 1/s`.
* `cycle3_exists` and `cycle3_unique` are Theorem 2 for `N = 3`, after the
  reduction of Lemma 1. When `0 < αᵢ < rᵢ < γᵢ` for each component, the
  cycle system

    r₁ u₁ + γ₂ u₂ + α₃ u₃ = 1
    α₁ u₁ + r₂ u₂ + γ₃ u₃ = 1
    γ₁ u₁ + α₂ u₂ + r₃ u₃ = 1

  has exactly one solution, and it is positive. Column `l` holds `γₗ` in row
  `l - 1`, `rₗ` in row `l` and `αₗ` in row `l + 1`, as in PROOF.md.

For three components the proof is explicit. The Cramer numerators factor as
`(r₂ - γ₂)(r₃ - γ₃) + (r₂ - α₂)(γ₃ - α₃)` and its rotations, which are sums
of two positive products, and the determinant is a positive combination of
them.

The reduction (Lemma 1), the derivation of the inequalities from
directionality, and the general cyclic lemma (Lemma 3, any `N ≥ 3`) are not
formalized here.
-/

namespace NeuroConjectures.CTLNDirectionalCycles

/-- Lemma 2, part 1: if the common input `1 - s α` to the next component is
positive, then `α < r` with `r = 1/s`. -/
theorem pair_ineq_one {s a : ℝ} (hs : 0 < s) (h : 0 < 1 - s * a) : a < 1 / s := by
  rw [lt_div_iff₀ hs]
  linarith [mul_comm a s]

/-- Lemma 2, part 2. The pair system `rᵢ uᵢ + γ u_j = 1`, `α uᵢ + r_j u_j = 1`
has solution `((r_j - γ)/D, (rᵢ - α)/D)` with `D = rᵢ r_j - α γ`. If `α < rᵢ`
and this solution is not positive (the union is not a fixed point support),
then `r_j < γ`, given the nondegeneracy facts `D ≠ 0` and `r_j ≠ γ`. -/
theorem pair_ineq {ri rj a g : ℝ} (ha : 0 < a) (hg : 0 < g) (hai : a < ri)
    (hD0 : ri * rj - a * g ≠ 0) (hne : rj ≠ g)
    (hnot : ¬ (0 < (rj - g) / (ri * rj - a * g) ∧ 0 < (ri - a) / (ri * rj - a * g))) :
    rj < g := by
  have hri : 0 < ri := lt_trans ha hai
  rcases lt_or_gt_of_ne hD0 with hneg | hpos
  · by_contra h
    push_neg at h
    have h1 : ri * g ≤ ri * rj := mul_le_mul_of_nonneg_left h hri.le
    have h2 : a * g < ri * g := mul_lt_mul_of_pos_right hai hg
    linarith
  · have hB : 0 < (ri - a) / (ri * rj - a * g) := div_pos (by linarith) hpos
    have hA : ¬ (0 < (rj - g) / (ri * rj - a * g)) := fun h => hnot ⟨h, hB⟩
    push_neg at hA
    have hle : rj - g ≤ 0 := by
      by_contra hc
      push_neg at hc
      exact absurd hA (not_le.mpr (div_pos hc hpos))
    rcases lt_or_eq_of_le hle with h | h
    · linarith
    · exact absurd (by linarith : rj = g) hne

/-- Cramer numerator of the first coordinate. The others are its rotations. -/
def num (r₂ r₃ a₂ a₃ g₂ g₃ : ℝ) : ℝ :=
  (r₂ - g₂) * (r₃ - g₃) + (r₂ - a₂) * (g₃ - a₃)

/-- Determinant of the cycle matrix, written as a combination of numerators. -/
def det3 (r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ : ℝ) : ℝ :=
  r₁ * num r₂ r₃ a₂ a₃ g₂ g₃ + g₂ * num r₃ r₁ a₃ a₁ g₃ g₁ + a₃ * num r₁ r₂ a₁ a₂ g₁ g₂

theorem num_pos {r₂ r₃ a₂ a₃ g₂ g₃ : ℝ} (h₂ : a₂ < r₂) (h₃ : a₃ < g₃)
    (k₂ : r₂ < g₂) (k₃ : r₃ < g₃) : 0 < num r₂ r₃ a₂ a₃ g₂ g₃ := by
  unfold num
  have e1 : 0 < (r₂ - g₂) * (r₃ - g₃) := mul_pos_of_neg_of_neg (by linarith) (by linarith)
  have e2 : 0 < (r₂ - a₂) * (g₃ - a₃) := mul_pos (by linarith) (by linarith)
  linarith

/-- Any solution has first coordinate `num / det3` (cofactor expansion). -/
theorem first_coord {r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ u₁ u₂ u₃ : ℝ}
    (e₁ : r₁ * u₁ + g₂ * u₂ + a₃ * u₃ = 1)
    (e₂ : a₁ * u₁ + r₂ * u₂ + g₃ * u₃ = 1)
    (e₃ : g₁ * u₁ + a₂ * u₂ + r₃ * u₃ = 1) :
    det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ * u₁ = num r₂ r₃ a₂ a₃ g₂ g₃ := by
  unfold det3 num
  linear_combination (r₂ * r₃ - g₃ * a₂) * e₁ - (g₂ * r₃ - a₃ * a₂) * e₂ +
    (g₂ * g₃ - a₃ * r₂) * e₃

theorem solve_row {c₁ c₂ c₃ n₁ n₂ n₃ D : ℝ} (hD : D ≠ 0)
    (h : c₁ * n₁ + c₂ * n₂ + c₃ * n₃ = D) :
    c₁ * (n₁ / D) + c₂ * (n₂ / D) + c₃ * (n₃ / D) = 1 := by
  rw [show c₁ * (n₁ / D) + c₂ * (n₂ / D) + c₃ * (n₃ / D) = (c₁ * n₁ + c₂ * n₂ + c₃ * n₃) / D by
    ring, h, div_self hD]

/-- Theorem 2 for three components, existence: under `0 < αᵢ < rᵢ < γᵢ`
the cycle system has a positive solution. -/
theorem cycle3_exists {r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ : ℝ}
    (p₁ : 0 < a₁) (p₂ : 0 < a₂) (p₃ : 0 < a₃)
    (h₁ : a₁ < r₁) (h₂ : a₂ < r₂) (h₃ : a₃ < r₃)
    (k₁ : r₁ < g₁) (k₂ : r₂ < g₂) (k₃ : r₃ < g₃) :
    ∃ u₁ u₂ u₃ : ℝ, 0 < u₁ ∧ 0 < u₂ ∧ 0 < u₃ ∧
      r₁ * u₁ + g₂ * u₂ + a₃ * u₃ = 1 ∧
      a₁ * u₁ + r₂ * u₂ + g₃ * u₃ = 1 ∧
      g₁ * u₁ + a₂ * u₂ + r₃ * u₃ = 1 := by
  have n₁ : 0 < num r₂ r₃ a₂ a₃ g₂ g₃ := num_pos h₂ (by linarith) k₂ k₃
  have n₂ : 0 < num r₃ r₁ a₃ a₁ g₃ g₁ := num_pos h₃ (by linarith) k₃ k₁
  have n₃ : 0 < num r₁ r₂ a₁ a₂ g₁ g₂ := num_pos h₁ (by linarith) k₁ k₂
  have hD : 0 < det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ := by
    unfold det3
    have q₁ : 0 < r₁ := by linarith
    have q₂ : 0 < g₂ := by linarith
    have := mul_pos q₁ n₁
    have := mul_pos q₂ n₂
    have := mul_pos p₃ n₃
    linarith
  have hD0 := hD.ne'
  refine ⟨num r₂ r₃ a₂ a₃ g₂ g₃ / det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃,
    num r₃ r₁ a₃ a₁ g₃ g₁ / det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃,
    num r₁ r₂ a₁ a₂ g₁ g₂ / det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃,
    div_pos n₁ hD, div_pos n₂ hD, div_pos n₃ hD, ?_, ?_, ?_⟩
  · exact solve_row hD0 (by unfold det3; ring)
  · exact solve_row hD0 (by unfold det3 num; ring)
  · exact solve_row hD0 (by unfold det3 num; ring)

/-- Theorem 2 for three components, uniqueness: every solution equals the
positive one, so the cycle matrix is invertible. -/
theorem cycle3_unique {r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ u₁ u₂ u₃ v₁ v₂ v₃ : ℝ}
    (p₁ : 0 < a₁) (p₂ : 0 < a₂) (p₃ : 0 < a₃)
    (h₁ : a₁ < r₁) (h₂ : a₂ < r₂) (h₃ : a₃ < r₃)
    (k₁ : r₁ < g₁) (k₂ : r₂ < g₂) (k₃ : r₃ < g₃)
    (e₁ : r₁ * u₁ + g₂ * u₂ + a₃ * u₃ = 1)
    (e₂ : a₁ * u₁ + r₂ * u₂ + g₃ * u₃ = 1)
    (e₃ : g₁ * u₁ + a₂ * u₂ + r₃ * u₃ = 1)
    (f₁ : r₁ * v₁ + g₂ * v₂ + a₃ * v₃ = 1)
    (f₂ : a₁ * v₁ + r₂ * v₂ + g₃ * v₃ = 1)
    (f₃ : g₁ * v₁ + a₂ * v₂ + r₃ * v₃ = 1) :
    u₁ = v₁ ∧ u₂ = v₂ ∧ u₃ = v₃ := by
  have n₁ : 0 < num r₂ r₃ a₂ a₃ g₂ g₃ := num_pos h₂ (by linarith) k₂ k₃
  have n₂ : 0 < num r₃ r₁ a₃ a₁ g₃ g₁ := num_pos h₃ (by linarith) k₃ k₁
  have n₃ : 0 < num r₁ r₂ a₁ a₂ g₁ g₂ := num_pos h₁ (by linarith) k₁ k₂
  -- The rotated systems have the same determinant.
  have rot₁ : det3 r₂ r₃ r₁ a₂ a₃ a₁ g₂ g₃ g₁ = det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ := by
    unfold det3 num; ring
  have rot₂ : det3 r₃ r₁ r₂ a₃ a₁ a₂ g₃ g₁ g₂ = det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ := by
    unfold det3 num; ring
  have hD : 0 < det3 r₁ r₂ r₃ a₁ a₂ a₃ g₁ g₂ g₃ := by
    unfold det3
    have q₁ : 0 < r₁ := by linarith
    have q₂ : 0 < g₂ := by linarith
    have := mul_pos q₁ n₁
    have := mul_pos q₂ n₂
    have := mul_pos p₃ n₃
    linarith
  have hD0 := hD.ne'
  have cu₁ := first_coord e₁ e₂ e₃
  have cv₁ := first_coord f₁ f₂ f₃
  have cu₂ := first_coord (r₁ := r₂) (r₂ := r₃) (r₃ := r₁) (a₁ := a₂) (a₂ := a₃) (a₃ := a₁)
    (g₁ := g₂) (g₂ := g₃) (g₃ := g₁) (u₁ := u₂) (u₂ := u₃) (u₃ := u₁)
    (by linear_combination e₂) (by linear_combination e₃) (by linear_combination e₁)
  have cv₂ := first_coord (r₁ := r₂) (r₂ := r₃) (r₃ := r₁) (a₁ := a₂) (a₂ := a₃) (a₃ := a₁)
    (g₁ := g₂) (g₂ := g₃) (g₃ := g₁) (u₁ := v₂) (u₂ := v₃) (u₃ := v₁)
    (by linear_combination f₂) (by linear_combination f₃) (by linear_combination f₁)
  have cu₃ := first_coord (r₁ := r₃) (r₂ := r₁) (r₃ := r₂) (a₁ := a₃) (a₂ := a₁) (a₃ := a₂)
    (g₁ := g₃) (g₂ := g₁) (g₃ := g₂) (u₁ := u₃) (u₂ := u₁) (u₃ := u₂)
    (by linear_combination e₃) (by linear_combination e₁) (by linear_combination e₂)
  have cv₃ := first_coord (r₁ := r₃) (r₂ := r₁) (r₃ := r₂) (a₁ := a₃) (a₂ := a₁) (a₃ := a₂)
    (g₁ := g₃) (g₂ := g₁) (g₃ := g₂) (u₁ := v₃) (u₂ := v₁) (u₃ := v₂)
    (by linear_combination f₃) (by linear_combination f₁) (by linear_combination f₂)
  rw [rot₁] at cu₂ cv₂
  rw [rot₂] at cu₃ cv₃
  refine ⟨?_, ?_, ?_⟩
  · exact mul_left_cancel₀ hD0 (cu₁.trans cv₁.symm)
  · exact mul_left_cancel₀ hD0 (cu₂.trans cv₂.symm)
  · exact mul_left_cancel₀ hD0 (cu₃.trans cv₃.symm)

end NeuroConjectures.CTLNDirectionalCycles
