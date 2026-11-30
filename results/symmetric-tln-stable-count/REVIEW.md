# Review

## Independent agent review, 2026-11-30

A separate Claude Opus 5.5 agent (high effort) refereed PROOF.md, check.py
and the Lean module. It found no critical issues. It re-ran check.py in both
modes and recomputed the main numbers with its own code: the n = 4 and
n = 5 maxima (4, and 6 under both rules against 7 under rule T alone), the
n = 6 maximum 11, and the n = 7 integer program (21, with size 22
infeasible). It also confirmed that the constructions give the same counts
under the weaker necessary conditions.

Minor issues raised and how they were handled:

1. Theorem 2 was stated for every n but fails at n = 1. Now stated for
   n ≥ 2.
2. The step that sets f_n = 0 mixed up M(n) and the LP. The LP now has no
   f_n, and the case where [n] is stable is handled separately.
3. Some claims could not be reproduced from check.py. The "e + 2f" integer
   programs are now in check.py's full mode. The annealing and local-search
   runs are marked as scratch runs, and "two 11-member families" no longer
   reads as a classification.
4. Stale theorem numbers in check.py's docstring: fixed.
5. The Lean docstring said the stability conditions were "exactly" right.
   It now says they are necessary, and sufficient with strict slacks.
6. Novelty: Broom 2000 and Broom–Cannings–Vickers 1993 were not read (only
   abstracts or nothing), and they bound ESS numbers by support size.
   NOVELTY.md now says that Theorem 2's level count and Lemma 3 were "not
   found" rather than new for certain.
7. The reviewer could not compile Lean locally (the toolchain download is
   blocked). The module was built by the repository's Lean CI on a test
   branch, axiom audit passed, before it was merged.

Not yet checked by a person.
