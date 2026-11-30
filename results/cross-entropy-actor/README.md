# Cross-entropy actor with an exact critic (work in progress)

Laroche and Tachet des Combes (AISTATS 2022) conjecture that the plain
cross-entropy actor update, which pushes each state's logits toward the
action the exact critic currently rates best, always reaches the optimal
policy value, even though one step can lower the value. This folder holds
work in progress; nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Progress so far

- Novelty check ([NOVELTY.md](NOVELTY.md)): open; with two actions per state
  the update coincides with their proved modified update, so a counterexample
  needs three or more actions.
- Proved so far ([PROOF.md](PROOF.md)): the greedy action never loses
  probability, an action that is greedy only finitely often vanishes, a
  neighbourhood of the optimal policy traps the dynamics, and every acyclic
  MDP converges whatever the number of actions.
- New: every MDP with a single decision state converges, whatever the number
  of actions there (Theorem B). If Q^π converges at all, its limit is Q*
  (Proposition C). The whole conjecture reduces to a static lemma about
  which actions can be greedy for policies supported on them (Theorem R).
  That lemma holds with one decision state but fails in general: a 3-state
  example ([self_consistent_example.json](self_consistent_example.json))
  satisfies the static condition, yet U_CE still converges there.
- Numerics: no counterexample in searches over random, near-tie,
  deterministic and evolved MDPs; the slowest cases were near-ties in Q*.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [PROOF.md](PROOF.md): proofs so far.
- [METHODS.md](METHODS.md): plan.
- [check.py](check.py): numerical checks, several seeds (random MDPs, and Theorem B's reduction and inequalities).
- [self_consistent_example.json](self_consistent_example.json): the 3-state example above.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
