import Mathlib

/-!
# The cap process never cycles when the kernel is positive definite

Reid and Vempala (arXiv:2203.12680) study the cap process of the assembly
calculus: from a set `A` of neurons, the next set is the `|A|` neurons with the
largest input `∑ j ∈ A, K i j`. This module proves, for the cap process on any
finite set of neurons with a symmetric positive semidefinite weight matrix
`K`, that the energy `E(A) = ∑ i ∈ A, ∑ j ∈ A, K i j` never decreases
(`cap_energy_mono`), increases strictly at every step that changes the set
when `K` is positive definite (`cap_energy_strict`), and hence that every
periodic orbit is a fixed point (`cap_orbit_periodic_is_fixed`).

This is the finite form of Theorem A of
`results/cap-process-convergence/PROOF.md`. Ties in the cap may be broken in
any way (`IsCap`). A Gaussian kernel sampled at any finite set of points gives
a positive definite `K`, which covers the grid simulations of `check.py`.
-/

namespace NeuroConjectures.CapEnergy

variable {ι : Type*} [Fintype ι] [DecidableEq ι] (K : ι → ι → ℝ)

/-- The bilinear form `xᵀ K y`. -/
def Q (x y : ι → ℝ) : ℝ := ∑ i, ∑ j, x i * K i j * y j

/-- Indicator vector of a set of neurons. -/
def ind (A : Finset ι) : ι → ℝ := fun i => if i ∈ A then 1 else 0

/-- Input to neuron `i` when the neurons in `A` fire. -/
def field (A : Finset ι) (i : ι) : ℝ := ∑ j, K i j * ind A j

/-- Energy of a set of neurons, `1_Aᵀ K 1_A`. -/
def energy (A : Finset ι) : ℝ := Q K (ind A) (ind A)

/-- `B` is a cap of `A`: it has as many neurons as `A`, and every neuron in
`B` receives at least as much input from `A` as every neuron outside `B`. -/
def IsCap (A B : Finset ι) : Prop :=
  B.card = A.card ∧ ∀ a ∈ B, ∀ b ∉ B, field K A b ≤ field K A a

