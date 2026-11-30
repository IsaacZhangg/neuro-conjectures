# Lean scope for composite graphs with a permitted skeleton

**Status: the counterexample is fully in Lean; the rest is not.** Lean proves
Theorem 3 of PROOF.md for every legal θ, δ, ε: the skeleton H and both
components are permitted, and the 5-node composite graph G is not. That the
graph G is the composite of H with these components is checked in Lean by
`decide`. The source's nondegeneracy condition for G is checked exactly in
check.py (step 2), not in Lean, so the mark is 🟢. Lemma 1, Corollary 4,
Theorem 5 and Proposition 7 stay in the written proof and check.py.

## Modules

- [CTLNCompositeSkeleton](../../lean/NeuroConjectures/CTLNCompositeSkeleton.lean)

## Main theorems

- `NeuroConjectures.CTLNCompositeSkeleton.counterexample`: for 0 < ε,
  0 < δ, 0 < θ and ε < δ/(δ + 1), `Permitted H ε δ θ`, `Permitted K1 ε δ θ`,
  `Permitted I2 ε δ θ` and `¬ Permitted G ε δ θ`.
- `NeuroConjectures.CTLNCompositeSkeleton.G_is_composite`: an edge u → v is
  in G exactly when u and v lie in different blocks and the block of u points
  to the block of v in H (blocks {0}, {1, 2}, {3}, {4}).
- `NeuroConjectures.CTLNCompositeSkeleton.G_not_permitted`: the key step. Any
  x with x = max(0, Wx + θ) and x > 0 satisfies a linear identity
  −δ²εq·x₄ = θδ²ε² with q = 2δ² − 2δε + 4δ − ε > 0, so x₄ < 0, a
  contradiction.

## Definitions

- `ctlnW adj ε δ i j` is 0 on the diagonal, −1 + ε if j → i in `adj`, and
  −1 − δ otherwise: the CTLN weight matrix of the source.
- `Permitted adj ε δ θ` says some x with every coordinate positive satisfies
  x_i = max(0, Σ_j W_ij x_j + θ) for all i, i.e. the full support is a fixed
  point support. This is the source's definition of a permitted motif.

## Differences from the source

- Nondegeneracy (source Definition 2.3) is not part of the Lean statement.
  The Lean theorem is stronger in that it needs no nondegeneracy at all; the
  source states the conjecture for nondegenerate parameters, and check.py
  confirms exactly that G is nondegenerate at 61 legal points, including
  ε = 1/4, δ = 1/2.
- Graphs are fixed concrete relations on `Fin 4`, `Fin 2`, `Fin 1` and
  `Fin 5`, not a general composite-graph construction.
