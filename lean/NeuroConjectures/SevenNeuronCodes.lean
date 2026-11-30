import Mathlib

/-!
# A seven-neuron code that is not closed convex

Neurons are indexed by `Fin 7`, with neuron `k + 1` of the write-up stored as
`k`. So the codeword 23456 of the write-up is `{1, 2, 3, 4, 5}` here.

The code is

  K = {23456, 1236, 1237, 1247, 1457, 123, 127, 147, 236, 24, 45, 2, 4, ∅}.

* `K_not_closed_convex_normed`: no family of closed convex sets in a real
  normed space in which closed balls are compact (`ProperSpace`) has code `K`.
  `K_not_closed_convex` and `K_not_closed_convex_pi` specialise it to
  `EuclideanSpace ℝ (Fin d)` and to `Fin d → ℝ`, for every `d`.
* `code_restrict`: if a family has code `K`, the family of its first five sets
  has code `C4` = {2345, 123, 124, 145, 12, 14, 23, 24, 45, 2, 4, ∅}.
  Lienkaemper, Shiu and Woodstock proved that `C4` is not open convex (not
  formalised here). As the restriction of an open convex realisation is an
  open convex realisation, it follows that `K` is not open convex.
* `Local`: finite certificates, by `decide`, for local goodness of `K`: the
  intersections of facets of Δ(K) that are not in `K` are exactly
  1, 12, 23 and 17, and the link of each in Δ(K) is collapsible
  (explicit elementary collapses). That collapsible links are contractible,
  and hence that `K` is locally good, is not formalised here.
-/

open Set Metric

namespace NeuroConjectures.SevenNeuronCodes

-- Some `decide` checks below unfold nested `Finset` literals.
set_option maxRecDepth 10000

/-- The code of a family of sets: all `σ` such that some point lies in exactly
the sets indexed by `σ`. -/
def code {X : Type*} (U : Fin 7 → Set X) : Set (Finset (Fin 7)) :=
  {σ | ∃ x, ∀ i, x ∈ U i ↔ i ∈ σ}

/-- K = {23456, 1236, 1237, 1247, 1457, 123, 127, 147, 236, 24, 45, 2, 4, ∅},
shifted to `Fin 7`. -/
def K : Finset (Finset (Fin 7)) :=
  {{1, 2, 3, 4, 5}, {0, 1, 2, 5}, {0, 1, 2, 6}, {0, 1, 3, 6}, {0, 3, 4, 6},
   {0, 1, 2}, {0, 1, 6}, {0, 3, 6}, {1, 2, 5}, {1, 3}, {3, 4}, {1}, {3}, ∅}

/-! ### Combinatorial facts about `K` (checked by `decide`) -/

/-- (F0) No codeword contains 1, 2, 3, 4 and 7. -/
lemma K_F0 : ∀ σ ∈ K, (0 : Fin 7) ∈ σ → (1 : Fin 7) ∈ σ → (2 : Fin 7) ∈ σ →
    (3 : Fin 7) ∈ σ → (6 : Fin 7) ∈ σ → False := by
  decide

/-- (F1) Every codeword containing 2 and 3 contains 1 or 6. -/
lemma K_F1 : ∀ σ ∈ K, (1 : Fin 7) ∈ σ → (2 : Fin 7) ∈ σ →
    (0 : Fin 7) ∈ σ ∨ (5 : Fin 7) ∈ σ := by
  intro σ hσ
  simp only [K, Finset.mem_insert, Finset.mem_singleton] at hσ
  rcases hσ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

/-- (F2) Every codeword containing 1 and 2 contains 3 or 7. -/
lemma K_F2 : ∀ σ ∈ K, (0 : Fin 7) ∈ σ → (1 : Fin 7) ∈ σ →
    (2 : Fin 7) ∈ σ ∨ (6 : Fin 7) ∈ σ := by
  intro σ hσ
  simp only [K, Finset.mem_insert, Finset.mem_singleton] at hσ
  rcases hσ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

