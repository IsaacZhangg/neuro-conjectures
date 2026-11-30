# Diagonal Lyapunov stability with unequal leak rates (work in progress)

Betteti, Retnaraj, Davydov, Cortés and Bullo conjectured (Conjecture 1 of
arXiv:2512.05252, restated in arXiv:2604.16710) that a linear-threshold
network ẋ = −Dx + clip₀¹(Wx + u) whose matrix W − D is Lyapunov diagonally
stable has, for every input, a globally asymptotically stable equilibrium,
even when the leak rates in D differ. This folder holds work in progress;
nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement and decision rule.
- [METHODS.md](METHODS.md), [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
- [check.py](check.py): placeholder until there is something to check.
