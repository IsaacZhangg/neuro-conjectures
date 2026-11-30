# Stable memories in symmetric threshold-linear networks (work in progress)

How many stable activity patterns can one symmetric threshold-linear network
store? Curto and Morrison proved at most C(n, ⌊n/2⌋) and noted the bound may
not be tight. This folder holds work in progress on the exact maximum M(n);
nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): M(n) is the maximum number of
  ESSs of a zero-diagonal partnership game; values are known only for n ≤ 5
  (n = 5 not fully rigorously), and no upper bound below Sperner is known in
  general.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md): plan.
- [check.py](check.py): numerical checks (placeholder for now).
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
