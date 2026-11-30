import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Combinatorics.SimpleGraph.Metric

/-!
# Synchronous majority dynamics: the deterministic lemmas of target 34

`results/diluted-hopfield-near-retrieval/PROOF.md` studies majority dynamics
on a finite simple graph: every vertex takes the majority value among its
neighbours and keeps its own value at a tie. Values are `Bool`, with `true`
for `+1` and `false` for `−1`.

* `degree_le_two_mul_minus_of_step_false` is Lemma 1: a vertex that is `−1`
  after a step had at least half of its neighbours at `−1`.
* `step_mono` is monotonicity of the step map.
* `step_neg` is oddness: flipping every value flips the result.
* `iterate_local` is the locality half of Lemma 5: after `t` steps the value
  at `v` depends only on the initial values at extended distance at most `t`.

The probabilistic statements (Lemmas 2 to 4, Theorems A and C) are not
formalized.
-/

namespace NeuroConjectures.MajorityDynamics

variable {V : Type*} [Fintype V] [DecidableEq V]
variable (G : SimpleGraph V) [DecidableRel G.Adj]

/-- Number of neighbours of `v` at `+1`. -/
def plusCount (y : V → Bool) (v : V) : ℕ :=
  ((G.neighborFinset v).filter (fun u => y u = true)).card

/-- Number of neighbours of `v` at `−1`. -/
def minusCount (y : V → Bool) (v : V) : ℕ :=
  ((G.neighborFinset v).filter (fun u => y u = false)).card

/-- One synchronous step of majority dynamics, keeping the old value at a tie. -/
def step (y : V → Bool) (v : V) : Bool :=
  if minusCount G y v < plusCount G y v then true
  else if plusCount G y v < minusCount G y v then false
  else y v

theorem plus_add_minus (y : V → Bool) (v : V) :
    plusCount G y v + minusCount G y v = G.degree v := by
  unfold plusCount minusCount
  rw [← SimpleGraph.card_neighborFinset_eq_degree, Finset.card_filter, Finset.card_filter,
    ← Finset.sum_add_distrib, Finset.card_eq_sum_ones]
  apply Finset.sum_congr rfl
  intro u _
  rcases Bool.eq_false_or_eq_true (y u) with h | h <;> simp [h]

/-- Lemma 1: a vertex that is `−1` after a step had at least half of its
neighbours at `−1`. -/
theorem degree_le_two_mul_minus_of_step_false {y : V → Bool} {v : V}
    (h : step G y v = false) : G.degree v ≤ 2 * minusCount G y v := by
  have hs := plus_add_minus G y v
  by_cases h1 : minusCount G y v < plusCount G y v
  · simp [step, h1] at h
  · omega

theorem plus_mono {y y' : V → Bool} (hy : ∀ u, y u = true → y' u = true) (v : V) :
    plusCount G y v ≤ plusCount G y' v := by
  unfold plusCount
  apply Finset.card_le_card
  intro u hu
  rw [Finset.mem_filter] at hu ⊢
  exact ⟨hu.1, hy u hu.2⟩

theorem minus_anti {y y' : V → Bool} (hy : ∀ u, y u = true → y' u = true) (v : V) :
    minusCount G y' v ≤ minusCount G y v := by
  unfold minusCount
  apply Finset.card_le_card
  intro u hu
  rw [Finset.mem_filter] at hu ⊢
  refine ⟨hu.1, ?_⟩
  cases hyu : y u
  · rfl
  · have h' := hy u hyu
    rw [h'] at hu
    exact absurd hu.2 (by decide)

/-- Monotonicity: more `+1` values before a step give more after it. -/
theorem step_mono {y y' : V → Bool} (hy : ∀ u, y u = true → y' u = true) (v : V) :
    step G y v = true → step G y' v = true := by
  have hp := plus_mono G hy v
  have hm := minus_anti G hy v
  intro h
  unfold step at h ⊢
  by_cases h1 : minusCount G y v < plusCount G y v
  · have h1' : minusCount G y' v < plusCount G y' v := by omega
    rw [if_pos h1']
  · rw [if_neg h1] at h
    by_cases h2 : plusCount G y v < minusCount G y v
    · rw [if_pos h2] at h
      exact absurd h (by decide)
    · rw [if_neg h2] at h
      by_cases h3 : minusCount G y' v < plusCount G y' v
      · rw [if_pos h3]
      · have h4 : ¬ plusCount G y' v < minusCount G y' v := by omega
        rw [if_neg h3, if_neg h4]
        exact hy v h

theorem plus_neg (y : V → Bool) (v : V) :
    plusCount G (fun u => !y u) v = minusCount G y v := by
  unfold plusCount minusCount
  congr 1
  all_goals (ext u; simp)

theorem minus_neg (y : V → Bool) (v : V) :
    minusCount G (fun u => !y u) v = plusCount G y v := by
  unfold plusCount minusCount
  congr 1
  all_goals (ext u; simp)

/-- Oddness: flipping every value before a step flips every value after it. -/
theorem step_neg (y : V → Bool) (v : V) :
    step G (fun u => !y u) v = !step G y v := by
  unfold step
  rw [plus_neg, minus_neg]
  by_cases h1 : plusCount G y v < minusCount G y v <;>
    by_cases h2 : minusCount G y v < plusCount G y v <;>
    simp [h1, h2] <;> omega

/-- One step at `v` reads only `v` and its neighbours. -/
theorem step_local {y y' : V → Bool} {v : V}
    (hy : ∀ u, (u = v ∨ G.Adj v u) → y u = y' u) : step G y v = step G y' v := by
  have hp : plusCount G y v = plusCount G y' v := by
    unfold plusCount
    congr 1
    apply Finset.filter_congr
    intro u hu
    rw [SimpleGraph.mem_neighborFinset] at hu
    rw [hy u (Or.inr hu)]
  have hm : minusCount G y v = minusCount G y' v := by
    unfold minusCount
    congr 1
    apply Finset.filter_congr
    intro u hu
    rw [SimpleGraph.mem_neighborFinset] at hu
    rw [hy u (Or.inr hu)]
  unfold step
  rw [hp, hm, hy v (Or.inl rfl)]

/-- Locality (Lemma 5): after `t` steps the value at `v` depends only on the
initial values at extended distance at most `t` from `v`. -/
theorem iterate_local (t : ℕ) :
    ∀ {y y' : V → Bool} {v : V}, (∀ u, G.edist v u ≤ t → y u = y' u) →
      (step G)^[t] y v = (step G)^[t] y' v := by
  induction t with
  | zero =>
    intro y y' v hy
    simpa using hy v (by simp)
  | succ t ih =>
    intro y y' v hy
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    apply step_local
    intro u hu
    apply ih
    intro w hw
    apply hy
    have hvu : G.edist v u ≤ 1 := by
      rcases hu with rfl | hadj
      · simp
      · exact le_of_eq (SimpleGraph.edist_eq_one_iff_adj.2 hadj)
    calc G.edist v w ≤ G.edist v u + G.edist u w := G.edist_triangle
      _ ≤ 1 + (t : ℕ∞) := add_le_add hvu hw
      _ = ((t + 1 : ℕ) : ℕ∞) := by rw [Nat.cast_add, Nat.cast_one, add_comm]

end NeuroConjectures.MajorityDynamics
