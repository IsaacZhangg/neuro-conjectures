# History

## 2026-12-09: Dense associative memory capacity: dynamical extension and Lean module (⬜ to 🟡)

[results/dense-am-capacity/](results/dense-am-capacity/) gains the second
version of its write-up ([note/](results/dense-am-capacity/note/README.md)),
which extends the static threshold to the retrieval dynamics
T(x) = Σ_μ softmax(λ x·ξ^μ)_μ ξ^μ. Below α_c(λ), every pattern has a ball of
radius ρ√N on which T is a contraction with one fixed point, exponentially
close to the pattern. Above α_c(λ), some pattern's ball is mapped off itself.
New Lean module `NeuroConjectures/DenseAMDynamics.lean` proves the
deterministic steps of the extension for any finite family of patterns
(a margin implies the contraction and the unique fixed point, the chord
inequalities, the leaving lemma, exit cases (O) and (B)). The threshold
theorem and every probabilistic step are not formalized. Status Proved
(static criterion) and rank 1 unchanged, verification ⬜ to 🟡. The frozen
claim in CLAIM.md is unchanged and the extension is outside it. The extension
has not been independently reviewed. This is the first folder in the
repository with a PDF and figures.

## 2026-11-30: Uniqueness of the unstable fixed point near a pattern polytope (work in progress)

New folder [results/hopfield-unstable-fixed-point/](results/hopfield-unstable-fixed-point/),
from target 36 in docs/candidates.md (Beise, Theorem 3.1 and Section 5).
Status Open, verification ⬜. It holds the novelty check (open as far as we
found) and the claim. Nothing is claimed yet. Listed at rank 16 in the README
Results table while the work goes on. Target 36 gains a Result line; its
wording is unchanged.

## 2026-11-30: Stable memories in symmetric threshold-linear networks (new result, Partial)

[results/symmetric-tln-stable-count/](results/symmetric-tln-stable-count/)
now holds the work on target 39 (Curto and Morrison 2016). Proved:
M(4) = 4, M(5) = 6, 9 ≤ M(6) ≤ 11, 14 ≤ M(7) ≤ 21, and an upper bound below
the Sperner bound for n = 4 and every n ≥ 6, smaller by a factor O(n^{−1/2}).
The proofs use the no-triangle rule (Vickers and Cannings, reproved) and a
new co-neighbour rule. New Lean module `NeuroConjectures/SymmetricTLNStable.lean`
for the algebraic cores of both rules. Status Open to Partial, verification
⬜ to 🟡, rank 16 kept. Target 39's Result line updated.

## 2026-11-30: Composite CTLN graphs with a permitted skeleton disproved

[results/ctln-composite-skeleton/](results/ctln-composite-skeleton/) moves
from Open to Disproved and from ⬜ to 🟢, and from rank 15 to rank 7. A
5-node composite graph has a permitted 4-vertex skeleton and permitted
components but is not permitted, for every legal θ, δ, ε, which disproves the
backward direction of Curto, Geneson and Morrison Conjecture 5.8. Lean module
CTLNCompositeSkeleton proves the counterexample; nondegeneracy is checked
exactly in check.py. The folder also proves an exact reduction to the
skeleton, the threshold for this skeleton, and the conjecture for skeletons on
at most 3 vertices, and records a census of 4-vertex skeletons. With five
results now at rank 7, ranks 11 and 15 become 12 and 16. Target 92's
Result line is updated.

## 2026-11-30: Composite CTLN graphs with a permitted skeleton (work in progress)

New folder [results/ctln-composite-skeleton/](results/ctln-composite-skeleton/),
from target 92 in docs/candidates.md (Curto, Geneson and Morrison, Conjecture
5.8). Status Open, verification ⬜. It holds the novelty check (open: no proof
or counterexample of the backward direction found). Nothing is claimed yet.
Listed at rank 15 in the README Results table while the work goes on. Target 92
gains a Result line; its wording is unchanged.

## 2026-11-30: Cross-entropy actor with an exact critic (work in progress)

New folder [results/cross-entropy-actor/](results/cross-entropy-actor/),
from target 29 in docs/candidates.md (Laroche & Tachet des Combes, U_CE).
Status Open, verification ⬜. It holds the novelty check (open; with two
actions per state the update equals their proved modified update) and a
placeholder numerical check. Nothing is claimed yet. Listed at rank 15 in the
README Results table while the work goes on. Target 29 gains a Result line;
its wording is unchanged.

