# Spherical exponential memory: is the one-step angle the eventual basin boundary? (work in progress)

Lucibello and Mézard computed the cosine φ above which a spherical pattern
in an exponential-capacity dense associative memory is recovered in one
softmax step, and conjectured that this one-step boundary is the true size
of its basin. This folder holds work on target 33: does a typical start at
cosine u eventually reach the pattern when u > φ, and fail forever when
u < φ? Nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md), [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
- [check.py](check.py): placeholder; prints φ for a few parameters.
