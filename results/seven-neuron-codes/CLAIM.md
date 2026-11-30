# Claim

## Statement tested

Target 102 of [docs/candidates.md](../../docs/candidates.md), wording kept:

> For every such C on at most seven neurons, either C has a realization by
> open convex fields in some ℝᵈ, or it has a realization by closed convex
> fields in some ℝᵉ. The disjunction is essential; the same fields need not
> work both ways.

Here "such C" is a locally good code. This is Conjecture 3.13 of Gambacini,
Jeffs, Macdonald and Shiu, "Non-monotonicity of closed convexity in neural
codes", Vietnam J. Math. 50 (2022) 359–373, doi:10.1007/s10013-021-00521-8,
arXiv:1912.00963: "Every locally good code on at most 7 neurons is open
convex or closed convex."

## Definitions used

- For sets U_1,…,U_n ⊆ ℝᵈ, code(U) is the set of σ ⊆ [n] such that some
  point x ∈ ℝᵈ has {i : x ∈ U_i} = σ. A code C is open (closed) convex if
  C = code(U) for some open (closed) convex sets U_1,…,U_n in some ℝᵈ. As in
  the source, ∅ ∈ C. The source (Definition 2.4) also allows a stimulus
  space X ⊆ ℝᵈ in place of ℝᵈ; since ∅ ∈ C, a realization in X gives one in
  ℝᵈ with the same code, so nothing changes.
- Δ(C) is the downward closure of C. The link of σ ∈ Δ is
  Lk(σ) = {τ ∈ Δ : τ ∩ σ = ∅, τ ∪ σ ∈ Δ}. C is locally good when Lk(σ) is
  contractible for every nonempty σ ∈ Δ ∖ C (Curto et al. 2017; equivalently,
  C has no local obstruction).

## Decision rule (fixed before the search)

- **Disproved:** one locally good code on at most seven neurons, with complete
  proofs that it has no open convex realization and no closed convex
  realization, in any dimension. Local goodness must be decided exactly
  (every link shown contractible, for example by an explicit collapse).
- **Proved:** a proof of the disjunction for every locally good code on at
  most seven neurons.
- **Partial:** the disjunction for a stated class of codes, or a
  counterexample whose non-convexity rests on an unproved step.
- A failed search decides nothing.
