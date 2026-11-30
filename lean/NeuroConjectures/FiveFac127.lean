import Mathlib.Analysis.Convex.Basic
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.OrderClosed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases
import Mathlib.Data.Fintype.Pi

/-!
# FiveFac127 is an open convex neural code

Neurons are indexed by `Fin 6`, with neuron `k + 1` of the write-up stored as
`k`. So the codeword 2346 of PROOF.md is `{1, 2, 3, 5}` here.

The ambient space is `Fin 3 → ℝ` with its product topology, which is the
usual topology of ℝ³. Points are `![x, y, z]`.
-/

open Set

namespace NeuroConjectures.FiveFac127

/-- The code of a family of sets: all `σ` such that some point lies in exactly
the sets indexed by `σ`. -/
def code {X : Type*} (U : Fin 6 → Set X) : Set (Finset (Fin 6)) :=
  {σ | ∃ x, ∀ i, x ∈ U i ↔ i ∈ σ}

/-- FiveFac127 = {2346, 145, 456, 12, 13, 45, 46, 1, 2, 3, ∅}, shifted to `Fin 6`. -/
def C : Finset (Finset (Fin 6)) :=
  {{1, 2, 3, 5}, {0, 3, 4}, {3, 4, 5}, {0, 1}, {0, 2}, {3, 4}, {3, 5},
   {0}, {1}, {2}, ∅}

abbrev P := Fin 3 → ℝ

/-- The open half-space `a₀x + a₁y + a₂z < b`. -/
def H (a₀ a₁ a₂ b : ℝ) : Set P := {p | a₀ * p 0 + a₁ * p 1 + a₂ * p 2 < b}

lemma H_open (a₀ a₁ a₂ b : ℝ) : IsOpen (H a₀ a₁ a₂ b) :=
  isOpen_lt (by fun_prop) continuous_const

lemma H_convex (a₀ a₁ a₂ b : ℝ) : Convex ℝ (H a₀ a₁ a₂ b) := by
  refine convex_halfSpace_lt (f := fun p : P => a₀ * p 0 + a₁ * p 1 + a₂ * p 2) ?_ b
  constructor
  · intro p q; simp only [Pi.add_apply]; ring
  · intro c p; simp only [Pi.smul_apply, smul_eq_mul]; ring

/-- The petal on the facet z = 0 of the corner simplex. -/
def U4 : Set P :=
  H (-1) 0 0 0 ∩ H 0 (-1) 0 0 ∩ H 1 1 1 1 ∩ H (-4) 0 (-1) 0 ∩ H 0 (-4) (-1) 0 ∩
    H 2 2 (-1) 2

/-- The six sets, `U k` being the set `U_(k+1)` of PROOF.md. -/
def U : Fin 6 → Set P
  | 0 => H (-1) (-1) (-1) (5/8) ∩ H 1 1 1 (-3/8) ∩ H 1 0 0 (5/16) ∩ H 0 1 0 (5/16) ∩
      H 0 0 1 (5/16)
  | 1 => H 0 (-1) 0 0 ∩ H 0 0 (-1) 0 ∩ H 1 1 1 1 ∩ H (-1) (-4) 0 0 ∩ H (-1) 0 (-4) 0 ∩
      H (-1) 2 2 2
  | 2 => H (-1) 0 0 0 ∩ H 0 0 (-1) 0 ∩ H 1 1 1 1 ∩ H (-4) (-1) 0 0 ∩ H 0 (-1) (-4) 0 ∩
      H 2 (-1) 2 2
  | 3 => U4
  | 4 => U4 ∩ H 0 0 1 (-1/8)
  | 5 => U4 ∩ H 0 0 (-1) (1/2)

lemma U_open (i : Fin 6) : IsOpen (U i) := by
  fin_cases i <;> simp only [U, U4] <;>
    repeat (first | exact H_open _ _ _ _ | apply IsOpen.inter)

lemma U_convex (i : Fin 6) : Convex ℝ (U i) := by
  fin_cases i <;> simp only [U, U4] <;>
    repeat (first | exact H_convex _ _ _ _ | apply Convex.inter)

/-! ### Step 1: the containments (a)–(g) of PROOF.md -/

section containments
variable (p : P)

lemma memH (a₀ a₁ a₂ b : ℝ) : p ∈ H a₀ a₁ a₂ b ↔ a₀ * p 0 + a₁ * p 1 + a₂ * p 2 < b :=
  Iff.rfl

lemma mem_U4 : p ∈ U4 ↔ (0 < p 0 ∧ 0 < p 1 ∧ p 0 + p 1 + p 2 < 1 ∧ 0 < 4 * p 0 + p 2 ∧
    0 < 4 * p 1 + p 2 ∧ 2 * p 0 + 2 * p 1 - p 2 < 2) := by
  simp only [U4, mem_inter_iff, memH]
  constructor
  · rintro ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3, h4, h5, h6⟩
    refine ⟨⟨⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩ <;> linarith

