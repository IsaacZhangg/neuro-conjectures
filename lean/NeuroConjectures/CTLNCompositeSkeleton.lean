import Mathlib

/-!
# A composite graph with permitted skeleton and components that is not permitted

This module formalizes the counterexample (Theorem 3) of
`results/ctln-composite-skeleton/PROOF.md` to the backward direction of
Curto, Geneson & Morrison, Conjecture 5.8 (arXiv:1804.00794).

* `H` is the skeleton on 4 vertices with edges 0→1, 0→2, 1→3, 2→0
  (uniform in-degree 1).
* `I2` is the graph on 2 vertices with no edges; `K1` is a single vertex.
* `G` is the composite graph on 5 vertices obtained by replacing vertex 1 of
  `H` by `I2` (nodes 1 and 2 of `G`); `G_is_composite` checks this against the
  composite rule of CGM Definition 5.1.

For every legal choice `θ > 0`, `δ > 0`, `0 < ε < δ/(δ+1)`:
`H`, `I2` and `K1` have a full-support fixed point (`H_permitted`,
`I2_permitted`, `K1_permitted`), and `G` has none (`G_not_permitted`).

A fixed point is a vector `x` with `x i = max 0 (∑ j, W i j * x j + θ)`;
full support means every coordinate is positive. The nondegeneracy condition
of the source is not formalized; it is checked in exact arithmetic by
`check.py` (it holds at ε = 1/4, δ = 1/2 and generic parameters).
-/

namespace NeuroConjectures.CTLNCompositeSkeleton

open Finset

/-- CTLN weights of a graph `adj`, where `adj j i` means `j → i`:
`W i i = 0`, `W i j = -1 + ε` if `j → i`, and `-1 - δ` otherwise. -/
def ctlnW {n : ℕ} (adj : Fin n → Fin n → Prop) [DecidableRel adj] (ε δ : ℝ)
    (i j : Fin n) : ℝ :=
  if i = j then 0 else if adj j i then -1 + ε else -1 - δ

/-- `x` is a fixed point of the threshold-linear network `(W, θ1)` with every
coordinate positive. -/
def IsFullSupportFP {n : ℕ} (W : Fin n → Fin n → ℝ) (θ : ℝ) (x : Fin n → ℝ) : Prop :=
  (∀ i, 0 < x i) ∧ ∀ i, x i = max 0 (∑ j, W i j * x j + θ)

/-- A graph is a permitted motif if its CTLN has a full-support fixed point. -/
def Permitted {n : ℕ} (adj : Fin n → Fin n → Prop) [DecidableRel adj] (ε δ θ : ℝ) : Prop :=
  ∃ x, IsFullSupportFP (ctlnW adj ε δ) θ x

/-- Edges of the skeleton `H`. -/
def hEdges : List (Fin 4 × Fin 4) := [(0, 1), (0, 2), (1, 3), (2, 0)]

/-- The skeleton `H` (`H j i` means `j → i`). -/
def H (j i : Fin 4) : Prop := (j, i) ∈ hEdges

instance : DecidableRel H := fun j i => inferInstanceAs (Decidable ((j, i) ∈ hEdges))

/-- Two vertices, no edges. -/
def I2 (_ _ : Fin 2) : Prop := False

instance : DecidableRel I2 := fun _ _ => inferInstanceAs (Decidable False)

/-- One vertex. -/
def K1 (_ _ : Fin 1) : Prop := False

instance : DecidableRel K1 := fun _ _ => inferInstanceAs (Decidable False)

/-- Edges of the composite graph `G`. -/
def gEdges : List (Fin 5 × Fin 5) := [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (3, 0)]

/-- The composite graph `G` on 5 vertices. -/
def G (j i : Fin 5) : Prop := (j, i) ∈ gEdges

instance : DecidableRel G := fun j i => inferInstanceAs (Decidable ((j, i) ∈ gEdges))

/-- The block of each vertex of `G`: vertices 1 and 2 of `G` form the copy of
`I2` that replaces vertex 1 of `H`; the other vertices are single-vertex
components. -/
def block (u : Fin 5) : Fin 4 :=
  if u.val = 0 then 0 else if u.val ≤ 2 then 1 else if u.val = 3 then 2 else 3

/-- `G` is the composite graph with skeleton `H` and components `K1`, `I2`,
`K1`, `K1` (CGM Definition 5.1): between different blocks, `u → v` iff
`block u → block v` in `H`; inside a block there are no edges (each component
has no edges). -/
theorem G_is_composite :
    ∀ u v : Fin 5, G u v ↔ (block u ≠ block v ∧ H (block u) (block v)) := by
  decide

lemma eq_of_eq_max {a b : ℝ} (ha : 0 < a) (h : a = max 0 b) : a = b := by
  rcases le_total b 0 with hb | hb
  · rw [max_eq_left hb] at h
    linarith
  · rwa [max_eq_right hb] at h

