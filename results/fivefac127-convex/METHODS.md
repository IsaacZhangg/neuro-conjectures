# Methods

## How the realization was found

By hand. The code forces U_2, U_3, U_4 to form a sunflower: the only codeword
containing two of 2, 3, 4 is 2346, so their pairwise intersections all equal
their triple intersection. U_1 must meet all three petals (codewords 12, 13,
145) and miss the center. In the plane Jeffs' sunflower theorem forbids this,
so the search started in ℝ³, where three petals can point away from the center
and a thin slab can touch all three tips. PROOF.md gives the sets and the
argument.

## What check.py does

All arithmetic is exact (Python `fractions.Fraction`); no floating point is
used anywhere.

1. Computes the codeword of each witness point in PROOF.md, Step 3.
2. Checks the containments (a) to (g) of PROOF.md, Step 1, by exact
   Fourier–Motzkin elimination of mixed strict and non-strict linear systems.
3. Enumerates the 64 patterns allowed by (a) to (g) and checks they lie in C
   (PROOF.md, Step 2).
4. Full run only: decides every one of the 64 atoms directly. An atom for σ is
   nonempty exactly when, for some choice of one violated facet of each U_j with
   j ∉ σ, the system "inside every U_i with i ∈ σ, outside those facets" is
   feasible. This is a second, independent route to code(U) = C.
5. Codewords of random rational points (200,000 in the full run) are all in C.

As a negative control, moving U_1's upper face from s < −3/8 to s < 1/2 (so
that U_1 reaches the center) makes the checker report the extra codewords 146,
1456 and 12346, as it should.

## Lean

Module [FiveFac127](../../lean/NeuroConjectures/FiveFac127.lean) states the claim with Mathlib's
`EuclideanSpace ℝ (Fin 3)`, `IsOpen` and `Convex ℝ`, and proves it for the
same six sets. See README.md for what it covers.

## Deviations from plan

None.