lemma mem_U0 : p ∈ U 0 ↔ (-(5/8) < p 0 + p 1 + p 2 ∧ p 0 + p 1 + p 2 < -(3/8) ∧
    p 0 < 5/16 ∧ p 1 < 5/16 ∧ p 2 < 5/16) := by
  simp only [U, mem_inter_iff, memH]
  constructor
  · rintro ⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3, h4, h5⟩
    refine ⟨⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩, ?_⟩ <;> linarith

lemma mem_U1 : p ∈ U 1 ↔ (0 < p 1 ∧ 0 < p 2 ∧ p 0 + p 1 + p 2 < 1 ∧ 0 < p 0 + 4 * p 1 ∧
    0 < p 0 + 4 * p 2 ∧ -p 0 + 2 * p 1 + 2 * p 2 < 2) := by
  simp only [U, mem_inter_iff, memH]
  constructor
  · rintro ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3, h4, h5, h6⟩
    refine ⟨⟨⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩ <;> linarith

lemma mem_U2 : p ∈ U 2 ↔ (0 < p 0 ∧ 0 < p 2 ∧ p 0 + p 1 + p 2 < 1 ∧ 0 < 4 * p 0 + p 1 ∧
    0 < p 1 + 4 * p 2 ∧ 2 * p 0 - p 1 + 2 * p 2 < 2) := by
  simp only [U, mem_inter_iff, memH]
  constructor
  · rintro ⟨⟨⟨⟨⟨h1, h2⟩, h3⟩, h4⟩, h5⟩, h6⟩
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith
  · rintro ⟨h1, h2, h3, h4, h5, h6⟩
    refine ⟨⟨⟨⟨⟨?_, ?_⟩, ?_⟩, ?_⟩, ?_⟩, ?_⟩ <;> linarith

lemma mem_U3 : p ∈ U 3 ↔ p ∈ U4 := Iff.rfl

lemma mem_U4' : p ∈ U 4 ↔ p ∈ U4 ∧ p 2 < -(1/8) := by
  simp only [U, mem_inter_iff, memH]
  constructor
  · rintro ⟨h, h'⟩; exact ⟨h, by linarith⟩
  · rintro ⟨h, h'⟩; exact ⟨h, by linarith⟩

lemma mem_U5 : p ∈ U 5 ↔ p ∈ U4 ∧ -(1/2) < p 2 := by
  simp only [U, mem_inter_iff, memH]
  constructor
  · rintro ⟨h, h'⟩; exact ⟨h, by linarith⟩
  · rintro ⟨h, h'⟩; exact ⟨h, by linarith⟩

