# Claim

## Statement tested

**Conjecture (Curto, Geneson & Morrison, Conjecture 5.8, backward direction).**
Let H be a finite loopless digraph and replace each vertex i by a nonempty
digraph Gᵢ. Keep internal edges; put all arrows from Gᵢ to Gⱼ if i → j in H and
none otherwise. If H and every Gᵢ are permitted (their CTLN has an equilibrium
with every coordinate strictly positive), then the resulting graph is
permitted. Same θ, δ > 0 and 0 < ε < δ/(1 + δ) in all networks, nondegenerate
parameters.

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 92.)

The source states the conjecture as an equivalence: "Let G be a composite
graph whose skeleton Ĝ is a permitted motif. Then G is a permitted motif if
and only if every component Gᵢ is permitted." Its forward direction is the
source's Theorem 5.2; the open part is the backward direction above.

## Result

**Disproved.** Theorem 3 of [PROOF.md](PROOF.md): a 5-vertex composite graph
whose 4-vertex skeleton and components are permitted, and which is not
permitted, for every legal choice of θ, δ, ε (and the source's nondegeneracy
condition holds for it at generic parameters, including ε = 1/4, δ = 1/2).

**Pushed further.**

- Lemma 1: an exact criterion. A composite graph with permitted components is
  permitted if and only if an N × N system for the skeleton, with the
  diagonal replaced by the inverse masses 1/sᵢ of the components, has a
  positive solution.
- Corollary 4: for the counterexample skeleton, the exact threshold on the
  substituted component, p = 1/s - 1 < δ²/(2δ + ε); every independent set of
  size ≥ 2 fails it.
- Theorem 5: the backward direction is true for every skeleton with at most 3
  vertices (computer-assisted symbolic certificate valid on the whole legal
  region). Corollary 6: 5 vertices is the smallest possible counterexample.
- Proposition 7 (computer-assisted, ε = 1/4, δ = 1/2): of the 38 permitted
  4-vertex skeletons, 30 satisfy the conjecture for all components and 8 fail
  it, each with a single 2-vertex independent set.

## Operational definitions

- CTLN: W_ii = 0, W_ij = -1 + ε if j → i, -1 - δ otherwise; legal range
  θ > 0, δ > 0, 0 < ε < δ/(1 + δ).
- Permitted: [n] ∈ FP(G), i.e. (I - W)x = θ1 has a solution with x > 0.
- Nondegenerate (source Definition 2.3): every principal submatrix of I - W
  and every Cramer matrix (one column replaced by θ1) is nonsingular.

## Decision rule

- Disproved if an explicit composite graph meets every premise (skeleton and
  components permitted, nondegenerate parameters) and is not permitted, with a
  complete written proof and an exact check.
- Proved if a complete proof covers every skeleton, component and legal
  nondegenerate parameter choice.
- Otherwise open, with any partial results stated with their exact scope.
