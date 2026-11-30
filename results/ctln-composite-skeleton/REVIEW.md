# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent Claude agent (Opus 5.5, high effort) | AI agent | PROOF.md (Lemmas 0–1, Theorem 3, Corollaries 4 and 6, Theorem 5, Proposition 7), check.py, the Lean module | Correct; no mathematical errors. Minor points fixed. |

## Findings

The reviewer rechecked every step by hand and with separate code:

- the composite edges, the explicit solution and det(I − W) = −δ²εq;
- q > 0 on the whole legal region, and exact rationals near its boundary;
- nondegeneracy: all 165 principal-minor and Cramer determinants of H, I₂ and
  G are nonzero polynomials, none zero at (1/4, 1/2);
- Lemma 1 on 1,955 random composites and Corollary 4 on 12,685 random
  components, with 0 mismatches;
- an independent reimplementation of the N ≤ 3 corner certificate (all 19
  skeletons pass) and of the Proposition 7 census (38 permitted classes, 30
  certified, 8 not).

It also found that for 7 of the 8 uncertified 4-vertex skeletons the I₂
refutation holds symbolically on the whole legal region.

Points raised and what was done:

1. The Lean file had not been compiled when the review began. It has since
   built in CI, on its branch and on main, with the axiom audit passing, so
   the 🟢 mark stands.
2. check.py step 6 selects permitted skeletons by a float test at one point,
   relying on CGM Theorem 4.1. The reviewer confirmed the count of 19
   symbolically on the whole legal region. Kept as is, and noted here.
3. Corollary 6 now says "at nondegenerate parameters".
4. Corollary 4 now says that row 2 with the row differences is equivalent to
   the full system, and notes the singular point p* in the failing range.
5. Lemma 1 now explains why invertibility transfers.

No human review.
