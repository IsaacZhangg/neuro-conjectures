# Lean scope for the quadratic threshold count

**Status: partial for the statements proved in CLAIM.md.**
Lean proves three of the ingredients of PROOF.md: the support bound of
Lemma C (every circuit of the degree-two feature matroid of the cube has at
least 8 points), the n = 3 case that three-bit parity is not a quadratic
threshold function, and the local LYM step behind the monotone face
fractions of Section 2. The matroid and arrangement steps (Whitney's broken
circuit theorem, Zaslavsky's theorem, Theorem A itself) and the exact counts
T₄ and T₅ are not formalized. This earns 🟡.

## Modules

- [QuadraticThreshold](../../lean/NeuroConjectures/QuadraticThreshold.lean):
  points of {−1,+1}ⁿ are encoded as subsets S of {0, …, n − 1} (the
  coordinates equal to −1), characters as χ_T(S) = (−1)^|T ∩ S|. The module
  proves the support bound by induction on n, the parity statement by
  evaluating at the eight points, and the face-number inequality from
  Mathlib's local LYM inequality.

## Main theorems

- `NeuroConjectures.QuadraticThreshold.support_lower_bound`: if
  f : {cube points} → ℝ is orthogonal to every character of degree < d, then
  f is identically zero on the cube or has at least 2^d nonzero values.
- `NeuroConjectures.QuadraticThreshold.circuit_card_ge_eight`: the case d = 3;
  a nonzero coefficient vector of a linear dependency among the degree-two
  feature vectors φ(x) is orthogonal to every character of degree at most 2,
  so it has at least 8 nonzero entries.
- `NeuroConjectures.QuadraticThreshold.parity_not_quadratic_threshold`: no
  real c makes x y z · p_c(x, y, z) > 0 at all eight points of {−1,+1}³,
  where p_c is a multilinear polynomial of degree at most two.
- `NeuroConjectures.QuadraticThreshold.face_number_mul_le` and
  `face_fraction_antitone_step`: for any downward-closed family of subsets of
  a finite set of size V, (k + 1) f_{k+1} ≤ (V − k) fₖ, and hence
  f_{k+1}/C(V, k+1) ≤ fₖ/C(V, k) for k < V.

## Differences from the source

- Lemma C is stated for functions on the cube and orthogonality to
  characters, not for the matroid directly. That a dependency
  Σ c(x) φ(x) = 0 is the same as c being orthogonal to the characters of
  degree at most 2 is immediate from the definition of φ, but it is not a
  Lean statement.
- The face-fraction step is stated for an arbitrary simplicial complex; that
  the NBC sets avoiding e₀ form one (PROOF.md, Section 2) is not formalized.

## What stays outside Lean

- Section 1 (Tₙ is the number of NBC sets: Zaslavsky and Whitney), the cone
  decomposition of Section 2, Theorem A, Corollary B and the probabilistic
  form of Section 4, all proved in [PROOF.md](PROOF.md).
- The exact counts T₄ and T₅ (computer results, [METHODS.md](METHODS.md)).
- The Monte Carlo evidence and the rate conjecture of PROOF.md, Section 6.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
