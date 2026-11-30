# Composite graphs with a permitted skeleton (CGM Conjecture 5.8)

Curto, Geneson and Morrison conjectured (Conjecture 5.8 of arXiv:1804.00794)
that a composite CTLN graph whose skeleton is a permitted motif is permitted
exactly when every component is. The forward direction is their Theorem 5.2.
This folder disproves the backward direction.

Status: Disproved
Kind: Theorem
Verification: 🟢 Lean proves the counterexample for every legal θ, δ, ε (see [FORMALIZATION.md](FORMALIZATION.md)); its nondegeneracy, the reduction lemma, the threshold, the N ≤ 3 result and the 4-vertex census are a written proof with exact computer checks, agent-reviewed, no outside review.

## Result

No. Take the skeleton H on four vertices with edges 0 → 1, 0 → 2, 1 → 3,
2 → 0, and replace vertex 1 by two nodes with no edge between them. H and
every component are permitted, but the 5-node composite graph is not, for
every legal choice of parameters: its only equilibrium of (I − W)x = θ1 has
x₄ = −θε/q < 0 with q = 2δ² − 2δε + 4δ − ε > 0 (Theorem 3 of
[PROOF.md](PROOF.md)). The source's nondegeneracy condition holds for it at
generic parameters, including ε = 1/4, δ = 1/2.

Pushed further:

- Lemma 1, an exact criterion: a composite graph with permitted components
  is permitted if and only if the skeleton's N × N system, with its diagonal
  replaced by the inverse masses 1/sᵢ of the components, has a positive
  solution.
- Corollary 4: for this skeleton, the substituted component works exactly
  when 1/s − 1 < δ²/(2δ + ε); every independent set of size 2 or more fails.
- Theorem 5: the backward direction holds for every skeleton with at most 3
  vertices (symbolic certificate on the whole legal region, computer-checked
  for all 19 labelled skeletons). So 5 nodes is the smallest counterexample
  (Corollary 6).
- Proposition 7 (ε = 1/4, δ = 1/2): of the 38 permitted 4-vertex skeletons,
  30 satisfy the conjecture for all components and 8 fail it, each with a
  2-node independent set at one vertex.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the main work.
- [CLAIM.md](CLAIM.md): the statement tested and the result.
- [PROOF.md](PROOF.md): the proofs.
- [METHODS.md](METHODS.md): how the counterexample was found and checked.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module covers.
- [check.py](check.py) and [check-output.json](check-output.json): exact
  checks of every step, with recorded output. `python check.py --quick` or
  `python check.py`.
- [requirements.txt](requirements.txt), [SOURCES.md](SOURCES.md),
  [REVIEW.md](REVIEW.md).

## Scope and limits

The counterexample holds for every legal θ, δ, ε; nondegeneracy is checked
exactly at 61 parameter points and holds off a closed measure-zero set.
Theorem 5 and Proposition 7 are computer-assisted, and Proposition 7 is at
one parameter point only. Whether the conjecture holds for some restricted
class of components (for example, cliques or cycles only) is left open.
Reviewed by an AI agent; no human review.
