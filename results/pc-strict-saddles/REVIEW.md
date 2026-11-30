# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Claude (author) | AI agent | Self-check of PROOF.md against check.py | No gap found by the author. Not an independent review. |
| 2026-11-30 | Claude, separate agent instance | AI agent (agent review) | Every step of PROOF.md; own numerical checks of Theorems 3 and 4 (four architectures) and Proposition 5 (nine critical points); the source paper (arXiv v2) read in full; SOURCES.md identifiers | No fatal error. Counterexample, Lemma 1, Theorems 2 to 4, Proposition 5 and Corollary 6 correct. Two serious points fixed: a false "only" in the remark after Theorem 2, and the framing of the disproof (the counterexamples use XYᵀ = 0 and sit at minimisers of the squared-error loss). Six minor points fixed (below). |

## Agent review, 2026-11-30: points raised and what changed

1. Framing (serious). The counterexamples need XYᵀ = 0, where P = 0 is a
   global minimiser of the squared-error loss, so they do not bear on the
   source's "loss saddles become strict" picture. The source implicitly
   assumes Σyy ≻ 0, which the data satisfy. Added to README, CLAIM and PROOF
   (remark after Theorem 3). The conjecture's location corrected to the
   Introduction and the Discussion.
2. The remark after Theorem 2 said the infimum is approached "only as
   ‖W_L‖ → ∞ and ‖W_{L−1}‖ → 0"; false for L ≥ 3 (serious). Rewritten.
3. The points (w_1, 0) with |w_1| < 1 in Theorem 3's example are local
   maxima, not saddles. Corrected.
4. The definitions were labelled "as in the source" but differ slightly from
   the source's Definition 1. Both readings are now stated; the results hold
   under both.
5. The source's Appendix A.3.3 claims W_L = 0 at every critical point for all
   data, which is false for realizable data; noted in NOVELTY.md and PROOF.md.
6. Theorem 4 and Corollary 6 now use rank X in place of d_x (the reviewer's
   suggestion), so the dichotomy holds for all data with XYᵀ = 0 and
   Σyy ≠ 0, without assuming Σxx ≻ 0. The construction uses the pseudo-inverse
   square root.
7. "Uncorrelated" replaced by XYᵀ = 0 (Σxy is a raw moment).
8. SOURCES.md: title added for arXiv:2602.07697; noted that the J. Stat. Mech.
   version was not re-read.

Not yet checked by a person.
