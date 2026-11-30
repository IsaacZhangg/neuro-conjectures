# Claim

## Statement tested

Target 28 of [docs/candidates.md](../../docs/candidates.md), wording kept:

> Fix C = {2346, 145, 456, 12, 13, 45, 46, 1, 2, 3, ∅}. Decide whether there
> exist a finite dimension d and six open convex subsets U₁,…,U₆ of ℝᵈ with
> code(U) = C.

Here code(U) = {σ ⊆ [6] : (∩_{i∈σ} U_i) \ (∪_{j∉σ} U_j) ≠ ∅}, with the empty
intersection equal to ℝᵈ. Equality is exact: every word of C must occur and no
other word may occur. This is census record FiveFac127 of Ruys de Perez,
Matusevich & Shiu (see NOVELTY.md for the raw record).

## Where it comes from

Ruys de Perez, Matusevich & Shiu, "Wheels: a new criterion for non-convexity
of neural codes", Adv. Appl. Math. 150 (2023) 102567, arXiv:2108.04995,
Appendix A.1 (codes on six neurons with five maximal codewords and unknown
convexity status) and Table 1. Restated as open in Ahmed et al.,
arXiv:2510.20323, Remark 2.33.

## Decision rule (fixed before the search)

- **Proved (convex):** an explicit family U₁,…,U₆ of open convex sets in some
  ℝᵈ, with every one of the 64 atoms decided by an exact argument (written
  proof, and exact rational arithmetic or Lean, not floating point), giving
  code(U) = C.
- **Disproved (not convex):** a complete proof that no dimension works.
- A failed search in a fixed dimension decides nothing.
