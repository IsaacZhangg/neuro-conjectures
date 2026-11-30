import Mathlib

/-!
# Quadratic threshold functions: circuits and face numbers

Facts used in `results/quadratic-threshold-count/PROOF.md` for the count `Tₙ`
of Boolean functions on `{-1,1}ⁿ` that are signs of multilinear polynomials of
degree at most two (Baldi and Vershynin, Conjecture 8.2 at degree two).

Points of the cube are encoded as subsets `S ⊆ range n` (the coordinates equal
to `-1`), and the character of `T ⊆ range n` is `chi T S = (-1) ^ #(T ∩ S)`,
the monomial `∏_{i ∈ T} xᵢ` evaluated at the point `S`.

* `support_lower_bound`: a function on the cube that is orthogonal to every
  character of degree `< d` is zero or has at least `2 ^ d` nonzero values.
  With `d = 3`: every linear dependency among the degree-two feature vectors
  `(1, xᵢ, xᵢxⱼ)` of distinct cube points involves at least 8 points
  (`circuit_card_ge_eight`).
* `parity_not_quadratic_threshold`: three-bit parity is not the sign of a
  multilinear polynomial of degree at most two, so `T₃ < 256`.
* `face_number_mul_le`, `face_fraction_antitone_step`: in a simplicial complex
  on `N` vertices with `f k` faces of size `k`, `f (k+1) * (k+1) ≤ f k * (N - k)`,
  so the fraction `f k / choose N k` of `k`-sets that are faces does not
  increase with `k`.
-/

namespace NeuroConjectures.QuadraticThreshold

open Finset

/-- The character `∏_{i ∈ T} xᵢ` at the cube point encoded by `S`. -/
noncomputable def chi (T S : Finset ℕ) : ℝ := (-1 : ℝ) ^ (T ∩ S).card

/-- `f` is orthogonal to every character of degree `< d` on the `n`-cube. -/
def OrthBelow (n d : ℕ) (f : Finset ℕ → ℝ) : Prop :=
  ∀ T ⊆ range n, T.card < d → ∑ S ∈ (range n).powerset, f S * chi T S = 0

/-- Points of the `n`-cube where `f` is nonzero. -/
noncomputable def supp (n : ℕ) (f : Finset ℕ → ℝ) : Finset (Finset ℕ) :=
  (range n).powerset.filter (fun S => f S ≠ 0)

lemma range_succ' (n : ℕ) : range (n + 1) = insert n (range n) := by
  ext x; simp only [mem_range, mem_insert]; omega

lemma inter_insert_eq {T S : Finset ℕ} {a : ℕ} (ha : a ∉ T) :
    T ∩ insert a S = T ∩ S := by
  ext x
  simp only [mem_inter, mem_insert]
  constructor
  · rintro ⟨hx, rfl | hx'⟩
    · exact absurd hx ha
    · exact ⟨hx, hx'⟩
  · rintro ⟨hx, hx'⟩
    exact ⟨hx, Or.inr hx'⟩

lemma insert_inter_eq {T S : Finset ℕ} {a : ℕ} (ha : a ∉ S) :
    insert a T ∩ S = T ∩ S := by
  rw [inter_comm, inter_insert_eq ha, inter_comm]

lemma chi_insert_right {T S : Finset ℕ} {a : ℕ} (ha : a ∉ T) :
    chi T (insert a S) = chi T S := by
  unfold chi; rw [inter_insert_eq ha]

lemma chi_insert_left {T S : Finset ℕ} {a : ℕ} (ha : a ∉ S) :
    chi (insert a T) S = chi T S := by
  unfold chi; rw [insert_inter_eq ha]

lemma chi_insert_insert {T S : Finset ℕ} {a : ℕ} (haT : a ∉ T) (haS : a ∉ S) :
    chi (insert a T) (insert a S) = - chi T S := by
  unfold chi
  have h1 : insert a T ∩ insert a S = insert a (T ∩ S) := by
    ext x; simp only [mem_inter, mem_insert]; tauto
  have h2 : a ∉ T ∩ S := fun h => haT (mem_inter.1 h).1
  rw [h1, card_insert_of_notMem h2, pow_succ]
  ring

