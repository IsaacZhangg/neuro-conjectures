# How many dichotomies a quadratic threshold neuron realizes (work in progress)

Baldi and Vershynin conjectured (Conjecture 8.2 of arXiv:1803.10868) that
the number Tₙ of Boolean functions on {−1,+1}ⁿ computed by the sign of a
degree-two multilinear polynomial is asymptotic to the general-position
count Qₙ, not only on a logarithmic scale. This folder holds work in progress
on the degree-two case; nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): the ratio limit is still open at
  degree two.
- Exact small values: T₃ = Q₃ = 254 and T₄ = 57,574 against Q₄ = 61,654
  (ratio 0.934). T₄ was computed two ways, by Zaslavsky's formula over all
  2¹⁶ subsets and by a linear program for each of the 2¹⁶ dichotomies.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md): how the counts are computed.
- [check.py](check.py) and [check-output.json](check-output.json): exact
  T₃ and T₄, with recorded output.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
