import Mathlib

/-!
# Long FLIP paths on the complete graph: arithmetic lemmas

This module checks some algebra in Theorem 1 of
`results/smoothed-flip-long-paths/PROOF.md` (refuting Angel–Bubeck–Peres–Wei
Conjecture 1.7). It does not model the vertex partition, the means, the path
or the state of `B` in each round: `b_margin` and `a_margin` are the final
arithmetic of Lemmas C and A only. The probabilistic step (Hoeffding plus a
union bound, Lemma D) is not formalized.

* `energy_flip`: for a symmetric weight matrix with zero diagonal, flipping
  vertex `v` changes `E(σ) = ½ ∑ᵢ ∑ⱼ Xᵢⱼ σᵢ σⱼ` by `-2 σᵥ hᵥ`, where
  `hᵥ = ∑ⱼ Xᵥⱼ σⱼ`. So a flip is strictly improving iff `σᵥ hᵥ > 0`.
* `block_sum` (Lemma B): with `2k` blocks, block `i` (0-based) carrying sign
  `(-1)^(i+1)`, and blocks `i < j` flipped to `-1`, the signed sum of block
  magnetizations is `2` for odd `j` and `0` for even `j`.
* `b_margin` (Lemma C): the clean field on a `B` vertex in round `j`, times
  that vertex's spin before the round, is exactly `ω s`.
* `a_margin` (Lemma A): the clean margin of an `A` vertex is at least
  `β f - ω b`.
* `step_improving`: clean margin above `Λ` and noise of size at most `Λ`
  give a strictly improving flip.
-/

namespace NeuroConjectures.SmoothedFlip

open Finset

/-! ## Energy change of one flip -/

variable {n : ℕ}

/-- The Ising energy `E(σ) = ½ ∑ᵢ ∑ⱼ Xᵢⱼ σᵢ σⱼ` (equal to `∑_{i<j} Xᵢⱼ σᵢ σⱼ`
when `X` is symmetric with zero diagonal). -/
noncomputable def energy (X : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) : ℝ :=
  (1 / 2) * ∑ i, ∑ j, X i j * σ i * σ j

/-- The field `hᵥ = ∑ⱼ Xᵥⱼ σⱼ` (the `j = v` term is zero for zero diagonal). -/
noncomputable def field (X : Fin n → Fin n → ℝ) (σ : Fin n → ℝ) (v : Fin n) : ℝ :=
  ∑ j, X v j * σ j

/-- Flip vertex `v`, written as `σ - 2 σᵥ eᵥ`. For `σᵥ = ±1` this is the spin
flip at `v`. -/
noncomputable def flip (σ : Fin n → ℝ) (v : Fin n) : Fin n → ℝ :=
  fun i => σ i - 2 * σ v * (if i = v then 1 else 0)

theorem flip_apply_self (σ : Fin n → ℝ) (v : Fin n) : flip σ v v = -σ v := by
  unfold flip
  rw [if_pos rfl]
  ring

theorem flip_apply_ne (σ : Fin n → ℝ) {v i : Fin n} (h : i ≠ v) :
    flip σ v i = σ i := by
  unfold flip
  rw [if_neg h]
  ring

theorem energy_flip (X : Fin n → Fin n → ℝ) (hsymm : ∀ i j, X i j = X j i)
    (hdiag : ∀ i, X i i = 0) (σ : Fin n → ℝ) (v : Fin n) :
    energy X (flip σ v) = energy X σ - 2 * σ v * field X σ v := by
  have key : ∀ i j, X i j * flip σ v i * flip σ v j
      = X i j * σ i * σ j
        - 2 * σ v * ((if i = v then X v j * σ j else 0))
        - 2 * σ v * ((if j = v then X i v * σ i else 0))
        + (2 * σ v) ^ 2 * (if i = v then (if j = v then X v v else 0) else 0) := by
    intro i j
    by_cases hi : i = v <;> by_cases hj : j = v
    · subst hi; subst hj; simp [flip] <;> ring
    · subst hi; simp [flip, hj] <;> ring
    · subst hj; simp [flip, hi] <;> ring
    · simp [flip, hi, hj]
  have h1 : ∑ i, ∑ j, (if i = v then X v j * σ j else (0 : ℝ)) = field X σ v := by
    rw [Finset.sum_comm]
    simp [field]
  have h2 : ∑ i, ∑ j, (if j = v then X i v * σ i else (0 : ℝ)) = field X σ v := by
    have hs : ∀ i, X i v = X v i := fun i => hsymm i v
    simp [field, hs]
  have h3 : ∑ i, ∑ j, (if i = v then (if j = v then X v v else 0) else (0 : ℝ)) = 0 := by
    simp [hdiag]
  unfold energy
  simp_rw [key]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [h1, h2, h3]
  ring

/-- A flip is strictly improving (lowers the energy) iff `σᵥ hᵥ > 0`. -/
theorem flip_improving_iff (X : Fin n → Fin n → ℝ) (hsymm : ∀ i j, X i j = X j i)
    (hdiag : ∀ i, X i i = 0) (σ : Fin n → ℝ) (v : Fin n) :
    energy X (flip σ v) < energy X σ ↔ 0 < σ v * field X σ v := by
  rw [energy_flip X hsymm hdiag σ v]
  constructor <;> intro h <;> linarith

/-! ## Lemma B: the alternating block sum -/

/-- Partial alternating sums `∑_{i<k} (-1)^(i+1)`. -/
def alt (k : ℕ) : ℤ := ∑ i ∈ range k, (-1 : ℤ) ^ (i + 1)