## 2026-11-30: Spherical exponential memory basin boundary, Lean (⬜ to 🟡)

[results/spherical-exp-basin/](results/spherical-exp-basin/) gets the Lean
module `NeuroConjectures/SphericalExpEnergy.lean`: the Gibbs inequality and
the energy descent of the softmax update (Lemma 3), the energy bound near the
pattern (Lemma 4) with the step of Theorem B1 that it gives, the invariant
ball of Theorem A and the slope bound of Lemma 7, for any finite family of
patterns with the bound (2.1) on the other patterns as a hypothesis. Scope in
its FORMALIZATION.md. Verification ⬜ to 🟡; status Partial and rank kept.

## 2026-11-30: Stable memories in symmetric threshold-linear networks (work in progress)

New folder [results/symmetric-tln-stable-count/](results/symmetric-tln-stable-count/),
from target 39 in docs/candidates.md (Curto and Morrison 2016). Status Open,
verification ⬜. It holds the novelty check: M(n) equals the largest number of
ESSs of a zero-diagonal partnership game; values are known only for n ≤ 5,
and no upper bound below Sperner is known in general. Nothing is claimed yet.
Listed at rank 15 while the work goes on. Target 39 gains a Result line; its
wording is unchanged.

## 2026-11-30: Diluted one-pattern Hopfield memory, near-retrieval (new result, Partial)

[results/diluted-hopfield-near-retrieval/](results/diluted-hopfield-near-retrieval/)
moves from Open to Partial, verification ⬜ to 🟡. Target 34, Benjamini–
Chan–O'Donnell–Tamuz–Tan Conjecture 1.5. Theorem A: for every dₙ → ∞, w.h.p.
over G(n, dₙ/n), any configuration with magnetization ≥ 2κ(β)/√dₙ keeps its
minority below βn forever, so the conjecture is equivalent to the
magnetization ever reaching order 1/√d (Corollary B). Theorem C and
Corollary D: the magnetization stays below K/√d for (1/2 − η) log n/log d
steps. Proposition E: uniform failure at fixed large degree would refute
the conjecture. Numerics at d = 8 and 10 show the consensus fraction falling
as n grows (evidence only). New Lean module MajorityDynamics (the
deterministic step lemmas; axiom audit). Novelty: Theorem A extends Zehmakan
(2020); the rest is elementary. Rank 15 kept. Target 34's Result line is
updated; its wording is unchanged.

## 2026-11-30: Smoothed local Max-Cut on the complete graph (new result, Disproved)

[results/smoothed-flip-long-paths/](results/smoothed-flip-long-paths/) moves
from Open to Disproved, verification ⬜ to 🟡. Angel–Bubeck–Peres–Wei
Conjecture 1.7 (every FLIP run on K_n ends within n(φ log n)^c steps whp) is
false: for every fixed φ > 1/2, explicit independent edge laws, each uniform
on an interval of length 1/φ, give with probability ≥ 1 − 2/n a strictly
improving path of length ≥ c_φ n^{3/2}/√log n. New Lean module SmoothedFlip
(the deterministic lemmas; axiom audit). check.py checks every flip of the
construction at n up to 6000 with 4 seeds, and records reluctant-descent
numerics for i.i.d. uniform weights (fitted exponent 2.08; evidence only).
README rank 7; the 10-rank group moves to 11 and the 14-rank group to 15. Target 35's Result line is updated; its wording is unchanged.

## 2026-11-30: Spherical exponential memory basin boundary (new result, Partial)

[results/spherical-exp-basin/](results/spherical-exp-basin/) moves from Open
to Partial, verification ⬜. Target 33, the Lucibello–Mézard conjecture that
the one-step angle φ is the eventual basin boundary. Theorem A: for every λ
in the retrieval regime φ < 1, a typical start at cosine u > φ reaches the
pattern and stays within 2√N e^{−cN} of it. Theorem B: a start at u < φ
stays at distance η₀√N from the pattern forever when λ < min(1, λ_c), or
1 ≤ λ < λ_c and 1 + log λ < 2α, with λ_c = b e^{2α} the condensation point.
So the conjecture holds on that region, which for α < 0.2406 is the whole
non-condensed retrieval regime. Open: u < φ for λ ≥ λ_c and in the window
1 ≤ λ < λ_c, 1 + log λ ≥ 2α. Novelty: new. Rank 14 kept. Target 33's
Result line updated; its wording is unchanged.

