# Claim

## Statement tested

**Conjecture (Nozari and Cortés, Conjecture IV.10, sufficiency direction).**
Wording as in [docs/candidates.md](../../docs/candidates.md), target 37:

> If every nonempty principal submatrix of −I+W is Hurwitz (all eigenvalues
> have negative real part), then for each d there is a unique equilibrium x*
> and constants C≥1, α>0 such that ‖x(t)−x*‖≤C exp(−αt)‖x(0)−x*‖ for every
> admissible x(0) and t≥0. The constants need not be uniform over d.

The setting is the linear-threshold network τẋ = −x + [Wx + d]₀ᵐ, with all
caps m finite or all m = ∞ (ReLU), states starting in 0 ≤ x ≤ m, under
Assumption 1: det W ≠ 0 and det(I − ΣW) ≠ 0 for every binary diagonal Σ.

**Statement proved here (Theorem 1 of [PROOF.md](PROOF.md)): the conjecture is
false.** For

    W = [[ 9/10, −2,   1/10],
         [ 2,     9/10, −5 ],
         [ −10,   5,    −3 ]],      d = (51/50, −7/20, −1/2),

every nonempty principal submatrix of −I+W is Hurwitz, Assumption 1 holds, and
the network has exactly one equilibrium x* = (1/5, 1/2, 0), both for ReLU and
for caps m = (1, 1, 1). But x* is not Lyapunov stable: for every ε ∈ (0, 1/40]
there is an admissible x(0) with ‖x(0) − x*‖∞ = 2ε whose trajectory reaches
‖x(t) − x*‖∞ = 1/20. So no C, α exist, for any τ > 0.

## Where it comes from

E. Nozari and J. Cortés, "Hierarchical selective recruitment in
linear-threshold brain networks, Part I: Single-layer dynamics and selective
inhibition", arXiv:1809.01674, IEEE Transactions on Automatic Control 66(3),
2021. Conjecture IV.10: "Consider the dynamics (4) and assume W satisfies
Assumption 1. The network has a unique GES equilibrium for all d ∈ ℝⁿ if and
only if −I+W ∈ H." Here H is the set of totally Hurwitz matrices. Only the
"if" direction is tested; the "only if" direction is proved in the paper.

## Operational definitions

- Totally Hurwitz: each of the 7 principal submatrices of −I+W passes the
  Routh–Hurwitz test, in exact rational arithmetic.
- Assumption 1: the 8 determinants det(I − ΣW) and det W, exactly.
- Unique equilibrium: every activation pattern (off / linear / saturated for
  each neuron) is solved exactly, and only x* is consistent.
- Failure of the exponential estimate: an explicit family of starts converging
  to x* whose trajectories still reach a fixed distance from x*.

## Decision rule (committed before writing the proof)

- Disproved if: the exact checks pass and the ball-arithmetic certificate of
  an invariant, expanding cross-section of the local switching system passes
  (check.py exits 0), and the written argument in PROOF.md that turns these
  into the instability of x* survives an independent agent review.
- Proved: not applicable (we found a counterexample).
- Otherwise: Open, with the reason.
