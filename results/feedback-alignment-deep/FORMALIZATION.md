# Lean scope for feedback alignment in wide deep ReLU networks

**Status: partial for the statement in CLAIM.md.**
Lean checks the deterministic steps that turn the random-matrix bounds of
PROOF.md into the conclusions of Theorems A and B: the convergence step of
the bootstrap for Theorem A (exponential decay of the error under
ė = −(G + H)e with G coercive and H small), the core of Theorem B (with the
readout frozen, ė = −He with H small keeps the loss near its initial value),
and the counting step of Lemma 5 (few ReLU sign flips). The random-matrix
lemmas, the network model and the width condition stay in the written
proof. This earns 🟡.

## Modules

- [FeedbackAlignment](../../lean/NeuroConjectures/FeedbackAlignment.lean):
  proves the perturbation bound for coercive operators, exponential upper
  and lower bounds for ‖e(t)‖² under one-sided bounds on ⟪e, ė⟫, the
  error-decay and frozen-readout inequalities, and the sign-flip lemmas.

## Main theorems

- `NeuroConjectures.FeedbackAlignment.error_decay`: in any real inner
  product space, if e is differentiable on [0, ∞) with
  ė(t) = −(G(t) + H(t)) e(t), every G(t) satisfies ⟪x, G(t)x⟫ ≥ λ‖x‖² and
  every ‖H(t)‖ ≤ ε, then ‖e(t)‖² ≤ exp(−2(λ − ε)t) ‖e(0)‖². PROOF.md
  applies this with λ replaced by 3λ/4 (the bound on λ_min(G(t))) and ε by
  λ/8 (section 6, bootstrap), which gives
  ℓ(t) ≤ e^(−5λt/4) ℓ(0) ≤ e^(−λt) ℓ(0).
- `frozen_error_lower` and `frozen_loss_lower`: if ė(t) = −H(t) e(t) and
  every ‖H(t)‖ ≤ ε, then ‖e(t)‖² ≥ exp(−2εt) ‖e(0)‖² ≥ (1 − 2εt) ‖e(0)‖²
  (section 7).
- `no_flip` and `flip_count`: if |d| < |h| then h + d is nonzero with the
  sign of h, so the ReLU pattern can change only at units with
  |h_k| ≤ |d_k|; for every τ > 0 these number at most
  #{k : |h_k| ≤ τ} + Σ d_k² / τ² (Lemma 5).

Also `coercive_add` (⟪x, (G + H)x⟫ ≥ (λ − ε)‖x‖²) and the general
`norm_sq_decay` and `norm_sq_lower`.

## Differences from the source

- PROOF.md works with absolutely continuous solutions of a differential
  inclusion, since ReLU is not differentiable at 0, and uses the
  differential inequality for almost every t. The Lean statements assume e
  is differentiable at every t ≥ 0, so as stated they do not apply to the
  non-smooth FA trajectories themselves; they check the inequality chain
  for smooth trajectories. The step from "almost every t" to the conclusion
  (an absolutely continuous function with nonpositive derivative almost
  everywhere is nonincreasing) is not formalized.
- G and H are arbitrary time-dependent continuous linear maps with the
  stated bounds; that the network's G(t) and H(t) satisfy these bounds at
  the stated width (Lemmas 2 to 7) is not formalized.

## What stays outside Lean

- The network model, Lemma 1 (the error equation), the concentration and
  perturbation Lemmas 2 to 7, the probability part of Lemma 5, the
  continuation argument, part 3 of Theorem A (Duhamel's formula) and the
  positive definiteness of the NNGP kernels (Proposition 0): PROOF.md and
  check.py.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