/-- (F3) No codeword contains 1, 2, 3, 6 and 7. -/
lemma K_F3 : ∀ σ ∈ K, (0 : Fin 7) ∈ σ → (1 : Fin 7) ∈ σ → (2 : Fin 7) ∈ σ →
    (5 : Fin 7) ∈ σ → (6 : Fin 7) ∈ σ → False := by
  decide

/-- If `code U = K`, the exact pattern of every point is a codeword of `K`. -/
lemma exists_pattern {X : Type*} {U : Fin 7 → Set X}
    (h : code U = (K : Set (Finset (Fin 7)))) (z : X) :
    ∃ σ ∈ K, ∀ i, z ∈ U i ↔ i ∈ σ := by
  classical
  have hmem : (Finset.univ.filter fun i => z ∈ U i) ∈ code U := ⟨z, fun i => by simp⟩
  rw [h] at hmem
  refine ⟨Finset.univ.filter (fun i => z ∈ U i), Finset.mem_coe.1 hmem, fun i => ?_⟩
  simp

/-- If `code U = K`, every codeword of `K` is the exact pattern of some point. -/
lemma exists_point {X : Type*} {U : Fin 7 → Set X}
    (h : code U = (K : Set (Finset (Fin 7)))) (σ : Finset (Fin 7)) (hσ : σ ∈ K) :
    ∃ z, ∀ i, z ∈ U i ↔ i ∈ σ := by
  have hmem : σ ∈ code U := by rw [h]; exact Finset.mem_coe.2 hσ
  exact hmem

/-! ### The geometric core -/

section geometry

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

lemma cvx {S : Set E} (hS : Convex ℝ S) {a b : E} (ha : a ∈ S) (hb : b ∈ S) {t : ℝ}
    (ht : t ∈ Icc (0 : ℝ) 1) : (1 - t) • a + t • b ∈ S :=
  hS ha hb (by linarith [ht.2]) ht.1 (by ring)

/-- A segment from a point of the closed set `F` to a point of the closed set
`G`, covered by `F ∪ G`, meets `F ∩ G`. -/
lemma seg_meet {F G : Set E} (hF : IsClosed F) (hG : IsClosed G) (a b : E)
    (hcov : ∀ t ∈ Icc (0 : ℝ) 1, (1 - t) • a + t • b ∈ F ∨ (1 - t) • a + t • b ∈ G)
    (ha : a ∈ F) (hb : b ∈ G) :
    ∃ t ∈ Icc (0 : ℝ) 1, (1 - t) • a + t • b ∈ F ∧ (1 - t) • a + t • b ∈ G := by
  have hc : Continuous fun t : ℝ => (1 - t) • a + t • b := by fun_prop
  obtain ⟨t, ht, htF, htG⟩ := (isPreconnected_closed_iff.1 isPreconnected_Icc)
    ((fun t : ℝ => (1 - t) • a + t • b) ⁻¹' F) ((fun t : ℝ => (1 - t) • a + t • b) ⁻¹' G)
    (hF.preimage hc) (hG.preimage hc)
    (by intro t ht; exact hcov t ht)
    ⟨0, Set.mem_inter (Set.left_mem_Icc.2 zero_le_one) (by simpa using ha)⟩
    ⟨1, Set.mem_inter (Set.right_mem_Icc.2 zero_le_one) (by simpa using hb)⟩
  exact ⟨t, ht, htF, htG⟩

variable [ProperSpace E]

