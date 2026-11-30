# Review

## Agent review, 2026-11-30

Reviewer: an AI agent (Claude Opus 5.5, high effort) that did not write the
proof. Not a person. Verdict: correct, no mathematical errors found. Full
notes: [review/REVIEW_NOTES.md](review/REVIEW_NOTES.md).

What it checked:

- Local goodness of K with its own code,
  [review/review_check.py](review/review_check.py) (standard library only,
  under a second): all 46 nonempty faces of Δ(K) outside K. Every link
  collapses to a point and has zero homology over Q, GF(2), GF(3) and Z; only
  1, 12, 17 and 23 need more than a cone, and their links and collapses match
  PROOF.md Section 2.
- The sources, from the papers' own text: the codes C4 (and the LSW code with
  neurons 2 and 3 swapped), C6, C10, C15, the theorem statements, and the
  wording of Conjecture 3.13. K|12345 = C4, K|13467 is C6 relabelled, and K is
  their fiber product over 1, 3, 4.
- The closed-convexity argument line by line, including the nearest point for
  unbounded sets, the connectedness steps, edge cases, and the source's
  stimulus-space convention X ⊆ ℝᵈ. Also the general certificate routine.
- The counts of Section 5, by rerunning `check.py` in full mode.

Issues raised, all fixed: the README overstated "gluing over four neurons is
impossible" (now scoped to the searched families); the 35,456 count's extra
dependencies are now stated; the six-neuron search result was missing (now in
README, PROOF and METHODS); Chan, Johnston, Lent, Ruys de Perez and Shiu
(2023) added to NOVELTY.md and SOURCES.md; a sentence on the stimulus-space
convention added to CLAIM.md; docs/candidates.md gets its result line at
merge.

No person has reviewed this result. No outside review.
