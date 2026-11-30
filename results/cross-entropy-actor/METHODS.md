# Methods (plan)

1. Exact simulation: policy evaluation by a linear solve, greedy action by
   first argmax, the update at every state at once.
2. Counterexample search: random, near-tie and deterministic small MDPs
   with three or more actions, many seeds and initializations, plus an
   evolutionary search for long-lived non-optimal greedy actions; long runs
   of anything suspicious.
3. Proof attempt in parallel: actions greedy only finitely often lose all
   their probability; reduce to states where the greedy action keeps
   switching, and look for a Lyapunov function there.
4. Independent agent review of the final proof or counterexample.

## Deviations from plan

- No Lyapunov function was found or needed for the one-decision-state case:
  Theorem B uses that the greedy action there depends only on the scalar
  V^π(s), and a minimal-crossing argument over the actions greedy
  infinitely often.
- The general case was reduced to a static lemma (Theorem R), which is now
  the main target, together with a static screen for counterexamples.

## Numerical searches so far

- Random dense MDPs (1 to 3 states, 2 to 4 actions), near-tie rewards,
  deterministic transitions, θ₀ scales up to 20: about 10⁵ instances,
  2·10⁴ steps each. No failure.
- Evolutionary search maximizing late non-optimal greedy steps: it only
  found instances with exact or near ties in Q* (gap down to 7·10⁻⁵).
- One-decision-state family, 2·10⁴ instances with 3, 5 and 8 actions: the
  slowest cases were near-ties and all ended at a* by 2.63·10⁵ steps over
  5 seeds.
- Inverse searches for periodic orbits (labels fixed, rewards solved by
  linear programming, Farkas certificates for infeasibility): exhaustive
  for 2 states × 3 actions with periods 4 to 6, plus structured searches
  up to period 40 with 2 and 3 states. None was feasible.
- A one-step update with fixed greedy labels contracts the logits (its
  Jacobian is I − c(diag π − ππᵀ)), so a periodic greedy pattern with
  strict margins would give a locally stable cycle with an open basin; none
  was found.
- 2-state structure: Q depends on V only through V(0) − V(1), so the
  dynamics is a zero-sum game in one scalar; 940 filtered MDPs × 64 starts
  and 700 bilinear analogues all converged.
- Static screen for self-consistent support systems: none in 15,240
  systems over 400 MDPs with 2 states × 3 actions; 8 in one of 150 MDPs
  with 3 states × 3 actions (the example in self_consistent_example.json),
  where U_CE still converges.
- Hub family with 3 satellites (35,910 runs): 9 flagged, all converged in
  4·10⁵-step reruns.