theorem alt_two_mul (k : ℕ) : alt (2 * k) = 0 := by
  induction k with
  | zero => simp [alt]
  | succ k ih =>
    unfold alt at *
    rw [show 2 * (k + 1) = 2 * k + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      Odd.neg_one_pow (show Odd (2 * k + 1) from ⟨k, rfl⟩),
      Even.neg_one_pow (show Even (2 * k + 1 + 1) from ⟨k + 1, by ring⟩)]
    norm_num

theorem alt_two_mul_add_one (k : ℕ) : alt (2 * k + 1) = -1 := by
  unfold alt
  rw [sum_range_succ]
  have := alt_two_mul k
  unfold alt at this
  rw [this, Odd.neg_one_pow (show Odd (2 * k + 1) from ⟨k, rfl⟩)]
  norm_num

theorem split_sum (g : ℕ → ℤ) (j d : ℕ) :
    ∑ i ∈ range (j + d), g i * (if i < j then -1 else 1)
      = ∑ i ∈ range (j + d), g i - 2 * ∑ i ∈ range j, g i := by
  induction d with
  | zero =>
    simp only [Nat.add_zero]
    have h : ∑ i ∈ range j, g i * (if i < j then -1 else 1) = ∑ i ∈ range j, -(g i) := by
      apply sum_congr rfl
      intro i hi
      rw [if_pos (mem_range.mp hi)]
      ring
    rw [h, sum_neg_distrib]
    ring
  | succ d ih =>
    rw [← Nat.add_assoc, sum_range_succ, sum_range_succ, ih,
      if_neg (show ¬ (j + d < j) by omega)]
    ring

/-- Lemma B. Blocks `0, …, 2k-1`; block `i` has sign `(-1)^(i+1)` (block
`i+1` of PROOF.md); blocks `i < j` are at `-1`, the rest at `+1`. -/
theorem block_sum (k j : ℕ) (hj : j ≤ 2 * k) :
    ∑ i ∈ range (2 * k), (-1 : ℤ) ^ (i + 1) * (if i < j then -1 else 1)
      = if j % 2 = 1 then 2 else 0 := by
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_le hj
  rw [hd, split_sum]
  have hall : ∑ i ∈ range (j + d), (-1 : ℤ) ^ (i + 1) = 0 := by
    rw [← hd]; exact alt_two_mul k
  rw [hall]
  rcases Nat.even_or_odd' j with ⟨r, rfl | rfl⟩
  · have h0 : alt (2 * r) = 0 := alt_two_mul r
    unfold alt at h0
    rw [h0]
    have : (2 * r) % 2 = 0 := by omega
    simp [this]
  · have h1 : alt (2 * r + 1) = -1 := alt_two_mul_add_one r
    unfold alt at h1
    rw [h1]
    have : (2 * r + 1) % 2 = 1 := by omega
    simp [this]

/-! ## Lemmas A and C and the step -/

/-- Lemma C. In round `j ≥ 1` the clean field on a `B` vertex is
`ω s (S_j - 1)` with `S_j` the block sum of Lemma B; the vertex sits at `+1`
before odd rounds and at `-1` before even rounds. The margin is `ω s`. -/
theorem b_margin (ω s : ℝ) (k j : ℕ) (_hj1 : 1 ≤ j) (hj : j ≤ 2 * k) :
    let S : ℤ := ∑ i ∈ range (2 * k), (-1 : ℤ) ^ (i + 1) * (if i < j then -1 else 1)
    let σb : ℝ := if j % 2 = 1 then 1 else -1
    σb * (ω * s * (S : ℝ) - ω * s) = ω * s := by
  intro S σb
  have hS : S = if j % 2 = 1 then 2 else 0 := block_sum k j hj
  by_cases h : j % 2 = 1
  · have : (S : ℝ) = 2 := by rw [hS, if_pos h]; norm_num
    simp only [σb, if_pos h, this]
    ring
  · have : (S : ℝ) = 0 := by rw [hS, if_neg h]; norm_num
    simp only [σb, if_neg h, this]
    ring

/-- Lemma A. An `A` vertex at `+1` sees `β f` from `F` (all `+1`) and
`ω ε ∑_{b} σ_b` from `B` with `ε = ±1` and every `|σ_b| ≤ 1`. -/
theorem a_margin {b : ℕ} (β ω ε : ℝ) (f : ℝ) (hω : 0 ≤ ω) (hε : |ε| = 1)
    (σB : Fin b → ℝ) (hσ : ∀ i, |σB i| ≤ 1) :
    β * f - ω * b ≤ β * f + ω * ε * ∑ i, σB i := by
  have hsum : |∑ i, σB i| ≤ b := by
    calc |∑ i, σB i| ≤ ∑ i, |σB i| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _i : Fin b, (1 : ℝ) := Finset.sum_le_sum (fun i _ => hσ i)
      _ = b := by simp
  have : |ω * ε * ∑ i, σB i| ≤ ω * b := by
    rw [abs_mul, abs_mul, abs_of_nonneg hω, hε, mul_one]
    exact mul_le_mul_of_nonneg_left hsum hω
  have := neg_abs_le (ω * ε * ∑ i, σB i)
  linarith

/-- The step: clean margin above `Λ`, noise at most `Λ`, spin `±1`. -/
theorem step_improving (σv c N Λ : ℝ) (hσ : σv = 1 ∨ σv = -1)
    (hc : Λ < σv * c) (hN : |N| ≤ Λ) : 0 < σv * (c + N) := by
  have hσN : |σv * N| ≤ Λ := by
    rcases hσ with h | h <;> simp [h, abs_neg, hN]
  have e : σv * (c + N) = σv * c + σv * N := by ring
  rw [e]
  linarith [neg_abs_le (σv * N)]

end NeuroConjectures.SmoothedFlip
