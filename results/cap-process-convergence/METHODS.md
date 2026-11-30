# Methods

## Numerics so far

check.py discretizes R^2 on an N × N grid of cells (half-width L, cell side
h = 2L/N), with zero padding so the convolution is not periodic. The kernel
is the Gaussian g(x) = exp(−|x|²/(2σ²)) with σ = 1, and the cap keeps the
K cells with the largest values of g * 1_A, where K cells make a disk of
radius 3. Each start is first capped once to bring it to K cells, then the
process runs until a step changes nothing (at most 400 steps).

Starts: dust (random cells under a Gaussian envelope), two unequal disks, a
thin annulus of radius 6, a 18 × 3.2 rod, a crescent, a square, a cross and
twelve randomly placed small disks.

For each orbit the script records whether the energy E(A) = <1_A, g * 1_A>
ever decreased (it never did) and the final disk deficit
|A Δ D| / |A|, with D the disk of the same area at the centroid of A.
Quick mode uses N = 256, L = 12; full mode N = 512, L = 20.

## Grid effects

The discrete process can stall at sets that are not disks, because a grid
cap has many more fixed points than the continuum one. On a coarse grid
(N = 256, L = 20, h ≈ 0.16) the thin annulus stalled as an annulus; at the
finer grids above it shrinks to a disk. Two equal disks placed 14σ apart also
stall, because their interaction (about exp(−49)) is below the resolution of
the cap. These stalls say nothing about the continuum process; the planned
write-up treats the far-apart pair separately, as the case the proof has not
yet excluded.
