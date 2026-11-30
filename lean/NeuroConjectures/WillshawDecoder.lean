import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-!
# The one-step Willshaw decoder (Lemma 1 of the fixed-weight erasure result)

Neurons are `Fin N`, stored messages are a family `S : Fin M → Finset (Fin N)`.
The Willshaw matrix has `J i j = 1` iff some message contains both `i` and `j`
(including `i = j`). Given a cue `R`, the score of neuron `i` is
`h i = ∑_{j ∈ R} J i j`, and the decoder returns every neuron of maximal score,
ties kept.

`decode_eq` is Lemma 1 of `results/willshaw-fixed-weight-erasure/PROOF.md`:
if `R ⊆ S μ₀`, the decoder returns `S μ₀` together with the neurons outside
`S μ₀` that share some *other* message with every element of `R`.
No size, weight or randomness assumption is needed.
-/

namespace NeuroConjectures.WillshawDecoder

variable {N M : ℕ}

/-- `J i j = 1`: some stored message contains both `i` and `j`. -/
abbrev Adj (S : Fin M → Finset (Fin N)) (i j : Fin N) : Prop :=
  ∃ μ, i ∈ S μ ∧ j ∈ S μ

/-- The score `h i = ∑_{j ∈ R} J i j`. -/
def score (S : Fin M → Finset (Fin N)) (R : Finset (Fin N)) (i : Fin N) : ℕ :=
  (R.filter (fun j => Adj S i j)).card

/-- The decoder output `T(R)`: all neurons of maximal score, ties kept. -/
def decode (S : Fin M → Finset (Fin N)) (R : Finset (Fin N)) : Finset (Fin N) :=
  Finset.univ.filter (fun i => ∀ k, score S R k ≤ score S R i)

/-- Spurious neurons: outside `S μ₀`, and sharing a message other than `μ₀`
with every element of `R` (the event `A_i` of PROOF.md). -/
def spurious (S : Fin M → Finset (Fin N)) (μ₀ : Fin M) (R : Finset (Fin N)) :
    Finset (Fin N) :=
  Finset.univ.filter (fun i => i ∉ S μ₀ ∧ ∀ j ∈ R, ∃ μ, μ ≠ μ₀ ∧ i ∈ S μ ∧ j ∈ S μ)

theorem score_le (S : Fin M → Finset (Fin N)) (R : Finset (Fin N)) (i : Fin N) :
    score S R i ≤ R.card :=
  Finset.card_filter_le _ _