-- (a) U_5, U_6 ⊆ U_4
lemma ca5 : p ∈ U 4 → p ∈ U 3 := fun h => ((mem_U4' p).1 h).1
lemma ca6 : p ∈ U 5 → p ∈ U 3 := fun h => ((mem_U5 p).1 h).1

-- (b) U_4 ⊆ U_5 ∪ U_6
lemma cb : p ∈ U 3 → p ∈ U 4 ∨ p ∈ U 5 := by
  intro h
  rcases lt_or_ge (p 2) (-(1/8)) with hz | hz
  · exact Or.inl ((mem_U4' p).2 ⟨h, hz⟩)
  · exact Or.inr ((mem_U5 p).2 ⟨h, by linarith⟩)

-- (c) U_2 ∩ U_3 ⊆ U_4 ∩ U_6
lemma cc : p ∈ U 1 → p ∈ U 2 → p ∈ U 3 ∧ p ∈ U 5 := by
  intro h2 h3
  obtain ⟨a1, a2, a3, -, -, -⟩ := (mem_U1 p).1 h2
  obtain ⟨b1, -, -, -, -, -⟩ := (mem_U2 p).1 h3
  have h4 : p ∈ U4 := (mem_U4 p).2 ⟨b1, a1, a3, by linarith, by linarith, by linarith⟩
  exact ⟨h4, (mem_U5 p).2 ⟨h4, by linarith⟩⟩

-- (d) U_2 ∩ U_4 ⊆ U_3
lemma cd : p ∈ U 1 → p ∈ U 3 → p ∈ U 2 := by
  intro h2 h4
  obtain ⟨a1, a2, a3, -, -, -⟩ := (mem_U1 p).1 h2
  obtain ⟨b1, -, -, -, -, -⟩ := (mem_U4 p).1 h4
  exact (mem_U2 p).2 ⟨b1, a2, a3, by linarith, by linarith, by linarith⟩

-- (e) U_3 ∩ U_4 ⊆ U_2
lemma ce : p ∈ U 2 → p ∈ U 3 → p ∈ U 1 := by
  intro h3 h4
  obtain ⟨a1, a2, a3, -, -, -⟩ := (mem_U2 p).1 h3
  obtain ⟨-, b2, -, -, -, -⟩ := (mem_U4 p).1 h4
  exact (mem_U1 p).2 ⟨b2, a2, a3, by linarith, by linarith, by linarith⟩

-- (f) U_2 ∩ U_5 = ∅
lemma cf : p ∈ U 1 → p ∈ U 4 → False := by
  intro h2 h5
  obtain ⟨-, a2, -, -, -, -⟩ := (mem_U1 p).1 h2
  obtain ⟨-, b⟩ := (mem_U4' p).1 h5
  linarith

-- (g) U_1 ∩ U_6 = ∅
lemma cg : p ∈ U 0 → p ∈ U 5 → False := by
  intro h1 h6
  obtain ⟨-, a2, -, -, -⟩ := (mem_U0 p).1 h1
  obtain ⟨h4, b⟩ := (mem_U5 p).1 h6
  obtain ⟨-, -, -, c4, c5, -⟩ := (mem_U4 p).1 h4
  linarith

end containments

/-! ### Step 2: the combinatorial step, checked by `decide` -/

/-- The containments (a)–(g) as one Boolean test on a 0/1 pattern. -/
def ok (f : Fin 6 → Bool) : Bool :=
  (!f 4 || f 3) && (!f 5 || f 3) && (!f 3 || f 4 || f 5) &&
  (!(f 1 && f 2) || (f 3 && f 5)) && (!(f 1 && f 3) || f 2) && (!(f 2 && f 3) || f 1) &&
  !(f 1 && f 4) && !(f 0 && f 5)

/-- Every 0/1 pattern that passes `ok` is a word of `C` (all 64 checked). -/
theorem comb : ∀ f : Fin 6 → Bool, ok f = true →
    Finset.univ.filter (fun i => f i = true) ∈ C := by
  decide

theorem ok_of (f : Fin 6 → Bool)
    (h1 : f 4 = true → f 3 = true) (h2 : f 5 = true → f 3 = true)
    (h3 : f 3 = true → f 4 = true ∨ f 5 = true)
    (h4 : f 1 = true → f 2 = true → f 3 = true ∧ f 5 = true)
    (h5 : f 1 = true → f 3 = true → f 2 = true) (h6 : f 2 = true → f 3 = true → f 1 = true)
    (h7 : f 1 = true → f 4 = true → False) (h8 : f 0 = true → f 5 = true → False) :
    ok f = true := by
  unfold ok
  generalize f 0 = a0 at *
  generalize f 1 = a1 at *
  generalize f 2 = a2 at *
  generalize f 3 = a3 at *
  generalize f 4 = a4 at *
  generalize f 5 = a5 at *
  cases a0 <;> cases a1 <;> cases a2 <;> cases a3 <;> cases a4 <;> cases a5 <;> simp_all

open Classical in
lemma code_sub (σ : Finset (Fin 6)) (hσ : σ ∈ code U) : σ ∈ C := by
  obtain ⟨p, hp⟩ := hσ
  have hσ' : σ = Finset.univ.filter (fun i => decide (p ∈ U i) = true) := by
    ext i; simp [hp i]
  rw [hσ']
  apply comb (fun i => decide (p ∈ U i))
  apply ok_of <;> simp only [decide_eq_true_eq]
  · exact ca5 p
  · exact ca6 p
  · exact cb p
  · exact cc p
  · exact cd p
  · exact ce p
  · exact cf p
  · exact cg p

/-! ### Step 3: witnesses -/

lemma witness {σ : Finset (Fin 6)} (p : P) (h : ∀ i, p ∈ U i ↔ i ∈ σ) : σ ∈ code U :=
  ⟨p, h⟩

lemma sub_code (σ : Finset (Fin 6)) (hσ : σ ∈ C) : σ ∈ code U := by
  simp only [C, Finset.mem_insert, Finset.mem_singleton] at hσ
  rcases hσ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact witness ![1/4, 1/4, 1/4] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![31/128, 31/128, -15/16] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![1/8, 1/8, -1/4] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![-15/16, 31/128, 31/128] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![31/128, -15/16, 31/128] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![1/5, 1/5, -3/4] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![1/4, 1/4, -1/16] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![-1/6, -1/6, -1/6] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5]
      all_goals norm_num)
  · exact witness ![-1/2, 1/4, 1/4] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![1/4, -1/2, 1/4] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)
  · exact witness ![5, 5, 5] (by
      intro i; fin_cases i <;> simp [mem_U0, mem_U1, mem_U2, mem_U3, mem_U4, mem_U4', mem_U5] <;> norm_num)

/-- **Main theorem.** FiveFac127 is realized by six open convex subsets of ℝ³. -/
theorem fivefac127_open_convex :
    ∃ U : Fin 6 → Set (Fin 3 → ℝ),
      (∀ i, IsOpen (U i)) ∧ (∀ i, Convex ℝ (U i)) ∧ code U = (C : Set (Finset (Fin 6))) :=
  ⟨U, U_open, U_convex, Set.ext fun σ => ⟨code_sub σ, sub_code σ⟩⟩

end NeuroConjectures.FiveFac127
