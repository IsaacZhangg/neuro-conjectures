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

None yet.
