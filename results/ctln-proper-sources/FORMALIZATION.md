# Lean scope for proper sources dying in threshold-linear networks

**Status: complete for the statement in CLAIM.md.**
Lean proves that in every CTLN with legal parameters, on any finite directed
graph, the activity of a proper source tends to zero along every solution that
starts in the nonnegative orthant (Theorem 1 of PROOF.md). It also proves the
more general Theorem 2 for threshold-linear networks, with the weaker
hypothesis W_ij ≥ -1 + ε of Remark 3. This earns ✅.

## Modules

- [CTLNProperSources](../../lean/NeuroConjectures/CTLNProperSources.lean):
  defines solutions of a threshold-linear network and the CTLN weight matrix,
  proves two comparison lemmas for functions with one-sided derivatives on
  [0, ∞), the total-activity floor (Lemma 1), and the decay theorem by the
  single Lyapunov function of PROOF.md Remark 5.

## Main theorem

`NeuroConjectures.CTLNProperSources.ctln_proper_source_dies`: for a graph `G`
on `Fin n`, parameters δ > 0, θ > 0 and 0 < ε < δ/(1 + δ), a node `j` with no
incoming edge and at least one outgoing edge, and any solution `x` of the CTLN
with x(0) ≥ 0, `x t j → 0` as t → ∞.

The general form is `NeuroConjectures.CTLNProperSources.tln_decay`
(Theorem 2 of PROOF.md, with W_ij ≥ -1 + ε in place of W_ij = -1 + ε).

## Differences from the source

- Solutions are taken as given: the theorem applies to every function
  x : ℝ → ℝⁿ that has the TLN right-hand side as its derivative within
  [0, ∞) at every t ≥ 0 (`IsSolution`). Existence and uniqueness of that
  solution (standard, since the right-hand side is globally Lipschitz) are not
  formalized.
- The graph is any decidable relation `G` on `Fin n`; self-loops are ignored
  because the diagonal of `ctlnW` is 0. Curto and Morrison use simple graphs,
  so this is a mild generalization.
- The Lean proof follows the shorter argument of PROOF.md Remark 5, which
  gives convergence to zero but not the exponential rate of Case 1 or the
  explicit C/(1 + t) bound. Those rate statements in Theorem 2 stay in the
  written proof only.

## What stays outside Lean

- The rate statements of Theorem 2 (exponential decay in Case 1 and the
  C/(1 + t) bound), proved in [PROOF.md](PROOF.md).
- The numerical survey in [check.py](check.py), which the proof does not
  depend on.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
