# Gluing fixed points around directional cycles

Parmelee, Londoño Álvarez, Curto and Morrison conjectured (Conjecture 1.6 of
arXiv:2107.10244) that in a combinatorial threshold-linear network (CTLN)
whose graph is a simply-embedded directional cycle, any choice of one fixed
point support in each component glues to a fixed point support of the whole
network. The converse direction is their Theorem 1.5. This folder proves the
conjecture.

Status: Proved
Kind: Theorem
Verification: 🟡 Partial Lean formalization: the algebraic core for three components and the pair inequality build in Lean (see [FORMALIZATION.md](FORMALIZATION.md)); the reduction, the general cyclic lemma and the directionality step are a written proof with a runnable check, agent-reviewed, no outside review.

## Result

Yes. Under the source's nondegeneracy condition, every union of local fixed
point supports, one from each component of a simply-embedded directional
cycle, is a fixed point support of the whole network (Theorem 1 of
[PROOF.md](PROOF.md)). With Theorem 1.5 of the source, FP(G) is exactly the
set of such unions.

The proof reduces the question to an N × N linear system for the masses of
the glued fixed point (Lemma 1). Directionality of each adjacent pair forces
two inequalities on the entries of that system (Lemma 2), and a cyclic matrix
lemma (Lemma 3, proved with nested invariant triangles) shows that any system
with this sign pattern has a positive solution. Since only those two
inequalities are used, the result extends (Theorem 2): for a simply-embedded
cycle of N ≥ 3 components, gluing works whenever, for every adjacent pair,
neither σi nor σi ∪ σ(i+1) is a fixed point support of the pair.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement tested and the statement proved.
- [PROOF.md](PROOF.md): the proof.
- [METHODS.md](METHODS.md): proof plan, checks and search.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module covers.
- [check.py](check.py) and [check-output.json](check-output.json): tests
  each step of the proof numerically, with recorded output.
  `python check.py --quick` or `python check.py`.
- [search/](search/): exhaustive search over small directional cycles.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).

## Scope and limits

Nondegenerate legal parameters, as in the source's statement of its
fixed point results. Degenerate parameter values are not covered. The Lean
module covers the three-component case of the final step and the pair
inequality; Lemma 1, Lemma 3 for N ≥ 4 and the directionality step are not
formalized. Reviewed by an AI agent; no human review.
