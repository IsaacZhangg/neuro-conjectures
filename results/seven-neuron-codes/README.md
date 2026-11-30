# A seven-neuron locally good code that is neither open nor closed convex

The 7-neuron code K = {23456, 1236, 1237, 1247, 1457, 123, 127, 147, 236,
24, 45, 2, 4, ∅} has no local obstruction, yet no family of open convex sets
and no family of closed convex sets, in any dimension, has code K. This
disproves Conjecture 3.13 of Gambacini, Jeffs, Macdonald and Shiu (2022):
"Every locally good code on at most 7 neurons is open convex or closed
convex."

Status: Disproved
Kind: Theorem
Verification: 🟡 Lean 4 (Mathlib) proves K is not closed convex in every dimension, the restriction to C4 and the collapse certificates; the cited theorem that C4 is not open convex is not in Lean. Exact finite check with recorded output; agent review only; no outside review.

## Result

- **Theorem (new).** K is locally good, not open convex and not closed
  convex. Before this, the smallest known locally good code that is neither
  had 8 neurons (Theorem 3.11 of the same paper).
- **Not open convex:** K restricted to neurons 1 to 5 is the five-neuron code
  C4 of Lienkaemper, Shiu and Woodstock, which is not open convex, and
  restricting a realization gives a realization.
- **Not closed convex:** a direct distance argument (the method Goldrup and
  Phillipson used for their code C6): take the point of U_1237 closest to the
  segment from a point with pattern 1247 to a point with pattern 23456; the
  covering facts U_23 ⊆ U_1 ∪ U_6 and U_12 ⊆ U_3 ∪ U_7, which hold in any
  realization of K, produce a closer point of U_1237. K restricted to
  neurons 1, 3, 4, 6, 7 is also a copy of their C6.
- **Locally good:** the only non-codeword facet intersections are 1, 12, 23
  and 17, and each link has an explicit collapse to a point.
- **How:** K is the fiber product of C4 and a copy of C6 glued over three
  shared neurons; the earlier 8-neuron example glues over two. A search over
  all such gluings finds 35,456 labelled seven-neuron counterexamples
  (35 isomorphism classes among those restricting exactly to C4). Within the
  same families, gluing over four shared neurons gives no six-neuron code.
- **Six neurons (search, partial).** None of the 354,294 six-neuron codes
  whose restriction to neurons 1 to 5 is exactly C4 is both locally good and
  covered by the closed-convexity certificate of PROOF.md Section 4.

PROOF.md has the full argument.

## How it is checked

- `check.py`: standard library only, exact set arithmetic. Checks the source
  codes as printed, the restrictions of K to C4 and C6, every facet
  intersection and link of K, replays each collapse, finds the covering
  certificate of PROOF.md Section 4, does the same for the second example
  K10, and (full run) reruns the gluing search. `python check.py --quick`
  takes a few seconds; the full run about a minute. Output in
  check-output.json.
- [FORMALIZATION.md](FORMALIZATION.md) and module
  [SevenNeuronCodes](../../lean/NeuroConjectures/SevenNeuronCodes.lean):
  `K_not_closed_convex` proves, for every d and every closed convex
  U_1,…,U_7 ⊆ ℝᵈ, that code(U) ≠ K, with no axioms beyond Lean's standard
  ones. `open_convex_restrict` and the `Local` lemmas cover the restriction
  to C4 and the collapses. Build with `bash scripts/verify_lean.sh`.

## Scope and limits

- Non-open convexity rests on the published theorem that C4 is not open
  convex (Lienkaemper, Shiu and Woodstock 2017, Theorem 3.1), cited, not
  re-proved here.
- The count of 35,456 also uses Ruys de Perez, Matusevich and Shiu's
  Prop. 6.11(ii) (which codes on Δ(C4) are not open convex) and, for codes
  glued from C10 or C15, the closed-convexity certificates that check.py finds
  for each. K itself needs only the C4 theorem and the proof in PROOF.md.
- The six-neuron search covers one restriction (exactly C4) and one kind of
  certificate, so it decides nothing about six neurons in general.
- Open: whether every locally good code on at most 6 neurons is open or
  closed convex, including the five-neuron codes on Δ(C4) whose closed
  convexity is undecided.
- Novelty: see NOVELTY.md. No source we found gives a counterexample on at
  most 7 neurons.
