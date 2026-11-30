# Feedback alignment in wide deep ReLU networks (work in progress)

Lillicrap et al. (2016) showed that training with fixed random feedback
weights (feedback alignment) works in practice. A proof that it drives
squared training loss to zero exists for deep linear networks and for
two-layer networks, but not for ReLU networks with three or more layers.
This folder holds work in progress on that case; nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): open as a rigorous finite-width
  theorem for deep ReLU networks.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md): the plan.
- [check.py](check.py) and [check-output.json](check-output.json): a first
  smoke test, with recorded output.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
