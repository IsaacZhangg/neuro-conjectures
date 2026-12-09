# Lean verification status

[Home](../README.md) · [Catalogue](../CONTENTS.md) · [How results are checked](verification.md) · [Lean project](../lean/README.md)

What each result's Lean code proves, if it has any. The mark in the README
table follows from this page: ✅ only when Lean proves the full claim, 🟢 or 🟡
when it proves part of it (🟢 when the rest rests on a computer-assisted
proof), ⬜ otherwise. A ✅, 🟢 or 🟡 needs a `FORMALIZATION.md` in the result
folder that names the Lean modules under [lean/](../lean/), says what they
prove, what they assume and where they differ from the source's statement.
`scripts/check_catalogue.py` checks that the file exists and links Lean files
that are present, and the Lean workflow builds them and audits their axioms.

As of 2026-12-09 fifteen results have a Lean formalization: proper sources
in threshold-linear networks (✅), composite CTLN skeletons (🟢), FiveFac127 is open convex (✅), strict
saddles of the predictive coding energy (🟡), the cap process (🟡), gluing
fixed points around directional cycles (🟡), the quadratic threshold count
(🟡), the seven-neuron codes (🟡), feedback alignment (🟡), the
fixed-activity Willshaw erasure threshold (🟡), long smoothed FLIP paths
(🟡), diluted one-pattern Hopfield near-retrieval (🟡) and the spherical
exponential memory basin boundary (🟡), stable memories in symmetric
threshold-linear networks (🟡) and the retrieval dynamics of dense associative
memory with Gaussian patterns (🟡). Every other result is ⬜.

## All-pattern capacity of dense associative memory, Gaussian patterns

🟡 Partially Lean-verified, and not for the threshold theorem itself. Module
[DenseAMDynamics](../lean/NeuroConjectures/DenseAMDynamics.lean) proves, for
any finite family of patterns in a real inner product space, the
deterministic steps of the dynamical extension (second version of the
write-up, Section 7): a static margin gives a ball around the pattern that the
update maps into itself and contracts, with a unique fixed point that every
start in the ball converges to (Proposition 18, `norm_update_sub_le_of_margin`,
`update_lipschitz_near`, `exists_unique_fixedPoint`, `not_both_near`); the
chord inequalities (Lemma 16(d), `log_partition_add_le`); the leaving lemma
(Lemma 19, `not_near_of_inner`); and exit cases (O) and (B) of Proposition 20
(`update_leaves_caseO`, `update_leaves_caseB`), with the noise control of
Lemma 10 as a hypothesis. The contraction is proved without derivatives on a
ball three times smaller than the write-up's. The threshold theorem of
CLAIM.md, every probabilistic lemma, case (F) beyond its slope bound and the
closed form of the threshold stay in the written proof, whose constants are
certified by interval arithmetic in check.py (computer-assisted part). Scope
in [FORMALIZATION.md](../results/dense-am-capacity/FORMALIZATION.md).
[Result](../results/dense-am-capacity/)

## Proper sources always die in threshold-linear networks

✅ Lean proves the full claim: in every CTLN with legal parameters, the
activity of a proper source tends to zero from every nonnegative initial
condition (`NeuroConjectures.CTLNProperSources.ctln_proper_source_dies`, in
[CTLNProperSources.lean](../lean/NeuroConjectures/CTLNProperSources.lean)),
and the general threshold-linear theorem behind it. Solutions are assumed
given (existence is standard, not formalized), and the decay rates stay in
the written proof. Details in
[FORMALIZATION.md](../results/ctln-proper-sources/FORMALIZATION.md).
[Result](../results/ctln-proper-sources/)

## Strict saddles of the predictive coding energy

🟡 Partially Lean-verified. Module
[PCStrictSaddles](../lean/NeuroConjectures/PCStrictSaddles.lean) proves the
counterexample (PROOF.md, Theorem 3): the equilibrated energy of a 1-1-1
network, derived in Lean as the minimum of the predictive coding energy over
the hidden activities, has a critical point with all second partial
derivatives zero that is neither a local minimum nor a local maximum. The
positive theorems (Theorems 2 and 4, Proposition 5, Corollary 6) are not
formalized. Scope and differences in
[FORMALIZATION.md](../results/pc-strict-saddles/FORMALIZATION.md).
[Result](../results/pc-strict-saddles/)

## SCS random network global stability

No Lean formalization. Written proofs of the g < 1/√2 bound and the
diagonal-weight barrier, with numerical spot checks that the proofs do not
depend on. [Result](../results/scs-global-stability/)

## Rigorous Hopfield energy-barrier bound

No Lean formalization. Written proofs with constants certified by exact
rational arithmetic, cross-checked with Arb (computer-assisted part).
[Result](../results/hopfield-rigorous-bound/)

## Total Hurwitzness does not force global exponential stability

No Lean formalization. Written proof with a computer-assisted step: exact
rational checks and an Arb ball-arithmetic certificate in check.py, which the
proof depends on.
[Result](../results/total-hurwitz-ges/)

