# Claim

## Statement tested

**Open question (Curto and Morrison 2023, Open Question 13).** In a
combinatorial threshold-linear network (CTLN) with parameters in the legal
range, let j be a proper source of the graph: a node with no incoming edges and
at least one outgoing edge. Then the activity x_j(t) tends to zero as time goes
to infinity, for every initial condition.

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 20.)

**Statement proved here.** Theorem 1 of [PROOF.md](PROOF.md): exactly the
statement above, for every simple directed graph, every legal parameter triple
(δ > 0, θ > 0, 0 < ε < δ/(1 + δ)) and every initial condition in the
nonnegative orthant. Theorem 2 of PROOF.md is a more general statement about
threshold-linear networks that implies it.

## Where it comes from

C. Curto and K. Morrison, "Graph rules for recurrent neural network dynamics",
Notices of the AMS 70(4), 2023; extended version arXiv:2301.12638, Section 7.1,
Open Question 13: "In numerical experiments, we have observed that proper
sources of CTLNs always seem to 'die' ... Can we prove this? Some progress on
this question was made in [Lie22], but the general conjecture remains open."

## Operational definitions

- CTLN: dx_i/dt = -x_i + [Σ_j W_ij x_j + θ]_+ with W_ii = 0,
  W_ij = -1 + ε if j → i and W_ij = -1 - δ otherwise.
- Legal range: δ > 0, θ > 0, 0 < ε < δ/(1 + δ).
- "Every initial condition": every x(0) with all entries ≥ 0 (the state space
  of the model; the orthant is forward invariant).
- "Tends to zero": lim_{t→∞} x_j(t) = 0.

## Decision rule

A theorem has no data to peek at, so the rule is about the argument.

- Proved if a complete written proof covers every graph, every legal parameter
  triple and every nonnegative initial condition, and passes an independent
  review with no unresolved gap.
- Disproved if an explicit CTLN and initial condition are exhibited in which
  the source provably stays bounded away from zero.
- Otherwise Partial, with the special cases covered stated.

The numerical checks in check.py are sanity checks only and do not count
toward the decision.
