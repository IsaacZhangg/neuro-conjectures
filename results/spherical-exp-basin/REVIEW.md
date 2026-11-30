# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent referee agent (Claude Opus 5.5, separate session, not the author) | AI agent | PROOF.md in full, CLAIM.md and README.md against it, check.py | Sound with small fixable gaps; no fatal error. All fixed (below). |

This is an agent review, not an outside review.

## Agent review, 2026-11-30

Verdict: sound, with small fixable gaps. Issues and what was done:

1. Lemma 2(c): the step ε = √δ needs |κ| ≤ R − √δ, not R − δ, and part (b)
   at κ ± ε. Fixed: (c) is stated for |κ| ≤ R − √δ, and Proposition 5
   takes √δ < (λ_c − λ)/2.
2. Lemma 4 did not name the inequality it uses (1 − η ≥ φ + δ + η, which
   is the hypothesis). Fixed.
3. The symbol m₀ was both the margin and the coefficient at t = 0. Fixed:
   the margin is μ₀; the margin constant in Theorem B1 is τ.
4. g was defined only for κ ≥ 0 but used for negative κ. Fixed (it is even).
5. The cross term 2m_t⟨x₀, e_t⟩ is exactly 0 since e_t ⊥ x₀. Fixed.
6. METHODS.md defined the rate c₀ over a smaller κ-range than Lemma 2(d).
   Fixed: both values are given and the difference explained.
7. The README title said "both sides below condensation", broader than
   proved (the window 1 ≤ λ < λ_c, 1 + log λ ≥ 2α is open). Fixed.
8. "Forever" in the README: Theorem B1 proved it only for t ≥ t₀. Fixed:
   the proofs of B1 and B2 now also cover t < t₀ through Proposition 5
   (distance² → r_t² − 2r_tu + 1 ≥ 1 − u²).
9. The source states the conjecture for the gradient flow with or without
   projection; this result is for the unit-step map T. Stated in the
   README.

The reviewer checked numerically: check.py --quick, the coverage counts,
α₁ = ½ log of the golden ratio, the Lemma 4 inequality on 10⁵ random
parameter triples, the Lemma 6 exponents for α from 0.01 to 3, Lemma 2
with overlaps sampled exactly (N up to 300, M ≈ 3.3·10⁶), and Proposition 5
with full vectors at α = 0.04, λ = 0.15, N = 300, where m_t tracked r_t and
failed starts settled at the origin.
