# Sources

Checked 2026-11-30.

## Primary

- P. Baldi and R. Vershynin. Polynomial threshold functions, hyperplane
  arrangements, and random tensors. SIAM J. Math. Data Sci. 1(4) (2019);
  arXiv:1803.10868. Conjecture 8.2, Eq. (8.1).

## Related work

- M. Anthony (2026), arXiv:2610.34378. Theorem A (log-scale count for fixed
  degree) and Section 6 (the ratio question left open).
- Xie (2026), arXiv:2609.29756v2. Sharp count for linear threshold functions.
- T. M. Cover. Geometrical and statistical properties of systems of linear
  inequalities with applications in pattern recognition. IEEE Trans.
  Electronic Computers EC-14 (1965) 326–334. The general-position count.
- T. Zaslavsky. Facing up to arrangements: face-count formulas for
  partitions of space by hyperplanes. Mem. Amer. Math. Soc. 154 (1975).
- Yu. A. Zuev. Asymptotics of the logarithm of the number of threshold
  functions of the algebra of logic. Soviet Math. Dokl. 39 (1989) 512–513.

## Tools used in the proof

- R. P. Stanley. An introduction to hyperplane arrangements. In Geometric
  Combinatorics, IAS/Park City Math. Ser. 13, AMS (2007), Theorems 2.5
  (Zaslavsky) and 4.12 (Whitney's broken circuit theorem).
- The local LYM inequality for shadows; in Mathlib as
  `Finset.local_lubell_yamamoto_meshalkin_inequality_mul`.
- J. Kahn, J. Komlós and E. Szemerédi. On the probability that a random ±1
  matrix is singular. J. Amer. Math. Soc. 8 (1995) 223–240; K. Tikhomirov.
  Singularity of random Bernoulli matrices. Ann. of Math. 191 (2020)
  593–634. Singularity bounds for independent entries, cited in PROOF.md,
  Section 5, as the kind of estimate that is missing here.
