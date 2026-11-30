# Methods

## Model or data

The CTLN and the general threshold-linear network of PROOF.md. No data.

## Analysis plan

1. Novelty check (NOVELTY.md), committed before any proof work.
2. Numerical search for counterexamples on small graphs (random graphs on 4 to
   8 nodes with node 0 a proper source, including graphs whose other nodes form
   a directed 3-cycle, which often carry a limit cycle), several (δ, ε) pairs
   across the legal range, random initial conditions.
3. A proof by comparison of the source u = x_j with one out-neighbour
   w = x_i: the ratio ψ = w/u and the difference D = w - u. Every pointwise
   inequality the proof uses (Lemmas 2 and 4) depends only on the current
   state, so it can be tested at arbitrary states.
4. check.py integrates random networks with RK4 (dt = 0.02) and checks that
   the source activity falls below 1e-6, that total activity never drops below
   θ_j/(1 + δ) once reached (Lemma 1), and that Lemmas 2 and 4 hold at every
   sampled trajectory state and at random states with total activity at least
   θ_j/(1 + δ). It also runs random TLNs that meet the hypotheses of
   Theorem 2 but are not CTLNs.
5. Independent agent review of PROOF.md (REVIEW.md).

## Uncertainty

Not applicable to the proof. In check.py, inequalities are compared with an
absolute tolerance of 1e-9 (looser, 1e-6 relative, for the two ratio
inequalities, which divide by u²).

## Robustness checks

- Small ε makes decay slow: the proved Case 1 rate is δε/(ε + 2δ), about 1e-3
  for δ = 0.02 and ε near 1e-3. A first version of check.py stopped at
  t = 150, and four such networks still had source activity up to 0.73. Run
  longer, they all died (activity below 1e-300 by t = 1000). The run length
  was raised accordingly; this is the expected slow rate, not a
  counterexample.
- Graph families with limit cycles among the non-source nodes are included.

## Deviations from plan

- The Lean toolchain could not be downloaded from this session (the network
  proxy refused the download), so the Lean proof was written here and built
  only by the repository's Lean workflow on GitHub. It passed on 2026-11-30,
  axiom audit included, and the mark moved from ⬜ to ✅ (FORMALIZATION.md).
  The Lean proof follows the shorter argument of PROOF.md Remark 5, found
  while formalizing, rather than the two-case proof.
