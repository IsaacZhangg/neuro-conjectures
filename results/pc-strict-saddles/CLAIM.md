# Claim

## Statement tested

**Conjecture** (Innocenti, Achour, Singh & Buckley 2024, stated after their
Theorems 2 and 3): "Based on these results, we conjecture that all the saddles
of the equilibrated energy are strict."

Candidate list wording (docs/candidates.md, target 12): "For predictive coding
networks, every saddle point of the equilibrated energy (the energy after the
activities have relaxed) is strict, meaning its Hessian has at least one
negative eigenvalue."

## Reading used here

The source states and studies the conjecture for deep linear networks, where
the equilibrated energy has the closed form of their Theorem 1 (Eq. 5):

F*(θ) = (1/2N) Σ_i (y_i − W_{L:1} x_i)ᵀ S⁻¹ (y_i − W_{L:1} x_i),
S = I + Σ_{ℓ=2}^{L} W_{L:ℓ} W_{L:ℓ}ᵀ,

for any depth L ≥ 2, any widths and any data (X, Y). No condition on the data
is stated in the conjecture.

- A critical point is a θ with ∇F*(θ) = 0.
- A saddle is a critical point that is neither a local minimum nor a local
  maximum.
- A saddle is strict if the Hessian ∇²F*(θ) has a negative eigenvalue.

## Decision rule

- **Disproved** if there is an explicit network and data set with a saddle of
  F* whose Hessian is positive semidefinite, with the gradient, the Hessian and
  the saddle property checkable by hand and by code.
- **Proved** if there is a proof that every saddle is strict for all deep
  linear networks and all data.
- Proofs for restricted classes of data or architectures are reported as
  additional results, not as a proof of the conjecture.

## What was found

Disproved, with an exact description of where the conjecture holds:

- Non-strict saddles exist when inputs and targets are uncorrelated
  (Σxy = 0, Σxx ≻ 0, Σyy ≠ 0) and the last hidden layer is no wider than
  the input and every earlier hidden layer (PROOF.md, Theorems 3 and 4). The
  smallest example is a 1-1-1 network on two data points.
- The conjecture is true for generic noisy data (residual covariance
  Σ_res ≻ 0 and Σxy ≠ 0), for every architecture (Theorem 2).
- The conjecture is true for every data set when the last hidden layer is
  wider than the input or some earlier hidden layer (Corollary 6).
- Open: data with Σxy ≠ 0 and singular Σ_res (for example exactly realizable
  data) with a narrow last hidden layer, and nonlinear networks.