lemma card_supp_succ (n : ℕ) (f : Finset ℕ → ℝ) :
    (supp (n + 1) f).card =
      (supp n f).card + (supp n (fun S => f (insert n S))).card := by
  unfold supp
  simp only [card_filter]
  rw [range_succ', sum_powerset_insert notMem_range_self]

lemma sum_succ (n : ℕ) (F : Finset ℕ → ℝ) :
    ∑ S ∈ (range (n + 1)).powerset, F S =
      ∑ S ∈ (range n).powerset, (F S + F (insert n S)) := by
  rw [range_succ', sum_powerset_insert notMem_range_self, sum_add_distrib]

lemma not_mem_of_mem_powerset_range {n : ℕ} {S : Finset ℕ}
    (hS : S ∈ (range n).powerset) : n ∉ S := by
  intro h
  have := mem_powerset.1 hS h
  simp at this

lemma zero_or_one_le (n : ℕ) (f : Finset ℕ → ℝ) :
    (∀ S ∈ (range n).powerset, f S = 0) ∨ 1 ≤ (supp n f).card := by
  by_cases h : ∀ S ∈ (range n).powerset, f S = 0
  · exact Or.inl h
  · right
    push_neg at h
    obtain ⟨S, hS, hf⟩ := h
    exact card_pos.2 ⟨S, by simp [supp, hS, hf]⟩

/-- A function on the `n`-cube orthogonal to every character of degree `< d`
is zero or has at least `2 ^ d` nonzero values. -/
theorem support_lower_bound :
    ∀ (n d : ℕ) (f : Finset ℕ → ℝ), OrthBelow n d f →
      (∀ S ∈ (range n).powerset, f S = 0) ∨ 2 ^ d ≤ (supp n f).card := by
  intro n
  induction n with
  | zero =>
    intro d f hf
    rcases d with _ | d
    · rcases zero_or_one_le 0 f with h | h
      · exact Or.inl h
      · exact Or.inr (by simpa using h)
    · left
      intro S hS
      have hS' : S = ∅ := by simpa using hS
      subst hS'
      have := hf ∅ (empty_subset _) (by simp)
      simpa [chi] using this
  | succ n ih =>
    intro d f hf
    set g : Finset ℕ → ℝ := fun S => f S + f (insert n S) with hg
    set h : Finset ℕ → ℝ := fun S => f S - f (insert n S) with hh
    -- `g` is orthogonal to degree `< d`
    have hgo : OrthBelow n d g := by
      intro T hT hTd
      have hnT : n ∉ T := fun h => by simpa using hT h
      have hT' : T ⊆ range (n + 1) := fun x hx => by
        have := hT hx; simp only [mem_range] at this ⊢; omega
      have := hf T hT' hTd
      rw [sum_succ] at this
      rw [← this]
      refine sum_congr rfl (fun S _ => ?_)
      rw [chi_insert_right hnT]; simp only [hg]; ring
    rcases ih d g hgo with hg0 | hgd
    · -- `f (insert n S) = - f S` on the lower half
      have hneg : ∀ S ∈ (range n).powerset, f (insert n S) = - f S := by
        intro S hS; have := hg0 S hS; simp only [hg] at this; linarith
      rcases d with _ | d
      · rcases zero_or_one_le (n + 1) f with h | h
        · exact Or.inl h
        · exact Or.inr (by simpa using h)
      · have hho : OrthBelow n d h := by
          intro T hT hTd
          have hnT : n ∉ T := fun h => by simpa using hT h
          have hT' : insert n T ⊆ range (n + 1) := by
            rw [range_succ']; exact insert_subset_insert n hT
          have hcard : (insert n T).card < d + 1 := by
            rw [card_insert_of_notMem hnT]; omega
          have := hf (insert n T) hT' hcard
          rw [sum_succ] at this
          rw [← this]
          refine sum_congr rfl (fun S hS => ?_)
          have hnS := not_mem_of_mem_powerset_range hS
          rw [chi_insert_left hnS, chi_insert_insert hnT hnS]; simp only [hh]; ring
        rcases ih d h hho with hh0 | hhd
        · left
          intro S hS
          have key : ∀ S ∈ (range n).powerset, f S = 0 := by
            intro S hS
            have a := hh0 S hS; have b := hneg S hS
            simp only [hh] at a; linarith
          rw [range_succ', powerset_insert, mem_union] at hS
          rcases hS with hS | hS
          · exact key S hS
          · obtain ⟨U, hU, rfl⟩ := mem_image.1 hS
            rw [hneg U hU, key U hU, neg_zero]
        · right
          have e1 : supp n h = supp n f := by
            ext S
            simp only [supp, mem_filter, hh]
            constructor
            · rintro ⟨hS, hne⟩; refine ⟨hS, fun h0 => hne ?_⟩
              rw [hneg S hS, h0]; ring
            · rintro ⟨hS, hne⟩; refine ⟨hS, fun h0 => hne ?_⟩
              rw [hneg S hS] at h0; linarith
          have e2 : supp n (fun S => f (insert n S)) = supp n f := by
            ext S
            simp only [supp, mem_filter]
            constructor
            · rintro ⟨hS, hne⟩; refine ⟨hS, fun h0 => hne ?_⟩
              rw [hneg S hS, h0, neg_zero]
            · rintro ⟨hS, hne⟩; refine ⟨hS, fun h0 => hne ?_⟩
              rw [hneg S hS] at h0; linarith
          rw [card_supp_succ, e2, pow_succ]
          rw [e1] at hhd
          calc 2 ^ d * 2 = 2 ^ d + 2 ^ d := by ring
            _ ≤ (supp n f).card + (supp n f).card := Nat.add_le_add hhd hhd
    · right
      have hsub : supp n g ⊆ supp n f ∪ supp n (fun S => f (insert n S)) := by
        intro S hS
        simp only [supp, mem_filter, mem_union, hg] at hS ⊢
        by_contra hc
        push_neg at hc
        obtain ⟨h1, h2⟩ := hc
        exact hS.2 (by rw [h1 hS.1, h2 hS.1]; ring)
      rw [card_supp_succ]
      exact hgd.trans ((card_le_card hsub).trans (card_union_le _ _))

/-- The degree-two feature vector of a cube point has the characters of degree
at most two as its entries; a linear dependency `∑ c S • φ S = 0` among
feature vectors is exactly `OrthBelow n 3 c`. Every nonzero dependency
involves at least 8 points. -/
theorem circuit_card_ge_eight (n : ℕ) (c : Finset ℕ → ℝ) (hc : OrthBelow n 3 c)
    (hne : ∃ S ∈ (range n).powerset, c S ≠ 0) : 8 ≤ (supp n c).card := by
  rcases support_lower_bound n 3 c hc with h0 | h8
  · obtain ⟨S, hS, h⟩ := hne; exact absurd (h0 S hS) h
  · simpa using h8

/-- A multilinear polynomial of degree at most two in three `±1` variables. -/
def quad3 (c : Fin 7 → ℝ) (x y z : ℝ) : ℝ :=
  c 0 + c 1 * x + c 2 * y + c 3 * z + c 4 * (x * y) + c 5 * (x * z) + c 6 * (y * z)

/-- Three-bit parity `xyz` is not the sign of a multilinear polynomial of
degree at most two: no such polynomial has `xyz · p(x, y, z) > 0` at all eight
points of `{-1,1}³`. -/
theorem parity_not_quadratic_threshold (c : Fin 7 → ℝ) :
    ¬ (∀ x y z : ℝ, (x = 1 ∨ x = -1) → (y = 1 ∨ y = -1) → (z = 1 ∨ z = -1) →
        0 < x * y * z * quad3 c x y z) := by
  intro h
  have h1 := h 1 1 1 (by norm_num) (by norm_num) (by norm_num)
  have h2 := h 1 1 (-1) (by norm_num) (by norm_num) (by norm_num)
  have h3 := h 1 (-1) 1 (by norm_num) (by norm_num) (by norm_num)
  have h4 := h 1 (-1) (-1) (by norm_num) (by norm_num) (by norm_num)
  have h5 := h (-1) 1 1 (by norm_num) (by norm_num) (by norm_num)
  have h6 := h (-1) 1 (-1) (by norm_num) (by norm_num) (by norm_num)
  have h7 := h (-1) (-1) 1 (by norm_num) (by norm_num) (by norm_num)
  have h8 := h (-1) (-1) (-1) (by norm_num) (by norm_num) (by norm_num)
  simp only [quad3] at h1 h2 h3 h4 h5 h6 h7 h8
  linarith

/-- In a down-closed family of subsets of a finite type with `N` elements,
`f (k+1) * (k+1) ≤ f k * (N - k)`, where `f j` counts members of size `j`. -/
theorem face_number_mul_le {α : Type*} [Fintype α] [DecidableEq α]
    (𝒦 : Finset (Finset α)) (hdown : ∀ B ∈ 𝒦, ∀ A ⊆ B, A ∈ 𝒦) (k : ℕ) :
    (𝒦.filter (fun s => s.card = k + 1)).card * (k + 1) ≤
      (𝒦.filter (fun s => s.card = k)).card * (Fintype.card α - k) := by
  set 𝒜 := 𝒦.filter (fun s => s.card = k + 1)
  have hsized : (𝒜 : Set (Finset α)).Sized (k + 1) := by
    intro s hs; exact (mem_filter.1 hs).2
  have hlym := local_lubell_yamamoto_meshalkin_inequality_mul hsized
  have hsh : Finset.shadow 𝒜 ⊆ 𝒦.filter (fun s => s.card = k) := by
    intro A hA
    obtain ⟨B, hB, hAB, hcard⟩ := mem_shadow_iff_exists_sdiff.1 hA
    have hB' := mem_filter.1 hB
    refine mem_filter.2 ⟨hdown B hB'.1 A hAB, ?_⟩
    have := card_sdiff_add_card_eq_card hAB
    rw [hcard, hB'.2] at this
    omega
  have : Fintype.card α - (k + 1) + 1 = Fintype.card α - k ∨ Fintype.card α ≤ k := by omega
  rcases this with h | h
  · rw [h] at hlym
    exact hlym.trans (Nat.mul_le_mul_right _ (card_le_card hsh))
  · -- no sets of size `k + 1` exist
    have : 𝒜 = ∅ := by
      apply filter_eq_empty_iff.2
      intro s _ hs
      have := card_le_univ s
      rw [hs] at this
      omega
    simp [this]

/-- The fraction of `k`-subsets that are faces does not increase with `k`. -/
theorem face_fraction_antitone_step {α : Type*} [Fintype α] [DecidableEq α]
    (𝒦 : Finset (Finset α)) (hdown : ∀ B ∈ 𝒦, ∀ A ⊆ B, A ∈ 𝒦) (k : ℕ)
    (hk : k < Fintype.card α) :
    ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) / (Fintype.card α).choose (k + 1) ≤
      ((𝒦.filter (fun s => s.card = k)).card : ℝ) / (Fintype.card α).choose k := by
  set N := Fintype.card α
  have hmul := face_number_mul_le 𝒦 hdown k
  have hc : N.choose (k + 1) * (k + 1) = N.choose k * (N - k) :=
    Nat.choose_succ_right_eq N k
  have hpos1 : (0 : ℝ) < N.choose (k + 1) := by
    exact_mod_cast Nat.choose_pos (by omega)
  have hpos0 : (0 : ℝ) < N.choose k := by
    exact_mod_cast Nat.choose_pos (by omega)
  rw [div_le_div_iff₀ hpos1 hpos0]
  have hNk : (0 : ℝ) < ((N - k : ℕ) : ℝ) := by
    have : 0 < N - k := by omega
    exact_mod_cast this
  have hmulR : ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) * (k + 1) ≤
      ((𝒦.filter (fun s => s.card = k)).card : ℝ) * ((N - k : ℕ) : ℝ) := by
    exact_mod_cast hmul
  have hcR : (N.choose (k + 1) : ℝ) * (k + 1) = (N.choose k : ℝ) * ((N - k : ℕ) : ℝ) := by
    exact_mod_cast hc
  have key : ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) * (N.choose k : ℝ) *
      ((N - k : ℕ) : ℝ) ≤
      ((𝒦.filter (fun s => s.card = k)).card : ℝ) * (N.choose (k + 1) : ℝ) *
      ((N - k : ℕ) : ℝ) := by
    calc ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) * (N.choose k : ℝ) *
          ((N - k : ℕ) : ℝ)
        = ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) *
            ((N.choose k : ℝ) * ((N - k : ℕ) : ℝ)) := by ring
      _ = ((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) *
            ((N.choose (k + 1) : ℝ) * (k + 1)) := by rw [hcR]
      _ = (((𝒦.filter (fun s => s.card = k + 1)).card : ℝ) * (k + 1)) *
            (N.choose (k + 1) : ℝ) := by ring
      _ ≤ (((𝒦.filter (fun s => s.card = k)).card : ℝ) * ((N - k : ℕ) : ℝ)) *
            (N.choose (k + 1) : ℝ) := mul_le_mul_of_nonneg_right hmulR (le_of_lt hpos1)
      _ = ((𝒦.filter (fun s => s.card = k)).card : ℝ) * (N.choose (k + 1) : ℝ) *
            ((N - k : ℕ) : ℝ) := by ring
  exact le_of_mul_le_mul_right key hNk

end NeuroConjectures.QuadraticThreshold