lemma eps_lt_one {ε δ : ℝ} (hδ : 0 < δ) (hεδ : ε < δ / (δ + 1)) : ε < 1 := by
  have h1 : δ / (δ + 1) < 1 := by
    rw [div_lt_one (by linarith)]
    linarith
  linarith

lemma eps_mul {ε δ : ℝ} (hδ : 0 < δ) (hεδ : ε < δ / (δ + 1)) : ε * (δ + 1) < δ :=
  (lt_div_iff₀ (by linarith)).mp hεδ

/-! ## The skeleton and the components are permitted -/

lemma H_rowsum (ε δ : ℝ) (i : Fin 4) : ∑ j, ctlnW H ε δ i j = -3 + ε - 2 * δ := by
  fin_cases i <;> simp +decide [Fin.sum_univ_four, ctlnW, H, hEdges] <;> ring

theorem H_permitted {ε δ θ : ℝ} (hδ : 0 < δ) (hθ : 0 < θ) (hεδ : ε < δ / (δ + 1)) :
    Permitted H ε δ θ := by
  have hε1 := eps_lt_one hδ hεδ
  have hden : 0 < 4 + 2 * δ - ε := by linarith
  set c := θ / (4 + 2 * δ - ε) with hc
  have hcpos : 0 < c := div_pos hθ hden
  refine ⟨fun _ => c, fun _ => hcpos, fun i => ?_⟩
  have hden' : 4 + 2 * δ - ε ≠ 0 := ne_of_gt hden
  have hcc : c * (4 + 2 * δ - ε) = θ := by
    rw [hc]
    field_simp
  have hrow : ∑ j, ctlnW H ε δ i j * c + θ = c := by
    rw [← Finset.sum_mul, H_rowsum]
    linear_combination -hcc
  rw [hrow, max_eq_right hcpos.le]

lemma I2_rowsum (ε δ : ℝ) (i : Fin 2) : ∑ j, ctlnW I2 ε δ i j = -1 - δ := by
  fin_cases i <;> simp +decide [Fin.sum_univ_two, ctlnW, I2]

theorem I2_permitted {ε δ θ : ℝ} (hδ : 0 < δ) (hθ : 0 < θ) :
    Permitted I2 ε δ θ := by
  have hden : 0 < 2 + δ := by linarith
  set c := θ / (2 + δ) with hc
  have hcpos : 0 < c := div_pos hθ hden
  refine ⟨fun _ => c, fun _ => hcpos, fun i => ?_⟩
  have hden' : 2 + δ ≠ 0 := ne_of_gt hden
  have hcc : c * (2 + δ) = θ := by
    rw [hc]
    field_simp
  have hrow : ∑ j, ctlnW I2 ε δ i j * c + θ = c := by
    rw [← Finset.sum_mul, I2_rowsum]
    linear_combination -hcc
  rw [hrow, max_eq_right hcpos.le]

theorem K1_permitted {ε δ θ : ℝ} (hθ : 0 < θ) : Permitted K1 ε δ θ := by
  refine ⟨fun _ => θ, fun _ => hθ, fun i => ?_⟩
  have hrow : ∑ j, ctlnW K1 ε δ i j * θ + θ = θ := by
    simp [ctlnW, Fin.sum_univ_one, Subsingleton.elim i 0]
  rw [hrow, max_eq_right hθ.le]

/-! ## The composite graph is not permitted -/

lemma G_row0 (ε δ : ℝ) (x : Fin 5 → ℝ) :
    ∑ j, ctlnW G ε δ 0 j * x j =
      (-1 - δ) * x 1 + (-1 - δ) * x 2 + (-1 + ε) * x 3 + (-1 - δ) * x 4 := by
  simp +decide [Fin.sum_univ_five, ctlnW, G, gEdges] <;> ring

lemma G_row1 (ε δ : ℝ) (x : Fin 5 → ℝ) :
    ∑ j, ctlnW G ε δ 1 j * x j =
      (-1 + ε) * x 0 + (-1 - δ) * x 2 + (-1 - δ) * x 3 + (-1 - δ) * x 4 := by
  simp +decide [Fin.sum_univ_five, ctlnW, G, gEdges] <;> ring

lemma G_row2 (ε δ : ℝ) (x : Fin 5 → ℝ) :
    ∑ j, ctlnW G ε δ 2 j * x j =
      (-1 + ε) * x 0 + (-1 - δ) * x 1 + (-1 - δ) * x 3 + (-1 - δ) * x 4 := by
  simp +decide [Fin.sum_univ_five, ctlnW, G, gEdges] <;> ring

lemma G_row3 (ε δ : ℝ) (x : Fin 5 → ℝ) :
    ∑ j, ctlnW G ε δ 3 j * x j =
      (-1 + ε) * x 0 + (-1 - δ) * x 1 + (-1 - δ) * x 2 + (-1 - δ) * x 4 := by
  simp +decide [Fin.sum_univ_five, ctlnW, G, gEdges] <;> ring

