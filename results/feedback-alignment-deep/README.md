# Feedback alignment in wide deep ReLU networks: zero training loss in the NTK regime, through the readout alone

Lillicrap et al. (2016) showed that training with fixed random feedback
weights (feedback alignment, FA) works in practice, but there was no proof
that it drives the training loss to zero for ReLU networks with three or more
layers. We prove that it does for wide networks in the neural tangent kernel
(NTK) parametrization, at a width polynomial in the data constants for each
fixed depth. The proof also shows why: the readout layer alone does the
fitting, and the hidden-layer FA updates do almost nothing. With the readout
frozen, FA leaves the loss essentially unchanged for a time that grows with
the width, while backpropagation is known to train. Whether frozen-readout
FA ever reaches zero loss, and other parametrizations, stay open.

Status: Partial
Kind: Theorem
Verification: 🟡 Partially Lean-verified: the error-decay and frozen-readout inequalities and the sign-flip counting step are proved in Lean, for smooth trajectories; the random-matrix lemmas have a written proof and a numerical check with recorded output. Agent review only.

## Result

Setting: L ≥ 1 hidden ReLU layers of width m, NTK parametrization, forward
and feedback weights i.i.d. Gaussian, n unit-norm inputs, FA gradient flow on
squared loss. λ is the least eigenvalue of the depth-L NNGP kernel K^(L), and
λ₀ the least over shallower layers; both are positive when d ≥ 3 and no two
inputs are parallel.

**Theorem A (convergence).** For m ≥ C^L n¹¹ Λ⁴ λ₀⁻³ λ⁻⁸, with
Λ = log(100mn²L/δ), with probability at least 1 − δ, every FA trajectory is
defined for all time and ℓ(t) ≤ e^(−λt) ℓ(0). The training error stays within
O(m^(−1/6)) of readout-only kernel regression ė = −K^(L) e, not of the NTK
flow that backpropagation follows.

**Theorem B (the hidden layers alone do nothing for a long time).** With the
readout frozen, for m ≥ C^L n¹¹ Λ⁴ T⁸ λ₀⁻³ γ⁻⁶, the error moves by at most
γ/2 times its initial size on [0, T], so the loss stays between (1 − γ) and
(1 + γ)² times its initial value. The quiet time grows like m^(1/8).

So "as backpropagation does in the same regime" holds with a trained readout
and is open with a frozen one. Not covered: mean-field and μP
parametrizations, standard parametrization, finite-step gradient descent,
narrow networks, feedback correlated with the forward weights. The width is
exponential in depth through C^L.

## Evidence

- [PROOF.md](PROOF.md): the written proof, Lemmas 1 to 7 and Theorems A and B.
- [check.py](check.py) and [check-output.json](check-output.json): 3 hidden
  layers, widths 256 to 4096, four initializations each. From width 256 to
  4096 the median largest ‖H‖ (the hidden-layer FA kernel) falls from 0.96 to
  0.15, and the median distance between FA and readout-only training from
  0.071 to 0.028, while backpropagation stays about 0.5 away. FA reaches loss
  ratio below 10⁻³ in every run. With the readout frozen, every run obeys the
  proof's bound |log ℓ(T)/ℓ(0)| ≤ 2T max‖H‖, and backpropagation reaches loss
  ratio below 10⁻² in every run.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module
  [FeedbackAlignment](../../lean/NeuroConjectures/FeedbackAlignment.lean)
  proves and what stays outside Lean.
- [REVIEW.md](REVIEW.md): independent agent review and the fixes made.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement tested and the statement proved.
- [METHODS.md](METHODS.md): how the proof, numerics and Lean were done.
- [SOURCES.md](SOURCES.md): references.