/-- The geometric argument. `A1, A2, A3, A4, A6, A7` stand for
`U_1, U_2, U_3, U_4, U_6, U_7` of the write-up (`A4` need not be closed). -/
theorem core (A1 A2 A3 A4 A6 A7 : Set E)
    (c1 : IsClosed A1) (c2 : IsClosed A2) (c3 : IsClosed A3) (c6 : IsClosed A6)
    (c7 : IsClosed A7)
    (v1 : Convex ℝ A1) (v2 : Convex ℝ A2) (v3 : Convex ℝ A3) (v4 : Convex ℝ A4)
    (F0 : ∀ z, z ∈ A1 → z ∈ A2 → z ∈ A3 → z ∈ A4 → z ∈ A7 → False)
    (F1 : ∀ z, z ∈ A2 → z ∈ A3 → z ∈ A1 ∨ z ∈ A6)
    (F2 : ∀ z, z ∈ A1 → z ∈ A2 → z ∈ A3 ∨ z ∈ A7)
    (F3 : ∀ z, z ∈ A1 → z ∈ A2 → z ∈ A3 → z ∈ A6 → z ∈ A7 → False)
    (p q x0 : E) (hp1 : p ∈ A1) (hp2 : p ∈ A2) (hp4 : p ∈ A4) (hp7 : p ∈ A7)
    (hq2 : q ∈ A2) (hq3 : q ∈ A3) (hq4 : q ∈ A4) (hq6 : q ∈ A6)
    (hx1 : x0 ∈ A1) (hx2 : x0 ∈ A2) (hx3 : x0 ∈ A3) (hx7 : x0 ∈ A7) : False := by
  have cA : IsClosed (A1 ∩ A2 ∩ A3 ∩ A7) := ((c1.inter c2).inter c3).inter c7
  have hx0A : x0 ∈ A1 ∩ A2 ∩ A3 ∩ A7 := ⟨⟨⟨hx1, hx2⟩, hx3⟩, hx7⟩
  have hγc : Continuous fun t : ℝ => (1 - t) • p + t • q := by fun_prop
  obtain ⟨M, hM⟩ : ∃ M : Set E, M = (fun t : ℝ => (1 - t) • p + t • q) '' Icc 0 1 :=
    ⟨_, rfl⟩
  have hMc : IsCompact M := by rw [hM]; exact isCompact_Icc.image hγc
  have hMne : M.Nonempty := by
    rw [hM]; exact ⟨_, 0, Set.left_mem_Icc.2 zero_le_one, rfl⟩
  have hMsub : ∀ m ∈ M, m ∈ A2 ∧ m ∈ A4 := by
    intro m hm
    rw [hM] at hm
    obtain ⟨r, hr, rfl⟩ := hm
    exact ⟨cvx v2 hp2 hq2 hr, cvx v4 hp4 hq4 hr⟩
  -- a closest pair `m0 ∈ M`, `x ∈ U_1237`
  obtain ⟨m0, hm0M, hmin⟩ :=
    hMc.exists_isMinOn hMne (continuous_infDist_pt (A1 ∩ A2 ∩ A3 ∩ A7)).continuousOn
  obtain ⟨x, hxA, hxd⟩ := cA.exists_infDist_eq_dist ⟨x0, hx0A⟩ m0
  have key : ∀ y ∈ A1 ∩ A2 ∩ A3 ∩ A7, ∀ m ∈ M, dist m0 x ≤ dist m y := by
    intro y hy m hm
    rw [← hxd]
    exact le_trans (isMinOn_iff.1 hmin m hm) (infDist_le_dist_of_mem hy)
  obtain ⟨r, hr, hrm⟩ : ∃ r ∈ Icc (0 : ℝ) 1, (1 - r) • p + r • q = m0 := by
    rw [hM] at hm0M; exact hm0M
  obtain ⟨⟨⟨xa1, xa2⟩, xa3⟩, xa7⟩ := hxA
  have hpos : 0 < dist m0 x := by
    rcases eq_or_lt_of_le (dist_nonneg : 0 ≤ dist m0 x) with h0 | h0
    · exfalso
      have hmx : m0 = x := dist_eq_zero.1 h0.symm
      have h4 : x ∈ A4 := by rw [← hmx]; exact (hMsub m0 hm0M).2
      exact F0 x xa1 xa2 xa3 h4 xa7
    · exact h0
  -- Step 1: the segment from x to q meets U_1 ∩ U_6
  obtain ⟨s, hs, hs1, hs6⟩ := seg_meet c1 c6 x q
    (fun t ht => F1 _ (cvx v2 xa2 hq2 ht) (cvx v3 xa3 hq3 ht)) xa1 hq6
  have hs0 : 0 < s := by
    rcases eq_or_lt_of_le hs.1 with h | h
    · exfalso
      subst h
      simp only [sub_zero, one_smul, zero_smul, add_zero] at hs6
      exact F3 x xa1 xa2 xa3 hs6 xa7
    · exact h
  have hw2 : (1 - s) • x + s • q ∈ A2 := cvx v2 xa2 hq2 hs
  have hw3 : (1 - s) • x + s • q ∈ A3 := cvx v3 xa3 hq3 hs
  -- Step 2: the segment from p to w meets U_3 ∩ U_7
  obtain ⟨t, ht, ht7, ht3⟩ := seg_meet c7 c3 p ((1 - s) • x + s • q)
    (fun t ht => (F2 _ (cvx v1 hp1 hs1 ht) (cvx v2 hp2 hw2 ht)).symm) hp7 hw3
  have hy : (1 - t) • p + t • ((1 - s) • x + s • q) ∈ A1 ∩ A2 ∩ A3 ∩ A7 :=
    ⟨⟨⟨cvx v1 hp1 hs1 ht, cvx v2 hp2 hw2 ht⟩, ht3⟩, ht7⟩
  -- the comparison point on M
  have hv0 : 0 ≤ (1 - s) * r + s := by nlinarith [hs.1, hs.2, hr.1, hr.2]
  have hv1 : (1 - s) * r + s ≤ 1 := by nlinarith [hs.1, hs.2, hr.1, hr.2]
  have hu : t * ((1 - s) * r + s) ∈ Icc (0 : ℝ) 1 :=
    ⟨mul_nonneg ht.1 hv0, by nlinarith [ht.1, ht.2]⟩
  have hm' : (1 - t * ((1 - s) * r + s)) • p + (t * ((1 - s) * r + s)) • q ∈ M := by
    rw [hM]; exact ⟨_, hu, rfl⟩
  have hvec : (1 - t * ((1 - s) * r + s)) • p + (t * ((1 - s) * r + s)) • q
      - ((1 - t) • p + t • ((1 - s) • x + s • q)) = (t * (1 - s)) • (m0 - x) := by
    rw [← hrm]; module
  have hc0 : 0 ≤ t * (1 - s) := mul_nonneg ht.1 (by linarith [hs.2])
  have hd : dist ((1 - t * ((1 - s) * r + s)) • p + (t * ((1 - s) * r + s)) • q)
      ((1 - t) • p + t • ((1 - s) • x + s • q)) = t * (1 - s) * dist m0 x := by
    rw [dist_eq_norm, dist_eq_norm, hvec, norm_smul, Real.norm_eq_abs, abs_of_nonneg hc0]
  have hlt : t * (1 - s) < 1 := by nlinarith [ht.1, ht.2, hs0, hs.2]
  have hk := key _ hy _ hm'
  rw [hd] at hk
  nlinarith [mul_pos (sub_pos.2 hlt) hpos]