## 2026-11-30: Cap process check gives the same result on every machine (fix)

[results/cap-process-convergence/](results/cap-process-convergence/): the
round-ring start of check.py had exact ties in the field, and rounding noise
that differs between CPUs decided which tied cells were kept, so CI passed on
some runs and failed on others. Ties are now broken by a fixed rule, and the
gated annulus has its hole slightly off centre, so its orbit no longer depends
on any tie-break rule. The round ring is still run, under nine fixed tie-break
orders, as a recorded observation. No claim changes.

## 2026-11-30: Smoothed local Max-Cut on the complete graph (work in progress)

New folder [results/smoothed-flip-long-paths/](results/smoothed-flip-long-paths/),
from target 35 in docs/candidates.md (Angel–Bubeck–Peres–Wei Conjecture 1.7).
Status Open, verification ⬜. It holds the novelty check (open: no proof,
disproof or superlinear lower bound at φ = O(1) found). Nothing is claimed
yet. Listed at rank 14 in the README Results table while the work goes on.
Target 35 gains a Result line; its wording is unchanged.

## 2026-11-30: Diluted one-pattern Hopfield memory, near-retrieval (work in progress)

New folder [results/diluted-hopfield-near-retrieval/](results/diluted-hopfield-near-retrieval/),
from target 34 in docs/candidates.md (Benjamini–Chan–O'Donnell–Tamuz–Tan
Conjecture 1.5, second bullet). Status Open, verification ⬜. It holds the
novelty check (open: Goel & Sah 2026 cover np ≥ n^ε only). Nothing is
claimed yet. Listed at rank 14 in the README Results table while the work
goes on. Target 34 gains a Result line; its wording is unchanged.

## 2026-11-30: Fixed-activity Willshaw memory, one-step erasure threshold (new result, Proved)

[results/willshaw-fixed-weight-erasure/](results/willshaw-fixed-weight-erasure/)
moves from Open to Proved, verification ⬜ to 🟡. Theorem A proves the
threshold that Gripon, Heusel, Löwe and Vermet expected in their Remark 4.4:
with messages of exactly c = ⌊log N⌋ active neurons and ⌊ρc⌋ erasures,
one-step retrieval succeeds with probability → 1 below α_ρ and → 0 above it,
for every 0 ≤ ρ < 1. Theorem B gives the success probability as
exp(−ν_N) + o(1) with a Poisson limit for the spurious neurons, and
Corollary C shows there is no limit at α = α_ρ. New Lean module
WillshawDecoder (decoder reduction and monotonicity; axiom audit passed).
check.py: brute-force decoder, exact inclusion–exclusion to N = 10³⁰, Monte
Carlo at N = 10⁴. An independent agent review found no error; its points
(erasure-rule wording, the order of choices in the no-limit argument,
notation, loose check tolerances) are fixed and recorded in REVIEW.md.
README rank 10; the 13-rank group moves to 14. Target 32's Result line is
updated; its wording is unchanged.

## 2026-11-30: Spherical exponential memory basin boundary (work in progress)

New folder [results/spherical-exp-basin/](results/spherical-exp-basin/),
from target 33 in docs/candidates.md (Lucibello–Mézard basin conjecture).
Status Open, verification ⬜. It holds the novelty check (open: no
trajectory-level result on either side of the one-step boundary found).
Nothing is claimed yet. Listed at rank 13 in the README Results table while
the work goes on. Target 33 gains a Result line; its wording is unchanged.
## 2026-11-30: Feedback alignment in wide deep ReLU networks (new result, Partial)

[results/feedback-alignment-deep/](results/feedback-alignment-deep/) moves
from Open to Partial, verification ⬜ to 🟡. Theorem A: in the NTK
parametrization, at width C^L n¹¹ Λ⁴ λ₀⁻³ λ⁻⁸, FA gradient flow drives the
training loss to zero at rate λ_min(K^(L)), following readout-only kernel
regression up to O(m^(−1/6)). Theorem B: with the readout frozen, the error
moves by at most γ/2 of its size up to time T at width polynomial in T and
1/γ. New Lean module FeedbackAlignment (error-decay and frozen-readout
inequalities, sign-flip counting; axiom audit passed). check.py runs widths
256 to 4096 with four initializations each. An independent agent review
found no error in the theorems; its findings (status, Theorem B numerics on
one seed, a kernel-flow check that did not involve FA, smooth-trajectory
scope of the Lean lemmas, wording) are fixed and recorded in REVIEW.md.
README rank stays 13. Target 10's Result line is updated; its wording is
unchanged.

