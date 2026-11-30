# Lean scope for the seven-neuron counterexample

**Status: partial (🟡).** Lean proves in full that K is not closed convex,
in every dimension. It proves that an open convex realization of K restricts
to one of C4, and it checks the finite certificate for local goodness. Two
steps stay outside Lean: the published theorem that C4 is not open convex
(Lienkaemper, Shiu and Woodstock 2017, Theorem 3.1), and the topological fact
that a collapsible complex is contractible. So the whole disproof is not
machine-checked, and the mark is 🟡, not ✅.

## Module

- [SevenNeuronCodes](../../lean/NeuroConjectures/SevenNeuronCodes.lean)
  (namespace `NeuroConjectures.SevenNeuronCodes`).

## Main theorems

- `K_not_closed_convex_normed`: for any real normed space `E` with compact
  closed balls (`ProperSpace`), and any `U : Fin 7 → Set E` with every `U i`
  closed and convex, `code U ≠ K`. Specialized to
  `EuclideanSpace ℝ (Fin d)` (`K_not_closed_convex`) and to `Fin d → ℝ`
  (`K_not_closed_convex_pi`), for every `d`. This is PROOF.md Section 4.
- `code_restrict` and `open_convex_restrict`: if `code U = K` then the sets
  `U 0, …, U 4` have code `C4`; with open convex `U i` this gives an open
  convex realization of `C4`. This is Lemma 1 and Section 3 of PROOF.md, up to
  the cited theorem.
- `Local.facets_eq`, `Local.missing_spec`, `Local.link_1`, `Local.link_12`,
  `Local.link_23`, `Local.link_17` (by `decide`, on bitmask encodings tied to
  `K` by `Kmask_spec`): the facets of Δ(K); every intersection of facets is a
  codeword or one of 1, 12, 23, 17; and each of those four links collapses to
  a single vertex by the sequences in PROOF.md Section 2.

## Differences from the source

- Neuron k of the write-up is `k − 1 : Fin 7` (and `Fin 5` for C4).
- `code U` is the set of `σ` such that some point lies in exactly the sets
  indexed by `σ`, as in the source with stimulus space the whole space.
- The closed-convexity theorem holds in any proper real normed space, which
  covers ℝᵈ with any norm; it needs only U_1, U_2, U_3, U_6, U_7 closed and
  U_1, U_2, U_3, U_4, U_6, U_7 convex.
- Local goodness is defined in the source through contractible links. Lean
  checks the explicit collapses only; that every other face of Δ(K) outside K
  has a cone link, and that collapsible implies contractible, are written
  arguments (PROOF.md Section 2, Curto et al. 2017).
- Not formalized: that C4 is not open convex.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). CI run 46337460796 built the module
and passed the axiom audit (no `sorry`, `native_decide` or nonstandard
axiom).
