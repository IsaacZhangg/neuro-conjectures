# Gluing fixed points around directional cycles (work in progress)

Parmelee, Londoño Álvarez, Curto and Morrison conjectured (Conjecture 1.6 of
arXiv:2107.10244) that in a combinatorial threshold-linear network (CTLN)
whose graph is a simply-embedded directional cycle, any choice of one fixed
point support in each component glues to a fixed point support of the whole
network. The converse direction is their Theorem 1.5. This folder holds work
in progress on the conjecture; nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): the conjecture is still open.
- An exact reduction (METHODS.md): for a simply-embedded directional cycle
  with N components, a union of local supports is a fixed point support of
  the whole graph if and only if an N × N linear system has a positive
  solution. Checked against brute-force fixed point enumeration on 200 random
  directional cycles with no mismatch.
- A random search over directional cycles with 3 to 5 components of up to 4
  nodes each, at eight parameter settings across the legal range, found no
  counterexample (about 55,000 nondegenerate directional cycles tested, about
  25,000 with a component carrying two or more fixed points; the paper's
  Proposition 1.7 already covers the rest).

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md): the reduction and the search.
- [check.py](check.py) and [check-output.json](check-output.json): the
  reduction check and a smaller rerun of the search, with recorded output.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