## 2026-11-30: Fixed-activity Willshaw memory, one-step erasure threshold (work in progress)

New folder [results/willshaw-fixed-weight-erasure/](results/willshaw-fixed-weight-erasure/),
from target 32 in docs/candidates.md (Gripon, Heusel, Löwe and Vermet,
Theorem 4.3 and Remark 4.4). Status Open, verification ⬜. The novelty check
finds the fixed-weight case still open. Listed in the README Results table
as work in progress. Target 32 gains a Result line; its wording is unchanged.

## 2026-11-30: A seven-neuron locally good code that is neither open nor closed convex (new result, Disproved)

New folder [results/seven-neuron-codes/](results/seven-neuron-codes/), from
target 102 in docs/candidates.md. Conjecture 3.13 of Gambacini, Jeffs,
Macdonald and Shiu (every locally good code on at most 7 neurons is open or
closed convex) is false: the 7-neuron code
K = {23456, 1236, 1237, 1247, 1457, 123, 127, 147, 236, 24, 45, 2, 4, ∅} is
locally good, not open convex (it restricts to the LSW code C4) and not
closed convex (a direct distance argument). The smallest example known
before had 8 neurons. A gluing search finds 35,456 labelled seven-neuron
counterexamples. Verification 🟡: Lean proves the closed-convexity half in
every dimension, the restriction step and the collapse certificates. Ranked 7
in the README Results table; the results at ranks 9 and 12 move to 10 and 13.
Target 102 gains a Result line; its wording is unchanged.

## 2026-11-30: Dichotomies of a quadratic threshold neuron (new result, Partial)

[results/quadratic-threshold-count/](results/quadratic-threshold-count/),
from target 52 in docs/candidates.md (Baldi–Vershynin Conjecture 8.2 at
degree two), moves from work in progress to Partial, verification 🟡. The
conjecture is not settled. Theorem A shows (1 − ρₙ)(1 − qₙ) ≤ 1 − Tₙ/Qₙ ≤
1 − qₙ, where qₙ is the number of NBC bases of the degree-two feature matroid
divided by C(2ⁿ − 1, mₙ − 1), so the conjecture holds iff that ratio tends
to 1; a singularity bound o(2⁻ⁿ) for random point sets would suffice; every
circuit has at least 8 points. New exact value T₅ = 1,414,120,376 (ratio
0.659), from an NBC counter in C. Monte Carlo up to n = 13 approaches the
generalized-3-cube prediction behind the conjectured rate
1 − Tₙ/Qₙ ∼ n¹⁴/(6144 · 16ⁿ). An independent agent review was applied.
Lean module QuadraticThreshold proves the circuit bound, the parity case and
the face-fraction step. Stays at rank 12 in the README Results table; target
52's Result line is updated and its wording is unchanged.

## 2026-11-30: Diagonal Lyapunov stability with unequal leak rates (work in progress)

New folder [results/diagonal-lyapunov-leaks/](results/diagonal-lyapunov-leaks/),
from target 38 in docs/candidates.md (Betteti et al., Conjecture 1). Status
Open, verification ⬜. The novelty check finds the conjecture still open: it
is proved when D and W commute (so for D ∝ I), and only limiting systems are
treated for general D. Ranked 12 in the README Results table as work in
progress. Target 38 gains a Result line; its wording is unchanged.

## 2026-11-30: Feedback alignment in wide deep ReLU networks (work in progress)

New folder [results/feedback-alignment-deep/](results/feedback-alignment-deep/),
from target 10 in docs/candidates.md. Status Open, verification ⬜. The
novelty check finds no finite-width convergence proof of feedback alignment
for ReLU networks with three or more layers (proofs exist for two-layer and
deep linear networks). Ranked 12 in the README Results table as work in
progress. Target 10 gains a Result line; its wording is unchanged.

## 2026-11-30: Convexity of four-maximal neural codes: a non-minimal L25 family classified (new result)

