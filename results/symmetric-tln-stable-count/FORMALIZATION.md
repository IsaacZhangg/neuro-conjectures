# Lean scope for stable memories in symmetric TLNs

**Status: partial for the statements in CLAIM.md.** Lean checks the
algebraic cores of the two exclusion rules in PROOF.md:
- Lemma 3, the co-neighbour rule, from the stability conditions of a
  two-neuron support;
- Lemma 2's two final steps, the sign of the off-diagonal entries of
  G = A_U⁻¹ and the 3 × 3 determinant contradiction.

The following stay in the written proof:
- Lemma 1, which reduces stability to the conditions N(σ);
- the linear algebra that produces Lemma 2's hypotheses (interlacing,
  Jacobi's identity, the positive semidefinite case);
- the exhaustive searches;
- the counting bound.

So the mark is 🟡.

## Module

- [SymmetricTLNStable](../../lean/NeuroConjectures/SymmetricTLNStable.lean)

## Main theorems

- `NeuroConjectures.SymmetricTLNStable.co_neighbour`: for a symmetric A,
  if `PairStable A a b` and `PairStable A a c` with b ≠ c, then
  1 ≤ A b c. `PairStable A a b` encodes PROOF.md's conditions for the
  support {a, b} under a unit diagonal: A_ab² < 1, and
  1 + A_ab ≤ A_ca + A_cb for every other c. These are the slack conditions
  with the positive factor 1 + A_ab cleared.
- `no_support_contains_pair`: under the same hypotheses, the 2 × 2 block
  [[1, A_bc], [A_bc, 1]] is not positive definite.
  `sq_lt_one_of_posdef` shows that positive definiteness of such a block
  forces A_bc² < 1.
- `offdiag_pos` (Lemma 2, Step 1): if α, β > 0, αβ < g², the slacks
  sa, sb ≥ 0, sa·α + sb·g > 0 and sb·β + sa·g > 0, then g > 0.
- `det3_eq` and `det3_pos` (Lemma 2, Step 2): the determinant of
  [[−α, p, q], [p, −β, r], [q, r, −γ]] is −αβγ + 2pqr + αr² + βq² + γp², and
  it is positive when α, β, γ, p, q, r > 0 and αβ < p².
- `no_three_facets`: the hypotheses that PROOF.md derives from three stable
  facets U − a, U − b, U − c are inconsistent. These are:
  - three 2 × 2 Jacobi inequalities;
  - a negative 3 × 3 determinant;
  - nonnegative slacks;
  - six positivity conditions.

## Differences from the source statements

- The Lean statements are about real numbers and a matrix given as a
  function `Fin n → Fin n → ℝ`, not about the differential equation. The
  link from asymptotic stability to the conditions N(σ) is Lemma 1 of
  PROOF.md and is not formalized.
- For Lemma 2, the entries of G = A_U⁻¹ enter as hypotheses. Their signs
  come from Cauchy interlacing and Jacobi's identity in PROOF.md.
- Nothing about M(n) itself (the searches, Theorems 1 to 3) is formalized.
