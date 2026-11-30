import Mathlib

/-!
# Exclusion rules for stable supports of symmetric threshold-linear networks

Setting (`results/symmetric-tln-stable-count/PROOF.md`): `ẋ = -x + [Wx + 1]₊`
with `W` symmetric and zero on the diagonal, and `A = I - W`, a symmetric
matrix with unit diagonal. If `σ` is the support of an asymptotically stable
equilibrium, then `A_σ` is positive definite, `x_σ = A_σ⁻¹ 1 > 0` and every
slack `(A x)_k - 1` with `k ∉ σ` is nonnegative (PROOF.md, Lemma 1; with
strict slacks these conditions are also sufficient).

This module checks the algebraic cores of the two exclusion rules of PROOF.md.

* Lemma 3 (co-neighbour rule, `co_neighbour`, `no_support_contains_pair`). For
  a support `{a, b}` of size two these conditions read `A_ab ^ 2 < 1` and
  `1 + A_ab ≤ A_ca + A_cb` for every `c ∉ {a, b}` (`PairStable`). If `{a, b}`
  and `{a, c}` are both stable then `A_bc ≥ 1`, so the `2 × 2` block of `A` on
  `{b, c}` is not positive definite (`not_posdef_of_one_le`), and no stable
  support contains both `b` and `c`.
* Lemma 2 (three-facet rule, `no_three_facets`). With `G = A_U⁻¹` the written
  proof derives sign conditions on the entries of `G` from three stable
  supports `U - a`, `U - b`, `U - c`. Here those conditions are hypotheses on
  real numbers, and Lean shows they are inconsistent.
-/

namespace NeuroConjectures.SymmetricTLNStable

variable {n : ℕ}

/-- `A` is symmetric. -/
def IsSymm (A : Fin n → Fin n → ℝ) : Prop := ∀ i j, A i j = A j i

/-- The necessary conditions for `{a, b}` to be a stable support, for `A` with
unit diagonal (PROOF.md, Lemma 1 specialized to two neurons): the `2 × 2` block `[[1, A_ab], [A_ab, 1]]`
is positive definite, so the equilibrium is `x_a = x_b = 1 / (1 + A_ab) > 0`,
and its slack at every other neuron `c` is nonnegative, which after clearing
the positive denominator `1 + A_ab` reads `1 + A_ab ≤ A_ca + A_cb`. -/
structure PairStable (A : Fin n → Fin n → ℝ) (a b : Fin n) : Prop where
  ne : a ≠ b
  posdef : A a b ^ 2 < 1
  slack : ∀ c, c ≠ a → c ≠ b → 1 + A a b ≤ A c a + A c b

/-- Lemma 3 (co-neighbour rule): if `{a, b}` and `{a, c}` are both stable,
then `A_bc ≥ 1`, that is `W_bc ≤ -1`. -/
theorem co_neighbour {A : Fin n → Fin n → ℝ} (hA : IsSymm A) {a b c : Fin n}
    (hab : PairStable A a b) (hac : PairStable A a c) (hbc : b ≠ c) :
    1 ≤ A b c := by
  have h1 := hab.slack c hac.ne.symm hbc.symm
  have h2 := hac.slack b hab.ne.symm hbc
  have e1 := hA c a
  have e2 := hA c b
  have e3 := hA b a
  linarith

/-- A `2 × 2` block `[[1, r], [r, 1]]` that is positive definite has
`r ^ 2 < 1`. -/
theorem sq_lt_one_of_posdef {r : ℝ}
    (h : ∀ u w : ℝ, (u ≠ 0 ∨ w ≠ 0) → 0 < u ^ 2 + 2 * r * u * w + w ^ 2) :
    r ^ 2 < 1 := by
  have h1 := h 1 (-r) (Or.inl one_ne_zero)
  nlinarith

/-- If `r ≥ 1`, the block `[[1, r], [r, 1]]` is not positive definite: the
vector `(1, -1)` has quadratic form `2 - 2r ≤ 0`. -/
theorem not_posdef_of_one_le {r : ℝ} (hr : 1 ≤ r) :
    ¬ ∀ u w : ℝ, (u ≠ 0 ∨ w ≠ 0) → 0 < u ^ 2 + 2 * r * u * w + w ^ 2 := by
  intro h
  have h1 := sq_lt_one_of_posdef h
  nlinarith

/-- Lemma 3, final form: if `{a, b}` and `{a, c}` are both stable, the `2 × 2`
block of `A` on `{b, c}` is not positive definite. Every stable support has a
positive definite block, and so does each of its `2 × 2` principal blocks, so
no stable support contains both `b` and `c`. -/
theorem no_support_contains_pair {A : Fin n → Fin n → ℝ} (hA : IsSymm A)
    {a b c : Fin n} (hab : PairStable A a b) (hac : PairStable A a c)
    (hbc : b ≠ c) :
    ¬ ∀ u w : ℝ, (u ≠ 0 ∨ w ≠ 0) → 0 < u ^ 2 + 2 * A b c * u * w + w ^ 2 :=
  not_posdef_of_one_le (co_neighbour hA hab hac hbc)

