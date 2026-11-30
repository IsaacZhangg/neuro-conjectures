# Claim

## Statement tested

**Conjecture 1.6 (Parmelee, Londoño Álvarez, Curto and Morrison).** Let G be
a directional cycle whose components form a simply-embedded partition
{τ1 | ... | τN}. Then σ ∈ FP(G) if and only if σ ∩ τi ∈ FP(G|τi) for all
i ∈ [N].

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 26.)
The forward direction is Theorem 1.5 of the same paper. The open part is the
converse: if σi ∈ FP(G|τi) for every i, then σ1 ∪ ... ∪ σN ∈ FP(G).

**Statement proved here.** The conjecture, under the source's nondegeneracy
condition (Theorem 1 of [PROOF.md](PROOF.md)): in a directional cycle with a
simply-embedded partition {τ1 | ... | τN} and nondegenerate legal
parameters, σ ∈ FP(G) if and only if σ ∩ τi ∈ FP(G|τi) for every i.

The proof gives a more general statement (Theorem 2 of PROOF.md). Directionality
can be replaced by two conditions on each adjacent pair: for a simply-embedded
cycle of N ≥ 3 components with no edges between non-adjacent components, the
union σ1 ∪ ... ∪ σN of local supports is in FP(G) whenever, for every i,
σi ∉ FP(G|τi ∪ τ(i+1)) and σi ∪ σ(i+1) ∉ FP(G|τi ∪ τ(i+1)).

## Where it comes from

K. Parmelee, C. Londoño Álvarez, C. Curto and K. Morrison, "Sequential
attractors in combinatorial threshold-linear networks", SIAM J. Appl. Dyn.
Syst. 21(2) (2022); arXiv:2107.10244, Conjecture 1.6.

## Operational definitions

- CTLN: dx_i/dt = -x_i + [Σ_j W_ij x_j + θ]_+ with W_ii = 0,
  W_ij = -1 + ε if j → i and W_ij = -1 - δ otherwise; legal parameters
  θ > 0, δ > 0, 0 < ε < δ/(1 + δ). FP(G) is the set of supports of fixed
  points, under the paper's nondegeneracy condition.
- Directional graph, directional cycle and simply-embedded partition: as in
  Definitions 2.3 and 2.9 of the source and in NOVELTY.md.
