# Lean scope for FiveFac127 is open convex

**Status: complete for the statement in CLAIM.md, in the convex direction.**
Lean proves Theorem 1 of PROOF.md in full: six explicit subsets of
`Fin 3 → ℝ`, each open and convex in Mathlib's sense, whose code is exactly
FiveFac127. That decides the question of CLAIM.md, so the mark is ✅.
Theorem 2 (no realization in ℝ²) is an extra and is not formalized.

## Modules

- [FiveFac127](../../lean/NeuroConjectures/FiveFac127.lean): the code of a
  family of sets, the code C, the six polyhedra, their openness and convexity,
  the containments (a) to (g), the combinatorial step (by `decide` over all 64
  patterns) and the eleven witness points.

## Main theorem

`NeuroConjectures.FiveFac127.fivefac127_open_convex`: there is a family
`U : Fin 6 → Set (Fin 3 → ℝ)` with every `U i` open, every `U i` convex over
ℝ, and `code U = C`.

## Differences from the source

- Neurons are `Fin 6`, so neuron k of the census is `k − 1` in Lean; the code
  `C` is written out with the shifted labels, and the comment in the module
  gives the translation.
- `code U` is defined directly as the set of `σ` such that some point lies in
  exactly the sets indexed by `σ`. This is the census definition: the atom of
  `σ`, the intersection of the `U_i` with `i ∈ σ` minus the union of the
  others, is nonempty (the empty intersection being the whole space).
- The space is `Fin 3 → ℝ` with its product topology, which is the usual
  topology of ℝ³, rather than `EuclideanSpace ℝ (Fin 3)`. The two have the same
  open sets and the same convex sets.

## What stays outside Lean

- Theorem 2 of PROOF.md (no realization in ℝ¹ or ℝ²), which uses Jeffs'
  sunflower theorem.
- check.py, an independent exact check of the same realization.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
