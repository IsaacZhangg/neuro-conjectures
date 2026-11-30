# Methods

## Model or data

CTLNs on small directed graphs. No data.

## Reduction

In a simply-embedded directional cycle every node of τi sends edges to all
of τ(i+1) or to none of it (its forward flag), and to all of τ(i-1) or to
none of it (its back flag), and to no other component. Let z_i be the fixed
point of G|τi on σi at θ = 1, s_i its total activity, and e(i, i-1) and
e(i, i+1) the mass of z_(i-1) on its forward senders and of z_(i+1) on its
back senders. On each σi the global fixed point, if any, is c_i z_i, and the
union σ is in FP(G) if and only if the solution of (I - Γ)c = θ1 is positive,
where Γ_ii = 0, Γ_il = -(1 + δ)s_l + (ε + δ)e(i, l) for adjacent l and
Γ_il = -(1 + δ)s_l otherwise. (The outside conditions inside each component
follow from the local ones, and the outside conditions for nodes of other
components follow from simple embedding.) The same scaling appears in Lemma 4
of arXiv:2606.07336.

check.py tests this reduction against brute-force enumeration of FP(G) on
random directional cycles.

## Search

Random simply-embedded cycles with 3 to 5 components of 1 to 4 nodes, random
internal edges and random forward and back flags. Each adjacent pair is tested
for directionality (Definition 2.3, every subset checked). Degenerate cases
(a singular principal matrix, or a fixed point coordinate or outside input
within 1e-10 of zero) are skipped. Cycles in which every component has a
unique fixed point are skipped, since Proposition 1.7 of the source covers
them. Parameters: (ε, δ) = (0.25, 0.5), (0.01, 0.02), (0.32, 0.5),
(0.001, 10), (0.6, 2), (0.09, 0.1), (0.1, 0.5), (0.74, 3), with θ = 1 (θ
scales out). The main sweep ran 400,000 random draws per setting; check.py
reruns a smaller version.

## Proof plan

PROOF.md turns the reduction into a proof in three steps.

1. Write the reduced matrix as A = h11ᵀ − B with h = 1 + δ. Around a cycle
   (no edges between non-adjacent components) B has three nonzero cyclic
   diagonals, with column l equal to p_l e_(l−1) + q_l e_l + w_l e_(l+1).
2. Directionality of each adjacent pair, through the graphical domination
   theorem, says that neither σi nor σi ∪ σ(i+1) is a fixed point support of
   the pair. Applied to the 2 × 2 reduced system of the pair, this gives
   0 ≤ p < q < w (Lemma 2).
3. Any such cyclic matrix with N ≥ 3 is invertible with B⁻¹1 > 0 (Lemma 3).
   After rescaling, the equations define affine maps that send nested
   triangles into each other; the composite around the cycle maps a triangle
   into its interior, which gives existence and uniqueness. Then
   u = θy/(hΣy − 1) with y = B⁻¹1 is positive (Theorem 2).

## Checks

check.py tests each step separately:

- Lemma 1 against brute-force enumeration of FP(G) on random directional
  cycles.
- Lemma 2 on every directional pair with components of up to 2 nodes
  (quick) or 3 nodes (full), at several parameter settings.
- Lemma 3 on random cyclic matrices with the ordered sign pattern, N = 3 to
  12.
- Theorem 2's hypothesis: unions satisfying (H_i) at every pair always glue
  in random non-directional cycles, while unions violating it often fail.
- Theorem 1 by random search.

search/ holds an exhaustive search: every three-component simply-embedded
directional cycle whose components have at most 3 nodes, at seven parameter
settings (241,804,367 labeled cycles per setting, 81,701,360 of them with a
component carrying two or more fixed points). No failure was found.

## Lean

The module lean/NeuroConjectures/CTLNDirectionalCycles.lean proves the pair
inequality of Lemma 2 and the three-component case of the final step, with
explicit Cramer numerators. See FORMALIZATION.md.

## Uncertainty

The written proof is the argument; the numerical checks only test it.
Nondegeneracy is assumed throughout, as in the source.
