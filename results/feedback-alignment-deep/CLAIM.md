# Claim

## Statement tested

"Feedback alignment with fixed random feedback weights drives training loss
to zero for wide deep ReLU networks (three or more layers) under squared
loss, as backpropagation does in the same regime."

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 10.)

## Statement proved here

Partial answer (PROOF.md). Setting: L ≥ 1 hidden ReLU layers of width m in
the NTK parametrization, all forward weights and the fixed feedback weights
i.i.d. Gaussian, n unit-norm inputs, feedback-alignment gradient flow (a
differential inclusion at the ReLU kinks) on squared loss, readout updated by
its true gradient.

- **Theorem A (yes, in this regime).** If λ = λ_min(K^(L)) > 0 and
  λ₀ = min over l ≤ L − 1 of λ_min(K^(l)) > 0 (true when d ≥ 3 and no two
  inputs are parallel, Proposition 0), then for
  m ≥ C^L n¹¹ Λ⁴ λ₀^(−3) λ^(−8), Λ = log(100mn²L/δ), with probability at
  least 1 − δ every maximal FA trajectory is defined for all t ≥ 0 and
  ℓ(t) ≤ e^(−λt) ℓ(0). So the training loss goes to zero, as for
  backpropagation in the same regime. The mechanism differs: the error
  follows readout-only kernel regression ė = −K^(L) e up to O(m^(−1/6)), and
  the hidden-layer FA updates contribute only a vanishing perturbation.
- **Theorem B (the hidden layers alone do nothing for a long time).** With
  the readout frozen, for m ≥ C^L n¹¹ Λ⁴ T⁸ λ₀^(−3) γ^(−6), with
  probability at least 1 − δ, ‖e(t) − e(0)‖ ≤ (γ/2)‖e(0)‖ on [0, T], so
  (1 − γ) ℓ(0) ≤ ℓ(t) ≤ (1 + γ)² ℓ(0). Backpropagation with a frozen readout
  is known to reach zero loss in wide networks (cited, under somewhat
  different hypotheses).

Why partial: the claim says "as backpropagation does in the same regime".
That holds for the NTK parametrization with a trained readout (Theorem A).
In the frozen-readout regime of the deep-ReLU backpropagation result that is
usually cited (Allen-Zhu, Li and Song 2019), Theorem B shows FA makes no
progress up to times of order m^(1/8), but whether it ever reaches zero loss
at fixed width is open. The mean-field and μP parametrizations, standard
parametrization, finite-step gradient descent, narrow networks and feedback
correlated with the forward weights are not covered. The width condition is
exponential in the depth L through C^L.

## Where it comes from

T. P. Lillicrap, D. Cownden, D. B. Tweed and C. J. Akerman, "Random synaptic
feedback weights support error backpropagation for deep learning", Nature
Communications 7 (2016) 13276. The open status is from docs/candidates.md,
target 10, and [NOVELTY.md](NOVELTY.md).
