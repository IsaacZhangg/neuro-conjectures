# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Claude (author) | AI agent | Self-check of PROOF.md; check.py lemma and trajectory tests | No gap found by the author. Not an independent review. |
| 2026-11-30 | Claude (separate agent, not the author) | AI agent | Independent agent review: every step of PROOF.md checked by hand; own numerical tests (800,000 random states, 435 high-accuracy trajectories including oscillating networks, 600 adversarial runs, tests with broken hypotheses) | Correct. No sign error, hidden assumption or regularity gap. Five minor presentation points, all fixed (below). |

## Points raised by the independent agent review, and what was done

1. The bound x_j ≤ C/(1 + t) for all t ≥ 0 was stated but only derived for
   t > t₁. Fixed: a paragraph on the constant C now combines the tail bounds
   with (P2) on the initial interval.
2. "Exponential if x_i < x_j for all large t" is a little stronger than Case 1
   as written. Fixed: one paragraph shows Case 2 is then impossible (Lemma 5).
3. Hypothesis 2 is used only as W_ij ≥ -1 + ε. Noted in Remark 3; the theorem
   statement is unchanged.
4. Lemma 2(a) is used as an equality, which is why the proof does not reach
   dominated nodes. Noted in Remark 3.
5. Wording: γ = min(1, ε) = ε relies on ε ≤ 1. Noted at that point.

The reviewer also confirmed the tests are sensitive: giving the source an
in-edge, or making θ_j larger than θ_i, makes the lemma inequalities fail
(and in the second case the source stays active), so those hypotheses matter.

Remaining caveat from the review: the full text of Lienkaemper's 2022 thesis
was not read (see NOVELTY.md), so an earlier proof there of more than the
acyclic case cannot be ruled out.

No review by a person yet, and no outside review.
