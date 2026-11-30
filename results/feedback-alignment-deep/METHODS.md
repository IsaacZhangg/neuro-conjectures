# Methods

Work in progress.

## Plan

1. A written proof in the NTK parametrization: gradient flow on squared loss
   where the hidden-layer updates use fixed random feedback matrices B_l in
   place of W_l^T, for ReLU networks with L ≥ 2 hidden layers and width m.
2. A numerical check of the proof's predictions on small data sets, widths
   256 to 4096, run on CPU in the cloud container.
3. A Lean formalization of one or more core lemmas.

## Model or data

Fully connected ReLU networks, unit-norm inputs, Gaussian initialization. No
data.