end geometry

/-! ### Theorem 1: `K` is not closed convex -/

/-- **Theorem 1 (general form).** In a real normed space whose closed balls are
compact (for example any finite-dimensional one), no family of seven closed
convex sets has code `K`. -/
theorem K_not_closed_convex_normed {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [ProperSpace E] (U : Fin 7 → Set E) (hc : ∀ i, IsClosed (U i))
    (hv : ∀ i, Convex ℝ (U i)) : code U ≠ (K : Set (Finset (Fin 7))) := by
  intro h
  obtain ⟨p, hp⟩ := exists_point h {0, 1, 3, 6} (by decide)
  obtain ⟨q, hq⟩ := exists_point h {1, 2, 3, 4, 5} (by decide)
  obtain ⟨x0, hx⟩ := exists_point h {0, 1, 2, 6} (by decide)
  refine core (U 0) (U 1) (U 2) (U 3) (U 5) (U 6) (hc 0) (hc 1) (hc 2) (hc 5) (hc 6)
    (hv 0) (hv 1) (hv 2) (hv 3) ?_ ?_ ?_ ?_ p q x0
    ((hp 0).2 (by decide)) ((hp 1).2 (by decide)) ((hp 3).2 (by decide))
    ((hp 6).2 (by decide))
    ((hq 1).2 (by decide)) ((hq 2).2 (by decide)) ((hq 3).2 (by decide))
    ((hq 5).2 (by decide))
    ((hx 0).2 (by decide)) ((hx 1).2 (by decide)) ((hx 2).2 (by decide))
    ((hx 6).2 (by decide))
  · intro z a1 a2 a3 a4 a7
    obtain ⟨σ, hσ, hz⟩ := exists_pattern h z
    exact K_F0 σ hσ ((hz 0).1 a1) ((hz 1).1 a2) ((hz 2).1 a3) ((hz 3).1 a4) ((hz 6).1 a7)
  · intro z a2 a3
    obtain ⟨σ, hσ, hz⟩ := exists_pattern h z
    rcases K_F1 σ hσ ((hz 1).1 a2) ((hz 2).1 a3) with h0 | h5
    · exact Or.inl ((hz 0).2 h0)
    · exact Or.inr ((hz 5).2 h5)
  · intro z a1 a2
    obtain ⟨σ, hσ, hz⟩ := exists_pattern h z
    rcases K_F2 σ hσ ((hz 0).1 a1) ((hz 1).1 a2) with h2 | h6
    · exact Or.inl ((hz 2).2 h2)
    · exact Or.inr ((hz 6).2 h6)
  · intro z a1 a2 a3 a6 a7
    obtain ⟨σ, hσ, hz⟩ := exists_pattern h z
    exact K_F3 σ hσ ((hz 0).1 a1) ((hz 1).1 a2) ((hz 2).1 a3) ((hz 5).1 a6) ((hz 6).1 a7)

/-- **Theorem 1.** `K` is not closed convex: for every `d`, no family of seven
closed convex subsets of `ℝ^d` (Euclidean space) has code `K`. -/
theorem K_not_closed_convex (d : ℕ) (U : Fin 7 → Set (EuclideanSpace ℝ (Fin d)))
    (hc : ∀ i, IsClosed (U i)) (hv : ∀ i, Convex ℝ (U i)) :
    code U ≠ (K : Set (Finset (Fin 7))) :=
  K_not_closed_convex_normed U hc hv

/-- Theorem 1 for `Fin d → ℝ` with its product topology (the usual topology
of `ℝ^d`). -/
theorem K_not_closed_convex_pi (d : ℕ) (U : Fin 7 → Set (Fin d → ℝ))
    (hc : ∀ i, IsClosed (U i)) (hv : ∀ i, Convex ℝ (U i)) :
    code U ≠ (K : Set (Finset (Fin 7))) :=
  K_not_closed_convex_normed U hc hv

/-! ### Theorem 2: restriction to the first five neurons -/

/-- The code of a family of five sets. -/
def code5 {X : Type*} (V : Fin 5 → Set X) : Set (Finset (Fin 5)) :=
  {τ | ∃ x, ∀ i, x ∈ V i ↔ i ∈ τ}

/-- C4 = {2345, 123, 124, 145, 12, 14, 23, 24, 45, 2, 4, ∅}, shifted to `Fin 5`. -/
def C4 : Finset (Finset (Fin 5)) :=
  {{1, 2, 3, 4}, {0, 1, 2}, {0, 1, 3}, {0, 3, 4}, {0, 1}, {0, 3}, {1, 2}, {1, 3},
   {3, 4}, {1}, {3}, ∅}

/-- Neurons 1..5 of the write-up, as a map `Fin 5 → Fin 7`. -/
def ι5 (i : Fin 5) : Fin 7 := ⟨i.val, by have := i.isLt; omega⟩

lemma restrict_K : ∀ σ ∈ K, ∃ τ ∈ C4, (Finset.univ.filter fun i : Fin 5 => ι5 i ∈ σ) = τ := by
  intro σ hσ
  simp only [K, Finset.mem_insert, Finset.mem_singleton] at hσ
  rcases hσ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide

lemma lift_C4 : ∀ τ ∈ C4, ∃ σ ∈ K, (Finset.univ.filter fun i : Fin 5 => ι5 i ∈ σ) = τ := by
  decide

/-- **Theorem 2.** If seven sets have code `K`, the first five of them have
code `C4`. -/
theorem code_restrict {X : Type*} (U : Fin 7 → Set X)
    (h : code U = (K : Set (Finset (Fin 7)))) :
    code5 (fun i => U (ι5 i)) = (C4 : Set (Finset (Fin 5))) := by
  ext τ
  constructor
  · rintro ⟨x, hx⟩
    obtain ⟨σ, hσ, hz⟩ := exists_pattern h x
    have hτ : τ = Finset.univ.filter fun i : Fin 5 => ι5 i ∈ σ := by
      ext i
      rw [Finset.mem_filter, ← hx i]
      simp [hz]
    obtain ⟨τ', hτ', hττ'⟩ := restrict_K σ hσ
    rw [hτ, hττ']
    exact Finset.mem_coe.2 hτ'
  · intro hτ
    obtain ⟨σ, hσ, hστ⟩ := lift_C4 τ (Finset.mem_coe.1 hτ)
    obtain ⟨x, hx⟩ := exists_point h σ hσ
    refine ⟨x, fun i => ?_⟩
    show x ∈ U (ι5 i) ↔ i ∈ τ
    rw [hx, ← hστ]
    simp

/-- Theorem 2 for open convex families: an open convex realisation of `K` in
any space gives one of `C4` (its first five sets). With Lienkaemper, Shiu and
Woodstock's theorem that `C4` is not open convex (not formalised), `K` is not
open convex. -/
theorem open_convex_restrict {E : Type*} [TopologicalSpace E] [AddCommGroup E] [Module ℝ E]
    (U : Fin 7 → Set E) (ho : ∀ i, IsOpen (U i)) (hv : ∀ i, Convex ℝ (U i))
    (h : code U = (K : Set (Finset (Fin 7)))) :
    ∃ V : Fin 5 → Set E, (∀ i, IsOpen (V i)) ∧ (∀ i, Convex ℝ (V i)) ∧
      code5 V = (C4 : Set (Finset (Fin 5))) :=
  ⟨fun i => U (ι5 i), fun _ => ho _, fun _ => hv _, code_restrict U h⟩

/-! ### Theorem 3: local goodness certificate (finite checks)

Sets of neurons are bitmasks: bit `k` is neuron `k + 1` of the write-up. -/

namespace Local

/-- The bitmask of a set of neurons. -/
def toMask (σ : Finset (Fin 7)) : Nat :=
  (List.finRange 7).foldr (fun i acc => if i ∈ σ then 2 ^ i.val + acc else acc) 0

/-- The codewords of `K` as bitmasks. -/
def Kmask : List Nat := [62, 39, 71, 75, 89, 7, 67, 73, 38, 10, 24, 2, 8, 0]

/-- `Kmask` lists exactly the bitmasks of the codewords of `K`. -/
theorem Kmask_spec : (∀ σ ∈ K, toMask σ ∈ Kmask) ∧ (∀ m ∈ Kmask, ∃ σ ∈ K, toMask σ = m) := by
  refine ⟨?_, ?_⟩
  · intro σ hσ
    simp only [K, Finset.mem_insert, Finset.mem_singleton] at hσ
    rcases hσ with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide
  · intro m hm
    simp [Kmask] at hm
    rcases hm with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact ⟨{1, 2, 3, 4, 5}, by decide, by decide⟩
    · exact ⟨{0, 1, 2, 5}, by decide, by decide⟩
    · exact ⟨{0, 1, 2, 6}, by decide, by decide⟩
    · exact ⟨{0, 1, 3, 6}, by decide, by decide⟩
    · exact ⟨{0, 3, 4, 6}, by decide, by decide⟩
    · exact ⟨{0, 1, 2}, by decide, by decide⟩
    · exact ⟨{0, 1, 6}, by decide, by decide⟩
    · exact ⟨{0, 3, 6}, by decide, by decide⟩
    · exact ⟨{1, 2, 5}, by decide, by decide⟩
    · exact ⟨{1, 3}, by decide, by decide⟩
    · exact ⟨{3, 4}, by decide, by decide⟩
    · exact ⟨{1}, by decide, by decide⟩
    · exact ⟨{3}, by decide, by decide⟩
    · exact ⟨∅, by decide, by decide⟩

/-- `a ⊆ b` for bitmasks. -/
def subB (a b : Nat) : Bool := a &&& b == a

/-- Membership in the simplicial complex Δ(K) (the down-closure of `K`). -/
def inDelta (t : Nat) : Bool := Kmask.any (subB t)

/-- The facets of Δ(K): the maximal codewords. -/
def facets : List Nat := Kmask.filter fun c => !(Kmask.any fun c' => c' != c && subB c c')

/-- Facets: 23456, 1236, 1237, 1247, 1457. -/
theorem facets_eq : facets = [62, 39, 71, 75, 89] := by decide

/-- The intersections of all nonempty subfamilies of a list of sets. -/
def inters : List Nat → List Nat
  | [] => []
  | f :: fs => f :: (inters fs ++ (inters fs).map (f &&& ·))

/-- The four intersections of facets missing from `K`: 1, 12, 23, 17. -/
def missing : List Nat := [1, 3, 6, 65]

/-- **Theorem 3(a).** The intersections of facets of Δ(K) that are not in `K`
are exactly 1, 12, 23 and 17. -/
theorem missing_spec :
    (inters facets).all (fun t => Kmask.contains t || missing.contains t) = true ∧
    missing.all (fun t => (inters facets).contains t && !Kmask.contains t) = true := by
  decide

/-- The nonempty faces of the link of `σ` in Δ(K):
`τ ≠ ∅` with `τ ∩ σ = ∅` and `τ ∪ σ ∈ Δ(K)`. -/
def link (σ : Nat) : List Nat :=
  (List.range 128).filter fun t => t != 0 && t &&& σ == 0 && inDelta (t ||| σ)

/-- Number of elements of a bitmask on 7 neurons. -/
def card (n : Nat) : Nat := (List.range 7).countP fun i => n / 2 ^ i % 2 == 1

/-- An elementary collapse: `s` is a face whose only proper coface is `t`,
with `|t| = |s| + 1`; remove both. -/
def collapseStep (L : List Nat) (s t : Nat) : Option (List Nat) :=
  if L.contains s && L.filter (fun u => subB s u && u != s) == [t] && card t == card s + 1
  then some (L.filter fun u => u != s && u != t) else none

/-- Run a list of elementary collapses. -/
def collapses : List Nat → List (Nat × Nat) → Option (List Nat)
  | L, [] => some L
  | L, (s, t) :: rest =>
    match collapseStep L s t with
    | some L' => collapses L' rest
    | none => none

/-- The collapses all apply and leave a single vertex. -/
def CollapsesToPoint (L : List Nat) (steps : List (Nat × Nat)) : Bool :=
  match collapses L steps with
  | some [v] => card v == 1
  | _ => false

/-- **Theorem 3(b), σ = 1.** Lk(1) has facets 236, 237, 247, 457; collapses
(24,247), (45,457), (26,236), (27,237), (2,23), (4,47), (5,57), (6,36), (7,37). -/
theorem link_1 : CollapsesToPoint (link 1)
    [(10, 74), (24, 88), (34, 38), (66, 70), (2, 6), (8, 72), (16, 80), (32, 36),
     (64, 68)] = true := by
  decide

/-- **Theorem 3(b), σ = 12.** Lk(12) has facets 36, 37, 47; collapses
(4,47), (6,36), (7,37). -/
theorem link_12 : CollapsesToPoint (link 3) [(8, 72), (32, 36), (64, 68)] = true := by
  decide

/-- **Theorem 3(b), σ = 23.** Lk(23) has facets 16, 456, 17; collapses
(45,456), (4,46), (5,56), (6,16), (7,17). -/
theorem link_23 : CollapsesToPoint (link 6)
    [(24, 56), (8, 40), (16, 48), (32, 33), (64, 65)] = true := by
  decide

/-- **Theorem 3(b), σ = 17.** Lk(17) has facets 23, 24, 45; collapses
(3,23), (5,45), (2,24). -/
theorem link_17 : CollapsesToPoint (link 65) [(4, 6), (16, 24), (2, 10)] = true := by
  decide

end Local

end NeuroConjectures.SevenNeuronCodes
