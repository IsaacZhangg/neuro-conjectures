# Methods

## Model or data

CTLNs on small digraphs and their composite graphs. No data.

## Analysis plan

1. Novelty check (NOVELTY.md). A short exploratory computer search for
   candidate counterexamples (random diagonal perturbations of the skeleton
   system on 3- and 4-vertex skeletons) ran in the scratch workspace before
   NOVELTY.md was committed; nothing from it was committed before NOVELTY.md.
2. Reduce the composite system to the skeleton (Lemma 1), then search
   permitted skeletons with N ≤ 4 and components from a library (all permitted
   graphs on ≤ 3 vertices, cliques and independent sets up to size 8) for a
   composite with no positive solution, smallest total size first.
3. Prove the smallest one symbolically for all legal parameters
   (Theorem 3, Corollary 4), and prove the positive result for N ≤ 3 with the
   multilinear corner argument (Theorem 5), with each corner sign certified by
   a positive-coefficient test after a substitution that maps (0, ∞)² onto the
   legal region.
4. check.py runs every step: exact rational arithmetic for the counterexample
   at 1,505 legal parameter points (40 in quick mode), symbolic Cramer
   solution, exact nondegeneracy check at 61 parameter points, brute-force
   FP(G), a floating-point test of Lemma 1 on 2,944 random composites from
   5 seeds, the threshold of Corollary 4 on 2,164 components at 4 parameter
   pairs, the certificate for N ≤ 3, and the 4-vertex census.
5. Lean formalization of Theorem 3 (FORMALIZATION.md).
6. Independent agent review of PROOF.md (REVIEW.md).

## Uncertainty

Steps 1a, 1b, 2, 3 and 6 of check.py are exact (rational or symbolic). Steps 4,
5 and 7 use floating point with tolerances 1e-7 to 1e-9 and only cross-check
or classify; no proof step rests on them except Proposition 7, which is stated
as a computation at ε = 1/4, δ = 1/2.

## Deviations from plan

None.