theorem score_eq_card_iff (S : Fin M → Finset (Fin N)) (R : Finset (Fin N)) (i : Fin N) :
    score S R i = R.card ↔ ∀ j ∈ R, Adj S i j := by
  unfold score
  constructor
  · intro h j hj
    have hfe : R.filter (fun j => Adj S i j) = R :=
      Finset.eq_of_subset_of_card_le (Finset.filter_subset _ R) (le_of_eq h.symm)
    have hj' : j ∈ R.filter (fun j => Adj S i j) := by rw [hfe]; exact hj
    exact (Finset.mem_filter.1 hj').2
  · intro h
    rw [Finset.filter_true_of_mem h]

theorem score_of_mem {S : Fin M → Finset (Fin N)} {μ₀ : Fin M} {R : Finset (Fin N)}
    (hR : R ⊆ S μ₀) {i : Fin N} (hi : i ∈ S μ₀) : score S R i = R.card :=
  (score_eq_card_iff S R i).2 (fun j hj => ⟨μ₀, hi, hR hj⟩)

/-- A neuron is returned iff it is joined to every element of the cue. -/
theorem mem_decode_iff {S : Fin M → Finset (Fin N)} {μ₀ : Fin M} {R : Finset (Fin N)}
    (hR : R ⊆ S μ₀) (i : Fin N) : i ∈ decode S R ↔ ∀ j ∈ R, Adj S i j := by
  unfold decode
  rw [Finset.mem_filter]
  constructor
  · rintro ⟨-, h⟩
    rw [← score_eq_card_iff S R i]
    rcases R.eq_empty_or_nonempty with hE | ⟨j0, hj0⟩
    · subst hE
      simp [score]
    · have h0 := h j0
      rw [score_of_mem hR (hR hj0)] at h0
      exact le_antisymm (score_le S R i) h0
  · intro h
    refine ⟨Finset.mem_univ i, fun k => ?_⟩
    rw [(score_eq_card_iff S R i).2 h]
    exact score_le S R k

/-- **Lemma 1.** If `R ⊆ S μ₀`, then `T(R) = S μ₀ ∪ {i ∉ S μ₀ : A_i}`. -/
theorem decode_eq {S : Fin M → Finset (Fin N)} {μ₀ : Fin M} {R : Finset (Fin N)}
    (hR : R ⊆ S μ₀) : decode S R = S μ₀ ∪ spurious S μ₀ R := by
  ext i
  rw [mem_decode_iff hR, Finset.mem_union]
  unfold spurious
  rw [Finset.mem_filter]
  by_cases hi : i ∈ S μ₀
  · constructor
    · intro _
      exact Or.inl hi
    · intro _ j hj
      exact ⟨μ₀, hi, hR hj⟩
  · constructor
    · intro h
      refine Or.inr ⟨Finset.mem_univ i, hi, fun j hj => ?_⟩
      obtain ⟨μ, h1, h2⟩ := h j hj
      refine ⟨μ, ?_, h1, h2⟩
      rintro rfl
      exact hi h1
    · rintro (h | ⟨-, -, h⟩)
      · exact absurd h hi
      · intro j hj
        obtain ⟨μ, -, h1, h2⟩ := h j hj
        exact ⟨μ, h1, h2⟩

/-- Retrieval succeeds exactly when there is no spurious neuron. -/
theorem decode_eq_self_iff {S : Fin M → Finset (Fin N)} {μ₀ : Fin M} {R : Finset (Fin N)}
    (hR : R ⊆ S μ₀) : decode S R = S μ₀ ↔ spurious S μ₀ R = ∅ := by
  rw [decode_eq hR]
  constructor
  · intro h
    ext i
    constructor
    · intro hi
      have hu : i ∈ S μ₀ ∪ spurious S μ₀ R := Finset.mem_union_right _ hi
      rw [h] at hu
      exact absurd hu (Finset.mem_filter.1 hi).2.1
    · intro hi
      simp at hi
  · intro h
    rw [h, Finset.union_empty]

/-- Adding messages can only enlarge the spurious set: the event `A_I` of
PROOF.md is increasing, which the Poissonization step uses. Here the larger
family `S'` contains every message of `S`, and `μ₀` is kept fixed. -/
theorem spurious_mono {M' : ℕ} {S : Fin M → Finset (Fin N)} {S' : Fin M' → Finset (Fin N)}
    {μ₀ : Fin M} {μ₀' : Fin M'} (h0 : S' μ₀' = S μ₀)
    (hsub : ∀ μ, μ ≠ μ₀ → ∃ ν, ν ≠ μ₀' ∧ S' ν = S μ) (R : Finset (Fin N)) :
    spurious S μ₀ R ⊆ spurious S' μ₀' R := by
  intro i hi
  unfold spurious at hi ⊢
  rw [Finset.mem_filter] at hi ⊢
  obtain ⟨-, hiS, hcov⟩ := hi
  refine ⟨Finset.mem_univ i, by rw [h0]; exact hiS, fun j hj => ?_⟩
  obtain ⟨μ, hμ, h1, h2⟩ := hcov j hj
  obtain ⟨ν, hν, hS⟩ := hsub μ hμ
  exact ⟨ν, hν, by rw [hS]; exact h1, by rw [hS]; exact h2⟩

end NeuroConjectures.WillshawDecoder
