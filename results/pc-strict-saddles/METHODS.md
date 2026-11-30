# Methods

## Model

Deep linear networks with the equilibrated predictive coding energy in closed
form (Innocenti et al. 2024, Eq. 5), any depth L ≥ 2 and widths. check.py
also computes the energy directly, by minimising the predictive coding energy
over the hidden activities with an exact least-squares solve, and checks it
against the closed form.

## How the results were found

1. **Numerical search (exploratory).** For several architectures and data
   types (noisy regression data, exactly realizable data, uncorrelated data),
   critical points of F* were found by minimising ‖∇F*‖² with
   Levenberg–Marquardt from many random and sparse starting points (jax for
   exact gradients and Hessians in float64, scipy least_squares). A point was
   kept if ‖∇F*‖ < 1e−9 and ‖θ‖ < 50; points running off to infinity reflect
   the infimum at infinity (PROOF.md, Theorem 2(c)) and were discarded. Each
   kept point was classified by the smallest Hessian eigenvalue.
2. **Observation.** Noisy data gave only critical points with W_L = 0, all
   strict. Uncorrelated data gave critical points with a positive
   semidefinite Hessian that were not minima. Realizable data gave only strict
   saddles and global minima.
3. **Proofs.** The observations led to Lemma 1 (a rescaling identity that
   holds at every critical point) and to Theorems 2 to 4, Proposition 5 and
   Corollary 6 in PROOF.md. The numerics are not used in any proof.

## What check.py checks

- The closed form equals the activity-minimised energy (random networks).
- Theorem 3: the 1-1-1 counterexample. Gradient and Hessian are zero at
  (1, 0), the third derivative is 2, and points above and below exist nearby.
- Theorem 4: the construction for several depths and widths. Gradient zero,
  Hessian positive semidefinite, and the two-parameter path gives values
  above and below.
- Theorem 2: on noisy data, every numerically found critical point has
  W_L = 0 and a negative Hessian eigenvalue.
- Lemma 1 on realizable data, and that no non-strict saddle was found there.
- Proposition 5: the second-derivative formula against automatic
  differentiation.

Fixed seed 20261129. `python check.py --quick` runs a smaller version.

## Deviations from plan

None. The plan in NOVELTY.md was to find a proof or an explicit non-strict
saddle; both kinds of result were found for different cases.