lemma G_row4 (ε δ : ℝ) (x : Fin 5 → ℝ) :
    ∑ j, ctlnW G ε δ 4 j * x j =
      (-1 - δ) * x 0 + (-1 + ε) * x 1 + (-1 + ε) * x 2 + (-1 - δ) * x 3 := by
  simp +decide [Fin.sum_univ_five, ctlnW, G, gEdges] <;> ring

/-- Any solution of the linear system `x = W x + θ1` of `G` has
`-(δ²ε q) x₄ = θ δ² ε²` with `q = 2δ² - 2δε + 4δ - ε` (Cramer's rule for the
last coordinate, written as a combination of the five equations with the
cofactors of the last column as coefficients). -/
lemma G_key {ε δ θ : ℝ} (x : Fin 5 → ℝ)
    (h0 : x 0 = (-1 - δ) * x 1 + (-1 - δ) * x 2 + (-1 + ε) * x 3 + (-1 - δ) * x 4 + θ)
    (h1 : x 1 = (-1 + ε) * x 0 + (-1 - δ) * x 2 + (-1 - δ) * x 3 + (-1 - δ) * x 4 + θ)
    (h2 : x 2 = (-1 + ε) * x 0 + (-1 - δ) * x 1 + (-1 - δ) * x 3 + (-1 - δ) * x 4 + θ)
    (h3 : x 3 = (-1 + ε) * x 0 + (-1 - δ) * x 1 + (-1 - δ) * x 2 + (-1 - δ) * x 4 + θ)
    (h4 : x 4 = (-1 - δ) * x 0 + (-1 + ε) * x 1 + (-1 + ε) * x 2 + (-1 - δ) * x 3 + θ) :
    -(δ ^ 2 * ε * (2 * δ ^ 2 - 2 * δ * ε + 4 * δ - ε)) * x 4 = θ * (δ ^ 2 * ε ^ 2) := by
  linear_combination
    (-δ ^ 2 * (2 * δ ^ 2 + δ * ε + 4 * δ - 2 * ε ^ 2 + 5 * ε)) * h0
    + (-δ * ε * (2 * δ ^ 2 + 4 * δ - ε ^ 2 + 3 * ε)) * h1
    + (-δ * ε * (2 * δ ^ 2 + 4 * δ - ε ^ 2 + 3 * ε)) * h2
    + (δ * (2 * δ ^ 3 + 3 * δ ^ 2 * ε + 4 * δ ^ 2 + 9 * δ * ε - 2 * ε ^ 3 + 6 * ε ^ 2)) * h3
    + (δ ^ 2 * ε * (2 * δ - ε + 4)) * h4

/-- The composite graph `G` has no full-support fixed point, for every legal
choice of parameters. -/
theorem G_not_permitted {ε δ θ : ℝ} (hε : 0 < ε) (hδ : 0 < δ) (hθ : 0 < θ)
    (hεδ : ε < δ / (δ + 1)) : ¬ Permitted G ε δ θ := by
  rintro ⟨x, hpos, hfix⟩
  have hlin : ∀ i, x i = ∑ j, ctlnW G ε δ i j * x j + θ :=
    fun i => eq_of_eq_max (hpos i) (hfix i)
  have h0 := hlin 0
  have h1 := hlin 1
  have h2 := hlin 2
  have h3 := hlin 3
  have h4 := hlin 4
  rw [G_row0] at h0
  rw [G_row1] at h1
  rw [G_row2] at h2
  rw [G_row3] at h3
  rw [G_row4] at h4
  have key := G_key x h0 h1 h2 h3 h4
  have hm := eps_mul hδ hεδ
  have hq : 0 < 2 * δ ^ 2 - 2 * δ * ε + 4 * δ - ε := by nlinarith
  have hA : 0 < δ ^ 2 * ε * (2 * δ ^ 2 - 2 * δ * ε + 4 * δ - ε) * x 4 :=
    mul_pos (mul_pos (mul_pos (pow_pos hδ 2) hε) hq) (hpos 4)
  have hB : 0 < θ * (δ ^ 2 * ε ^ 2) := mul_pos hθ (mul_pos (pow_pos hδ 2) (pow_pos hε 2))
  nlinarith

/-- **Counterexample to the backward direction of CGM Conjecture 5.8.**
For every legal choice of parameters, the skeleton `H` and the components
`K1`, `I2` are permitted motifs, but the composite graph `G` is not. -/
theorem counterexample {ε δ θ : ℝ} (hε : 0 < ε) (hδ : 0 < δ) (hθ : 0 < θ)
    (hεδ : ε < δ / (δ + 1)) :
    Permitted H ε δ θ ∧ Permitted K1 ε δ θ ∧ Permitted I2 ε δ θ ∧
      ¬ Permitted G ε δ θ :=
  ⟨H_permitted hδ hθ hεδ, K1_permitted hθ, I2_permitted hδ hθ,
    G_not_permitted hε hδ hθ hεδ⟩

end NeuroConjectures.CTLNCompositeSkeleton
