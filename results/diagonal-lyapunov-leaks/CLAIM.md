# Claim

Source: Betteti et al., arXiv:2512.05252, Conjecture 1, in the linear-threshold
form restated as Conjecture 1 of Retnaraj et al., arXiv:2604.16710
(target 38 in docs/candidates.md).

Let n ≥ 1, D = diag(d₁, …, dₙ) with every dᵢ > 0, W a real n × n matrix and
u ∈ ℝⁿ. Consider

    ẋ = −Dx + clip₀¹(Wx + u),      clip₀¹(s) = min(1, max(0, s)) coordinatewise,

on the box X = ∏ᵢ [0, 1/dᵢ], which is forward invariant.

**Conjecture.** If there is a positive diagonal P with
(W − D)ᵀP + P(W − D) ≺ 0, then for every u the network has a unique
equilibrium x* in X, x* is Lyapunov stable relative to X, and every
trajectory starting in X converges to x*. D is not assumed proportional to I.

Decision rule: a complete proof for all n and all positive diagonal D settles
it (Proved); one explicit (D, W, u) satisfying the matrix inequality, checked
exactly, with x* not Lyapunov stable or not globally attracting in X settles
it the other way (Disproved). A proof for a restricted class (fixed n, Dale
sign pattern) is Partial.

Work in progress; nothing is claimed yet.
