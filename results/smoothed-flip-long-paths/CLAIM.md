# Claim

## The target

Angel, Bubeck, Peres and Wei, "Local max-cut in smoothed polynomial time"
(STOC 2017, arXiv:1610.04807), Conjecture 1.7, verbatim:

> Let G be the complete graph on n vertices, and assume the edge weights
> X = (X_e)_{e∈E} are independent random variables with |X| ≤ 1 and density
> bounded above by φ. With high probability any implementation of FLIP
> terminates in at most n(φ log n)^c steps where c > 0 is a universal
> constant.

FLIP repeatedly moves one vertex to the other side of the cut when that
strictly increases the X-weighted cut. With σ ∈ {−1,+1}ⁿ and
E(σ) = Σ_{i<j} X_ij σ_i σ_j, the cut is (Σ_{i<j} X_ij − E(σ))/2, so a FLIP step
is exactly a strictly energy-lowering single-spin flip of the symmetric
Hopfield network with couplings J = −X (target 35 in docs/candidates.md).

Our reading (as in docs/candidates.md): let L_n be the length of the longest
strictly improving single-flip path, over all starting configurations and all
choices of improving vertex. The conjecture asserts a universal c > 0 such that
Pr[L_n ≤ n(φ log n)^c] → 1 for every sequence of admissible laws. The laws
need not be identically distributed; the paper says "one should think of X_e
as the original edge weight w(e) plus some independent small noise".

## What is proved here

**Theorem 1.** Fix φ > 1/2. There are c_φ > 0 and n_φ such that for every
n ≥ n_φ there are independent edge laws on K_n, each uniform on an interval of
length 1/φ inside [−1, 1] (so each density is exactly φ), for which, with
probability at least 1 − 2/n, some strictly improving single-flip path has
length at least c_φ n^{3/2}/√(log n).

**Corollary 2.** Conjecture 1.7 is false: for every fixed φ > 1/2 and every
c > 0, these laws give Pr[L_n ≤ n(φ log n)^c] → 0.

Status: **Disproved** (the conjecture as stated). Kind: Theorem.

## What is not proved

- The case φ = 1/2, where the only admissible law is i.i.d. Uniform[−1, 1]
  (an SK-type model with no adversarial means), is not covered. Numerics here
  and in the physics literature (reluctant descent takes about 0.1 n² flips)
  suggest that L_n grows like n² there too, but that is evidence, not proof.
- The true worst exponent is not settled: n^{3/2}/√log n here versus the best
  upper bound O(φ n^{7.83}) of Bibak, Carlson and Chandrasekaran.
