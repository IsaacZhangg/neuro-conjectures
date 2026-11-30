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