## Tree committee machine capacity, K = 3

No Lean formalization. Written proof with Arb-certified constants
(computer-assisted part). [Result](../results/tree-committee-k3/)

## A seven-neuron locally good code that is neither open nor closed convex

🟡 Partially Lean-verified. Module
[SevenNeuronCodes](../lean/NeuroConjectures/SevenNeuronCodes.lean) proves that
K is not closed convex in any proper real normed space (so in ℝᵈ for every d),
that an open convex realization of K restricts to one of C4, and the finite
collapse certificates for local goodness, by `decide`. Not in Lean: the cited
theorem that C4 is not open convex, and that collapsible complexes are
contractible. Scope in
[FORMALIZATION.md](../results/seven-neuron-codes/FORMALIZATION.md).
[Result](../results/seven-neuron-codes/)

## FiveFac127 is open convex

✅ Fully Lean-verified. Module
[FiveFac127](../lean/NeuroConjectures/FiveFac127.lean) proves that six
explicit subsets of `Fin 3 → ℝ`, each open and convex, have code exactly
FiveFac127, which decides the question of CLAIM.md. The extra result that no
realization exists in ℝ² is a written proof only. Scope and differences in
[FORMALIZATION.md](../results/fivefac127-convex/FORMALIZATION.md).
[Result](../results/fivefac127-convex/)

## Convexity of four-maximal neural codes: a non-minimal L25 family classified

No Lean formalization. Written proof with an exact computer check
(computer-assisted part). [Result](../results/four-maximal-convexity/)

## Gluing fixed points around directional cycles

🟡 Partially Lean-verified. Module
[CTLNDirectionalCycles](../lean/NeuroConjectures/CTLNDirectionalCycles.lean)
proves the pair inequality of Lemma 2 and the three-component case of the
final step: the 3 × 3 cycle system with 0 < α_i < r_i < γ_i has exactly one
solution, and it is positive
(`NeuroConjectures.CTLNDirectionalCycles.cycle3_exists`, `cycle3_unique`).
The reduction to the components, the cyclic lemma for N ≥ 4 and the
directionality step stay in the written proof. Details in
[FORMALIZATION.md](../results/ctln-directional-cycles/FORMALIZATION.md).
[Result](../results/ctln-directional-cycles/)

## Cap process convergence in two or more dimensions

🟡 Partially Lean-verified. Module
[CapEnergy](../lean/NeuroConjectures/CapEnergy.lean) proves Theorem A in its
finite form: for the cap process on finitely many neurons with a symmetric
positive definite weight matrix, the energy increases strictly at every step
that changes the set, so every periodic orbit is a fixed point
(`NeuroConjectures.CapEnergy.cap_orbit_periodic_is_fixed`). The continuum
theorems (no cycles on R^d, fixed points are balls, convergence near a ball)
and the torus proposition stay in the written proof. Details in
[FORMALIZATION.md](../results/cap-process-convergence/FORMALIZATION.md).
[Result](../results/cap-process-convergence/)

## Dichotomies of a quadratic threshold neuron

🟡 Partially Lean-verified. Module
[QuadraticThreshold](../lean/NeuroConjectures/QuadraticThreshold.lean)
proves Lemma C (a function on the cube orthogonal to all characters of degree
below d has at least 2^d nonzero values, so every circuit of the degree-two
feature matroid has at least 8 points,
`NeuroConjectures.QuadraticThreshold.circuit_card_ge_eight`), that three-bit
parity is not a quadratic threshold function
(`parity_not_quadratic_threshold`), and the face-fraction step behind
Theorem A (`face_fraction_antitone_step`). The matroid and arrangement steps,
Theorem A and the exact counts T₄ and T₅ stay in the written proof and the
computer checks. Details in
[FORMALIZATION.md](../results/quadratic-threshold-count/FORMALIZATION.md).
[Result](../results/quadratic-threshold-count/)

## Feedback alignment in wide deep ReLU networks

🟡 Partially Lean-verified. Module
[FeedbackAlignment](../lean/NeuroConjectures/FeedbackAlignment.lean) proves
the error-decay inequality of Theorem A (ė = −(G + H)e with G coercive and
‖H‖ ≤ ε gives ‖e(t)‖² ≤ e^(−2(λ − ε)t)‖e(0)‖²), the frozen-readout
inequality of Theorem B (‖e(t)‖² ≥ (1 − 2εt)‖e(0)‖²) and the sign-flip
counting step of Lemma 5, for trajectories differentiable at every time; the
FA flow itself is only absolutely continuous, and the random-matrix lemmas
stay in the written proof. Scope in
[FORMALIZATION.md](../results/feedback-alignment-deep/FORMALIZATION.md).
[Result](../results/feedback-alignment-deep/)

## Diagonal Lyapunov stability with unequal leak rates

Work in progress. No Lean formalization yet.
[Result](../results/diagonal-lyapunov-leaks/)

## Fixed-activity Willshaw memory, one-step erasure threshold

