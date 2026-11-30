# FiveFac127 is open convex, with minimal dimension 3

The six-neuron code FiveFac127 = {2346, 145, 456, 12, 13, 45, 46, 1, 2, 3, ∅},
listed as undecided in the census of Ruys de Perez, Matusevich & Shiu (2023),
is realized by six open convex polyhedra in ℝ³, and by none in ℝ².

Status: Proved
Kind: Theorem
Verification: ✅ Lean 4 (Mathlib) proves the realization in ℝ³; the ℝ² lower bound is a written proof only. Exact rational check with recorded output; agent review only; no outside review.

## Result

- **Theorem 1 (new).** Six explicit open polyhedra U_1,…,U_6 ⊆ ℝ³, each cut
  out by at most seven strict linear inequalities with small rational
  coefficients, have code exactly C. So C is open convex, which takes it off
  the census list of 96 five-maximal six-neuron codes of unknown status
  (arXiv:2108.04995, Appendix A.1; restated open in arXiv:2510.20323,
  Remark 2.33). It also shows C has no wheel, the other question that remark
  leaves open.
- **Theorem 2.** No realization exists in ℝ¹ or ℝ². U_2, U_3, U_4 must form a
  three-petal sunflower that U_1 meets petal by petal but not at the center,
  and Jeffs' sunflower theorem forbids that in the plane. So the minimal open
  embedding dimension of C is exactly 3.

The idea: U_2, U_3, U_4 are the open corner simplex
{x, y, z > 0, x + y + z < 1} with a pyramid glued onto one of its three
coordinate facets. The three pyramid tips lie in the plane x + y + z = −1/2,
and U_1 is a thin slab around the triangle they span. U_5 and U_6 split the
third petal into overlapping far and near parts. PROOF.md has the sets and the
full argument.

## How it is checked

- [FORMALIZATION.md](FORMALIZATION.md) and module
  [FiveFac127](../../lean/NeuroConjectures/FiveFac127.lean):
  `fivefac127_open_convex` states that some
  `U : Fin 6 → Set (Fin 3 → ℝ)` has every `U i` open and convex (Mathlib's
  `IsOpen` and `Convex ℝ`) and `code U = C`, and proves it with no axioms
  beyond Lean's standard ones. `Fin 3 → ℝ` carries the product topology, which
  is the usual topology of ℝ³. Neurons are shifted to `Fin 6` (neuron k is
  `k − 1`). Theorem 2 is not in Lean.
- `check.py`: exact rational arithmetic, standard library only. Checks the
  eleven witness points, the containment lemmas of PROOF.md by exact
  Fourier–Motzkin elimination, decides all 64 atoms (full run), and samples
  200,000 rational points. `python check.py --quick` runs in under a second;
  the full run takes about 25 seconds.

To build the Lean file: `bash scripts/verify_lean.sh` from the repository root.

## Scope and limits

- Theorem 2 relies on Jeffs' published sunflower theorem (Corollary 2.1 of
  arXiv:1810.03741) and is not machine-checked.
- Closed convexity of C is not addressed.
- Novelty: see NOVELTY.md. No source we found decides this code; Prabhakar's
  2026 report settles three other census codes (499, 505, 511) as non-convex.
