# Cap process convergence in two or more dimensions: no cycles, only balls as fixed points, convergence near a ball

Reid and Vempala (2022) proved that the continuous cap process of the
assembly calculus converges to a single interval in one dimension and left
two or more dimensions open. In every dimension we prove that the process
never cycles for positive definite kernels, that its only fixed points are
balls for strictly decreasing radial kernels, and that for Gaussian kernels
it converges in shape to a ball from every start near a ball and along every
orbit that stays tight. Convergence from every start is still open, and on the
2-torus the single-ball answer is false.

Status: Partial
Kind: Theorem
Verification: 🟡 Partially Lean-verified: the no-cycle theorem is proved in Lean for the discrete cap process on finitely many neurons; the continuum theorems have written proofs and numerical checks with recorded output. Agent review only.

## Result

**No cycles (Theorem A).** If g is positive definite, the energy
E(A) = ⟨1_A, g * 1_A⟩ never decreases along the cap process, because
E(A') − E(A) = 2(∫_{A'} g * 1_A − ∫_A g * 1_A) + ‖1_{A'} − 1_A‖_g², and both
terms are ≥ 0. When ĝ > 0 a.e. it strictly increases unless A' = A, so every
periodic orbit is a fixed point.

**Fixed points are balls (Theorem B).** For g = φ(|x|) with φ' < 0 and
g, ∇g integrable, every set with S = {g * 1_S ≥ C} is a ball (moving planes).

**Convergence (Theorem C).** For Gaussian kernels and Gaussian scale
mixtures, in every dimension: every orbit that stays tight up to translations
converges in shape to a ball, and there is ε_0 > 0 such that every start with
energy above e(α) − ε_0 (in particular every start close enough in measure to
a ball) gives such an orbit.

**Torus.** On R²/Z² with a periodized Gaussian of width 0.05 and α = 1/2, the
band {dist(x_1, Z) ≤ 1/4} is a fixed point with higher energy than every disk
of the same area, so starts near the band never approach any disk.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the question, our reading and what is proved.
- [PROOF.md](PROOF.md): proofs of Theorems A to C and the torus proposition,
  and what is left open.
- [FORMALIZATION.md](FORMALIZATION.md): the Lean scope.
- [METHODS.md](METHODS.md): the numerics.
- [check.py](check.py) and [check-output.json](check-output.json): 2D
  simulations, the torus quadratures and a Mexican-hat run, with recorded
  output.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).

## Limits

- Convergence from every start in R^d, d ≥ 2, is not proved. The only
  scenario left is pieces of the set running apart (PROOF.md Section 7).
- Theorem C gives convergence in shape, modulo translation; convergence of
  the centre is supported by a linear stability computation and by the
  simulations but not proved.
- Theorem C needs Gaussian-type kernels (positive definite, real-analytic);
  Theorem B needs only radial strict decrease.
- The torus number E(band) − E(disk) ≈ 1.57 × 10⁻⁴ comes from adaptive
  quadrature, not interval arithmetic.
- Agent-drafted; one independent agent review; not checked by a person.
