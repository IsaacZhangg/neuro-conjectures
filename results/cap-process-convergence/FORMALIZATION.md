# Lean scope for the cap process

**Status: partial for the statement in CLAIM.md.**
Lean proves Theorem A in its finite form: for the cap process on any finite
set of neurons with a symmetric positive semidefinite weight matrix, the
energy never decreases, and with a positive definite matrix it increases
strictly at every step that changes the set, so every periodic orbit is a
fixed point. The continuum statements (Theorem A on R^d, Theorems B and C,
the torus proposition) stay in the written proof. This earns 🟡.

## Modules

- [CapEnergy](../../lean/NeuroConjectures/CapEnergy.lean): defines the
  bilinear form, indicator vectors, the energy and the cap relation, and
  proves the bathtub step, the energy identity, energy monotonicity and the
  absence of cycles.

## Main theorem

`NeuroConjectures.CapEnergy.cap_orbit_periodic_is_fixed`: for a symmetric
weight matrix K on a finite type with xᵀKx > 0 for every x ≠ 0, and any
sequence of sets A_t in which each A_{t+1} is a cap of A_t (any tie-breaking),
if A_{t+p} = A_t for some p ≥ 1 then A_{t+1} = A_t.

Also `cap_energy_mono` (positive semidefinite K: E(A) ≤ E(B) when B is a cap
of A) and `cap_energy_strict` (positive definite K: strict when A ≠ B).

## Differences from the source

- Reid and Vempala's continuous model lives on [0, 1] or R^d with a kernel;
  the Lean statement is the finite model, a cap on finitely many neurons
  (as in the assembly calculus on a finite graph, and as in the grid
  simulations of check.py). Positive definiteness is a hypothesis on the
  matrix; that a Gaussian kernel matrix at distinct points is positive
  definite is not formalized.

## What stays outside Lean

- Theorem A on R^d (measure theory and Fourier transform), Theorem B
  (moving planes), Theorem C (compactness and concentration compactness),
  the torus proposition and its quadratures: PROOF.md and check.py.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