New folder [results/four-maximal-convexity/](results/four-maximal-convexity/),
from target 14 in docs/candidates.md (Jeffs' conjecture, Ahmed et al. 2025).
Status Partial, verification ⬜. Theorem B classifies all 4,194,304 supersets
of one minimal L25 code: convex iff they contain b, abd, ace or acf. The
non-convex codes containing aef have no partial wheel, so whether they break
the conjecture depends on how "no wheels" is read. C₂₅ ∪ {abd} has
embedding dimension exactly 3. Theorem A re-derives a known L26 family: the
independent agent review found that it is the code C⋆ classified by Ruys de
Perez, Matusevich and Shiu (Proposition 6.11(ii)), and the folder credits
them. Exact checker, standard library only. Ranked 9 in the README Results
table; the two results at rank 11 move to 12. Target 14 gains a
Result line; its wording is unchanged.

## 2026-11-30: Gluing fixed points around directional cycles (new result, Proved)

[results/ctln-directional-cycles/](results/ctln-directional-cycles/), from
target 26 in docs/candidates.md, moves from work in progress to Proved,
verification 🟡. Conjecture 1.6 of Parmelee, Londoño Álvarez, Curto and
Morrison holds for nondegenerate parameters: in a simply-embedded directional
cycle, every union of local fixed point supports, one per component, is a
fixed point support of the whole network. The proof also gives a
generalization to cycles whose adjacent pairs satisfy two non-fixed-point
conditions. Lean module CTLNDirectionalCycles proves the pair inequality and
the three-component core. Ranked 2 in the README Results table; the rows
below move from 6, 8 and 10 to 7, 9 and 11. Target 26's Result line now says
Proved; its wording is unchanged.

## 2026-11-30: Cap process convergence in two or more dimensions (new result, Partial)

[results/cap-process-convergence/](results/cap-process-convergence/), from
target 17 in docs/candidates.md (Reid and Vempala 2022), moves from work in
progress to Partial, verification 🟡. Proved in every dimension: the cap
process never cycles for positive definite kernels; its only fixed points are
balls for strictly decreasing radial kernels; for Gaussian kernels every tight
orbit, and every start near a ball, converges in shape to a ball. On the
2-torus a band fixed point shows the single-ball answer is false. Lean module
CapEnergy proves the no-cycle theorem for the finite cap process. Convergence
from every start in R^d stays open. Rank 10 in the README Results table.

## 2026-11-30: FiveFac127 is open convex (target 28)

New result [results/fivefac127-convex/](results/fivefac127-convex/), status
Proved, mark ✅. The six-neuron code FiveFac127, the first code of the census
list of 96 five-maximal six-neuron codes of unknown convexity (Ruys de Perez,
Matusevich & Shiu 2023, Appendix A.1), is realized by six explicit open
polyhedra in ℝ³ and by no open convex sets in ℝ², so its minimal open
embedding dimension is 3. Lean module `NeuroConjectures.FiveFac127` proves
the realization; the ℝ² bound is a written proof using Jeffs' sunflower
theorem. Ranked 8 in the README table, tied with the neuropeptide result; the three work-in-progress rows move from 9 to 10.
Candidate 28 now links the result.

## 2026-11-30: Dichotomies of a quadratic threshold neuron (work in progress)

New folder [results/quadratic-threshold-count/](results/quadratic-threshold-count/),
from target 52 in docs/candidates.md (Baldi and Vershynin, Conjecture 8.2 at
degree two). Status Open, verification ⬜. It holds the novelty check and exact
counts T₃ = 254 and T₄ = 57,574 (against Q₄ = 61,654). Nothing is claimed yet.
Listed at rank 9 in the README Results table while the work goes on. Target 52
gains a Result line; its wording is unchanged.

## 2026-11-30: Cap process convergence in two or more dimensions (work in progress)

New folder [results/cap-process-convergence/](results/cap-process-convergence/),
from target 17 in docs/candidates.md (Reid and Vempala 2022). Status Open,
verification ⬜. It holds the novelty check and 2D grid simulations with a
Gaussian kernel, in which the energy never decreased and every start tested
ended at a near-disk. Nothing is claimed yet. Listed at rank 9 in the README
Results table while the work goes on. Target 17 gains a Result line; its
wording is unchanged.

## 2026-11-30: Gluing fixed points around directional cycles (work in progress)

New folder [results/ctln-directional-cycles/](results/ctln-directional-cycles/),
from target 26 in docs/candidates.md (Parmelee et al., Conjecture 1.6).
Status Open, verification ⬜. It holds the novelty check, an exact reduction
of the gluing test to an N × N linear system checked against brute force, and
a random search with no counterexample so far. Nothing is claimed yet. Listed
at rank 9 in the README Results table while the work goes on. Target 26 gains
a Result line; its wording is unchanged.

## 2026-11-30: Total Hurwitzness does not force global exponential stability (new result)

New result [results/total-hurwitz-ges/](results/total-hurwitz-ges/), from
target 37 in docs/candidates.md (Nozari and Cortés, Conjecture IV.10,
sufficiency direction). Status Disproved, verification ⬜: an explicit
3-neuron linear-threshold network with rational weights whose −I+W is totally
Hurwitz and satisfies Assumption 1, and whose unique equilibrium is unstable,
for ReLU and for caps 1. The proof is written, with a computer-assisted step
(exact rational checks and an Arb ball-arithmetic certificate in check.py).
It passed an independent agent review; it has not been checked by a person.
Ranked 2 in the README Results table; the predictive coding and tree
committee results move from 5 to 6 and the C. elegans result from 7 to 8.
Target 37 in docs/candidates.md gains a Result line; its wording is
unchanged.

## 2026-11-30: Proper sources in threshold-linear networks verified in Lean

[results/ctln-proper-sources/](results/ctln-proper-sources/) moves from ⬜ to
✅. New module
[lean/NeuroConjectures/CTLNProperSources.lean](lean/NeuroConjectures/CTLNProperSources.lean)
proves that the activity of a proper source tends to zero in every CTLN with
legal parameters, and the general threshold-linear theorem behind it, built
and axiom-audited by the Lean workflow. It follows a shorter argument with a
single Lyapunov function, added to PROOF.md as Remark 5. Solutions are taken
as given and the decay rates are not formalized (FORMALIZATION.md). Status
and claim unchanged.

## 2026-11-30: Strict saddles of the predictive coding energy (new result)

New result [results/pc-strict-saddles/](results/pc-strict-saddles/), from
target 12 in docs/candidates.md (Innocenti, Achour, Singh and Buckley 2024).
Status Disproved, verification 🟡: the conjecture that every saddle of the
equilibrated energy of a deep linear network is strict is false. A 1-1-1
network on two data points has a saddle with zero Hessian, and the same
happens at every depth when XYᵀ = 0 and the last hidden layer is narrow. The
result also proves the conjecture for generic noisy data (where the energy
has no local minima at all) and for any data when the last hidden layer is
wide. The counterexample is proved in Lean
(`lean/NeuroConjectures/PCStrictSaddles.lean`, the first Lean formalization in
the repository; axiom audit passed). The proofs passed an independent agent
review, whose two serious and six minor points were fixed; they have not been
checked by a person. Ranked 5 in the README Results table, level with the tree
committee machine; the C. elegans result moves from 6 to 7.

## 2026-11-30: Proper sources always die in threshold-linear networks (new result)

New result [results/ctln-proper-sources/](results/ctln-proper-sources/),
from target 20 in docs/candidates.md (Curto and Morrison 2023, Open Question
13). Status Proved, verification ⬜: a written proof that in every
combinatorial threshold-linear network with legal parameters, the activity of
a proper source tends to zero from every initial condition. It was known
before only for acyclic graphs. The proof passed an independent agent review,
whose five presentation points were fixed; it has not been checked by a
person. No Lean formalization, because the Lean toolchain could not be
downloaded in the session that wrote it. Ranked 2 in the README Results
table; the tree committee machine moves from 4 to 5 and the C. elegans
result from 5 to 6.

## 2026-11-29: Repository restructured after solved-conjectures

At the owner's request, the repository layout now follows the strongest parts
of [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures)
(MIT License, credited in the README). No result, claim, status or
verification mark changed, and no file was removed.

- The README Results table is ranked by editorial importance (competition
  ranking), with one Lean verification mark per result. The Hopfield storage
  capacity replication moves to its own unranked Replications table, as
  DESIGN.md already counted replications separately. The results were
  numbered 1 to 6 in the old table; the ranks are new and are not the same
  numbers. Each result's full status text moves unchanged from the README to a
  new Status column in CONTENTS.md, next to its rank.
- New shared Lean 4 project in [lean/](lean/README.md) (Lean 4.35.0, Mathlib
  v4.35.0) with an axiom audit that rejects `sorry`, `native_decide` and
  nonstandard axioms, `scripts/verify_lean.sh`, and a CI workflow that builds
  it. It holds no formalization yet, so every result stays ⬜.
- New [docs/lean-status.md](docs/lean-status.md) (Lean status of every
  result) and [docs/setup.md](docs/setup.md) (first run for a new
  contributor). [docs/verification.md](docs/verification.md) gains where
  Lean code lives and how to rerun each result.
- [docs/candidates.md](docs/candidates.md) gains a generated index of targets
  6 to 124. The entries are unchanged.
- `scripts/check_catalogue.py` now also checks ranks, the Replications table,
  docs/lean-status.md, FORMALIZATION.md links for ✅, 🟢 and 🟡, and that the
  target numbers run without gaps and match the index. New
  `scripts/check_markdown.py` checks links, anchors and tables in every
  Markdown file, and `tests/` tests the checks. CI runs both.
- AGENTS.md and DESIGN.md gain rules for ranking, earlier resolutions by
  others and Lean; the result template gains NOVELTY.md and FORMALIZATION.md.
  History entries are now newest first. CITATION.cff gets the repository URL.

## 2026-11-29: Empirical targets 1 to 5 removed from the candidate list

At the owner's request, the candidate list now holds only targets that can be
stated in Lean 4. The five empirical targets were removed: 1, Rall's 3/2 power
rule at dendritic branch points; 2, the power-law eigenspectrum of visual
cortex responses; 3, the grid cell module scale ratio; 4, universal scaling of
cortical folding; 5, the neuronal avalanche size exponent of 3/2. Their full
text stays in this repository's history (commit b75b254, docs/candidates.md).
The remaining targets keep their numbers 6 to 124. No result folder changed.

## 2026-11-29: 119 open Lean-statable conjectures, and Lean verification marks

[docs/candidates.md](docs/candidates.md) gains targets 6 to 124: open
mathematical conjectures from theoretical and computational neuroscience, each
precise enough to state in Lean 4, with its source identifiers, the open check
made at the time, what counts as solving it, and a note on how hard it is to
state in Lean. They are open conjectures, not results, and carry no mark.
Statements are copied as found, not reworded. The 5 existing empirical targets
are unchanged.

The README's Reproducibility column is replaced by a Verification column with
Lean-based marks (✅ fully Lean-verified, 🟢 partially, with a computer-assisted
proof, 🟡 partially, ⬜ no Lean verification, ★ outside confirmation). No result
has Lean files and none has a documented outside review, so the marks change
as follows:

- Hopfield network storage capacity: 🟡 → ⬜
- Neuropeptide links and C. elegans signal propagation: 🟡 → ⬜
- All-pattern capacity of dense associative memory: 🟡 → ⬜ (computer-assisted part: interval-arithmetic constants)
- SCS random network global stability: 🟡 → ⬜
- Rigorous Hopfield energy-barrier bound: 🟡 → ⬜ (computer-assisted part: certified constants)
- Tree committee machine, K = 3: 🟡 → ⬜ (computer-assisted part: Arb-certified constants)

No status word changed. `scripts/check_catalogue.py` now checks that each
result has one `Verification:` line matching the README table, that ✅, 🟢 and
🟡 come with Lean files, and that ★ comes with an outside review in REVIEW.md.
AGENTS.md, DESIGN.md, docs/verification.md and the result template use the new
marks.

## 2026-11-27: Dense associative memory capacity, second agent review

A second AI agent, independent of the drafting, read every step of [PROOF.md](results/dense-am-capacity/PROOF.md), recomputed the constants and ran its own simulations at λ = ∞ and λ = 0.3. It found no gap that affects the theorem. Six minor points were fixed: a wrong remark about the witness, a misquoted rate function, a missing line in Lemma 1, the order of constants in Section 1, the definition of λ_x, and integer rounding. A remark was added that a margin in the retrieval criterion does not move the threshold; it is a sketch and has not been independently reviewed. A second novelty check, with Exa and the list of citing papers, found no earlier proof. The status stays Proved, agent-reviewed only, until a person checks the proof.

## 2026-11-26: Hopfield bound, ±1 proof passes agent review

A separate agent reviewed the ±1 energy-barrier proof ([PROOF-pm1.md](results/hopfield-rigorous-bound/PROOF-pm1.md)) and its certificate independently and found no gap. Six cosmetic issues were fixed. The status stays Partial until a person checks the proof.

## 2026-11-26: SCS global stability, diagonal-weight barrier

Added results/scs-global-stability/BARRIER.md (Theorem 3), barrier_check.py and
its output. New result: for every fixed g > 1/√2, (g/√N)G − I is not Lyapunov
diagonally stable with probability ≥ 1 − exp(−cN), so no diagonal Lyapunov
weight can push the SCS stability proof past 1/√2. This settles, for zero-mean
Gaussian matrices, the open question in Gibbs, Grilli, Rogers and Allesina
(2018) on when large random matrices are diagonally stable. Independent agent
review, fixes applied. Conjecture status unchanged (Partial).

## 2026-11-25: Hopfield bound, ±1 proof and novelty audit

The universality step (U) is now proved in writing ([PROOF-pm1.md](results/hopfield-rigorous-bound/PROOF-pm1.md)). That makes the energy barrier around every ±1 pattern hold for α < 0.12948, up from 0.08 on record. Its constants are certified exactly. An independent review is still pending. A novelty audit ([NOVELTY.md](results/hopfield-rigorous-bound/NOVELTY.md)) found Zhou's 2026-11-05 preprint (unrefereed). It claims ±1 fixed points up to 0.1382, which would supersede the folder's original fixed-point goal and Theorem 3. The work is retargeted at the exact energy-barrier capacity, predicted to be about 0.1298.

## 2026-11-25: Rigorous Hopfield capacity bound (Partial)

Complete proof that the Hopfield energy barrier holds for α < 0.12948 when
the interference patterns are Gaussian, with a certified constant. Matches
Stojnic's first-level value. The ±1 model is reduced to an unproved
universality hypothesis, so the rigorous ±1 bound is still 0.113.
Later the same day: Theorem 3, a reference-state refinement, proves a stable
fixed point for α < 0.134716 in the same Gaussian-interference model.

## 2026-11-25: Start the collection

Collection design, verification guide, result template and candidate list
drafted. First worked example: a finite-size simulation of Hopfield network
storage capacity (replication).

## 2026-11-25: Neuropeptides and C. elegans signal propagation

Pre-registered test of whether the Ripoll-Sánchez neuropeptide connectome
improves prediction of the Randi et al. 2023 signal-propagation atlas beyond
wiring. Status Partial: it lowers AUROC over all pairs, raises it to 0.61 for
pairs with no wired path within two steps, and most of that gain comes from
peptide degree. Agent-drafted and agent-reviewed only.

## 2026-11-25: Dense associative memory capacity, plan frozen

Claim and proof plan for the all-pattern capacity of dense associative memory
with Gaussian patterns (Lucibello and Mézard 2024 open question) committed
before proof work. Status Open.

## 2026-11-25: Dense associative memory capacity, proved

Proof that the all-pattern capacity of dense associative memory with Gaussian
patterns equals the Lucibello and Mézard union bound for every λ ∈ (0, ∞]
under the static retrieval criterion, with constants certified by Arb and an
independent AI-agent review. Status Proved.

## 2026-11-25: SCS network global stability (Partial)

Proved that the silent state of the Sompolinsky–Crisanti–Sommers random
network is globally stable with high probability for g < 1/√2, past the
known g < 1/2. The range 1/√2 ≤ g < 1 stays open. Not yet independently
reviewed.

## 2026-11-25: Dense associative memory capacity, novelty check

Added NOVELTY.md. Fresh literature search found no earlier rigorous proof
that the Gaussian all-pattern capacity equals the union bound; the union
bound itself is Lucibello and Mézard's and is credited to them. Verdict: new.

## 2026-11-25: C. elegans neuropeptides, novelty check

Added NOVELTY.md. The wired path-score baseline with a degree-preserving null
and the one-line negative for peptide networks are already in Sale and
Richardson (2026); the pre-registered peptide-specific test, the
no-wired-path gain and the proximity control are not, as far as we found.
Verdict: partly known.

## 2026-11-25: SCS global stability, novelty audit

Added results/scs-global-stability/NOVELTY.md. No rigorous bound above g = 1/2 for the SCS model was found in print, but the same argument and constant 1/√2 are published for random Lotka–Volterra systems (Clenet, Massol and Najim 2023). Verdict: partly known. Status unchanged (Partial).

## 2026-11-25: Tree committee machine, K = 3

New result: a proved lower bound α_c(3) ≥ 1.55 for the storage capacity of the
K = 3 tree committee machine with Gaussian patterns, the first explicit proved
lower bound we found. Status Partial: the exact capacity is still open (best
proved upper bound 3.43). Agent-drafted, review pending. NOVELTY.md
verdict: new as far as we can find; Wendemuth (1994) could not be read.
