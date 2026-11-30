# Methods

## Proof

A written proof (PROOF.md) in the NTK parametrization: gradient flow on
squared loss, where the hidden-layer updates use fixed random feedback
matrices B_l in place of W_lᵀ and a fixed random vector b in place of the
readout v, for ReLU networks with L hidden layers of width m. The flow is
a differential inclusion at the ReLU kinks. The proof writes the training
error equation as ė = −(G + H)e (Lemma 1), bounds the initialization by
Gaussian concentration (Lemmas 2 and 3), controls the network in a ball of
radius R around initialization (Lemmas 4 to 6, including a count of ReLU sign
flips), bounds the hidden-layer FA kernel H (Lemma 7), and closes with a
bootstrap (Theorem A) and a short-time argument with the readout frozen
(Theorem B). Positive definiteness of the NNGP kernels (Proposition 0) uses
Chen, Menegatto and Sun (2003).

## Numerical check

check.py, run on CPU in the cloud container (about 15 minutes for the full
run; Colab was not needed).

- **Model.** L = 3 hidden ReLU layers (four weight layers), NTK
  parametrization, σ(z) = √2 max(z, 0), all forward and feedback weights
  i.i.d. N(0, 1). One data set: n = 12 random unit inputs in ℝ¹⁶, labels
  uniform in [−1, 1] (λ_min of the NNGP kernels about 0.18).
- **Training.** Gradient descent with step 0.1 up to time 60 for full
  training, and step 0.05 up to time 2 for frozen-readout training, as a
  discretization of the gradient flow in the proof.
- **Runs.** Widths 256, 512, 1024, 2048 and 4096, four initializations
  each. From each initialization: readout-only training (the hidden layers
  fixed), FA with all layers, backpropagation with all layers, FA with the
  readout frozen, and backpropagation with the readout frozen.
- **Measured.** Loss ratios; ‖H(t)‖ along the FA runs (every 10 steps for
  full FA, every step for frozen-readout FA); the largest distance between
  the FA (or backpropagation) error path and the readout-only error path
  from the same initialization, relative to ‖e(0)‖.
- **Pass criteria.** Listed in the docstring of check.py and recorded in
  check-output.json. The main ones: FA reaches loss ratio below 10⁻³ in every
  run; the FA distance to readout-only training falls by at least half from
  width 256 to 4096 while backpropagation stays at least four times farther;
  the median of max ‖H‖ falls by at least half, both along full and frozen
  FA; in every frozen-readout FA run that does not diverge,
  |log ℓ(T)/ℓ(0)| ≤ 1.25 · 2T max‖H‖ (the bound of Theorem B's proof, with
  slack for the finite step); no frozen-readout FA run diverges at width
  1024 or more; backpropagation with a frozen readout reaches loss ratio
  below 10⁻² in every run.

`python check.py --quick` is a smoke test (two widths, one initialization,
shorter horizon) that checks only that the runs are finite and that FA
lowers the loss. It prints its result and does not overwrite check-output.json.

## Lean

lean/NeuroConjectures/FeedbackAlignment.lean, built by the repository's CI
(scripts/verify_lean.sh): the perturbation bound for coercive operators,
exponential upper and lower bounds on ‖e(t)‖², the error-decay inequality of
Theorem A's bootstrap, the frozen-readout inequality of Theorem B, and the
sign-flip lemmas of Lemma 5. Scope in FORMALIZATION.md.

## Literature

NOVELTY.md and SOURCES.md. Web search used Firecrawl (Exa was unreachable).
