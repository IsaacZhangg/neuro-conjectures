# Cap process convergence in two or more dimensions (work in progress)

Reid and Vempala (2022) proved that the continuous cap process of the
assembly calculus converges to a single interval in one dimension and left
two or more dimensions open. This folder holds work in progress on d ≥ 2;
nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): the question is still open.
- Proof work under way (not yet written up here): an energy that never
  decreases along the process for positive definite kernels, which rules out
  cycles; a moving-planes argument that every fixed point is a closed ball for
  strictly decreasing radial kernels; and convergence from starts whose energy
  is close to the ball's.
- Numerics on a 2D grid with a Gaussian kernel (METHODS.md): from dust, two
  unequal disks, an annulus, a rod, a crescent, a square, a cross and twelve
  scattered blobs, the energy never decreased and every orbit stopped at a
  near-disk.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the question and the reading used here.
- [METHODS.md](METHODS.md): the numerics so far.
- [check.py](check.py) and [check-output.json](check-output.json): the 2D
  simulations, with recorded output.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
