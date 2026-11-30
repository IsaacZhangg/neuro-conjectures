# Claim

## Question tested

**Target 17.** Does the cap process of the assembly calculus converge in two
or more dimensions?

(Question as in [docs/candidates.md](../../docs/candidates.md), target 17.)
Reid and Vempala prove that in one dimension the continuous α-cap process
converges to a single interval (their Theorem 1.1) and list the
higher-dimensional case as open ("Even in R^2 ... the behavior seems
significantly more complicated").

## Our reading

The source states the question informally. We read it as follows (our
reading). The continuous α-cap process on R^d, d ≥ 2: from a measurable set A
of measure α, the next set is {g * 1_A ≥ C} with C chosen so that it has
measure α. The kernel g is radial and strictly decreasing (the analogue of
Reid and Vempala's g' < 0). "Converges" means: the sets approach a single
ball of measure α in measure.

## Statement proved here

Partial answer (PROOF.md):

- **Theorem A (no cycles).** For every integrable, bounded, even, positive
  definite kernel, in every dimension, the energy ⟨1_A, g * 1_A⟩ never decreases along the cap process,
  and strictly increases at every step that changes the set when ĝ > 0 a.e.
  So the process has no periodic orbits other than fixed points.
- **Theorem B (fixed points).** For every radial kernel g = φ(|x|) with φ
  positive and continuous, φ' < 0 and g, ∇g ∈ L^1, every fixed point is a ball, in every dimension.
- **Theorem C (convergence).** For Gaussian kernels, and Gaussian scale
  mixtures with scales in a compact subset of (0, ∞), in every dimension:
  every orbit that stays tight up to translations converges in shape to a
  ball, and every orbit started close enough to a ball (in energy, or in
  measure) stays tight and so converges in shape to a ball.
- **Torus.** On the 2-torus with a periodized Gaussian (σ = 0.05, α = 1/2)
  a band is a fixed point of higher energy than any disk, and an open set of
  starts never comes close to any disk. One numerical input (two quadratures).

Not proved: convergence from every start in R^d, d ≥ 2, and convergence of
the centre (Theorem C is modulo translation). The question stays open in
full; Status Partial.

## Where it comes from

M. Reid and S. Vempala, "The k-cap process on geometric random graphs",
arXiv:2203.12680 (2022), Definition 3.1, Theorems 1.1 and 3.1, and the open
problems section.
