# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Author self-check | AI agent (the solving agent) | check.py on every proof step; exhaustive three-component search in search/ | All checks pass; no counterexample |
| 2026-11-30 | Independent agent review | AI agent, separate from the author | PROOF.md line by line, definitions checked against the sources, own numerical tests | Correct; one gap and three small points, all fixed (below) |

## Independent agent review

An AI agent that did not write the proof checked every step of Lemmas 1 to 3
and Theorems 1 and 2 by hand, checked the definitions (directional graph,
directional cycle, nondegeneracy, graphical domination) against the sources,
and wrote its own numerical tests. It found no mathematical error. Its
points, and what changed:

1. Theorem 1 asserted N ≥ 3 from Definition 2.9, which does not require it.
   Fixed: the proof now shows N = 2 cannot occur (the graph would be
   directional both ways, so FP(G) would be empty, against the odd parity of
   |FP(G)|) and N = 1 is trivial.
2. Lemma 3's uniqueness step did not say why a line of fixed points meets
   Q_1. Fixed: the fixed points form an affine subspace through the fixed
   point already found in Q_1.
3. Lemma 1 part 2 spoke of "the solution" before noting that A is
   invertible. Fixed, with a note that Theorem 2 uses only the direction that
   holds for any solution.
4. The nondegeneracy condition was credited to the source. Fixed: it is
   Definition 2.3 of Curto, Geneson and Morrison 2019 (arXiv:1804.00794).
5. Remark 3 said the no-edges hypothesis is "needed"; it is only used.
   Fixed.

Its own tests (separate scripts, not in this folder) found no violation:
28,193 unions for Lemma 1 against direct solves and brute force; 210,000
random instances for Lemma 3, N = 3 to 12, with near-degenerate gaps and
exact rational checks of adversarial cases; about 674,000 pair checks for
Lemma 2; and 893,186 unions on 45,910 random cycles with N = 3 to 6 and
components of up to 6 nodes, 323,689 of them on directional cycles, with no
failure of Conjecture 1.6 or of Theorem 2.

No person has reviewed this result.