🟡 Partially Lean-verified. Module
[WillshawDecoder](../lean/NeuroConjectures/WillshawDecoder.lean) proves the
decoder reduction (Lemma 1): for any stored messages and any cue R inside the
message S₁, the max-score decoder with ties kept returns S₁ plus exactly the
outside neurons that share another message with every element of R
(`NeuroConjectures.WillshawDecoder.decode_eq`, `decode_eq_self_iff`), and the
spurious set only grows when messages are added (`spurious_mono`). The
probabilistic part (Proposition 2, Theorems A to C) is a written proof with
exact and Monte Carlo checks. [Result](../results/willshaw-fixed-weight-erasure/)

## Spherical exponential memory, eventual basin boundary

🟡 Partially Lean-verified. Module
[SphericalExpEnergy](../lean/NeuroConjectures/SphericalExpEnergy.lean)
proves, for any finite family of patterns in a real inner product space, the
Gibbs inequality F(y) ≥ F(x) + λ⟪T(x), y − x⟫ and the energy descent
E(T(x)) ≤ E(x) − ½‖T(x) − x‖² (Lemma 3, `energy_update_le`), the bound
E(x) ≥ −N/2 − (log 2)/λ near the pattern given the bound (2.1) on the other
patterns (Lemma 4, `energy_ge_near_pattern`) and its consequence that a start
below that energy never comes within η√N of the pattern
(`iterates_stay_away`), the invariant ball of Theorem A
(`update_near_pattern`, `iterate_near_pattern`) and the slope bound that
starts Lemma 7 (`inner_update_le_slope`). The probabilistic lemmas, (2.1),
Proposition 5 and the assembly of Theorems A, B1 and B2 stay in the written
proof. Scope in
[FORMALIZATION.md](../results/spherical-exp-basin/FORMALIZATION.md).
[Result](../results/spherical-exp-basin/)

## Diluted one-pattern Hopfield memory, near-retrieval

🟡 [MajorityDynamics](../lean/NeuroConjectures/MajorityDynamics.lean) proves
the deterministic step lemmas on any finite simple graph: Lemma 1
(`degree_le_two_mul_minus_of_step_false`), monotonicity, oddness and
locality after t steps (`iterate_local`). The probabilistic theorems stay in
the written proof. See
[FORMALIZATION.md](../results/diluted-hopfield-near-retrieval/FORMALIZATION.md).
[Result](../results/diluted-hopfield-near-retrieval/)

## Stable memories in symmetric threshold-linear networks

🟡 Lean proves the algebraic cores of the two exclusion rules: the
co-neighbour rule (`NeuroConjectures.SymmetricTLNStable.co_neighbour`,
`no_support_contains_pair`) from the stability conditions of a two-neuron
support, and the sign and determinant steps of the three-facet rule
(`offdiag_pos`, `det3_pos`, `no_three_facets`), in
[SymmetricTLNStable.lean](../lean/NeuroConjectures/SymmetricTLNStable.lean).
The reduction from stability to these conditions, the exhaustive searches and
the counting bound stay in the written proof. See
[FORMALIZATION.md](../results/symmetric-tln-stable-count/FORMALIZATION.md).
[Result](../results/symmetric-tln-stable-count/)

## Neuropeptide links and C. elegans signal propagation

Empirical claim; not a Lean target. [Result](../results/celegans-neuropeptides/)

## Hopfield network storage capacity (replication)

Model claim checked by simulation; not a Lean target.
[Result](../results/hopfield-capacity/)

## Smoothed local Max-Cut on the complete graph is not quasi-linear

🟡 Partially Lean-verified. Module `NeuroConjectures.SmoothedFlip`: the energy
change of one flip, the alternating block-sum parity (Lemma B), the final
arithmetic of Lemmas A and C and the step lemma. Not formalized: the
construction itself (partition, means, path), Hoeffding's inequality and the
union bound (Lemma D), the parameter choice and the final count.
[Result](../results/smoothed-flip-long-paths/) ·
[Formalization](../results/smoothed-flip-long-paths/FORMALIZATION.md)

## Cross-entropy actor with an exact critic

Work in progress. No Lean formalization yet.
[Result](../results/cross-entropy-actor/)

## Composite CTLN graphs with a permitted skeleton

🟢 Lean-verified counterexample. Module
[CTLNCompositeSkeleton](../lean/NeuroConjectures/CTLNCompositeSkeleton.lean)
proves, for every legal θ, δ, ε, that the 4-vertex skeleton and its
components are permitted and the 5-node composite graph is not
(`NeuroConjectures.CTLNCompositeSkeleton.counterexample`). Nondegeneracy, the
reduction lemma, the threshold, the N ≤ 3 theorem and the 4-vertex census
rest on exact computer checks in check.py. Details in
[FORMALIZATION.md](../results/ctln-composite-skeleton/FORMALIZATION.md).
[Result](../results/ctln-composite-skeleton/)

## Uniqueness of the unstable fixed point near a separated pattern polytope

Work in progress. No Lean formalization yet.
[Result](../results/hopfield-unstable-fixed-point/)
