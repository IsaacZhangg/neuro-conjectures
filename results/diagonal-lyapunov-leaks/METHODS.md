# Methods

## Plan as carried out

1. Novelty check (NOVELTY.md), committed before any work.
2. Counterexample search. A counterexample would need an equilibrium on one
   neuron's threshold whose two linear modes (both Hurwitz) glue into an
   unstable cone system, as in results/total-hurwitz-ges. We parametrized
   all Lyapunov diagonally stable matrices as A = P⁻¹(K − M) (K skew, M ≻ 0),
   set W = A + D with random positive D, and maximized the exact per-turn
   growth of the return map on the switching plane (eigendecomposition and
   bisection for the return time) by random restarts and Nelder–Mead, for
   n = 3 (16 seeds × 60 starts). No positive growth was found. This search
   was exploratory and its code is not part of the result.
3. Proof. Rewriting the flow as ẋ = v with v the projection of g = (W − D)x + u
   onto the interval [−y, 1 − y] (y = Dx) suggested Fukushima's regularized
   gap function as a Lyapunov function. Its derivative splits into the LDS
   quadratic form and a leak term of fixed sign (PROOF.md).
4. check.py tests every lemma at 20,000 random points of 400 random networks
   (n = 2 to 6, leak rates spread over a factor e^{±1.5} each, large skew
   parts), checks formula (1) against a central finite difference, and runs
   480 high-accuracy LSODA simulations (rtol 1e-10) from corners and random
   points, checking that V never increases and all runs of one network end at
   the same zero of f. Output is in check-output.json.
5. Lean formalization of the pointwise and algebraic core (FORMALIZATION.md).
6. Independent agent review (REVIEW.md).

## Uncertainty

Not applicable to the proof. In check.py the inequalities are compared with
tolerance 1e-12 (absolute), the finite-difference comparison with 1e-4
(relative), and V along simulations with 1e-8, which is above the integrator
error.

## Deviations from plan

The planned separate treatment of n = 2 and of Dale networks was dropped
because the general proof covers both.
