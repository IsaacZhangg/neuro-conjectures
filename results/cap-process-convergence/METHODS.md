# Methods

## Numerics so far

check.py discretizes R^2 on an N × N grid of cells (half-width L, cell side
h = 2L/N), with zero padding so the convolution is not periodic. The kernel
is the Gaussian g(x) = exp(−|x|²/(2σ²)) with σ = 1, and the cap keeps the
K cells with the largest values of g * 1_A, where K cells make a disk of
radius 3. Each start is first capped once to bring it to K cells, then the
process runs until a step changes nothing (at most 400 steps).

Starts: dust (random cells under a Gaussian envelope), two unequal disks, a
thin annulus of radius 6 whose hole is off centre by (0.25, 0.1) (width 0.48
to 1.02), a 18 × 3.2 rod, a crescent, a square, a cross and
twelve randomly placed small disks.

For each orbit the script records whether the energy E(A) = <1_A, g * 1_A>
ever decreased (it never did) and the final disk deficit
|A Δ D| / |A|, with D the disk of the same area at the centroid of A.
Quick mode uses N = 256, L = 12; full mode N = 512, L = 20.

Ties. On symmetric starts many cells have exactly the same field value (the
exactly round ring has eightfold ties at the cut). Before 2026-11-30 the
script used that round ring as its annulus and let numpy's argpartition choose
among tied cells, so FFT rounding of about 1e-16, which differs between CPUs,
decided the orbit: the ring reached a disk on some machines and stopped as two
far-apart disks (deficit 1.77) on GitHub's runners. Two changes fix this. The
field is rounded to 1e-9 of its maximum and ties are broken by the lower flat
cell index, so every machine runs the same orbit. And the gated annulus now
has its hole slightly off centre, which removes the exact ties, so its orbit
is the same under nine different tie-break orders and under relative noise of
3e-15 injected into every convolution, in both modes; the other seven starts
are likewise unaffected by the order. Cells within 1e-9 of each other count as
tied, so the energy check allows a relative drop of 1e-9, as it did before.

## Torus quadratures

For PROOF.md Section 6, check.py computes on R²/Z² with the periodized
Gaussian of σ = 0.05 the energy of the band of width 1/2 (a one-dimensional
integral against the triangle function, summed over images |k| ≤ 3) and of a
disk of area 1/2 (the lens area of two overlapping disks against the Gaussian,
summed over images |k_x|, |k_y| ≤ 2), with scipy's adaptive quadrature at
tolerances 1e-10 to 1e-13. The values agree to about 15 digits with an
independent 30-digit mpmath computation done while drafting:
E(band) = 0.0072273245653, E(disk) = 0.0070701320778. Images farther out
contribute below exp(−200).

## Mexican-hat run

With g(r) = exp(−r²/2) − 0.6 exp(−r²/8) (neither radially decreasing nor
positive definite) the disk start breaks up and stops at nine pieces. This is
an observation recorded to show that the hypotheses of Theorems B and C
matter; it is not a claim.

## Grid effects

The discrete process can stall at sets that are not disks, because a grid
cap has many more fixed points than the continuum one. On a coarse grid
(N = 256, L = 20, h ≈ 0.16) the round ring stalled as an annulus; at the finer
grids above it no longer does. Two equal disks placed 14σ apart also
stall, because their interaction (about exp(−49)) is below the resolution of
the cap. How the exactly round ring breaks depends on the tie-break order alone:
check.py runs it under nine fixed orders and records the outcome without
gating on it (check-output.json, `symmetric_ring_tie_breaks`). Some orders
reach a disk; others split the ring into two equal disks about 12σ apart,
which then stall for the same reason. These stalls say nothing about
the continuum process; the planned
write-up treats the far-apart pair separately, as the case the proof has not
yet excluded.