/-- Lemma 2, step 1. Here `-α` and `-β` are the diagonal entries `G_aa`,
`G_bb` of `G = A_U⁻¹` (negative), `g = G_ab`, and `sa`, `sb` the slacks of the
supports `U - a` and `U - b` at their missing neurons. Jacobi's identity gives
`α β < g ^ 2`, and positivity of the two equilibria at each other's missing
neuron gives `h1` and `h2`. Then `g > 0`. -/
theorem offdiag_pos {α β g sa sb : ℝ} (_hα : 0 < α) (_hβ : 0 < β)
    (hJ : α * β < g ^ 2) (hsa : 0 ≤ sa) (hsb : 0 ≤ sb)
    (h1 : 0 < sa * α + sb * g) (h2 : 0 < sb * β + sa * g) : 0 < g := by
  by_contra hg
  push_neg at hg
  have k1 : sb * (-g) < sa * α := by linarith
  have k2 : sa * (-g) < sb * β := by linarith
  have p1 : 0 ≤ sb * (-g) := mul_nonneg hsb (by linarith)
  have p2 : 0 ≤ sa * (-g) := mul_nonneg hsa (by linarith)
  have k3 : (sb * (-g)) * (sa * (-g)) < (sa * α) * (sb * β) :=
    mul_lt_mul'' k1 k2 p1 p2
  have k4 : 0 ≤ (sa * sb) * (g ^ 2 - α * β) :=
    mul_nonneg (mul_nonneg hsa hsb) (le_of_lt (sub_pos.mpr hJ))
  nlinarith

/-- Lemma 2, step 2: the symmetric matrix `[[-α, p, q], [p, -β, r], [q, r, -γ]]`
with `α, β, γ, p, q, r > 0` and `α β < p ^ 2` has positive determinant. -/
theorem det3_pos {α β γ p q r : ℝ} (hγ : 0 < γ) (hα : 0 < α) (hβ : 0 < β)
    (hp : 0 < p) (hq : 0 < q) (hr : 0 < r) (hpJ : α * β < p ^ 2) :
    0 < -α * β * γ + 2 * p * q * r + α * r ^ 2 + β * q ^ 2 + γ * p ^ 2 := by
  have h1 : γ * (α * β) < γ * p ^ 2 := mul_lt_mul_of_pos_left hpJ hγ
  have h2 : 0 < p * q * r := mul_pos (mul_pos hp hq) hr
  have h3 : 0 ≤ α * r ^ 2 := mul_nonneg hα.le (sq_nonneg r)
  have h4 : 0 ≤ β * q ^ 2 := mul_nonneg hβ.le (sq_nonneg q)
  nlinarith

/-- The polynomial in `det3_pos` is the determinant of that matrix. -/
theorem det3_eq (α β γ p q r : ℝ) :
    Matrix.det !![-α, p, q; p, -β, r; q, r, -γ]
      = -α * β * γ + 2 * p * q * r + α * r ^ 2 + β * q ^ 2 + γ * p ^ 2 := by
  rw [Matrix.det_fin_three]
  simp
  ring

/-- Lemma 2 (three-facet rule), algebraic core. Take `G = A_U⁻¹` restricted
to three neurons `a, b, c` of the window `U`: diagonal `-α, -β, -γ`
(negative), off-diagonal `p = G_ab`, `q = G_ac`, `r = G_bc`. Jacobi's identity
for complementary minors gives the three `2 × 2` conditions and `hdet`
(the `3 × 3` block of `G` has negative determinant). If the supports `U - a`,
`U - b` and `U - c` were all stable, with slacks `sa, sb, sc ≥ 0`, each of the
three equilibria would be positive at the other two missing neurons, which
gives the six hypotheses `hab1` to `hbc2`. These are inconsistent. -/
theorem no_three_facets {α β γ p q r sa sb sc : ℝ}
    (hα : 0 < α) (hβ : 0 < β) (hγ : 0 < γ)
    (hJab : α * β < p ^ 2) (hJac : α * γ < q ^ 2) (hJbc : β * γ < r ^ 2)
    (hdet : Matrix.det !![-α, p, q; p, -β, r; q, r, -γ] < 0)
    (hsa : 0 ≤ sa) (hsb : 0 ≤ sb) (hsc : 0 ≤ sc)
    (hab1 : 0 < sa * α + sb * p) (hab2 : 0 < sb * β + sa * p)
    (hac1 : 0 < sa * α + sc * q) (hac2 : 0 < sc * γ + sa * q)
    (hbc1 : 0 < sb * β + sc * r) (hbc2 : 0 < sc * γ + sb * r) : False := by
  have hp := offdiag_pos hα hβ hJab hsa hsb hab1 hab2
  have hq := offdiag_pos hα hγ hJac hsa hsc hac1 hac2
  have hr := offdiag_pos hβ hγ hJbc hsb hsc hbc1 hbc2
  have hpos := det3_pos hγ hα hβ hp hq hr hJab
  rw [det3_eq] at hdet
  linarith

end NeuroConjectures.SymmetricTLNStable