lemma Q_sub (x y : ι → ℝ) :
    Q K (y - x) (y - x) = Q K y y - Q K y x - Q K x y + Q K x x := by
  simp only [Q, Pi.sub_apply, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

lemma Q_comm (hK : ∀ i j, K i j = K j i) (x y : ι → ℝ) : Q K x y = Q K y x := by
  unfold Q
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [hK j i]
  ring

lemma Q_ind_left (B : Finset ι) (x : ι → ℝ) :
    Q K (ind B) x = ∑ i ∈ B, ∑ j, K i j * x j := by
  unfold Q
  have h : ∀ i, ∑ j, ind B i * K i j * x j =
      if i ∈ B then ∑ j, K i j * x j else 0 := by
    intro i
    by_cases hi : i ∈ B <;> simp [ind, hi]
  simp_rw [h]
  rw [Finset.sum_ite_mem, Finset.univ_inter]

lemma ind_injective {A B : Finset ι} (h : ind A = ind B) : A = B := by
  ext i
  have := congrFun h i
  by_cases ha : i ∈ A <;> by_cases hb : i ∈ B <;> simp_all [ind]

lemma sum_split {M : Type*} [AddCommMonoid M] (A B : Finset ι) (f : ι → M) :
    ∑ i ∈ A, f i = ∑ i ∈ A ∩ B, f i + ∑ i ∈ A \ B, f i := by
  rw [← Finset.sum_union (Finset.disjoint_left.mpr fun x hx hx' =>
    (Finset.mem_sdiff.mp hx').2 (Finset.mem_inter.mp hx).2)]
  congr 1
  ext x
  by_cases hx : x ∈ B <;> simp [hx]

/-- Swapping the neurons of `A \ B` for those of `B \ A` cannot lower the
total of a function that is larger on `B` than off it. -/
lemma cap_sum_ge (f : ι → ℝ) (A B : Finset ι) (hcard : B.card = A.card)
    (htop : ∀ a ∈ B, ∀ b ∉ B, f b ≤ f a) : ∑ i ∈ A, f i ≤ ∑ i ∈ B, f i := by
  have hA := sum_split A B f
  have hB := sum_split B A f
  rw [Finset.inter_comm] at hB
  have hc : (A \ B).card = (B \ A).card := by
    have h1 := sum_split A B (fun _ => (1 : ℕ))
    have h2 := sum_split B A (fun _ => (1 : ℕ))
    simp only [Finset.sum_const, smul_eq_mul, mul_one] at h1 h2
    rw [Finset.inter_comm] at h2
    omega
  suffices h : ∑ i ∈ A \ B, f i ≤ ∑ i ∈ B \ A, f i by linarith
  rcases (B \ A).eq_empty_or_nonempty with he | hne
  · have h0 : A \ B = ∅ := Finset.card_eq_zero.mp (by rw [hc, he, Finset.card_empty])
    simp [he, h0]
  · obtain ⟨m, hm, hmin⟩ := (B \ A).exists_min_image f hne
    have h1 : ∑ i ∈ A \ B, f i ≤ (A \ B).card • f m :=
      Finset.sum_le_card_nsmul _ _ _
        (fun b hb => htop m (Finset.mem_sdiff.mp hm).1 b (Finset.mem_sdiff.mp hb).2)
    have h2 : (B \ A).card • f m ≤ ∑ i ∈ B \ A, f i :=
      Finset.card_nsmul_le_sum _ _ _ (fun x hx => hmin x hx)
    rw [hc, nsmul_eq_mul] at h1
    rw [nsmul_eq_mul] at h2
    linarith

lemma cap_cross_ge {A B : Finset ι} (h : IsCap K A B) :
    energy K A ≤ Q K (ind B) (ind A) := by
  unfold energy
  rw [Q_ind_left, Q_ind_left]
  exact cap_sum_ge (field K A) A B h.1 h.2

/-- Energy never decreases along the cap process (symmetric positive
semidefinite `K`). -/
theorem cap_energy_mono (hK : ∀ i j, K i j = K j i) (hpsd : ∀ v, 0 ≤ Q K v v)
    {A B : Finset ι} (h : IsCap K A B) : energy K A ≤ energy K B := by
  have hc := cap_cross_ge K h
  have e := Q_sub K (ind A) (ind B)
  have c := Q_comm K hK (ind A) (ind B)
  have p := hpsd (ind B - ind A)
  unfold energy at hc ⊢
  linarith

/-- Energy increases strictly at every step that changes the set (symmetric
positive definite `K`). -/
theorem cap_energy_strict (hK : ∀ i j, K i j = K j i)
    (hpd : ∀ v, v ≠ 0 → 0 < Q K v v) {A B : Finset ι} (h : IsCap K A B)
    (hAB : A ≠ B) : energy K A < energy K B := by
  have hc := cap_cross_ge K h
  have e := Q_sub K (ind A) (ind B)
  have c := Q_comm K hK (ind A) (ind B)
  have hv : ind B - ind A ≠ 0 := fun h0 =>
    hAB (ind_injective (sub_eq_zero.mp h0)).symm
  have p := hpd _ hv
  unfold energy at hc ⊢
  linarith

theorem cap_orbit_energy_mono (hK : ∀ i j, K i j = K j i)
    (hpsd : ∀ v, 0 ≤ Q K v v) (A : ℕ → Finset ι)
    (hcap : ∀ t, IsCap K (A t) (A (t + 1))) (t k : ℕ) :
    energy K (A t) ≤ energy K (A (t + k)) := by
  induction k with
  | zero => simp
  | succ k ih => exact ih.trans (cap_energy_mono K hK hpsd (hcap (t + k)))

/-- With a symmetric positive definite kernel, every periodic orbit of the cap
process is a fixed point: there are no cycles of any period `p ≥ 2`. -/
theorem cap_orbit_periodic_is_fixed (hK : ∀ i j, K i j = K j i)
    (hpd : ∀ v, v ≠ 0 → 0 < Q K v v) (A : ℕ → Finset ι)
    (hcap : ∀ t, IsCap K (A t) (A (t + 1))) {t p : ℕ} (hp : 0 < p)
    (hper : A (t + p) = A t) : A (t + 1) = A t := by
  by_contra hne
  have hpsd : ∀ v, 0 ≤ Q K v v := fun v => by
    by_cases hv : v = 0
    · subst hv
      simp [Q]
    · exact (hpd v hv).le
  have h1 := cap_energy_strict K hK hpd (hcap t) (Ne.symm hne)
  have h2 := cap_orbit_energy_mono K hK hpsd A hcap (t + 1) (p - 1)
  have ht : t + 1 + (p - 1) = t + p := by omega
  rw [ht, hper] at h2
  linarith

end NeuroConjectures.CapEnergy
