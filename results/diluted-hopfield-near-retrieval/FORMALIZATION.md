# Lean scope for majority dynamics

**Status: partial for the statement in CLAIM.md.**
Lean checks the deterministic facts about one synchronous majority step on
any finite simple graph: Lemma 1, monotonicity, oddness, and locality after
t steps (the first half of Lemma 5). The probabilistic statements
(Lemmas 2 to 4, Theorems A and C, Corollaries B and D, Proposition E) stay
in the written proof. This earns 🟡.

## Modules

- [MajorityDynamics](../../lean/NeuroConjectures/MajorityDynamics.lean):
  defines the counts of neighbours at +1 and −1 and the step map, and proves
  the lemmas below.

## Main theorems

- `degree_le_two_mul_minus_of_step_false`: if v is −1 after a step, then
  deg v ≤ 2·(number of neighbours of v at −1). This is Lemma 1.
- `step_mono`: if y ≤ y′ coordinatewise then step y ≤ step y′.
- `step_neg`: step(−y) = −step(y).
- `iterate_local`: if y and y′ agree at every vertex within extended
  distance t of v, then after t steps they agree at v.

## Differences from the source

- Values are `Bool`, with `true` for +1 and `false` for −1, and the step is
  written with counts rather than the sum of the field; the two are the same
  rule, including keeping the old value at a tie.
- Distance is mathlib's extended distance `SimpleGraph.edist`, which is ∞
  between components, so locality covers disconnected graphs directly.
- The oddness half of Lemma 5 for t steps follows from `step_neg` by
  induction and is not stated separately.

## What stays outside Lean

- The random graph G(n, d/n), the Chernoff, Bernstein and union bounds
  (Lemmas 2 to 4), Theorem A, and the variance computation of Theorem C.
- The existence of the period-2 limit (Goles–Olivos), which is cited.
