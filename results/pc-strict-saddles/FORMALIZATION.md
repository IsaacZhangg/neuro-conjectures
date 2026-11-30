# Lean scope for strict saddles of the predictive coding energy

**Status: partial for the statement in CLAIM.md.** Lean checks the
counterexample of PROOF.md, Theorem 3, which by itself disproves the
conjecture: for the 1-1-1 linear network on the data (1, 1), (−1, 1), the
equilibrated energy has a critical point at (w₁, w₂) = (1, 0) where all second
partial derivatives vanish and which is neither a local minimum nor a local
maximum. Theorems 2 and 4, Proposition 5 and Corollary 6 are not formalized,
so the mark is 🟡.

## Modules

- [PCStrictSaddles](../../lean/NeuroConjectures/PCStrictSaddles.lean): the
  energy, its minimum over the hidden activities, the partial derivatives, and
  the saddle property.

## Main theorem

`NeuroConjectures.PCStrictSaddles.nonstrict_saddle`: at (1, 0) both first
partial derivatives and all four second partial derivatives of `F` vanish, and
(1, 0) is neither a local minimum nor a local maximum of `F` on ℝ × ℝ.

Supporting theorems:

- `F_isLeast`: `F w₁ w₂` is the least value of the predictive coding energy
  over the hidden activities, so `F` is the equilibrated energy computed from
  first principles, not taken from the source's Eq. 5.
- `contDiff_F`: `F` is twice continuously differentiable on ℝ × ℝ.

## Differences from the source

- The Hessian is stated as its four entries, the second partial derivatives
  written with `deriv`, not as a Fréchet second derivative. Since `F` is C²
  (`contDiff_F`), these entries are the Hessian matrix, here the zero matrix,
  which has no negative eigenvalue. The step from "second partials" to
  "Hessian" is this standard identification, not a Lean theorem.
- One explicit network and data set only, which is all a disproof needs.

## What stays outside Lean

- Theorems 2 and 4, Proposition 5, Corollary 6 and Lemma 1 (PROOF.md).
- The numerical checks in check.py.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
