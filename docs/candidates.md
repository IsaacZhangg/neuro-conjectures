# Candidate targets

Screened targets that nobody has started. Each needs a full screening issue
(see DESIGN.md) before work begins. Sources were checked on 2026-11-25 from the
pages linked; statement locations still need confirming against the full text.
Every target here is an open mathematical conjecture that could be stated in
Lean 4. Targets 1 to 5, which were empirical data reanalyses, were removed on
2026-11-29 because they cannot be stated in Lean (see HISTORY.md); the
numbering starts at 6 so that existing references stay valid.

## Index

<!-- target-index:start -->

| # | Target |
| --: | :-- |
| 6 | [Ising perceptron capacity with a margin](#6-ising-perceptron-capacity-with-a-margin) |
| 7 | [Pinwheel density equals π](#7-pinwheel-density-equals-π) |
| 8 | [Rigorous tempotron capacity](#8-rigorous-tempotron-capacity) |
| 9 | [The memory frontier for complex synapses](#9-the-memory-frontier-for-complex-synapses) |
| 10 | [Feedback alignment converges in deep nonlinear networks](#10-feedback-alignment-converges-in-deep-nonlinear-networks) |
| 11 | [Rigorous existence of the balanced state](#11-rigorous-existence-of-the-balanced-state) |
| 12 | [Only strict saddles in the predictive coding energy](#12-only-strict-saddles-in-the-predictive-coding-energy) |
| 13 | [Mean-field limit of random networks with heavy-tailed synapses](#13-mean-field-limit-of-random-networks-with-heavy-tailed-synapses) |
| 14 | [Convexity of neural codes with four maximal codewords](#14-convexity-of-neural-codes-with-four-maximal-codewords) |
| 15 | [Phase transition and metastability of Galves-Löcherbach spiking systems on lattices](#15-phase-transition-and-metastability-of-galves-löcherbach-spiking-systems-on-lattices) |
| 16 | [Two-cycles dominate, and the critical symmetry, in asymmetric networks](#16-two-cycles-dominate-and-the-critical-symmetry-in-asymmetric-networks) |
| 17 | [Does the cap process of the assembly calculus converge in two or more dimensions?](#17-does-the-cap-process-of-the-assembly-calculus-converge-in-two-or-more-dimensions) |
| 18 | [Exact critical connectivity for global synchrony of Kuramoto oscillators](#18-exact-critical-connectivity-for-global-synchrony-of-kuramoto-oscillators) |
| 19 | [Analytic capacity of Hebbian unlearning ("dreaming")](#19-analytic-capacity-of-hebbian-unlearning-dreaming) |
| 20 | [Proper sources always die in threshold-linear networks](#20-proper-sources-always-die-in-threshold-linear-networks) |
| 21 | [Prove that the "baby chaos" network is chaotic](#21-prove-that-the-baby-chaos-network-is-chaotic) |
| 22 | [Low tensor rank learning in nonlinear RNNs](#22-low-tensor-rank-learning-in-nonlinear-rnns) |
| 23 | [How feedforward is the fly brain? A certified bound](#23-how-feedforward-is-the-fly-brain-a-certified-bound) |
| 24 | [Self-sustained oscillations in the voltage–conductance population equation](#24-self-sustained-oscillations-in-the-voltageconductance-population-equation) |
| 25 | [Projection-rule Hopfield false-memory rate (Kalai–Linial–Odlyzko conjecture)](#25-projection-rule-hopfield-false-memory-rate-kalailinialodlyzko-conjecture) |
| 26 | [Can local fixed-point supports always be combined around a directional cycle?](#26-can-local-fixed-point-supports-always-be-combined-around-a-directional-cycle) |
| 27 | [Four-state inhibitory pulse coupling on every finite square grid](#27-four-state-inhibitory-pulse-coupling-on-every-finite-square-grid) |
| 28 | [Is the six-neuron receptive-field code FiveFac127 open convex?](#28-is-the-six-neuron-receptive-field-code-fivefac127-open-convex) |
| 29 | [Does an ordinary cross-entropy actor reach the optimal policy value with an exact critic?](#29-does-an-ordinary-cross-entropy-actor-reach-the-optimal-policy-value-with-an-exact-critic) |
| 30 | [A forbidden interval for optimal Poisson input levels](#30-a-forbidden-interval-for-optimal-poisson-input-levels) |
| 31 | [Polynomial sequence memory: the converse for exact recall of an entire cycle](#31-polynomial-sequence-memory-the-converse-for-exact-recall-of-an-entire-cycle) |
| 32 | [Fixed-activity Willshaw memory: sharp one-step erasure threshold](#32-fixed-activity-willshaw-memory-sharp-one-step-erasure-threshold) |
| 33 | [Spherical exponential memory: is the one-step angle the eventual basin boundary?](#33-spherical-exponential-memory-is-the-one-step-angle-the-eventual-basin-boundary) |
| 34 | [Diluted one-pattern Hopfield memory: near-retrieval at every diverging mean degree](#34-diluted-one-pattern-hopfield-memory-near-retrieval-at-every-diverging-mean-degree) |
| 35 | [Asynchronous symmetric Hopfield networks: quasi-linear smoothed convergence](#35-asynchronous-symmetric-hopfield-networks-quasi-linear-smoothed-convergence) |
| 36 | [Uniqueness of the unstable fixed point near a separated pattern polytope](#36-uniqueness-of-the-unstable-fixed-point-near-a-separated-pattern-polytope) |
| 37 | [Does total Hurwitzness force global exponential stability?](#37-does-total-hurwitzness-force-global-exponential-stability) |
| 38 | [Diagonal Lyapunov stability with unequal leak rates](#38-diagonal-lyapunov-stability-with-unequal-leak-rates) |
| 39 | [Sharp number of stable memories in a symmetric threshold-linear network](#39-sharp-number-of-stable-memories-in-a-symmetric-threshold-linear-network) |
| 40 | [A localized disk-and-ring equilibrium in a planar neural field](#40-a-localized-disk-and-ring-equilibrium-in-a-planar-neural-field) |
| 41 | [Stable and unstable N-bump profiles for every N in one fixed field](#41-stable-and-unstable-n-bump-profiles-for-every-n-in-one-fixed-field) |
| 42 | [Spectral stability of the fast traveling pulse with slow adaptation](#42-spectral-stability-of-the-fast-traveling-pulse-with-slow-adaptation) |
| 43 | [Do cortical stripe boundaries persist up to the contraction threshold?](#43-do-cortical-stripe-boundaries-persist-up-to-the-contraction-threshold) |
| 44 | [Count the even equilibria of a multimode ring field](#44-count-the-even-equilibria-of-a-multimode-ring-field) |
| 45 | [Is the average fixed-point count exponentially larger than the typical count?](#45-is-the-average-fixed-point-count-exponentially-larger-than-the-typical-count) |
| 46 | [Can width and vanishing regularization be interchanged in a recurrent-network Lyapunov spectrum?](#46-can-width-and-vanishing-regularization-be-interchanged-in-a-recurrent-network-lyapunov-spectrum) |
| 47 | [Square-root law for real eigenvalues in a two-population Rajan–Abbott matrix](#47-square-root-law-for-real-eigenvalues-in-a-two-population-rajanabbott-matrix) |
| 48 | [Do two low-rank outliers still predict two nonlinear fixed-point branches with binary disorder?](#48-do-two-low-rank-outliers-still-predict-two-nonlinear-fixed-point-branches-with-binary-disorder) |
| 49 | [Uniqueness of stationary firing rates in the pair-replica mean-field model](#49-uniqueness-of-stationary-firing-rates-in-the-pair-replica-mean-field-model) |
| 50 | [Does electrical coupling preserve convergence to the active spiking equilibrium?](#50-does-electrical-coupling-preserve-convergence-to-the-active-spiking-equilibrium) |
| 51 | [Exponential duration of irregular transients in a strictly inhibitory pulse network](#51-exponential-duration-of-irregular-transients-in-a-strictly-inhibitory-pulse-network) |
| 52 | [How many dichotomies can a quadratic threshold neuron realize?](#52-how-many-dichotomies-can-a-quadratic-threshold-neuron-realize) |
| 53 | [How much integer synaptic precision do typical threshold functions need?](#53-how-much-integer-synaptic-precision-do-typical-threshold-functions-need) |
| 54 | [Storage threshold of a single neuron with excitatory synapses and saturating dendrites](#54-storage-threshold-of-a-single-neuron-with-excitatory-synapses-and-saturating-dendrites) |
| 55 | [Free-label storage capacity for correlated pairs of patterns](#55-free-label-storage-capacity-for-correlated-pairs-of-patterns) |
| 56 | [Can efficient learning close the logarithmic gap for the negative spherical perceptron?](#56-can-efficient-learning-close-the-logarithmic-gap-for-the-negative-spherical-perceptron) |
| 57 | [Does the multi-overlap gap locate the efficient-search threshold of the symmetric binary perceptron?](#57-does-the-multi-overlap-gap-locate-the-efficient-search-threshold-of-the-symmetric-binary-perceptron) |
| 58 | [Can any noise-stable learning rule find an isolated binary solution with nonvanishing probability?](#58-can-any-noise-stable-learning-rule-find-an-isolated-binary-solution-with-nonvanishing-probability) |
| 59 | [Random-start message passing for a two-hidden-unit parity teacher](#59-random-start-message-passing-for-a-two-hidden-unit-parity-teacher) |
| 60 | [Exponential concentration of the number of nearby binary weight configurations](#60-exponential-concentration-of-the-number-of-nearby-binary-weight-configurations) |
| 61 | [Winfree oscillators: does existence of an equilibrium force oscillator death?](#61-winfree-oscillators-does-existence-of-an-equilibrium-force-oscillator-death) |
| 62 | [Heterogeneous Kuramoto oscillators: a sharp, dimension-independent locking bound](#62-heterogeneous-kuramoto-oscillators-a-sharp-dimension-independent-locking-bound) |
| 63 | [Radius-two Kuramoto ring: a Gaussian law for twisted-state basin sizes](#63-radius-two-kuramoto-ring-a-gaussian-law-for-twisted-state-basin-sizes) |
| 64 | [Bimodal Ott–Antonsen reduction: transverse stability of the standing wave](#64-bimodal-ottantonsen-reduction-transverse-stability-of-the-standing-wave) |
| 65 | [Pulse-coupled oscillators on the square lattice: is four the critical number of phases?](#65-pulse-coupled-oscillators-on-the-square-lattice-is-four-the-critical-number-of-phases) |
| 66 | [Central-pattern-generator networks: generic hyperbolicity under shared cell rules](#66-central-pattern-generator-networks-generic-hyperbolicity-under-shared-cell-rules) |
| 67 | [Gaussian-kernel spiral chimera: existence and core-radius asymptotics](#67-gaussian-kernel-spiral-chimera-existence-and-core-radius-asymptotics) |
| 68 | [Local stability of the phase-locked firing order in a finite quadratic IF network](#68-local-stability-of-the-phase-locked-firing-order-in-a-finite-quadratic-if-network) |
| 69 | [Recurrence at the double-root critical point of a discrete Hawkes spike-count process](#69-recurrence-at-the-double-root-critical-point-of-a-discrete-hawkes-spike-count-process) |
| 70 | [All rational spike-count plateaux for a periodically forced LIF neuron with a dynamic threshold](#70-all-rational-spike-count-plateaux-for-a-periodically-forced-lif-neuron-with-a-dynamic-threshold) |
| 71 | [Can infinitely many mean-field IF blow-up episodes accumulate in finite dilated time?](#71-can-infinitely-many-mean-field-if-blow-up-episodes-accumulate-in-finite-dilated-time) |
| 72 | [Convergence to a uniform voltage plateau in a strongly excitatory delayed LIF population](#72-convergence-to-a-uniform-voltage-plateau-in-a-strongly-excitatory-delayed-lif-population) |
| 73 | [An exact positive image measure for the first spike at a logarithmic boundary](#73-an-exact-positive-image-measure-for-the-first-spike-at-a-logarithmic-boundary) |
| 74 | [Exponential relaxation for an age-dependent spiking population without a small-coupling bound](#74-exponential-relaxation-for-an-age-dependent-spiking-population-without-a-small-coupling-bound) |
| 75 | [A fold of firing cycles in the original Hodgkin–Huxley axon](#75-a-fold-of-firing-cycles-in-the-original-hodgkinhuxley-axon) |
| 76 | [An isolated periodic orbit in the two-cell Matsuoka half-center](#76-an-isolated-periodic-orbit-in-the-two-cell-matsuoka-half-center) |
| 77 | [A Smale horseshoe in unforced Hodgkin–Huxley](#77-a-smale-horseshoe-in-unforced-hodgkinhuxley) |
| 78 | [Where the FitzHugh–Nagumo two-pulse branch ends](#78-where-the-fitzhughnagumo-two-pulse-branch-ends) |
| 79 | [Sharp stability radius for a FitzHugh–Nagumo pulse on a cylindrical axon](#79-sharp-stability-radius-for-a-fitzhughnagumo-pulse-on-a-cylindrical-axon) |
| 80 | [Does the two-to-three-spike homoclinic curve close in Hindmarsh–Rose?](#80-does-the-two-to-three-spike-homoclinic-curve-close-in-hindmarshrose) |
| 81 | [A three-spike maximal canard in piecewise-linear Morris–Lecar](#81-a-three-spike-maximal-canard-in-piecewise-linear-morrislecar) |
| 82 | [The SNIC surface in the planar piecewise-linear Morris–Lecar model](#82-the-snic-surface-in-the-planar-piecewise-linear-morrislecar-model) |
| 83 | [A mixed-type torus canard in the Leidenator elliptic burster](#83-a-mixed-type-torus-canard-in-the-leidenator-elliptic-burster) |
| 84 | [Chaos in the potassium-slow Hodgkin–Huxley mixed-mode regime](#84-chaos-in-the-potassium-slow-hodgkinhuxley-mixed-mode-regime) |
| 85 | [Does a bistable front still propagate when outgoing branches merge close to the junction?](#85-does-a-bistable-front-still-propagate-when-outgoing-branches-merge-close-to-the-junction) |
| 86 | [Which multiport measurements identify all rates of a passive compartment chain?](#86-which-multiport-measurements-identify-all-rates-of-a-passive-compartment-chain) |
| 87 | [Is 9/4 the sharp universal eigenvalue-ratio constant for a clamped cable tree?](#87-is-94-the-sharp-universal-eigenvalue-ratio-constant-for-a-clamped-cable-tree) |
| 88 | [Which metric trees are uniquely determined by all-leaf measurements with nonstandard junction laws?](#88-which-metric-trees-are-uniquely-determined-by-all-leaf-measurements-with-nonstandard-junction-laws) |
| 89 | [Does balanced branching maximize terminal conductance for sufficiently many leaves?](#89-does-balanced-branching-maximize-terminal-conductance-for-sufficiently-many-leaves) |
| 90 | [Which compartment tree maximizes terminal conductance at fixed matching number br+2?](#90-which-compartment-tree-maximizes-terminal-conductance-at-fixed-matching-number-br2) |
| 91 | [Can an optimal branched wiring plan have arbitrarily long paths to its terminals?](#91-can-an-optimal-branched-wiring-plan-have-arbitrarily-long-paths-to-its-terminals) |
| 92 | [Full-support equilibria under substitution into a CTLN skeleton](#92-full-support-equilibria-under-substitution-into-a-ctln-skeleton) |
| 93 | [The dense-side vanishing window for directed flag H₁](#93-the-dense-side-vanishing-window-for-directed-flag-h₁) |
| 94 | [Short-cycle counts in the cortical small-world torus model](#94-short-cycle-counts-in-the-cortical-small-world-torus-model) |
| 95 | [All-or-almost-nothing recruitment in a random geometric threshold network](#95-all-or-almost-nothing-recruitment-in-a-random-geometric-threshold-network) |
| 96 | [Rapid mixing for the loopless directed degree-preserving switch chain](#96-rapid-mixing-for-the-loopless-directed-degree-preserving-switch-chain) |
| 97 | [The leading constant for zero forcing in a random regular network](#97-the-leading-constant-for-zero-forcing-in-a-random-regular-network) |
| 98 | [Do equally rate-limited Poisson neurons optimally use equally many firing levels?](#98-do-equally-rate-limited-poisson-neurons-optimally-use-equally-many-firing-levels) |
| 99 | [Growth rate of the optimal Poisson alphabet at high peak intensity](#99-growth-rate-of-the-optimal-poisson-alphabet-at-high-peak-intensity) |
| 100 | [The bounded term in low-cost Poisson photon efficiency](#100-the-bounded-term-in-low-cost-poisson-photon-efficiency) |
| 101 | [Fixed-density place fields from a modular grid code](#101-fixed-density-place-fields-from-a-modular-grid-code) |
| 102 | [Seven neurons: must a locally good code be open convex or closed convex?](#102-seven-neurons-must-a-locally-good-code-be-open-convex-or-closed-convex) |
| 103 | [Can closed embedding dimension exceed the number of neurons?](#103-can-closed-embedding-dimension-exceed-the-number-of-neurons) |
| 104 | [Does every open-convex code admit a polytope realization?](#104-does-every-open-convex-code-admit-a-polytope-realization) |
| 105 | [Is open-convex receptive-field recognition decidable in dimension three?](#105-is-open-convex-receptive-field-recognition-decidable-in-dimension-three) |
| 106 | [Are missing-pattern links collapsible for every oriented-matroid neural code?](#106-are-missing-pattern-links-collapsible-for-every-oriented-matroid-neural-code) |
| 107 | [Does a multidimensional online Kohonen map converge to a point?](#107-does-a-multidimensional-online-kohonen-map-converge-to-a-point) |
| 108 | [Local stability of the square-grid equilibrium of the Kohonen mean ODE](#108-local-stability-of-the-square-grid-equilibrium-of-the-kohonen-mean-ode) |
| 109 | [Does logarithmic cooling almost surely order a Kohonen chain?](#109-does-logarithmic-cooling-almost-surely-order-a-kohonen-chain) |
| 110 | [Almost-global convergence of similarity matching for 0<τ<1/2](#110-almost-global-convergence-of-similarity-matching-for-0τ12) |
| 111 | [Does the attracting BCM cycle end in a homoclinic orbit?](#111-does-the-attracting-bcm-cycle-end-in-a-homoclinic-orbit) |
| 112 | [Can the biological and normalized Oja rules be coupled for all time?](#112-can-the-biological-and-normalized-oja-rules-be-coupled-for-all-time) |
| 113 | [Can a persistent sparse-coding neuron have arbitrarily long silent intervals?](#113-can-a-persistent-sparse-coding-neuron-have-arbitrarily-long-silent-intervals) |
| 114 | [Are there spurious attracting directions in overcomplete fourth-cumulant learning?](#114-are-there-spurious-attracting-directions-in-overcomplete-fourth-cumulant-learning) |
| 115 | [A deterministic large-network limit with active pair-based STDP](#115-a-deterministic-large-network-limit-with-active-pair-based-stdp) |
| 116 | [Must bounded nonlinear Gauss–Newton target propagation converge?](#116-must-bounded-nonlinear-gaussnewton-target-propagation-converge) |
| 117 | [Is the directed equilibrium-propagation update a descent direction beyond the four-neuron example?](#117-is-the-directed-equilibrium-propagation-update-a-descent-direction-beyond-the-four-neuron-example) |
| 118 | [Can a homogeneous nonlinear TD predictor repeatedly escape the reward bound?](#118-can-a-homogeneous-nonlinear-td-predictor-repeatedly-escape-the-reward-bound) |
| 119 | [Constant-gain nonlinear Zap Q-learning: does its limiting mean-square error scale as α?](#119-constant-gain-nonlinear-zap-q-learning-does-its-limiting-mean-square-error-scale-as-α) |
| 120 | [Finite-time convergence of quantile TD when the fixed point is a set](#120-finite-time-convergence-of-quantile-td-when-the-fixed-point-is-a-set) |
| 121 | [Joint convergence of a learned source trace and the values it updates](#121-joint-convergence-of-a-learned-source-trace-and-the-values-it-updates) |
| 122 | [Can off-policy differential TD with one global clock diverge almost surely?](#122-can-off-policy-differential-td-with-one-global-clock-diverge-almost-surely) |
| 123 | [Can averaged linear TD attain the minimax effective-horizon dependence?](#123-can-averaged-linear-td-attain-the-minimax-effective-horizon-dependence) |
| 124 | [A conjectured sample-complexity lower bound for learning Q* without resets](#124-a-conjectured-sample-complexity-lower-bound-for-learning-q-without-resets) |

<!-- target-index:end -->

## Open mathematical conjectures (added 2026-11-29)

Targets 6 to 124 are open conjectures, not results. Each is a precise
mathematical statement from theoretical or computational neuroscience that
could be written in Lean 4. They come from a literature screen run with AI
search agents in November 2026. Each entry keeps the statement as found, the
source identifiers, the open check made at the time (citing papers and later
work), what counts as solving it, and a first note on how hard it is to state
in Lean. Numbers written as #N inside an entry are screening-list numbers,
given in each entry's Status line. In target 6, "the precedent" is the
zero-margin case (the Krauth–Mézard conjecture at κ = 0), now proved: Ding and
Sun's lower bound (arXiv:1809.07742) and Huang's upper bound (arXiv:2404.18902),
each conditional on a numerical check, with both checks certified by Shmalo
(arXiv:2607.11010, preprint). "Confidence" in an open check is the
screen's own estimate, not a guarantee: confirm that nobody has settled a
target before claiming it.

Three screened conjectures are not repeated here because work on them is
already in results/: dense associative memory capacity (proved,
results/dense-am-capacity/), SCS global stability (partial,
results/scs-global-stability/) and the tree committee machine (partial,
results/tree-committee-k3/).

## 6. Ising perceptron capacity with a margin

- **Status.** Open conjecture, not a result (screening list #7).
- **Claim.** For margin κ > 0, the capacity of the ±1-weight perceptron (patterns must be stored with margin κ, a model of noise-robust binary synapses) equals the Krauth–Mézard prediction α*(κ), the zero-entropy point of the replica-symmetric formula.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gardner & Derrida 1988; Krauth & Mézard 1989.
- **Open check.** Appears open. The κ = 0 case is settled (see the precedent). Nakajima proved uniqueness of the replica-symmetric saddle point for all κ ≥ 0 (arXiv:2512.23195), and a sharp threshold sequence exists (Nakajima & Sun 2022, arXiv:2204.03469). I found no matching bounds for κ > 0; check.
  - Audit note (Nov 25): Huang's positive-margin upper bound holds only under margin-dependent numerical conditions nobody has verified; the lower bound and certified check exist at zero margin only.
- **Test.** a proof (with certified numerics where needed) that the capacity equals the Krauth-Mezard value for a stated range of positive margins, or a proof that it differs.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 7. Pinwheel density equals π

- **Status.** Open conjecture, not a result (screening list #11).
- **Claim.** In species with columnar orientation maps, the number of pinwheels per hypercolumn area is π.
- **Kind.** Theorem (open conjecture).
- **Sources.** Kaschube et al. 2010, Science 330:1113.
- **Open check.** Disputed (Meng, Tanaka & Poon 2012 comment, doi:10.1126/science.1205737); species values vary. A marsupial fits the pinwheel picture (Jung et al. 2022, Sci Adv, doi:10.1126/sciadv.abn0954). On the math side, Gaussian random fields give π, and a thin spectrum is not required (Afgoustidis 2015, doi:10.1186/s13408-015-0022-9).
  - Audit note (Nov 25): wallaby pinwheel density was measured at 2.62 ± 0.40, below π (doi:10.1126/sciadv.abn0954).
- **Test.** a proof that the long-range interaction model, or a stated model class beyond Gaussian random fields, has expected pinwheel density exactly pi, or a counterexample; on the data side, remeasured public maps give per-species intervals that include or exclude pi.
- **Lean.** Statable only for one fixed model (first-pass reading).
- **Data.** None for the model version; the data side of the test needs public orientation maps.

## 8. Rigorous tempotron capacity

- **Status.** Open conjecture, not a result (screening list #17).
- **Claim.** For random spike-pattern classification, the tempotron has a finite capacity per synapse as N→∞, equal to the value given by the statistical-mechanics and extreme-value calculation, which grows weakly with stimulus duration.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gütig & Sompolinsky 2006, Nature Neuroscience; Rubin, Monasson & Sompolinsky 2010 (arXiv:1010.5496).
- **Open check.** No rigorous proof found. The literature cites "about 3 bits per synapse" from simulation and replica-style analysis.
- **Test.** a proof of matching upper and lower bounds on capacity per synapse for a discrete-time tempotron with T time bins that agree with the statistical-mechanics value, or a proof that the capacity differs from it.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 9. The memory frontier for complex synapses

- **Status.** Open conjecture, not a result (screening list #19).
- **Claim.** At early times (below about M/r), either some Markov-chain synapse model with M internal states reaches Lahiri & Ganguli's memory envelope, or a strictly tighter bound holds there. (Restated after the audit: the 2013 paper already proves the envelope and shows it is tight at late times; the authors suspect it is not reachable at early times.)
- **Kind.** Theorem (open conjecture).
- **Sources.** Lahiri & Ganguli 2013, NeurIPS ("A memory frontier for complex synapses"). It is related to Fusi & Abbott 2007 (doi:10.1038/nn1859) and Benna & Fusi 2016 (doi:10.1038/nn.4401). Benna & Fusi reach near-linear scaling with non-Markov, bidirectionally coupled variables.
- **Open check.** Open at early times. The audit read the full 2013 paper: tightness is proved only beyond about M/r, and no later paper settles the early-time case.
- **Test.** a proof that some family of M-state Markov synapses reaches the envelope up to a constant factor at times below M/r, or a proof of a strictly tighter upper bound at those times.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 10. Feedback alignment converges in deep nonlinear networks

- **Status.** Open conjecture, not a result (screening list #24).
- **Claim.** Feedback alignment with fixed random feedback weights drives training loss to zero for wide deep ReLU networks (three or more layers) under squared loss, as backpropagation does in the same regime.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lillicrap et al. 2016, Nature Communications.
- **Open check.** Partly proven. Proofs exist for deep linear networks (Girotti, Mitliagkas & Gidel 2021, arXiv:2110.10815) and for overparameterized two-layer networks (Song, Xu & Lafferty 2021, arXiv:2106.06044). I found no proof for deep nonlinear networks.
- **Test.** a proof that feedback alignment drives training loss to zero for ReLU networks with three or more layers under stated width conditions, or an explicit counterexample or proof of failure in that regime.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial, 2026-11-30: zero training loss proved in the NTK parametrization with a trained readout; with the readout frozen, FA makes no progress up to times of order m^(1/8). [results/feedback-alignment-deep/](../results/feedback-alignment-deep/).

## 11. Rigorous existence of the balanced state

- **Status.** Open conjecture, not a result (screening list #29).
- **Claim.** For the van Vreeswijk–Sompolinsky network of binary excitatory and inhibitory neurons with K random inputs, in the limit N→∞ then K→∞, population rates converge to the linear solution of the balance equations, and the state is stable for the parameter range the mean-field theory gives.
- **Kind.** Theorem (open conjecture).
- **Sources.** van Vreeswijk & Sompolinsky 1996, Science; 1998, Neural Computation.
- **Open check.** Open as a theorem as far as I found. Gu et al. 2018 (doi:10.3389/fncom.2018.00047) proved that a related integrate-and-fire network under Poisson drive has a negative largest Lyapunov exponent, so it is not chaotic. That makes the binary model's chaos claim model-specific. Baker, Zhu & Rosenbaum 2020 give proofs about semi-balanced states in rate models. *Check for a mean-field limit theorem before posting.*
  - Audit note (Nov 25): Quiñinao & Touboul (arXiv:2501.11769) still state convergence to the balanced regime as a conjecture and prove only a one-dimensional case. Rigorous limits exist for other models (MacLaurin & Vilanova, arXiv:2412.17273), not for the sparse binary network.
- **Test.** a proof that in the sparse binary excitatory-inhibitory network, taking N to infinity and then K to infinity, population rates converge to the solution of the balance equations and the state is stable in the mean-field parameter range, or a proof that this fails.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 12. Only strict saddles in the predictive coding energy

- **Status.** Open conjecture, not a result (screening list #31).
- **Claim.** For predictive coding networks, every saddle point of the equilibrated energy (the energy after the activities have relaxed) is strict, meaning its Hessian has at least one negative eigenvalue.
- **Kind.** Theorem (open conjecture).
- **Sources.** Innocenti, Achour, Singh & Buckley 2024, NeurIPS (arXiv:2408.11979). They prove that for deep linear networks the saddle at the origin and other non-strict saddles of the squared-error loss become strict in the equilibrated energy.
- **Open check.** Open. The 2024 paper states "we conjecture that all the saddles of the equilibrated energy are strict." Follow-up papers by the same group build on the result but do not prove it: Innocenti et al. 2025 (arXiv:2505.13124) and Innocenti, Achour & Bogacz 2026 (arXiv:2602.07697).
  - Open check (Nov 25): searched paper index and web for proofs or counterexamples of the strict-saddle conjecture for the equilibrated predictive coding energy, and citing papers of Innocenti et al. 2024; nothing settles it. The closest recent paper, Innocenti, Achour & Bogacz 2026 (arXiv:2602.07697), studies infinite width and depth limits and gradient alignment with backprop, not the saddle classification.
- **Test.** There is a proof that every saddle of the equilibrated energy of deep linear networks is strict, or an explicit non-strict saddle (in a linear or nonlinear network) that can be checked by computing the gradient and Hessian.
- **Why it matters.** Strict saddles are easy for gradient descent to escape, so a proof would explain why predictive coding, one of the main biologically plausible alternatives to backpropagation, trains deep networks reliably where backprop faces flat saddles.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.
- **Result.** Disproved on 2026-11-30, with proofs for generic noisy data and wide last hidden layers: [results/pc-strict-saddles/](../results/pc-strict-saddles/).

## 13. Mean-field limit of random networks with heavy-tailed synapses

- **Status.** Open conjecture, not a result (screening list #32).
- **Claim.** Take n rate neurons with random couplings J_ij = g_ij / n^(1/α), where g_ij has symmetric power-law tails with index α between 0 and 2. As n grows, each neuron's input converges to a self-consistent symmetric α-stable process, and the network converges (averaged over couplings, and for almost every coupling draw) to the corresponding limit equation. In addition, the limit equation has a unique solution for α < 1 and for nonlinear leak terms.
- **Kind.** Theorem (open conjecture).
- **Sources.** Touboul 2026, "Universality in randomly connected neural networks: old and new on a conjecture of Geman and Hwang" (arXiv:2610.38893). The paper proves that the limit equation has a solution for every α in (0,2) and that it is unique for α in [1,2) when the leak is affine.
- **Open check.** Open. Touboul 2026 states that convergence of the network to this limit, averaged or quenched, is open, as is uniqueness for α < 1 or nonlinear leak. The paper is from October 2026 and I found no follow-up.
- **Test.** There is a proof that the finite network converges to the stable-process limit on finite time intervals (averaged over couplings is enough for a first result), or a proof or disproof of uniqueness of the limit for α < 1 or nonlinear leak.
- **Why it matters.** Measured synaptic weights are heavy-tailed, while all rigorous mean-field theory (and the classic chaos transition) assumes Gaussian-like weights. This would be the first rigorous limit theorem for the heavy-tailed case.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 14. Convexity of neural codes with four maximal codewords

- **Status.** Open conjecture, not a result (screening list #34).
- **Claim.** A combinatorial neural code with at most four maximal codewords is convex (realizable by convex open place fields in Euclidean space) if and only if it has no local obstructions and no wheels.
- **Kind.** Theorem (open conjecture).
- **Sources.** Conjecture of Amzi Jeffs, stated as Conjecture 1.1 in Ahmed, Crepeau, Flores, Isekenegbe, Perez & Shiu 2025 (arXiv:2510.20323). Background: Curto et al. (arXiv:1508.00150); the first non-convex code with no local obstructions, Lienkaemper, Shiu & Woodstock (arXiv:1509.03328); the three-maximal-codeword case, Johnston, Shiu & Spinner (arXiv:2008.13192).
- **Open check.** Open in five of twenty cases. Ahmed et al. 2025 sort codes by the nerve of their maximal codewords (cases L9 to L28), prove the conjecture for L9 to L23 and for minimal codes in L24, and state that non-minimal L24 codes and all of L25 to L28 remain open. The same paper notes that the analogous question for five or more maximal codewords is open and lists 96 codes on 6 neurons whose convexity is unknown. I found no later paper.
- **Test.** The conjecture is proved for the remaining cases (non-minimal L24 codes and all of L25 to L28), or someone exhibits a code with at most four maximal codewords that has no local obstructions and no wheels and is provably not convex.
- **Why it matters.** Convex codes are the mathematical model of place-cell activity. This would give a complete, checkable test for convexity in the first case where the older test (local obstructions alone) is known to fail.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial: one non-minimal L25 family classified (and a known L26 family re-derived), see [results/four-maximal-convexity/](../results/four-maximal-convexity/).

## 15. Phase transition and metastability of Galves-Löcherbach spiking systems on lattices

- **Status.** Open conjecture, not a result (screening list #35).
- **Claim.** For the interacting spiking-neuron system of Galves and Löcherbach with nearest-neighbour coupling and leak rate γ on the lattice Z^d with d at least 2, there is a critical leak rate γ_c(d): below it activity survives forever with positive probability, above it every neuron stops spiking. In finite boxes below γ_c, the time to extinction divided by its mean converges to an exponential law (metastability). In one dimension, metastability holds for every γ below γ_c, not only for small γ.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ferrari, Galves, Grigorescu & Löcherbach prove the phase transition in one dimension (arXiv:1802.07829). André proves metastability in one dimension for small γ (arXiv:1905.07053). André & Planche treat large γ and the complete graph (arXiv:1910.00055). Romaro, Najman & André give numerical evidence in two and three dimensions (arXiv:1911.02609).
- **Open check.** Open. The July 2026 review by André & Laxa (arXiv:2607.05652) lists the d-dimensional lattice as unproved, though "almost certainly not out of reach", and lists trees, power-law graphs and Erdős-Rényi graphs as harder open cases.
- **Test.** There is a proof of the phase transition on Z^d for some d of 2 or more. The full item also needs a proof of metastability for all γ below γ_c, in one dimension and above.
- **Why it matters.** This is the main mathematically rigorous model of interacting spiking neurons. The results would show that its "active versus silent" transition and long-lived activity are not artifacts of one dimension.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 16. Two-cycles dominate, and the critical symmetry, in asymmetric networks

- **Status.** Open conjecture, not a result (screening list #36).
- **Claim.** In a fully connected network of N binary neurons with synchronous updates and random couplings of symmetry η (η = 1 symmetric, η = 0 fully asymmetric), the number of limit cycles of length L grows like exp(N Σ_L). Conjecture: Σ_2 is larger than Σ_L for every other L whenever η > 0, so cycles of length 2 always outnumber every other fixed length. Second claim: there is a critical symmetry η_c, estimated between about 0.32 and 0.39, below which exponentially long cycles (chaos) take over. Find η_c exactly.
- **Kind.** Theorem (open conjecture).
- **Sources.** Hwang, Folli, Lanza, Parisi, Ruocco & Zamponi 2019 (arXiv:1810.09325). They compute Σ_L only for L up to 3, state the conjecture on Σ_2, and give two estimates of the transition (η_c about 0.39 and a refined 0.32). Bastolla & Parisi 1998 found about 0.33 numerically (arXiv:cond-mat/9803224). See also Folli et al. 2018 (doi:10.1016/j.neunet.2018.04.003).
- **Open check.** Open, check. The conjecture is stated in Hwang et al. 2019 and I found no later calculation beyond L = 3: Hwang et al. 2020 treat diluted networks (arXiv:2001.00262) and Kumar et al. 2026 build networks with many cycles by design (arXiv:2605.24611). Martorell, Calvo, Annibale & Muñoz 2023 (arXiv:2312.12039) note that for non-reciprocal networks there is still no general framework to count limit cycles and chaotic states. The supporting source for the exact conjecture is from 2019, older than ideal.
- **Test.** Σ_L is derived for general L and the inequality Σ_2 > Σ_L is proved for all η > 0 (or an L and η are exhibited where it fails), and η_c is obtained as the solution of an explicit equation.
- **Why it matters.** Real synaptic connectivity is partly asymmetric. This fixes how much asymmetry an attractor network tolerates before its dynamics turn chaotic, a basic number that is still only known from small simulations and a low-order calculation.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 17. Does the cap process of the assembly calculus converge in two or more dimensions?

- **Status.** Open conjecture, not a result (screening list #37).
- **Claim.** In the continuous α-cap process, a set A_t of measure α in d-dimensional space is replaced at each step by the set of measure α containing the points with the most input from A_t through a distance-dependent kernel. In one dimension the process converges to a single interval. Question: in dimension 2 and higher, does the process always converge, and is the limit always a single ball?
- **Kind.** Theorem (open conjecture).
- **Sources.** Reid & Vempala 2022, "The k-Cap Process on Geometric Random Graphs" (arXiv:2203.12680). They prove one-dimensional convergence of the continuous process and concentration of the discrete process in a small ball.
- **Open check.** Open, check. Reid & Vempala 2022 leave the higher-dimensional continuous process open and remark that even in the plane the behaviour "seems significantly more complicated"; they also leave open general edge kernels and graphs with power-law degrees. I searched for follow-ups (including later papers by the same group on assemblies) and found none on this question.
- **Test.** There is a proof that the process converges to a single ball in dimension 2 or higher for a stated class of kernels, or an explicit starting set whose orbit provably does not converge to a single ball (for example a stable two-blob state or a cycle).
- **Why it matters.** The cap operation (the k most excited neurons fire) is the basic step of the assembly calculus, a leading formal model of how neuron assemblies compute. Convergence in realistic dimensions is what makes assemblies well defined.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial since 2026-11-30: [results/cap-process-convergence/](../results/cap-process-convergence/).

## 18. Exact critical connectivity for global synchrony of Kuramoto oscillators

- **Status.** Open conjecture, not a result (screening list #38).
- **Claim.** For n identical Kuramoto oscillators coupled along the edges of a graph, let μ_c be the smallest fraction such that every graph in which each node is connected to at least a fraction μ_c of the others synchronizes from almost every starting state. Determine μ_c. Current knowledge: 0.6929 ≤ μ_c < 0.75.
- **Kind.** Theorem (open conjecture).
- **Sources.** Townsend, Stillman & Strogatz 2020 suggested μ_c = 0.75 (arXiv:1906.10627). Upper bounds: Lu & Steinerberger (arXiv:1911.12336), then Kassabov, Strogatz & Townsend proved μ_c ≤ 0.75 (arXiv:2105.11406). Lower bound from circulant networks: Yoneda, Tatsukawa & Teramae (arXiv:2104.05954).
- **Open check.** Open and moving fast. O'Keeffe, October 2026 (arXiv:2610.21271) states that μ_c is only known to satisfy 11/16 ≤ μ_c < 3/4 and raises the lower bound to about 0.6929 with networks verified by interval arithmetic. The old guess of 0.75 was refuted in August 2026 by Lepsveridze & Zhang, who show that connectivity 3/4 minus a small unspecified constant already forces synchrony (arXiv:2608.20010). There is no longer a conjectured value.
- **Test.** Matching upper and lower bounds on μ_c are proved. Any rigorous improvement of either bound is publishable partial progress.
- **Why it matters.** It is the cleanest form of the question "how densely must oscillating units be wired before in-phase synchrony is the only stable outcome", which underlies models of neural rhythms. The link to neuroscience is indirect, since the result is about idealized identical oscillators.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 19. Analytic capacity of Hebbian unlearning ("dreaming")

- **Status.** Open conjecture, not a result (screening list #39).
- **Claim.** Start from a Hopfield network with Hebbian couplings and repeatedly "unlearn" the states the network falls into from random starts (the Hopfield-Feinstein-Palmer rule). Simulations show that this raises the storage capacity several-fold and enlarges the basins of attraction. Open problem: derive, in the large-N limit and without fitted parameters, the critical load of this original rule and the optimal amount of unlearning.
- **Kind.** Theorem (open conjecture).
- **Sources.** Hopfield, Feinstein & Palmer 1983, Nature (doi:10.1038/304158a0). Benedetti, Ventura, Marinari, Ruocco & Zamponi 2022 characterize the rule numerically and compare it with a symmetric perceptron (arXiv:2201.00032).
- **Open check.** Open in its original form, check. Benedetti, Carillo, Marinari & Mézard 2023 (arXiv:2308.13445) note that the original scheme does not lend itself easily to analytical understanding and solve a simplified "eigenvector dreaming" version instead. Later papers also treat variants, not the original rule: Takeuchi, Takahashi & Kabashima 2026 (arXiv:2602.08428), Fachechi, Agliari & Barra 2019 (doi:10.1016/j.neunet.2019.01.006) and Serricchio et al. 2025 (doi:10.1016/j.neunet.2025.107216).
- **Test.** There is an analytic derivation, with no fitted parameters, of the critical load and the optimal number of unlearning steps for the original rule, and its predictions agree with simulations extrapolated to large N.
- **Why it matters.** Unlearning is the oldest concrete proposal for what sleep does to memory networks. A real theory would say how much "dreaming" is optimal and why the rule works, which is known only from simulation.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 20. Proper sources always die in threshold-linear networks

- **Status.** Open conjecture, not a result (screening list #40).
- **Claim.** In a combinatorial threshold-linear network (CTLN) with parameters in the legal range, let j be a proper source of the graph: a node with no incoming edges and at least one outgoing edge. Then the activity x_j(t) tends to zero as time goes to infinity, for every initial condition.
- **Kind.** Theorem (open conjecture).
- **Sources.** Open Question 13 in Curto & Morrison 2023, "Graph rules for recurrent neural network dynamics" (extended version arXiv:2301.12638), based on numerical experiments. It is known that proper sources never appear in a fixed-point support, but that does not imply their activity decays.
- **Open check.** Open, check. Curto & Morrison 2023 report some partial progress and say "the general conjecture remains open." Later CTLN papers I found address other questions: Geneson's counterexamples to two sister conjectures (arXiv:2511.05517, arXiv:2607.21396) and Curto's 2025 theorems that removing a dominated node preserves fixed points (arXiv:2510.05098), which is about fixed points, not about decay of activity.
- **Test.** The statement is proved for all graphs and all legal parameters, or an explicit CTLN and initial condition are exhibited in which a proper source provably stays active forever.
- **Why it matters.** CTLNs are the main model in which a network's dynamics can be read from its wiring diagram, but the proved "graph rules" only concern fixed points. This would be a first rule that controls the full dynamics, and it would justify pruning source neurons when predicting attractors.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.
- **Result.** Proved for every graph on 2026-11-30: [results/ctln-proper-sources/](../results/ctln-proper-sources/).

## 21. Prove that the "baby chaos" network is chaotic

- **Status.** Open conjecture, not a result (screening list #41).
- **Claim.** The five-neuron CTLN called "baby chaos" has only unstable fixed points, and simulations show four irregular attractors, one for each embedded 3-cycle. Prove that these attractors are chaotic in the same sense as the Lorenz or Rössler attractors.
- **Kind.** Theorem (open conjecture).
- **Sources.** Open Question 12 in Curto & Morrison 2023 (extended version arXiv:2301.12638), which shows the network and its attractors.
- **Open check.** Open, check. Curto & Morrison 2023 list it as an open problem ("Prove that the baby chaos network ... is chaotic"). I found no later paper proving chaos in any CTLN.
- **Test.** There is a rigorous proof of chaos for this network at the stated parameters (for example a topological horseshoe, which gives positive topological entropy), or a proof that the attractor is in fact periodic or quasi-periodic.
- **Why it matters.** Chaos in threshold-linear networks is observed everywhere in simulation and never proved. A rigorous proof for the smallest known example would give the field its first certified chaotic network and a reusable method.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 22. Low tensor rank learning in nonlinear RNNs

- **Status.** Open conjecture, not a result (screening list #79).
- **Claim.** When a nonlinear RNN with rank-R initial weights is trained by gradient descent on a task with m-dimensional input and d-dimensional output, the stack of weight matrices across training steps has numerical tensor rank bounded by a polynomial in R, m and d that does not grow with the number of neurons.
- **Kind.** Theorem (open conjecture).
- **Sources.** Pellegrino, Cayco-Gajic & Chadwick 2023 (arXiv:2308.11567) proved the bound (2R+m+d)^2 for linear RNNs, gave only singular-value bounds for nonlinear ones, and observed low tensor rank in motor-learning recordings and in trained nonlinear networks. Schuessler et al. 2020 (arXiv:2006.11036) first showed that training changes connectivity by low-rank matrices.
- **Open check.** Open. The source paper proves the linear case only. Ger & Barak 2026 (arXiv:2605.04115) write that a theoretical understanding of learning in low-rank RNNs remains elusive, and derive low-dimensional learning equations that are exact for linear networks and asymptotically exact for nonlinear ones in the large-network Gaussian limit. That is a natural starting point but not the bound. I found no later paper that proves or refutes it.
- **Test.** A proof of a size-independent polynomial bound on tensor rank for a stated class of nonlinear RNNs (for example the large-network Gaussian limit with a smooth activation), or an explicit family of trained networks whose tensor rank at a fixed tolerance grows with the number of neurons.
- **Why it matters.** A proven bound would justify fitting low-tensor-rank models to neural recordings made during learning, and would tell experimenters how few connectivity dimensions they should expect to change.
- **Lean.** Statable, but needs ODE, PDE or measure machinery that Mathlib only partly has (first-pass reading).
- **Data.** None needed; this is a mathematical statement.

## 23. How feedforward is the fly brain? A certified bound

- **Status.** Open conjecture, not a result (screening list #92).
- **Claim.** The best known ordering of the neurons of the FlyWire brain, which maximises how many of its 41,912,141 synapses point "forward", is within 1% of the true optimum.
- **Kind.** Theorem (open conjecture).
- **Sources.** The FlyWire Minimum Feedback Challenge, posted December 2024 (challenge page), asks for the most feedforward ordering of the connectome of Dorkenwald et al. 2024 (doi:10.1038/s41586-024-07558-y). Network background is in Lin et al. 2024, Nature (doi:10.1038/s41586-024-07968-y).
- **Open check.** Open. Vahidi 2025 (arXiv:2506.13799) reports heuristics that beat earlier top entries but gives no upper bound, so nobody knows how far the best ordering is from optimal. My search to November 2026 found only general theory on feedback arc sets, no bound or optimality certificate for this graph. Check the current best score on the challenge page before starting.
- **Test.** Someone produces an ordering together with a machine-checkable upper bound on the forward weight (for example a weighted packing of edge-disjoint cycles, or an LP dual solution) and the gap between the two is under 1%. That proves the statement. Finding an ordering more than 1% better than the published best disproves it. An exact optimum with proof settles it completely.
- **Why it matters.** It would replace a leaderboard score with a proven number for how much feedback a whole brain must contain, a basic quantity for theories of recurrent computation.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 24. Self-sustained oscillations in the voltage–conductance population equation

- **Status.** Open conjecture, not a result (screening list #99).
- **Claim.** The kinetic voltage–conductance population equation for integrate-and-fire neurons has a nonconstant periodic solution for some parameter values.
- **Kind.** Theorem (open conjecture).
- **Sources.** Listed as open by Carrillo & Roux 2025, section 7.6, and catalogued as AIM open problem 354 (AIM 354).
- **Open check.** Open. The AIM catalog lists it as open, last checked Sep 22, 2026. Its sibling, the delayed NNLIF case (#33 here, AIM 353), was marked solved on Oct 2, 2026, with an AI-written bifurcation proof that no human has reviewed yet.
  - Audit note (Nov 29): a complete proof is already claimed. AIM pull request #190 (Kaiwen Jin, Nov 12, 2026, AI-assisted, no review yet) proves existence for positive parameters chosen in a small-noise regime, with no explicit values and no stability. Still open: explicit certified parameters, stability, prescribed parameters. Details in results/voltage-conductance-periodic/NOVELTY.md on branch feat/voltage-conductance-periodic.
- **Test.** a proof that such a periodic solution exists (ideally with explicit parameters or a computer-assisted certificate), or a proof that none exists.
- **Why it matters.** It would prove that a standard population model of spiking neurons can generate rhythms on its own, a mechanism usually shown only in simulations.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 25. Projection-rule Hopfield false-memory rate (Kalai–Linial–Odlyzko conjecture)

- **Status.** Open conjecture, not a result (screening list #100).
- **Claim.** Store r ≤ n−1 random ±1 memories in an n-neuron projection-rule Hopfield network. The probability that their span contains a spurious ±1 sign vector is about 4·C(r,3)·(3/4)^n.
- **Kind.** Theorem (open conjecture).
- **Sources.** Kalai–Linial–Odlyzko conjecture; see the open check below.
- **Open check.** Open. Xie (arXiv:2609.29756, Nov 20, 2026) proves only a weaker O(n^−99) bound; Irmatov's claimed full proof has unresolved issues. scout run searched paper indexes and the web for the last week of arXiv and bioRxiv; nothing settles it.
- **Test.** a proof of the 4·C(r,3)·(3/4)^n rate for all r ≤ n−1, or a disproof.
- **Why it matters.** A proof of the exact rate would give the false-memory rate of the projection-rule network at every load up to capacity.
- **Lean.** Statable in Lean 4 now (first-pass reading, not a formalization).
- **Data.** None needed; this is a mathematical statement.

## 26. Can local fixed-point supports always be combined around a directional cycle?

- **Status.** Open conjecture, not a result (screening list #101).
- **Setting.** Use a combinatorial threshold-linear network on a finite loopless digraph G: x=[Wx+θ1]₊ at equilibrium, Wᵢᵢ=0, Wᵢⱼ=−1+ε for j→i and −1−δ otherwise. Take θ,δ>0 and 0<ε<δ/(1+δ), with the paper’s nondegeneracy condition: every principal I−W_S and every matrix obtained from it by replacing one column by θ1 have nonzero determinant. FP(H) denotes the nonempty positive-coordinate supports of equilibria on the induced subgraph H.
- **Claim.** Partition G into cyclically ordered blocks B₁,…,B_k, k≥3, with no edges between nonadjacent blocks. Each outside vertex sends edges to all or none of any given block. Require each adjacent pair A=Bᵢ, B=Bᵢ₊₁ to be directional from A to B: for every S⊆A∪B meeting A, some j∈S∩A and h∈(A∪B)∖{j} satisfy j→h, h↛j if h∈S, and ℓ→j implies ℓ→h for every ℓ∈S∖{j,h}. If Sᵢ∈FP(G[Bᵢ]) for every i, must ⋃ᵢ Sᵢ belong to FP(G)?
- **Kind.** Theorem (open conjecture).
- **Sources.** Parmelee, Londoño Álvarez, Curto & Morrison, Sequential attractors in combinatorial threshold-linear networks, Conjecture 1.6: “We conjecture that the backward direction of the statement in Theorem 1.5 also holds”. The theorem proves that global supports restrict to nonempty local supports; the conjecture asks for the converse. Source: arXiv:2107.10244.
- **Open check.** Open (check Nov 29, confidence high): Semantic Scholar citing list for arXiv:2107.10244. Londoño Álvarez’s dissertation (2024) (arXiv:2410.11012) distinguishes cyclic unions from more general directional cycles. Her 2026 low-rank gluing paper (arXiv:2606.07336) gives a necessary condition for general gluings and an exact rule for cyclic unions, where all edges to the next component are present. That sufficient condition does not cover the directional cycles in Conjecture 1.6. No general proof or counterexample was found. Spot check (Nov 29): Londoño Álvarez (arXiv:2606.07336) proves the forward, at-most-one-per-block direction for low-rank gluings; the converse for directional cycles is still not proved.
- **Test.** Prove the local-to-global implication for all allowed blocks, or exhibit a legal nondegenerate network and local supports whose union fails the fixed-point equations. The global-to-local direction and the cyclic-union special case are already known.
- **Why it matters.** A positive answer would let one compute all equilibrium supports of these sequence-generating networks from their components. It predicts equilibria, not the existence of a periodic orbit.
- **Lean.** Moderate statement and a good finite counterexample target: a directed adjacency relation, Finsets, real matrices, determinants, and coordinatewise max. No ODE solver or limiting probability is needed.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Proved on 2026-11-30, for nondegenerate parameters: [results/ctln-directional-cycles/](../results/ctln-directional-cycles/).

## 27. Four-state inhibitory pulse coupling on every finite square grid

- **Status.** Open conjecture, not a result (screening list #102).
- **Setting.** Take the ordinary n×n square grid, with horizontal and vertical nearest neighbours and no wraparound. At each integer time update every vertex simultaneously. A vertex of colour 2 or 3 waits if any neighbour has colour 1 (a blink); every other vertex advances by 1 modulo 4.
- **Claim.** For every n≥1 and every initial colouring X₀, there exists a finite t such that Xₜ is constant on the entire grid. This is the four-colour implication of Lyu’s conjecture, not a claim about a torus or a random initial state.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lyu, abstract of the 2026 journal version (oldcitypublishing.com): “on a finite square lattice, arbitrary initial configuration eventually synchronizes under the κ-color FCA if and only if κ = 4.” Source: arXiv:1610.00837.
- **Open check.** Open (check Nov 29, confidence high): Aguirre, Lyu & Sivakoff, July 2024 revision (arXiv:1701.00319) cites the original as [Lyu16] and studies one-dimensional dynamics, not finite two-dimensional squares. Most importantly, the 2026 publication (oldcitypublishing.com) itself still presents the square-lattice claim as a conjecture. Spot check (Nov 29): the 2026 Journal of Cellular Automata version of Lyu's paper still states the square-lattice claim as a conjecture.
- **Test.** Prove eventual constancy uniformly in the choice of grid size and initial colouring (no uniform time bound is required), or exhibit one finite grid with a certified non-synchronizing orbit.
- **Why it matters.** It asks whether a local inhibitory pulse eliminates every phase defect on a two-dimensional network containing cycles. The finite-tree synchronization theorems do not cover squares.
- **Lean.** Low statement cost. A configuration is a function Fin n × Fin n → Fin 4. Define the four-neighbour update, iterate it t times, and quantify over configurations. Fixed-size examples are decidable.
- **Related.** Finite-grid companion of the infinite-lattice FCA item in this round.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 28. Is the six-neuron receptive-field code FiveFac127 open convex?

- **Status.** Open conjecture, not a result (screening list #103).
- **Setting.** For receptive fields U₁,…,Uₙ⊆ℝᵈ define code(U)={{i : x∈Uᵢ} : x∈ℝᵈ}; equality specifies absent patterns as well as present ones. Write 2346 for {2,3,4,6}, etc. Fix C={2346,145,456,12,13,45,46,1,2,3,∅}. Its five maximal words are 2346, 145, 456, 12 and 13.
- **Claim.** Decide whether there exist a finite dimension d and six open convex subsets U₁,…,U₆ of ℝᵈ with code(U)=C.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ruys de Perez, Matusevich & Shiu, Appendix A, “Codes on 6 neurons with 5 to 7 maximal codewords and unknown convexity status”; this is the explicit first code in Appendix A.1, not a four-maximal-word case. Source: arXiv:2108.04995.
- **Open check.** Open (check Nov 29, confidence high): Ahmed et al. (2025), Remark 2.33 (arXiv:2510.20323) revisit the unknown five-maximal-word census. Prabhakar’s September 2026 report, Table 2 and Appendix A (yau-assets.yau-science-awards.org) flags three of its original 96 cases as nonconvex: IDs 499, 505 and 511. The exact code above is ID 127 in the original census data (raw.githubusercontent.com), not one of those three. I found no decision for 127. Spot check (Nov 29): Ahmed et al. (arXiv:2510.20323, Remark 2.33) still call the 96 five-maximal-codeword six-neuron codes unresolved.
- **Test.** Give one explicit exact open-convex realization in any dimension, or prove impossibility in every finite dimension. A failed planar construction is not a negative answer.
- **Why it matters.** This is a small test case with all the atoms specified. Either a construction or a new obstruction would remove a concrete entry from the unresolved classification.
- **Lean.** Use Fin 6 and a literal finset of bit masks. Define code equality by nonemptiness of its atoms in EuclideanSpace ℝ (Fin d), with IsOpen and Convex ℝ on each region. The statement requires little infrastructure.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.
- **Result.** Solved on 2026-11-30: open convex, realized in ℝ³ and not in ℝ², so its minimal open embedding dimension is 3: [results/fivefac127-convex/](../results/fivefac127-convex/).

## 29. Does an ordinary cross-entropy actor reach the optimal policy value with an exact critic?

- **Status.** Open conjecture, not a result (screening list #104).
- **Setting.** Let πₜ(a|s)=softmax(θₜ(s,·))ₐ. The critic supplies the exact discounted action value Q^{πₜ}. Let gₜ(s) be its first maximizing action in a fixed order. Simultaneously at every state set θₜ₊₁(s,a)=θₜ(s,a)+ηd(s)[1{a=gₜ(s)}−πₜ(a|s)]. Rewards are bounded and 0<γ<1. This is U_CE in Eq. (13), not U_MCE in Eqs. (14)–(15).
- **Claim.** In every finite discounted MDP with a unique optimal action at each state, start with arbitrary finite logits. For uniform state weights d(s)=1/|S| and any fixed 0<η≤1, does ‖Q^{πₜ}−Q*‖∞→0 for the unmodified cross-entropy update? This asks about values, not convergence of the logits to finite numbers.
- **Kind.** Theorem (open conjecture).
- **Sources.** Laroche & Tachet des Combes, §3.1, on U_CE: “We conjecture its convergence and global optimality to be true, but they remain an open problem.” Source: arXiv:2202.07496.
- **Open check.** Open (check Nov 29, confidence high): Proposition 1 already disproves monotone improvement for U_CE. Theorem 3 proves convergence for the modified actor, which penalizes all non-greedy actions equally. Yang, Li & Wang (AAMAS 2026) (doi:10.65109/SOOJ3168) cite the paper in work on observation unlearning, not a convergence analysis of Eq. (13). I found no later proof for the unmodified update. Spot check (Nov 29): no proof or counterexample for the unmodified update found in later work.
- **Test.** Prove optimality in value from every finite initialization, or give an MDP, step and initialization for which it fails. One value-decreasing step is not a counterexample to eventual optimality.
- **Why it matters.** This isolates the choice rule from errors in the critic. Even an ideal reward predictor does not guarantee that one actor update improves behavior. The actor–critic division has a proposed striatal interpretation; an exact critic is an idealization, not a biological assumption. O’Doherty et al., Science (doi:10.1126/science.1094285).
- **Lean.** Moderate and entirely deterministic: finite sums, exponentials, a tie-broken maximum and the unique discounted Bellman solution for each policy. No martingale formalization is needed.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.
- **Result.** Work in progress since 2026-11-30: [results/cross-entropy-actor/](../results/cross-entropy-actor/).

## 30. A forbidden interval for optimal Poisson input levels

- **Status.** Open conjecture, not a result (screening list #105).
- **Setting.** A single count channel has input X∈[0,A], output Y|X=x ∼ Poisson(x), zero baseline and no average-input constraint. P_A^⋆ denotes the capacity-achieving Borel input law, maximizing I(X;Y). It is unique and finitely supported.
- **Claim.** For every real A>1, P_A^⋆((0,1))=0. The atom at zero is allowed; neither endpoint of the proposed gap is excluded.
- **Kind.** Theorem (open conjecture).
- **Sources.** Barletta & Dytso, §III.A: “for A > 1, there exists no mass point in the open interval (0, 1)” is the proposed strengthening of the known at-most-one result. Source: arXiv:2111.11371.
- **Open check.** Open (check Nov 29, confidence high): Barletta, Dytso & Shamai (2024), Theorem 1(i) (arXiv:2401.05045) cite the original study and bound interior support locations. Their lower bound depends on A and drops below 1; it does not prove a uniform gap. I found no later exclusion theorem. Spot check (Nov 29): Barletta, Dytso and Shamai (arXiv:2401.05045, Thm 1(ii)) show the optimal input has exactly two points {0, A} when A < e, so the gap already holds for 1 < A < e. The open range is A ≥ e.
- **Test.** Prove the interval is empty of support for every A>1, or certify an A and an optimal input law with an interior atom there.
- **Why it matters.** For a Poisson neuron the input is its expected spike count. This asks if, whenever the peak exceeds one, every nonzero level used optimally costs at least one expected spike.
- **Lean.** Define the Poisson kernel and information supremum on probability measures on a real interval. Quantify over maximizing measures directly; this avoids needing a formal uniqueness theorem just to state the gap.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 31. Polynomial sequence memory: the converse for exact recall of an entire cycle

- **Status.** Open conjecture, not a result (screening list #106).
- **Setting.** Fix an integer d ≥ 2. Draw P independent uniform vectors ξ^μ ∈ {−1,+1}ᴺ and read μ cyclically. For s ∈ {−1,+1}ᴺ put mᵢ^μ(s) = (Σ_{j≠i} ξⱼ^μ sⱼ)/(N−1). Update all neurons simultaneously by T(s)ᵢ = sign(Σ_μ ξᵢ^{μ+1} mᵢ^μ(s)^d). Fix sign(0)=+1 to specify ties.
- **Claim.** Let a_d = 1/[2(d+1)(2d−1)!!], where (2d−1)!! is the product of the odd integers through 2d−1. For every fixed a > a_d, set P = ⌊aNᵈ/log N⌋. As N → ∞, does Pr[∀μ, T(ξ^μ)=ξ^{μ+1}] → 0? The event includes the transition from the last pattern back to the first.
- **Kind.** Theorem (open conjecture).
- **Sources.** Chaudhry, Zavatone-Veth, Krotov & Pehlevan, Long sequence Hopfield memory (2024), §§2.1–2.2, equations (4), (6), (9): “we expect for these bounds to be tight in the thermodynamic limit … but we will not attempt to prove that this is so”. The published §2.2 explicitly calls (9) a rigorous asymptotic LOWER bound. Source: doi:10.1088/1742-5468/ad6427.
- **Open check.** Open (check Nov 29, confidence high): Semantic Scholar citing list for arXiv:2306.04532. The published article and supplement (pehlevan.seas.harvard.edu) prove the below-threshold direction; that is not the proposed project. Kumar et al. (2026) (arXiv:2605.24611) construct long robust cycles using specially designed asymmetric weights, not this polynomial rule applied to random patterns. Betteti et al. (Nov 2026) (arXiv:2611.09995) study an input-driven sequential network and leave its capacity limits open. Neither gives the converse for the random cycle.
- **Test.** Prove the displayed above-threshold limit for every fixed d and a>a_d, or rigorously refute it. Reproving the lower bound or approximating a single local field by a Gaussian is not a solution.
- **Why it matters.** This determines how long a random sequence can be before at least one prescribed transition fails. The probability of a bit error, or even of an entire single-transition error, does not answer that question.
- **Lean.** Moderate statement: finite product of fair signs, Fin-indexed sums, a cyclic successor, and Tendsto of finite-event probabilities. The hard part is controlling dependence between errors at different neurons and sequence positions.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.

## 32. Fixed-activity Willshaw memory: sharp one-step erasure threshold

- **Status.** Open conjecture, not a result (screening list #107).
- **Setting.** Let c=⌊log N⌋ and M=⌊αN²/(log N)²⌋, using natural logarithms. Choose independent uniform c-subsets S₁,…,S_M of {1,…,N}. Set Jᵢⱼ=1 iff some S_μ contains both i and j, including i=j. Erase ⌊ρc⌋ uniformly chosen elements of S₁ to obtain R. Return T(R)={i : hᵢ=max_k h_k}, where hᵢ=Σ_{j∈R}Jᵢⱼ. Thus ties are retained, not broken to force c outputs.
- **Claim.** For every fixed 0≤ρ<1, let α_ρ=−log(1−exp(−1/(1−ρ))). Is lim_{N→∞} Pr[T(R)=S₁] equal to 1 for 0<α<α_ρ and 0 for α>α_ρ? This asks for all bits of one designated message; it does not require simultaneous recall of all M messages.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gripon, Heusel, Löwe & Vermet, A Comparative Study of Sparse Associative Memories, Theorem 4.3 and Remark 4.4: “We can naturally expect the same results in the case where exactly c neurons are active in each stored message, but properties of independence are lacking to prove such results in this situation.” The preceding theorem includes random erasures. Source: arXiv:1512.08892.
- **Open check.** Open (check Nov 29, confidence medium): Semantic Scholar citing list. Knoblauch (2024) (arXiv:2412.18349) studies Bayesian auto-association and Willshaw retrieval; Löwe & Vermet (2026) (arXiv:2603.26217) analyze higher-order sparse memories, using Bernoulli coordinates for the Willshaw patterns. Neither gives this fixed-weight whole-message threshold. The earlier exact Willshaw–Palm distribution (doi:10.1137/070700012) concerns a neuron’s dendritic potential; that marginal alone does not give the above-threshold probability that at least one false neuron ties.
- **Test.** Prove both limits for the uniform fixed-weight ensemble and the specified decoder, or disprove the proposed threshold for some fixed ρ. An expected bit-error rate alone is insufficient.
- **Why it matters.** Fixing the number of active neurons is a natural sparse code. It preserves the typical sparsity of the solved Bernoulli model but changes the dependence that determines whether any wrong neuron is returned.
- **Lean.** Moderate statement: uniform probability on fixed-cardinality Finsets and their erased subsets, Boolean incidence matrices, maxima, and a real limit. No continuous dynamics are needed.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Proved (both limits, plus a Poisson law and no limit at α_ρ), 2026-11-30: [results/willshaw-fixed-weight-erasure/](../results/willshaw-fixed-weight-erasure/).

## 33. Spherical exponential memory: is the one-step angle the eventual basin boundary?

- **Status.** Open conjecture, not a result (screening list #108).
- **Setting.** Fix α,λ>0. Draw P=⌊exp(αN)⌋ independent uniform patterns ξ^μ on the radius-√N sphere. Use the unprojected unit gradient step T(x)=Σ_μ ξ^μ exp(λ⟨x,ξ^μ⟩)/Σ_μ exp(λ⟨x,ξ^μ⟩). Given ξ¹, draw v uniformly from the radius-√N sphere in (ξ¹)⊥, independently of the other patterns, and set x₀=uξ¹+√(1−u²)v. Thus u is a prescribed initial cosine, not a worst-case overlap.
- **Claim.** Put b=√(1−exp(−2α)) and φ=max_{|s|≤b}{s+[α+½log(1−s²)]/λ}. In the retrieval regime φ<1, fix −1<u<1, u≠φ. Define D_N=limsup_{t→∞} ‖Tᵗ(x₀)−ξ¹‖/√N. Is lim_{η↓0} liminf_{N→∞} Pr[D_N<η] = lim_{η↓0} limsup_{N→∞} Pr[D_N<η] = 𝟙{u>φ}? This is a precise random-start, discrete-time version of basin tightness; it does not require finite-N equality to a softmax memory.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lucibello & Mézard, Exponential Capacity of Dense Associative Memories, §IV: “θ_c is thus a lower bound to the size of the attraction basin, that we conjecture to be tight.” Appendix C.3 specializes the boundary to spherical patterns, cos θ_c=φ_{α,1}(λ). Source: arXiv:2304.14964.
- **Open check.** Open (check Nov 29, confidence high): Semantic Scholar citing list for arXiv:2304.14964. Clark, Transient dynamics of associative memory models, §V.5 (arXiv:2506.05303) quotes the trajectory-analysis gap, treats polynomial-capacity models, and explicitly leaves extension to exponential capacity open. Achilli et al. (2025) (arXiv:2503.09518) extend capacity calculations to structured patterns, not eventual retrieval from a prescribed angle in the spherical model. No trajectory-level proof of tightness was found.
- **Test.** Prove or refute the two-sided typical-start boundary for the stated iteration. In particular, show whether starts below the proposed cosine fail to approach the target after arbitrarily many steps; a one-step estimate is not enough.
- **Why it matters.** A pattern may fail to dominate the first update yet still attract a later iterate. Deciding whether that actually happens with appreciable probability separates a basin theorem from a one-step signal-to-noise calculation.
- **Lean.** Heavy statement: finite-dimensional Euclidean spaces of varying dimension, spherical probability (for example via normalized Gaussians), iterates, limsup, and probability limits. Sampling in the orthogonal complement avoids conditioning on a probability-zero event.
- **Related.** Related to #30 (same dense-memory family, different question: basin boundary, not capacity).
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial (2026-11-30): u > φ side for every λ, u < φ side below condensation when λ < 1 or 1 + log λ < 2α. [results/spherical-exp-basin/](../results/spherical-exp-basin/).

## 34. Diluted one-pattern Hopfield memory: near-retrieval at every diverging mean degree

- **Status.** Open conjecture, not a result (screening list #109).
- **Setting.** Fix ξ∈{−1,+1}ⁿ. Draw one graph G∼G(n,dₙ/n), hold its adjacency matrix A fixed, and set Jᵢⱼ=Aᵢⱼξᵢξⱼ with Jᵢᵢ=0. Start σ(0) uniformly on {−1,+1}ⁿ independently of G. Update all spins by the sign of their local field, retaining the old spin at a tie. The variables yᵢ=ξᵢσᵢ obey ordinary majority dynamics on G. Their even-time limit exists since the finite-graph dynamics eventually has period at most two.
- **Claim.** Let qₙ be the fraction of vertices with lim_{t→∞} yᵢ(2t)=+1. For every 0≤dₙ≤n with dₙ→∞ and every ε>0, does Pr[min(qₙ,1−qₙ)≤ε]→1? Either sign of the memory counts: the limiting even-time configuration must agree with ξ or −ξ except on a vanishing fraction of sites.
- **Kind.** Theorem (open conjecture).
- **Sources.** Benjamini, Chan, O’Donnell, Tamuz & Tan, Convergence, unanimity and disagreement in majority dynamics on unimodular graphs and random graphs, Conjecture 1.5, second bullet. It places the fraction with even-time limit +1 in “[0, ε] ∪ [1−ε, 1]” with high probability when dₙ→∞. Multiplication by ξ gives the equivalent memory formulation. Source: arXiv:1405.2486.
- **Open check.** Open (check Nov 29, confidence high): Semantic Scholar citing list for arXiv:1405.2486. Kim & Tran (2025) (arXiv:2503.07447) give sufficient density and initial-bias conditions. Goel & Sah (Sept 2026) (arXiv:2609.14957) obtain the stronger conclusion of full unanimity when dₙ≥n^γ for a fixed γ>0, but explicitly say: “The regime in which pN grows more slowly than every positive power of N remains outside these results.” This is a fixed-graph conjecture, not one about drawing a new graph at each step.
- **Test.** Cover arbitrarily slowly diverging dₙ, or construct a diverging sequence for which the displayed probability does not tend to one. Another polynomial-degree unanimity theorem would not close the gap.
- **Why it matters.** It asks how little connectivity a single planted memory needs to attract a random initial configuration up to sign and a vanishing error fraction. Demanding perfect retrieval would be a different problem: an isolated spin keeps its initial value.
- **Lean.** Moderate statement: finite random simple graphs, fair Boolean vectors, counting, and synchronous iteration. Eventual even-time values can be encoded by “∃t₀, ∀t≥t₀” without developing a general theory of dynamical systems.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial, 2026-11-30: [results/diluted-hopfield-near-retrieval/](../results/diluted-hopfield-near-retrieval/). Endgame and early-time bound at every diverging degree; the conjecture itself stays open.

## 35. Asynchronous symmetric Hopfield networks: quasi-linear smoothed convergence

- **Status.** Open conjecture, not a result (screening list #110).
- **Setting.** On Kₙ draw independent real edge weights Xᵢⱼ, each supported on [−1,1] with Lebesgue density at most φ; the laws need not be identical. Put Jᵢⱼ=Jⱼᵢ=−Xᵢⱼ, Jᵢᵢ=0, and E(σ)=−Σ_{i<j}Jᵢⱼσᵢσⱼ for σ∈{−1,+1}ⁿ. At each step flip any one spin that strictly decreases E. This is exactly a strictly improving single-vertex move for the X-weighted cut, since cut(σ)=(Σ_{i<j}Xᵢⱼ−E(σ))/2.
- **Claim.** Let Lₙ be the longest such path, maximizing over all initial configurations and all improving choices for the sampled weights. Does a universal c>0 exist such that, for every sequence of admissible edge laws with density bounds φ=φₙ, Pr[Lₙ≤n(φₙ log n)^c]→1? Only actual strictly improving flips count as steps.
- **Kind.** Theorem (open conjecture).
- **Sources.** Angel, Bubeck, Peres & Wei, Local Max-Cut in Smoothed Polynomial Time, Conjecture 1.7: “With high probability any implementation of FLIP terminates in at most n(φ log n)ᶜ steps where c > 0 is a universal constant.” The conjecture is for the complete graph. Source: arXiv:1610.04807.
- **Open check.** Open (check Nov 29, confidence high): Semantic Scholar citing list. Bibak, Carlson & Chandrasekaran (arXiv:1807.05665) improve the polynomial upper bound on Kₙ, not to quasi-linear time. Schwartzman (ESA 2024) (arXiv:2311.00182) gives bounds in terms of sparse-graph arboricity. The superpolynomial smoothed lower bound of Michel & Scott (2024) (arXiv:2310.19594) is for 3-FLIP; their exponential 1-FLIP construction is unsmoothed. Neither settles the complete-graph, smoothed, single-spin claim.
- **Test.** Prove the common high-probability bound on every improving path, or refute the existence of any universal exponent under admissible independent edge laws. A bound for one initialization or one pivot rule does not suffice.
- **Why it matters.** Energy descent proves eventual convergence but says little about how long it takes. The bound would control even the slowest update schedule, not just a typical random schedule.
- **Lean.** Moderate statement: finite sign configurations and paths, independent real random variables with bounded densities, and an asymptotic probability. Strict energy descent makes the maximum path length finite.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Disproved on 2026-11-30: [results/smoothed-flip-long-paths/](../results/smoothed-flip-long-paths/).

## 36. Uniqueness of the unstable fixed point near a separated pattern polytope

- **Status.** Open conjecture, not a result (screening list #111).
- **Setting.** Let w₁,…,wₙ be distinct unit vectors in ℝᵈ and f_β(x)=Σⱼwⱼ exp(β⟨wⱼ,x⟩)/Σⱼexp(β⟨wⱼ,x⟩). Call J separated if for each v∈P=conv{wⱼ:j∈J}, max_{j∈J}⟨wⱼ,v⟩ exceeds ⟨wₖ,v⟩ for every k∉J. Take |J|>1 and require both J and the index set of every facet of P to be separated in this sense, relative to the full pattern set.
- **Claim.** Let b be the mean of the vertices of P, let P_η=b+η(P−b), and fix an orthonormal basis of span(P−P)⊥. Let C be the closed unit ℓ¹ ball in that basis. Do there exist 0<η<1 and a function β(ε)>0 tending to ∞ as ε↓0 such that, for every sufficiently small ε>0, there is exactly one x∈P_η+εC with f_{β(ε)}(x)=x? This asks whether “nonempty” in Theorem 3.1 can be strengthened to “singleton” with the same existential parameter choices.
- **Kind.** Theorem (open conjecture).
- **Sources.** Beise, On Unstable Fixed Points in Modern Continuous Hopfield Networks, Theorem 3.1 and §5: “the proof of Theorem 3.1 does not imply that the fixed points located in the sets (P_η)^ε are unique”. The author postpones the question and notes that additional assumptions may be necessary. Source: arXiv:2603.27804.
- **Open check.** Open (check Nov 29, confidence medium): Semantic Scholar citing list for arXiv:2603.27804. Villatoro (Aug 2026) (arXiv:2608.21304) cites Beise’s existence theorem and studies discretizations that preserve basins; it does not count the fixed points in these neighborhoods. The related Schimmenti–Ciarchi bifurcation analysis (Sept 2026) (arXiv:2609.07757) studies branch stability and does not give uniqueness under these separation hypotheses. This is an open yes/no question, not an assertion by Beise that the answer must be yes.
- **Test.** Prove the singleton statement under the given hypotheses, or give a configuration ruling out every allowed choice of η and β(ε). Multiple fixed points at just one finite value of β would not refute it.
- **Why it matters.** Existence of an unstable equilibrium near a group of memories does not tell us whether the group corresponds to one equilibrium or several. Uniqueness would make that part of the energy landscape identifiable from the pattern geometry.
- **Lean.** Heavier geometry but no probability: Euclidean inner products, finite softmax sums, convex hulls, facets, orthogonal complements, Minkowski sums, and unique existence. The theorem is about fixed points of a map, so formalizing flow instability is unnecessary.
- **Area.** Attractor and associative memory
- **Data.** None needed; this is a mathematical statement.
- **Result.** Proved on 2026-11-30 (answer Yes): [results/hopfield-unstable-fixed-point/](../results/hopfield-unstable-fixed-point/).

## 37. Does total Hurwitzness force global exponential stability?

- **Status.** Open conjecture, not a result (screening list #112).
- **Setting.** Nozari–Cortés network: τẋ=−x+clip₀ᵐ(Wx+d), with τ>0, real n×n W and constant d∈ℝⁿ. Clipping is coordinatewise; either all caps mᵢ are finite and positive, or all are +∞ (ReLU). Start in 0≤x≤m. Assume det W≠0 and det(I−ΣW)≠0 for each binary diagonal Σ.
- **Claim.** If every nonempty principal submatrix of −I+W is Hurwitz (all eigenvalues have negative real part), then for each d there is a unique equilibrium x* and constants C≥1, α>0 such that ‖x(t)−x*‖≤C exp(−αt)‖x(0)−x*‖ for every admissible x(0) and t≥0. The constants need not be uniform over d.
- **Kind.** Theorem (open conjecture).
- **Sources.** Nozari & Cortés, Conjecture IV.10, “Sufficiency of total-Hurwitzness for GES,” for dynamics (4) under Assumption 1. Source: arXiv:1809.01674.
- **Open check.** Open (check Nov 29, confidence high): The McCreesh–Nozari–Cortés review (arXiv:2410.13710) (2024 preprint; 2026 publication (doi:10.1109/mcs.2026.3664673)) still says that “[6] conjectures” total Hurwitzness is necessary and sufficient for GES. It distinguishes this from sufficient Lyapunov conditions and the equilibrium-uniqueness result. No proof or counterexample for the stated implication was found.
- **Test.** Prove the sufficiency implication in arbitrary finite dimension, or give a totally Hurwitz network satisfying the hypotheses for which the exponential estimate fails. The necessity direction is not the target.
- **Why it matters.** This asks whether stability of every active linear subsystem controls trajectories that switch among subsystems. Uniqueness of the equilibrium alone does not answer it.
- **Lean.** Moderate statement. Define Hurwitzness by complex roots of characteristic polynomials of principal submatrices. Quantify over differentiable trajectories and write the exponential estimate directly. Finite caps and ReLU can be separate cases.
- **Result.** Disproved on 2026-11-30 with a 3-neuron counterexample: [results/total-hurwitz-ges/](../results/total-hurwitz-ges/).
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 38. Diagonal Lyapunov stability with unequal leak rates

- **Status.** Open conjecture, not a result (screening list #113).
- **Setting.** Let D=diag(dᵢ) with dᵢ>0, and ẋ=−Dx+clip₀¹(Wx+u), where W is real, u is constant and clipping acts coordinatewise. The invariant rate box is X=∏ᵢ[0,1/dᵢ]. Dale networks are included by requiring each presynaptic column of W to be entirely nonnegative or entirely nonpositive; the published conjecture does not require that restriction.
- **Claim.** If there exists a positive diagonal P such that (W−D)ᵀP+P(W−D) is negative definite, then for every u the network has a unique equilibrium in X, Lyapunov stable in X and attracting every trajectory in X. D is not assumed proportional to I.
- **Kind.** Theorem (open conjecture).
- **Sources.** Betteti et al., Conjecture 1, “LDS ensures global asymptotic stability of the firing rate,” for network (63). The statement here is its bounded linear-threshold specialization, itself explicitly restated as Conjecture 1 in the follow-up. Source: arXiv:2512.05252.
- **Open check.** Open (check Nov 29, confidence high): Retnaraj et al., Timescale Limits of Linear-Threshold Networks (2026) (arXiv:2604.16710) cites the original as [10] and again calls the clipped-network statement Conjecture 1. Its stability results for projected and hard-selector limits are not stability of the original network at arbitrary finite timescales.
- **Test.** A proof for all positive diagonal D and admissible W, or a counterexample satisfying the matrix inequality. The signed-column restriction is a biologically meaningful subcase, not a replacement for the full claim.
- **Why it matters.** This would turn a single matrix inequality into a convergence certificate for circuits with different decay rates, including mixed excitatory–inhibitory circuits. Unlike #112, it assumes a diagonal Lyapunov certificate and asks for asymptotic, not exponential, stability.
- **Lean.** Moderate. Positive diagonal matrices, quadratic forms, coordinatewise min/max, and a finite-dimensional real ODE suffice. State attraction using Tendsto atTop and Lyapunov stability with ε–δ quantifiers relative to X.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.
- **Result.** Work in progress since 2026-11-30: [results/diagonal-lyapunov-leaks/](../results/diagonal-lyapunov-leaks/).

## 39. Sharp number of stable memories in a symmetric threshold-linear network

- **Status.** Open conjecture, not a result (screening list #114).
- **Setting.** For n≥1 take ẋ=−x+[Wx+1]₊ on ℝⁿ₊, W=Wᵀ, Wᵢᵢ=0. The common positive drive is normalized to 1 by scaling the rates. For each W let A(W) be the set of supports {i:xᵢ*>0} of its asymptotically stable equilibria.
- **Claim.** Determine the exact extremal function M(n)=max_W |A(W)| for every n. Equivalently, give a sharp upper bound depending only on n and prove it is attained. The known bound M(n)≤binom(n,⌊n/2⌋) is not an assertion that equality holds.
- **Kind.** Theorem (open conjecture).
- **Sources.** Curto & Morrison, immediately after Corollary 1.2: “We note, however, that this upper bound is not necessarily tight.” They ask whether the Sperner bound can be attained for each n and, more generally, which antichains are realizable. M(n) is the sharp-bound formulation of that question. Source: arXiv:1512.00897.
- **Open check.** Open (check Nov 29, confidence medium): Curto, Geneson & Morrison, 2024 (pmc.ncbi.nlm.nih.gov) cites the source and identifies maximal cliques for symmetric combinatorial TLNs, whose off-diagonal weights take only two values. Geneson, 2026 (arXiv:2607.21396) also cites the source but gives counterexamples to a directed CTLN conjecture. Neither gives M(n) for arbitrary real symmetric weights.
- **Test.** A uniform extremal formula or evaluable recurrence, together with a matching upper-bound proof and realizing networks. Counting maximal cliques for binary weights or deciding one fixed n does not solve the arbitrary-weight problem.
- **Why it matters.** M(n) measures the largest number of distinct stable activity patterns one symmetric circuit can store. The antichain theorem excludes nested supports, but it does not tell which large antichains one weight matrix can realize.
- **Lean.** Moderate. Represent a support by Finset (Fin n) and count the family in the finite Boolean lattice. The sharp bound can be stated as two quantified propositions (upper bound and attainment), without taking a maximum over a matrix space.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial (2026-11-30): M(5) = 6, 9 ≤ M(6) ≤ 11, 14 ≤ M(7) ≤ 21, and the Sperner bound is never sharp for n ≥ 6; see [results/symmetric-tln-stable-count/](../results/symmetric-tln-stable-count/).

## 40. A localized disk-and-ring equilibrium in a planar neural field

- **Status.** Open conjecture, not a result (screening list #115).
- **Setting.** Laing–Troy’s planar rate model has convolution multiplier G(|ξ|²)=A/[B+(|ξ|²−M)²]. In its PDE formulation a stationary profile satisfies [(Δ+M)²+B]U=A f(U−h) on ℝ². Use their §3.4 parameters M=1, A=0.4, B=0.1, h=0.25, and f(v)=exp(−0.1/v²) for v>0, zero otherwise.
- **Claim.** Prove that there exists a radial C⁴ solution U(x)=v(|x|) with v′(0)=v‴(0)=0, v″(0)<0, and v,v′,v″,v‴→0 at infinity, for which v(0)>h and v(r₁)<h<v(r₂) for some 0<r₁<r₂. Thus the excited center is separated by a subthreshold gap from at least one excited annulus.
- **Kind.** Theorem (open conjecture).
- **Sources.** Laing & Troy, discussion: “A first step in making our methods mathematically rigorous is to prove the existence of the fundamentally important solutions of the ODE problem (3.18).” The target above is the core-plus-annulus case illustrated at Q₁, Figures 3.10–3.12, not a claim about an entire continuation branch. Source: doi:10.1137/030600040.
- **Open check.** Open (check Nov 29, confidence medium): Bramburger, Hill & Lloyd, Localized Patterns (2026) (doi:10.1137/24m165658x) cites Laing–Troy and reviews radial localization; it gives no proof at these parameter values. The closer Faye–Rankin–Lloyd existence theorem (doi:10.1088/0951-7715/26/2/437) establishes small-amplitude spots near a bifurcation, not this finite-amplitude disk-and-ring solution.
- **Test.** An existence proof, including regularity at the origin, decay and the three strict threshold inequalities, or a proof of nonexistence at these parameters. A solution on a truncated disk with no validated tail estimate is not enough.
- **Why it matters.** This isolates the equilibrium underlying the paper’s computed ring breakup. Without existence of the radial profile on the plane, the subsequent azimuthal stability calculation has no rigorously established equilibrium to linearize about.
- **Lean.** Hard analysis, short statement. Quantify over an even C⁴ radial profile on ℝ and use the radial Laplacian L v=v″+v′/r for r>0; impose the origin and infinity conditions separately. This avoids formalizing Fourier multipliers.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 41. Stable and unstable N-bump profiles for every N in one fixed field

- **Status.** Open conjecture, not a result (screening list #116).
- **Setting.** On ℝ let uₜ(x)=−u(x)+2∫ w(x−y)1_{u(y)>3/2}dy, with w(s)=exp(−|s|/4)[cos s+(1/4)sin|s|]. An N-bump profile is a decaying stationary U with exactly 2N simple threshold crossings a₁<⋯<a_{2N} and active set ⋃_{j=1}^N (a_{2j−1},a_{2j}). Define the interface linearization Lᵢⱼ=−1_{i=j}+2w(aᵢ−aⱼ)/|U′(aⱼ)|.
- **Claim.** Whole-line, spectral version of the published conjecture: for every integer N≥1 there are two N-bump profiles. For one, L has a simple zero eigenvalue from translation and all other eigenvalues have negative real part. For the other, L has an eigenvalue with positive real part. Neither the threshold nor the kernel changes with N.
- **Kind.** Theorem (open conjecture).
- **Sources.** Laing, Troy, Gutkin & Ermentrout, §4: “For the values r = 0, b = 0.25, and th = 1.5, and a sufficiently large domain, we conjecture that both stable and unstable N-bump stationary solutions exist for each N ≥ 1.” Here stability is made precise spectrally, and the spatial domain is the full line of their integral equation. Source: doi:10.1137/S0036139901389495.
- **Open check.** Open (check Nov 29, confidence medium): Provata et al. (2025) (doi:10.1063/5.0244833) and Chemetov & Lima (2026) (doi:10.1016/j.jmaa.2026.131232) cite the source but study, respectively, two-dimensional integrate-and-fire localization and a dendritic two-field model. Chan & Lin (2007) (doi:10.1142/s0218127407019883) is a closer existence/stability result for a class of kernels. I found no theorem establishing both branches for every N at the specified kernel and threshold; this is a less certain status check than a recent explicit restatement.
- **Test.** Construct both profiles and certify the threshold signs and spectra for every N, or prove failure for some N. An N-bump maintained by N external inputs, or a finite collection of numerically computed profiles, does not answer this question.
- **Why it matters.** The question is whether one homogeneous, unforced circuit can support arbitrarily many distinct islands of activity, with both a stable configuration and an unstable one at each count.
- **Lean.** Moderate. Use a strictly increasing tuple of 2N real endpoints. The stationary profile is twice the sum of integrals of translates of w over the N active intervals. This reduces the target to endpoint equalities, sign inequalities on ℝ and finite-matrix eigenvalues.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 42. Spectral stability of the fast traveling pulse with slow adaptation

- **Status.** Open conjecture, not a result (screening list #117).
- **Setting.** On ℝ take uₜ=−u−q+K*1_{u>θ}, qₜ=ε(u−γq), with 0<γ/(1+γ)<θ<1/2 and γ>0. Restrict to continuous, positive, even, nonincreasing-on-[0,∞) kernels of unit integral bounded by C exp(−b|x|), C,b>0. Assume the scalar limit q=0 has a front U_f(x+c_f t) from 0 to 1 with c_f>0 and one transverse threshold crossing. On the fast pulse branch write z=x+c_ε t; the two simple crossings are 0 and a_ε, U>θ between them, c_ε→c_f and a_ε→∞.
- **Claim.** For each such kernel and parameters, for all sufficiently small ε>0 the fast pulse has no growing or neutral localized eigenmode except translation. Precisely, for the moving-frame linearization on C₀(ℝ;ℂ²) with C¹ domain and derivatives in C₀, its point spectrum in Re λ≥0 consists only of an algebraically simple zero. The linearization sends (v,p) to (−c_εv′−v−p+Σₛ K(·−s)v(s)/|U′(s)|, −c_εp′+ε(v−γp)), s∈{0,a_ε}.
- **Kind.** Theorem (open conjecture).
- **Sources.** Pinto, Jackson & Wayne, abstract: “For the monostable system, our results suggest that fast pulses are stable and slow pulses are unstable.” The target is the fast half, restricted to positive bell-shaped kernels and formulated for localized eigenmodes. Source: doi:10.1137/040613020.
- **Open check.** Open (check Nov 29, confidence medium): Dyson (2025), Theorem 1.1 and Discussion (arXiv:2511.17328) cites Pinto–Jackson–Wayne as [43] and proves existence and uniqueness up to translation under hypotheses that allow more general kernels. On stability: “We also did not study stability rigorously.” The discussion identifies the real O(ε) eigenvalue whose position remains to be proved.
- **Test.** A rigorous exclusion of all other closed-right-half-plane eigenvalues and generalized zero modes, or a qualifying fast pulse with a violating eigenmode. This is the spectral fast-branch problem, not a request to prove pulse existence again.
- **Why it matters.** Existence of a pulse does not show that it propagates robustly. The difficult mode here is near zero for small adaptation; it must be distinguished from the exact zero created by translation.
- **Lean.** Hard. One can quantify directly over complex C¹ functions tending to zero and satisfying the displayed eigen-equation. At λ=0 require that the kernel is spanned by (U′,Q′) and that no generalized eigenvector maps to that translation mode.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 43. Do cortical stripe boundaries persist up to the contraction threshold?

- **Status.** Open conjecture, not a result (screening list #118).
- **Setting.** In the forced planar Amari field, the unique bounded stationary representative solves a(x)=I(x)+μ∫ω(x−y)f(a(y))dy. Use I(x)=1_{x₁≤0}cos(2πλx₂), λ>0, and the odd clipped response f(s)=max(−1,min(1,s)). Let ω=Gσ₁−κGσ₂, where Gσ(x)=exp(−|x|²/(2σ²))/(2πσ²), κ>0, 0<σ₁<σ₂ and σ₁√κ<σ₂. Put μ₀=1/‖ω‖₁.
- **Claim.** For every μ₀/2≤μ<μ₀, prove that for Lebesgue-almost every horizontal coordinate x₁, {y∈ℝ:a(x₁,y)=0}={y∈ℝ:cos(2πλy)=0}. Use the representative given pointwise by the stationary equation, so that its one-dimensional zero sets are well-defined. The almost-everywhere qualifier on x₁ is essential.
- **Kind.** Theorem (open conjecture).
- **Sources.** Tamekue, Prandi & Chitour, Proposition 3.8 and Remark 3.9: “Numerical simulations suggest that the conclusion of the proposition remains valid for all μ₀/2 ≤ μ < μ₀.” The odd clipped response is the example in Figure 8. Proposition 3.8 proves the result only for μ<μ₀/2. Source: arXiv:2401.09108.
- **Open check.** Open (check Nov 29, confidence medium): Bolelli & Prandi, Neural Field Equations with Time-Periodic External Inputs (arXiv:2407.17294) (arXiv:2407.17294, revised version) cites the 2025 journal version of this source and analyzes flickering stimuli. Its periodic-response results do not extend Proposition 3.8 for stationary input. No proof or counterexample for the interval in Remark 3.9 was found.
- **Test.** Extend the zero-set equality to the stated coupling interval, or exhibit admissible parameters for which it fails on a positive-measure set of x₁. Showing that the input zeros remain zeros proves only one inclusion.
- **Why it matters.** This is an exact pattern-selection question: does an odd cortical response introduce any new stripe boundaries before the contraction argument for a unique stationary state breaks down? No comparison with perceptual data is needed.
- **Lean.** Moderate to hard. Use ℝ×ℝ with Lebesgue measure, Gaussian convolution as an integral, and an a.e. quantifier over just the first coordinate. A bounded function satisfying the pointwise equation is more convenient than an L∞ equivalence class.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 44. Count the even equilibria of a multimode ring field

- **Status.** Open conjecture, not a result (screening list #119).
- **Setting.** On the circle ℝ/(2πℤ) take uₜ=−u+W*f(u) with unnormalized Lebesgue convolution, f(s)=1/(1+exp(−(s−h)/κ)), 0<h<1, κ>0. Let W(x)=Σₖ₌₀ᵐ cₖ cos(kx), m≥2, with at least two nonzero Fourier modes. In the even sector a stationary profile has the form u(x)=Σⱼ₌₀ᵐ aⱼ cos(jx).
- **Claim.** Determine, as a function of (m,c,h,κ), the cardinality of the set of a∈ℝᵐ⁺¹ such that for every k=0,…,m, aₖ=cₖ∫₋π^π cos(ky) f(Σⱼ₌₀ᵐ aⱼ cos(jy))dy. Count distinct amplitude vectors, not a continuum of translates. The cₖ are prescribed kernel weights, not unknown amplitudes. No assumption is made that every multimode profile is a translate of an even one.
- **Kind.** Theorem (open conjecture).
- **Sources.** Agathe-Nerine, “On the interaction kernel,” after (2.25): “The exact number of solutions to (2.25) remain unclear”. The formulation here separates the kernel and profile coefficients and restricts to precisely the cosine-amplitude question. Source: doi:10.1016/j.spa.2025.104577.
- **Open check.** Open (check Nov 29, confidence medium): Luçon & Poquet (2025) (arXiv:2507.19236) explicitly describe their work as a continuation of Agathe-Nerine [3]. They study long-time stability of a traveling front on the line and contrast it with wandering bumps for the cosine ring. They do not count solutions of the multimode amplitude system.
- **Test.** A parameter-dependent count with a proof that the list of roots is complete, including exceptional parameter values or non-isolated root families if they occur. Merely deriving the moment system or continuing one solution branch is not a count.
- **Why it matters.** The one-mode model has a single scalar self-consistency equation. With multiple harmonics, counting self-consistent profiles is the first step toward identifying which competing bump shapes can be stable.
- **Lean.** Moderate statement. Use Fin (m+1) → ℝ for coefficients and interval integrals on [−π,π]; quotient-circle analysis is unnecessary. State a proposed count by finite cardinality, or use Set.encard to allow an infinite exceptional case.
- **Area.** Threshold-linear networks and neural fields
- **Data.** None needed; this is a mathematical statement.

## 45. Is the average fixed-point count exponentially larger than the typical count?

- **Status.** Open conjecture, not a result (screening list #120).
- **Setting.** Fix g>1. For each N draw Jᵢⱼ independently from Normal(0,g²/N), once, and let ẋ=−x+J tanh(x) on ℝᴺ, with coordinatewise tanh and no external input. Let Z_N count distinct real solutions of x=J tanh(x), including the origin.
- **Claim.** Is it true for every fixed g>1 that [log E Z_N − E log Z_N]/N → 0 as N→∞? Expectations are over J. The origin ensures Z_N≥1. This asks about equality on the exponential scale, not equality of the two counts at finite N.
- **Kind.** Theorem (open conjecture).
- **Sources.** Stubenrauch et al., Discussion: “The analysis is restricted to the average number of fixed points, which provides an upper bound to the typical number of fixed points”. They say the bound looks “rather tight”; their stronger expectation of no difference concerns the density. Equality of count exponents is the question here, not a theorem or a verbatim prediction. Source: arXiv:2210.07877.
- **Open check.** Open (check Nov 29, confidence medium): Yang, La Camera & Mongillo (2025–26) (arXiv:2510.19091) cite this work and distinguish annealed and quenched complexities for a threshold-linear network. Lacroix-A-Chez-Toine, Le Doussal & Ros (Nov 2026), ref. 38 (arXiv:2611.08324) compute typical complexity for Gaussian random force fields. Neither computes E log Z_N for this tanh network.
- **Test.** Prove the displayed limit for all g>1, or exhibit a fixed g>1 for which the normalized gap has positive limsup. Matching the spatial density of equilibria does not suffice.
- **Why it matters.** Kac–Rice gives a first moment. If the gap is extensive, unusually complicated networks can determine that moment, and its exponential rate need not describe a typical network.
- **Lean.** Use finite real matrices, a product Gaussian measure and the solution set in Euclidean space. The statement is short; almost-sure finiteness and measurability of the count should be explicit lemmas rather than assumptions hidden in a cardinality definition.
- **Related.** Same SCS/tanh model as #8, different question.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 46. Can width and vanishing regularization be interchanged in a recurrent-network Lyapunov spectrum?

- **Status.** Open conjecture, not a result (screening list #121).
- **Setting.** Use Clark’s discrete-time tanh network at g=3 and δ=1/2. Draw Jᵢⱼ independently from Normal(0,g²/N) and x₀ independently from Normal(0,I). Iterate xₙ₊₁=(1−δ)xₙ+δJ tanh(xₙ); write Mₙ=(1−δ)I+δJ diag(sech²(xₙ)). The same J is used at every step.
- **Claim.** Here is a finite-matrix version of the limit question. F_{N,T}(s) is the fraction of singular values of M_{T−1}⋯M₀ below exp(sδT). On paths v₀,…,v_T put (Kv)ₙ=vₙ₊₁−exp(−sδ)Mₙvₙ, 0≤n<T. Put Rη=(KᵀK+η²I)⁻¹Kᵀ and H_{N,T,η}(s)=(NT)⁻¹∑ₙ tr[(Rη)_{n+1,n}]. For Lebesgue-almost every s, do both limits exist and satisfy lim_{N→∞} lim_{T→∞} E F_{N,T}(s) = lim_{η↓0} lim_{N→∞} lim_{T→∞} E H_{N,T,η}(s)? Expectations include the initial condition.
- **Kind.** Theorem (open conjecture).
- **Sources.** David G. Clark, §2.3, Eq. (36), on exchanging N→∞ and η↓0: “This exchange is the main assumption of the calculation.” The least-squares response is defined in Eqs. (23)–(25). The finite time window, time averaging and initialization above make one test of the assumption precise. Source: arXiv:2610.12426.
- **Open check.** Open (check Nov 29, confidence high): Wang & Dai (Oct 2026), ref. 4 (arXiv:2610.14922) give another spectrum analysis, but explicitly say: “Establishing a uniform interchange of large size, long time, and vanishing regularizer likewise requires control beyond the present comparisons.” Their comparison does not establish the limit equality above.
- **Test.** Prove existence and equality in the specified order, or show failure on a set of thresholds of positive measure. This targets one missing justification, not the already-derived finite-N projector identity or the entire cavity theory.
- **Why it matters.** The right side keeps the tangent response regularized while taking the width limit, as required by the spectrum calculation. A failure of interchange would distinguish that calculation from the Lyapunov law of a large but finite network run for a long time.
- **Lean.** All pre-limit quantities are finite matrices: use products, singular values, blocks, trace and a positive-definite inverse. Use real expectations, Lebesgue-a.e. thresholds and nested limits. This avoids needing a formal multiplicative ergodic theorem merely to state the problem.
- **Related.** Same SCS/tanh model as #8, different question.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 47. Square-root law for real eigenvalues in a two-population Rajan–Abbott matrix

- **Status.** Open conjecture, not a result (screening list #122).
- **Setting.** Fix rational 0<f<1, unequal σ_E,σ_I>0, and μ_E>0>μ_I with fμ_E+(1−f)μ_I=0. Take fN excitatory and (1−f)N inhibitory columns along admissible N. Set Dⱼⱼ=σ_type(j), mⱼ=μ_type(j)/√N, P=I−11ᵀ/N and W=XD P+1mᵀ, where Xᵢⱼ are independent Normal(0,1/N) and 1 is the all-ones vector. W1=0. E/I labels specify column means and variances, not a hard sign constraint on each Gaussian weight.
- **Claim.** Let ν_N be the expected counting measure of the nonzero real eigenvalues of W, with algebraic multiplicity, divided by its expected total mass. Put f_E=f, f_I=1−f and R²=∑ₜ fₜσₜ². For 0<r<R let F(r)∈(0,1) solve ∑ₜ fₜσₜ²/[r²+σₜ²(1−F(r))]=1 and set ρ(r)=F′(r)/(2πr). Does ν_N converge weakly to the probability measure with density proportional to √ρ(|x|) on (−R,R), zero outside?
- **Kind.** Theorem (open conjecture).
- **Sources.** Wojciech Tarnowski, §III, application (2), applies the square-root-density relation to Rajan–Abbott connectivity. §IV: “Proving this relation with full mathematical rigor remains an open problem.” The explicit row projection is the convention of Ipsen & Peterson, Eqs. (9)–(10), up to transpose. Source: arXiv:2104.02584.
- **Open check.** Open (check Nov 29, confidence high): Byun & Noda (2025), Remark 1.5 (arXiv:2503.14942) cite Tarnowski and establish the relation for asymmetric Wishart matrices. That is not the projected two-variance ensemble above. The existing row-balance construction (arXiv:1907.07293) and the planar bulk radius are not the proposed new result.
- **Test.** Prove the normalized weak limit against bounded continuous test functions, or rigorously show it differs. No asymptotic constant for the total number of real eigenvalues is requested; the forced zero is excluded.
- **Why it matters.** The planar bulk law does not determine a lower-dimensional population of exactly real eigenvalues by ordinary weak convergence. These eigenvalues correspond to nonoscillatory linear modes.
- **Lean.** Use complex roots of a real characteristic polynomial with multiplicities; select roots with zero imaginary part and remove zero. Integrate the counting measure over the Gaussian matrix law. The remaining objects are a scalar implicit function, a density and weak convergence.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 48. Do two low-rank outliers still predict two nonlinear fixed-point branches with binary disorder?

- **Status.** Open conjecture, not a result (screening list #123).
- **Setting.** Fix g=0.9. Let Jᵢⱼ be independent uniform signs times g/√N. Independently draw mᵢ iid Normal(0,1). Set n=(5m−6Jm/g²)/N, W=J+mnᵀ and ẋ=−x+W tanh(x). The two roots of λ²−5λ+6 are 2 and 3. This keeps the paper’s correlation between the rank-one perturbation and the random bulk, changing the bulk entry law.
- **Claim.** For every ε>0, does the probability tend to one that there exist distinct nonzero equilibria x⁽²⁾,x⁽³⁾ such that |N⁻¹∑ᵢ sech²(xᵢ⁽ᵏ⁾)−1/k|<ε for both k=2,3? The two reciprocal gains distinguish genuinely different branches, not the symmetry pair x and −x.
- **Kind.** Theorem (open conjecture).
- **Sources.** Schuessler et al., Discussion: “It remains an open question to which degree these insights extend to non-Gaussian connectivity.” Eqs. (9), (11) and (26) supply the outlier polynomial, the construction of n and the gain relation. The binary law and roots 2,3 are a specific test of that question, not a separately published conjecture. Source: arXiv:1909.04358.
- **Open check.** Open (check Nov 29, confidence medium): Pals et al. (2024) (arXiv:2406.16749) cite Schuessler et al. and find fixed points in a piecewise-linear low-rank inference model. The 2026 low-rank adaptation study, ref. 29 (arXiv:2606.30366) analyzes networks with activity-dependent adaptation. Neither establishes these two tanh branches for a rank-one perturbation correlated with a binary bulk.
- **Test.** Prove simultaneous high-probability existence at both prescribed gains, or disprove it for some fixed tolerance. Neither stability of both branches nor an exact count of all equilibria is required.
- **Why it matters.** This tests whether the spectrum at the origin predicts a quantitative property at other equilibria when Gaussian disorder is replaced. A universality theorem for the linear eigenvalues alone would not answer it.
- **Lean.** Use independent finite-product sign and Gaussian measures, a rank-one matrix and two vector equations. The event can be defined without enumerating equilibria: existentially quantify the two vectors and impose the gain inequalities.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 49. Uniqueness of stationary firing rates in the pair-replica mean-field model

- **Status.** Open conjecture, not a result (screening list #124).
- **Setting.** Partition K neurons into singletons and pairs. Neuron i has intensity λᵢ≥0, drift (bᵢ−λᵢ)/τᵢ with bᵢ,τᵢ>0, reset 0≤rᵢ≤bᵢ and excitatory weights μᵢⱼ≥0 (μᵢᵢ=0). In each driven block B a spike of i∈B occurs at rate λᵢ, resets i to rᵢ and adds μⱼᵢ to its partner j, if any. For each k outside B an independent Poisson input of rate βₖ adds μᵢₖ to every i∈B at the same arrival. Write Fᵢ(β) for i’s stationary mean intensity in this driven block.
- **Claim.** For every finite K, block partition and choice of these excitatory parameters, is there at most one β∈(0,∞)ᴷ with βᵢ=Fᵢ(β) for every i? In particular, allow feedback cycles between blocks; solving the blocks in feedforward order is not sufficient.
- **Kind.** Theorem (open conjecture).
- **Sources.** Baccelli & Taillefumier, immediately after Eqs. (99)–(100): “However, the question of the uniqueness of the pair-partition-RMF limit for excitatory LGL networks remains open.” Source: arXiv:2004.06246.
- **Open check.** Open (check Nov 29, confidence high): Papageorgiou (2024 preprint), ref. 13 (arXiv:2401.10955) cites the pair-replica paper and studies replica limits and stationary rate equations with additional structural hypotheses. It does not prove uniqueness for arbitrary recurrent partitions into pairs and singletons.
- **Test.** Prove uniqueness for arbitrary allowed parameters, or give one explicit network and prove that it admits two distinct positive self-consistent rate vectors. Convergence of a rate iteration from one initial guess is not enough.
- **Why it matters.** Each block can be solved with its inputs specified. Uniqueness is what would make the closed network predict one stationary rate vector rather than several self-consistent operating points.
- **Lean.** Index blocks by finite types. Define F using stationary probability laws for the one- and two-dimensional jump generators, or use the paper’s generating-function characterization. Once the block response is defined, uniqueness is a finite-dimensional fixed-point proposition.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 50. Does electrical coupling preserve convergence to the active spiking equilibrium?

- **Status.** Open conjecture, not a result (screening list #125).
- **Setting.** Use the Fournier–Löcherbach mean-field reset model on ℝ≥0 with firing rate f(x)=x² and electrical coupling λ>0. If μₜ is the voltage law, set mₜ=∫x dμₜ and pₜ=∫x² dμₜ. Voltage has drift λ(mₜ−x)+pₜ and jumps to zero at rate x². Equivalently, d/dt ∫h dμₜ=∫[(λ(mₜ−x)+pₜ)h′(x)+x²(h(0)−h(x))] dμₜ for smooth compactly supported h. Let μ* be the model’s unique invariant probability other than δ₀.
- **Claim.** For every λ>0 and every initial probability on ℝ≥0 with a compactly supported C¹ density, does μₜ converge weakly to μ* as t→∞? The smooth initial class and quadratic firing rate give a precise subcase of the authors’ question.
- **Kind.** Theorem (open conjecture).
- **Sources.** Fournier & Löcherbach, §1.6, following Theorem 8: “Starting from a (reasonable) non-trivial initial condition, it is likely that Yₜ goes in law to g as t→∞.” After Proposition 9: “When λ>0, the situation is more intricate and we have not been able to prove the convergence to equilibrium.” Source: arXiv:1410.3263.
- **Open check.** Open (check Nov 29, confidence high): Löcherbach, published 2024 (doi:10.1214/22-aihp1359), studies finite-time fluctuations around the mean-field limit (arXiv:2201.09255). Duarte et al. (2025 preprint; 2026 journal article), ref. 21 (arXiv:2506.24065) study firing-rate estimation and propagation of chaos. Both cite the original model; neither proves this t→∞ selection theorem with λ>0.
- **Test.** Prove convergence for all the stated λ and initial laws, or exhibit an admissible λ and initial law for which weak convergence to μ* fails. The no-electrical-coupling case λ=0 does not settle it.
- **Why it matters.** Knowing there is only one active stationary voltage law does not imply that a population approaches it; time-dependent collective states are not excluded by classifying stationary solutions.
- **Lean.** Use a curve of probability measures and the time-integrated weak equation with test functions. State weak convergence by integration against bounded continuous functions. This formulation needs no construction of a Poisson random measure just to state the conjecture.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 51. Exponential duration of irregular transients in a strictly inhibitory pulse network

- **Status.** Open conjecture, not a result (screening list #126).
- **Setting.** For N≥4 let K=⌊N/4⌋. Choose each neuron’s K distinct nonself parents uniformly, independently across neurons, conditioning the directed graph on strong connectivity. Between events V̇ᵢ=3−Vᵢ; at threshold 1 a neuron spikes and resets to 0. Each spike sends −1.5/K to every target after delay d=log(3/2)/10. Start with no pending spikes and Vᵢ(0)=3(1−exp(−Uᵢ log(3/2))) for iid Uᵢ uniform on [0,1], independent of the graph. These conventions pin down an ensemble based on Fig. 9C, with the delay from Fig. 7.
- **Claim.** Record the ordered event word, labeling each event by its emitting neuron and whether it is an emission or the delayed delivery; one spike’s simultaneous deliveries form one event. In a tie, register threshold crossings before deliveries, sorting equal-kind events by neuron index. Let T_N be the least index after which the word is periodic with some integer period, or ∞ if none exists. Is 0 < liminf_{N→∞} N⁻¹ log E(1+T_N) ≤ limsup_{N→∞} N⁻¹ log E(1+T_N) < ∞?
- **Kind.** Theorem (open conjecture).
- **Sources.** Jahnke, Memmesheimer & Timme, §III.4 and Fig. 9: “We observe an exponential increase of the mean transient length with network size N”. Their large-N conclusion is conditional: “Assuming that the rapid increase continues for much larger networks”. The open target is this extrapolation as a theorem for a fixed probability law, not a request to reproduce the plot. Source: arXiv:1308.3363.
- **Open check.** Open (check Nov 29, confidence medium): Engelken, Monteforte & Wolf (Dec 2024 preprint), ref. 81 (arXiv:2412.21188) cite this work in studying spike-network chaos and finite perturbations. Their rapid-theta networks and Lyapunov spectra do not give a bound on the mean eventual-periodicity time of this delayed inhibitory network. The scaling law is less firmly sourced as a conjecture than the explicit uniqueness problem above.
- **Test.** Prove exponential lower and upper bounds on the ensemble mean, with positive finite constants in the exponent, or rigorously rule out one of those bounds. The observable is the onset of periodic event order, not exact repetition of voltages or the period length.
- **Why it matters.** This separates two meanings of persistent irregular firing: an asymptotic chaotic attractor versus a transient whose mean duration grows exponentially with network size, even when trajectories ultimately stabilize.
- **Lean.** Use a finite random digraph, iid phases and an event-driven recursive state with a pending-delivery queue. Eventual periodicity is ∃p>0, ∀j≥n, aⱼ₊ₚ=aⱼ. Define the stopping index as extended-natural-valued; its expectation is allowed to be infinite. Formalizing the event dynamics is substantial.
- **Area.** Random recurrent networks
- **Data.** None needed; this is a mathematical statement.

## 52. How many dichotomies can a quadratic threshold neuron realize?

- **Status.** Open conjecture, not a result (screening list #127).
- **Setting.** On {−1,+1}ⁿ, let Tₙ count distinct functions sign(p(x)), where p has real coefficients, is multilinear of degree at most two, and is nonzero at every vertex. Count functions, not representing polynomials. Put mₙ=1+n+binom(n,2) and Qₙ=2∑_{j=0}^{mₙ−1} binom(2ⁿ−1,j).
- **Claim.** Prove or refute lim_{n→∞} Tₙ/Qₙ=1. This is the fixed-degree-two case of the multiplicative counting conjecture.
- **Kind.** Theorem (open conjecture).
- **Sources.** Baldi and Vershynin, Conjecture 8.2, Eq. (8.1). They explicitly caution: “This conjecture might be too strong and it possibly holds only after we take logarithms on both sides of (8.1).” Source: arXiv:1803.10868.
- **Open check.** Open (check Nov 29, confidence high): Anthony (2026), Theorem A (arXiv:2610.34378) names Conjecture 8.2 and proves log Tₙ ∼ log Qₙ, not Tₙ ∼ Qₙ. The multiplicative result he cites for degrees at least ⌈n/2⌉ does not cover fixed degree two. Xie (November 2026 revision) (arXiv:2609.29756) cites the primary paper and obtains the sharp count for linear gates.
- **Test.** A proof of the ratio limit, or an asymptotic obstruction on an infinite subsequence. An estimate with relative error o(1) in the logarithm is insufficient.
- **Why it matters.** It tests whether the general-position hyperplane count is sharp even for the highly structured features xᵢxⱼ. Its logarithm measures the information a neuron with pairwise input interactions can store.
- **Lean.** Low statement overhead: a finite type of Boolean truth tables, real coefficients indexed by subsets of size ≤2, Nat.choose, and Tendsto of a real ratio. No probability or algorithm model is needed.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.
- **Result.** Partial (2026-11-30): [results/quadratic-threshold-count/](../results/quadratic-threshold-count/). The conjecture is reduced to the number of NBC bases of the degree-two feature matroid, with exact values up to n = 5 and Monte Carlo evidence; the limit is not proved.

## 53. How much integer synaptic precision do typical threshold functions need?

- **Status.** Open conjecture, not a result (screening list #128).
- **Setting.** Let Hₙ be the finite set of distinct strict affine threshold functions on {−1,+1}ⁿ. For f∈Hₙ, W(f) is the least integer M≥1 for which some integers a₀,…,aₙ with |aᵢ|≤M satisfy f(x)(a₀+∑ᵢaᵢxᵢ)>0 at every vertex. Sample Fₙ uniformly from Hₙ, not by sampling a weight vector.
- **Claim.** Decide whether for every ε>0, Pr[W(Fₙ)≤n^(εn)]→1. Equivalently: is the bit length of the largest necessary coefficient o(n log n) in probability? This is a precise “most functions” version of the authors’ question, not a prediction that the answer is yes.
- **Kind.** Theorem (open conjecture).
- **Sources.** Baldi and Vershynin, §8.3.1, “Integer coefficients”: “What is then the optimal bound? Is it significantly smaller than n^{n/2+o(n)}, the bound that holds for all functions f(x)? This question seems to be open for all degrees including d=1.” Source: arXiv:1803.10868.
- **Open check.** Open (check Nov 29, confidence medium): Xie (2026) (arXiv:2609.29756), ref. [4], sharply counts Hₙ but does not count the subset representable in a bounded integer box. Anthony (2026) (arXiv:2610.34378) also counts functions with unrestricted real coefficients. Neither result determines the distribution of W(Fₙ); confidence is lower because the precise rate comparison here specializes the source’s question.
- **Test.** Prove the limit for every ε, or exhibit ε,c>0 and infinitely many n for which at least a c fraction require larger coefficients. A single worst-case gate, or a low-weight approximation that changes some outputs, does not suffice.
- **Why it matters.** This asks how much precision a typical realizable input-output table actually costs, as opposed to the precision needed by the hardest possible table.
- **Lean.** Low statement overhead. Avoid minimizing W altogether: count the image of the finite integer box inside Hₙ and divide by |Hₙ|. Encode the integer bias exactly like one extra synapse.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 54. Storage threshold of a single neuron with excitatory synapses and saturating dendrites

- **Status.** Open conjecture, not a result (screening list #129).
- **Setting.** Fix j branches of j synapses, N=j². Each input bit ξₗᵢ is independently Bernoulli(1/2); labels y are independent fair signs. Weights Wₗᵢ≥0 are trained. Set λₗ=j^(−1/2)∑ᵢWₗᵢξₗᵢ−√j/2 and Δ=j^(−1/2)∑ₗg(λₗ)−√j/2. With a=0.33, take g(x)=max(0,x) for x<a and g(x)=2(1−a)/(1+exp(−15(x−a)))−1+2a otherwise. A stored example satisfies yΔ>0.
- **Claim.** Find α_D∈(0,∞) such that, for P=⌊αN⌋ independent labeled examples, the probability that one W stores them all tends to 1 for 0≤α<α_D and to 0 for α>α_D as j→∞. This fixes a particular growth sequence, thresholds, and zero-margin convention in the published model.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lauditi et al., Eqs. (2a–c), (3), and the critical-capacity discussion following Fig. 2: “the RS ansatz is thought to be only an upper bound to the true result.” RS denotes the replica-symmetric calculation. Source: arXiv:2407.07572.
- **Open check.** Open (check Nov 29, confidence medium): Local gated-Hebbian learning of deep cerebellar networks (2026) (doi:10.64898/2026.04.17.718957v1.full) cites Lauditi et al. as ref. [60]. Its capacity result is for a feedforward gated network and a local learning rule, not feasibility over all nonnegative weights of this single dendritic neuron. I found no proof identifying the latter threshold.
- **Test.** Prove both probability limits with the same constant and identify it, for example by a rigorously derived variational formula. Reproducing the replica-symmetric curve numerically does not settle the problem.
- **Why it matters.** The sign restriction and dendritic nonlinearity act together. This isolates what a single cell with plastic excitatory inputs can store, rather than the capacity of an unconstrained committee machine.
- **Lean.** Moderate. Use two Fin j indices, real matrices, Real.exp, and uniform finite pattern and label spaces. Since the sampled dataset is finite-valued, quantifying over real W inside the success event creates no measurability obstacle.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 55. Free-label storage capacity for correlated pairs of patterns

- **Status.** Open conjecture, not a result (screening list #130).
- **Setting.** Fix rational −1<ρ<1. Along n with n(1−ρ)/2 integral, draw p=⌊αn⌋ independent ordered pairs (xμ,zμ), each uniform on pairs of sign vectors with xμ·zμ=nρ. A homogeneous threshold neuron must give the two members of each pair the same sign; there is no prescribed label for the pair.
- **Claim.** Determine α_*(ρ) such that Pr[∃w∈ℝⁿ, ‖w‖₂=√n, (w·xμ)(w·zμ)>0 for every μ] tends to 1 below α_*(ρ) and 0 above it. A stand-alone first case is ρ=1/2 along 4|n.
- **Kind.** Theorem (open conjecture).
- **Sources.** Mauro Pastore, §2, “Constraint satisfaction problem 2 (unsupervised CSP, uCSP),” and §7: the proposed next step is “to find the true critical α_* line in a full RSB approach.” The paper distinguishes this from the supervised transition. Source: arXiv:2109.08502.
- **Open check.** Open (check Nov 29, confidence medium): Corti et al. (2025) (arXiv:2508.20989) cite Pastore as ref. [37] in their analysis of feature geometry in Bayesian one-hidden-layer networks. They do not establish the doublet feasibility threshold. In the primary paper the replica-symmetric line is unstable; the alternative combinatorial argument is described as uncontrolled.
- **Test.** Identify the critical load and prove both typical-instance limits. Counting the expected number of compatible labelings alone does not show that a typical sample has any compatible labeling.
- **Why it matters.** It measures the load at which a neuron can no longer assign internally consistent responses to different versions of the same stimulus, even when it may choose what each response is.
- **Lean.** Moderate. Use a finite subtype of pairs at prescribed Hamming distance, its uniform law, and a real inner product. Index admissible dimensions by multiples of the denominator of (1−ρ)/2.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 56. Can efficient learning close the logarithmic gap for the negative spherical perceptron?

- **Status.** Open conjecture, not a result (screening list #131).
- **Setting.** Let G have ⌊δd⌋ independent N(0,I_d) rows. A solution is a unit x with Gx≥−k coordinatewise, k a positive integer. Define δ_alg(−k) as the supremum of δ for which a randomized polynomial-time algorithm succeeds with positive liminf probability as d→∞. To fix a bit model: give the algorithm entries clipped to [−d,d] and rounded down to multiples of 2^(−d); it returns a nonzero rational v, tested as x=v/‖v‖₂ against the original G. The algorithm is uniform in d for each fixed k,δ.
- **Claim.** Decide whether lim_{k→∞} δ_alg(−k) Φ(−k)/log k = 1, where Φ is the standard normal CDF. This is a leading-order version of the authors’ algorithmic question. Their information-theoretic threshold has this limit; their linear-programming algorithm reaches the smaller scale 1/Φ(−k).
- **Kind.** Theorem (open conjecture).
- **Sources.** Montanari, Zhong and Zhou, Eqs. (5)–(7), Theorem 3.3 and discussion: “It is natural to ask whether better optimization algorithms can be constructed for this problem, or there is a fundamental computational barrier”. Their note after Eq. (6) calls for a finite-precision input convention. Source: arXiv:2110.15824.
- **Open check.** Open (check Nov 29, confidence high): Chen and El Alaoui (2026) (arXiv:2606.06469) cite the source as [MZZ24] and study how abundant good interpolators are, not polynomial-time satisfaction of all constraints. The October 2026 negative-perceptron manuscript (hexagonmath.org) addresses capacity and jamming, not a matching search algorithm or general search lower bound. I am not listing the static capacity formula as open.
- **Test.** Prove asymptotically full leading-order algorithmic attainability, or prove that the displayed limit is not 1 in the stated computation model. A barrier for one optimizer, or allowing even a small fraction of violations, does not answer it.
- **Why it matters.** It separates how many associations a continuous-weight neuron can store from how many a computationally bounded learning rule can actually find weights for.
- **Lean.** High. The event uses a product Gaussian and a normalized rational vector. Encode rounding, a probabilistic bit machine with a polynomial time bound, liminf success, then the outer supremum and limit. The explicit precision convention is part of this formulation.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 57. Does the multi-overlap gap locate the efficient-search threshold of the symmetric binary perceptron?

- **Status.** Open conjecture, not a result (screening list #132).
- **Setting.** Use the finite-input variant: G is a ⌊αn⌋×n matrix of independent fair signs, and S={x∈{−1,+1}ⁿ : ‖Gx‖∞≤κ√n}. For m≥2 let a_m(κ) be the infimum of α in [0,α_c(κ)] for which some 0<η<β<1 has the following property with probability tending to 1: there are no m solutions of the SAME G whose pairwise signed overlaps x·y/n all lie in [β−η,β]. Here α_c=−log 2/log Pr(|Z|≤κ), Z standard normal. Use inf ∅=+∞ and put a_∞=inf_{m≥2} a_m.
- **Claim.** For every 0<ε<1, for all sufficiently small fixed κ>0: if 0<α<(1−ε)a_∞(κ), a randomized polynomial-time search algorithm outputs a member of S with probability tending to 1; if α>(1+ε)a_∞(κ), no such algorithm does. Algorithms are uniform in n; probability is over G and the algorithm’s independent coins.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gamarnik, Kızıldağ, Perkins and Xu, Eqs. (8)–(9), Conjecture 3.7 and the paragraph immediately following. The conjecture gives both the polynomial-time existence and nonexistence inequalities and specifies the non-ensemble (same-instance) overlaps; the paragraph permits Rademacher entries. Source: arXiv:2203.15667.
- **Open check.** Open (check Nov 29, confidence high): Symmetric Perceptrons, Number Partitioning and Lattices (STOC 2025) (doi:10.1145/3717823.3718263) gives conditional, nearly tight hardness for the Gaussian problem assuming worst-case lattice hardness. It does not prove an unconditional two-sided threshold at a_∞. The primary paper’s stable-algorithm obstruction also does not quantify over all polynomial-time algorithms.
- **Test.** Prove both implications with the overlap-defined a_∞, or refute one of them. A threshold for existence of weights, without an algorithm, answers a different question.
- **Why it matters.** This connects the geometry of several discrete synaptic assignments to a prediction about whether efficient learning is possible, not merely whether storage is possible.
- **Lean.** High, but inputs and certificates are finite. Define the m-tuple predicate and the threshold using finite probability, extended nonnegative reals, and limits; separately encode a uniform randomized polynomial-time machine on sign matrices.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 58. Can any noise-stable learning rule find an isolated binary solution with nonvanishing probability?

- **Status.** Open conjecture, not a result (screening list #133).
- **Setting.** Fix α>0, κ∈ℝ and 0<ι<1. For M=⌊αN⌋ standard Gaussian rows gₐ let S={x∈{−1,+1}ᴺ : gₐ·x≥κ√N for all a}. Let I⊂S consist of x with no other solution within Hamming distance ⌊ιN⌋. Couple G̃=√(1−η_N)G+√η_N G′ using independent G′. A measurable A_N takes values in [−1,1]ᴺ and uses the same independent seed on the two inputs.
- **Claim.** For any 0<η_N<1 with η_N→0 and Nη_N/log N→∞, suppose Pr(‖A_N(G)−A_N(G̃)‖₂>r_N)≤t_N for some r_N=o(√N), t_N→0. Prove Pr(∃x∈I : ‖A_N(G)−x‖₂≤√(ιN)/3)→0. There is no assumption that A_N usually locates a solution of any kind.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gong, Huang, Li and Sellke, Discussion, Open problem 1: “Show that stable algorithms cannot locate an isolated solution (in the sense of Theorem 1.1) with probability more than o_N(1).” Definitions 1, 3 and 4 specify isolation, stability and location. Source: arXiv:2604.00328.
- **Open check.** Open (check Nov 29, confidence high): Li and Schoenbach (November 2026) (arXiv:2611.03397), ref. [50], prove an o(1) bound for online algorithms that sign columns irrevocably. They do not prove it under noise stability alone. The primary paper bounds success by (3√17−9)/4+o(1); its o(1) conclusion for stable algorithms has an additional high-success hypothesis.
- **Test.** Improve the constant bound to a vanishing bound under stability alone, or construct a stable rule with positive limsup probability along a subsequence. Merely proving that typical solutions are isolated does not suffice.
- **Why it matters.** It asks whether an isolated synaptic state is inaccessible even occasionally to a rule insensitive to small perturbations in the examples. That is stronger than saying that it cannot be found reliably.
- **Lean.** Moderate. No Turing machine is needed: quantify over measurable randomized maps. Use a finite Hamming ball, a coupled Gaussian product, Euclidean norm, and convergence of event probabilities.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 59. Random-start message passing for a two-hidden-unit parity teacher

- **Status.** Open conjecture, not a result (screening list #134).
- **Setting.** Let W*∈ℝ^(2×d) have independent N(0,1) entries. Draw n=⌊αd⌋ independent inputs uᵢ∼N(0,I_d/d); observe yᵢ=sign((W*uᵢ)₁)sign((W*uᵢ)₂). Run Troiani et al.’s Bayesian approximate message passing (AMP), Algorithm 1, with its parity output denoiser, independent prior-drawn Gaussian initial weight rows, and no side information. Let Ŵᵗ denote its two estimated rows.
- **Claim.** For every fixed α>π²/4, do there exist C,c>0 such that Pr[max_{0≤t≤⌈C log d⌉} ‖Ŵᵗ(W*)ᵀ/d‖_F ≥ c]→1? This is the weak-recovery implication of Conjecture 1 for the two-index parity link. The norm detects a teacher direction without asking the algorithm to recover its arbitrary sign or row ordering.
- **Kind.** Theorem (open conjecture).
- **Sources.** Troiani et al., Conjecture 1 after Theorem 4.2: “AMP initialized randomly will find a finite overlap with the easy directions” in O(log d) steps “without side information.” Eq. (20) and Appendix F.3 give the parity link and α_c(2)=π²/4. Source: arXiv:2405.15480.
- **Open check.** Open (check Nov 29, confidence high): Defilippis et al. (2025) (arXiv:2502.02545) cite Troiani et al. and establish a reconstruction transition for spectral estimators obtained by linearizing message passing. That is not a growing-time theorem for the randomly initialized nonlinear AMP iteration. The original fixed-side-information result does not provide one either.
- **Test.** Prove the stated high-probability bound for Algorithm 1, or disprove it for some fixed α above π²/4. A successful spectral initializer or an AMP theorem that assumes a fixed positive seed overlap is not enough.
- **Why it matters.** It would explain when a learning rule can amplify the tiny accidental correlation of its initial synaptic weights into recovery of a hidden feature of a parity neuron.
- **Lean.** High. The Gaussian teacher, two-by-two overlap and time horizon are straightforward. The substantial definition is Algorithm 1 itself: its matrix recursions, Gaussian-integral denoisers, derivatives, and initialization must be specified rather than postulating state evolution.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 60. Exponential concentration of the number of nearby binary weight configurations

- **Status.** Open conjecture, not a result (screening list #135).
- **Setting.** Fix α,κ,δ>0 and rational −1<m<1. For admissible N with N(1+m)/2 integral let M=⌊αN⌋, g₁,…,g_M be independent standard Gaussian vectors in ℝᴺ, and hⱼ∈[−κ,κ] deterministic. Let Z_N count x∈{−1,+1}ᴺ with ∑ᵢxᵢ=Nm and |gⱼ·(x−m1)/√N−hⱼ|≤κ for every j; 1 denotes the all-ones vector. Define L_N=log(max{Z_N,exp(Nδ)}).
- **Claim.** For every fixed t>0, are there c>0 and N₀, independent of the centers hⱼ, such that Pr(|L_N−E L_N|≥Nt)≤exp(−cN) for every admissible N≥N₀? This asks for fixed-deviation exponential concentration on the overlap slice, a restriction of Assumption 1, not its literal finite-N bound for all t.
- **Kind.** Theorem (open conjecture).
- **Sources.** Barbier, El Alaoui, Krzakala and Zdeborová, §III, Eqs. (15)–(16): “For our purposes, an essential feature is exponential decay in Nθ(t)” and “Establishing the above assumption is an interesting mathematical problem on its own and goes beyond the scope of this paper.” Source: arXiv:2310.02850.
- **Open check.** Open (check Nov 29, confidence medium): Gong and Li (2026) (arXiv:2610.06275) cite this paper as [BEKZ24] and prove strong freezing of typical solutions. They do not prove exponential concentration of the truncated log count at prescribed overlap. The primary paper explains why the previous concentration estimate, with a weaker exponent and an additional error term, does not give the required tail.
- **Test.** Prove the exponential tail for each fixed t, uniformly over the indicated intervals, or find allowed parameters and centers violating it. Convergence in probability without an exponential rate is insufficient.
- **Why it matters.** The slice fixes Hamming distance from a reference weight vector. Its log count measures how many alternative synaptic assignments are nearby, whereas freezing describes isolation of a typical solution.
- **Lean.** Moderate. Z_N is a finite sum of measurable slab indicators; truncation makes its logarithm bounded and defined even at zero. Use Gaussian product measures, integrals, and explicit exponential tail inequalities.
- **Area.** Perceptron capacity and learning
- **Data.** None needed; this is a mathematical statement.

## 61. Winfree oscillators: does existence of an equilibrium force oscillator death?

- **Status.** Open conjecture, not a result (screening list #136).
- **Setting.** For N≥1 and fixed ω∈ℝᴺ, use lifted phases satisfying θ̇ᵢ=ωᵢ−κR(θ)sin θᵢ, with R(θ)=N⁻¹∑ⱼ(1+cos θⱼ). Define κc as the infimum of a>0 such that an equilibrium exists for every κ>a. For initial vector x, define κpc(x) by the same infimum with “the solution from x has a finite limit in ℝᴺ” in place of existence. Use +∞ for an empty threshold set.
- **Claim.** For every ω and every x∈ℝᴺ, κpc(x)=κc. The weak version asks for the same equality for Lebesgue-almost every x, for each fixed ω. Neither version asserts convergence at κ=κc.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ryoo, On oscillator death in the Winfree model, Definition 8 and Conjecture 11(a,b). Part (b): “κc(Ω) = κpc(Θ⁰, Ω) for all Θ⁰”. Theorem 9 gives only κpc≤2 maxᵢ|ωᵢ| for almost every initial vector. Source: arXiv:2601.01203.
- **Open check.** Open (check Nov 29, confidence high): Moreno-Earle, Ryoo & To (2026) (arXiv:2605.01695), reference [Ryo26], distinguishes the first-order result from its new inertial results. Its Theorem 1.1 imposes conditions on the initial order parameter and parameters; it does not prove that the two first-order thresholds coincide. No resolution found through 29 Nov 2026.
- **Test.** Prove the equality with the indicated quantifiers, or exhibit ω and x with a strict gap. A single exceptional orbit refutes only the strong version; a proof for almost every x resolves only the weak one.
- **Why it matters.** An equilibrium means it is possible for the oscillators to stop. The conjecture says when stopping is unavoidable, for a network with a specified phase-response curve.
- **Lean.** Moderate statement: use Fin N → ℝ, finite sums and HasDerivAt for trajectories. Define both thresholds in the extended nonnegative reals and use Tendsto atTop for convergence; the weak form also needs product Lebesgue measure.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 62. Heterogeneous Kuramoto oscillators: a sharp, dimension-independent locking bound

- **Status.** Open conjecture, not a result (screening list #137).
- **Setting.** On the complete graph, θ̇ᵢ=νᵢ+(κ/N)∑ⱼsin(θⱼ−θᵢ), using real lifts. Put D(ν)=maxᵢνᵢ−minᵢνᵢ. Let κpc(x,ν,N) be the infimum of a>0 such that for every κ>a all differences θᵢ(t)−θⱼ(t) from x have finite real limits as t→∞; inf ∅=+∞.
- **Claim.** For each N≥2, κpc(x,ν,N)≤D(ν) for Lebesgue-almost every (x,ν) in [−π,π)ᴺ×ℝᴺ. The weak conjecture replaces 1 by a finite universal constant C independent of N, x and ν.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ha & Ryoo, Asymptotic phase-locking dynamics and critical coupling strength for the Kuramoto model, Definition 2.3 and Conjecture 2.1(2): “The constant C can be taken as unity”. Compare Theorem 3.3, whose sufficient coupling is κ>1.6ND(Ω). Source: arXiv:2004.05252.
- **Open check.** Open (check Nov 29, confidence high): Cho, Dong, Ha & Ryoo (2025) (arXiv:2508.11241) cites this paper as [43]. It proves perturbation results for small inertia, not the constant-1 or even the uniform-in-N conjecture for generic first-order initial data. Existence of a locked state alone is explicitly distinguished from the pathwise threshold in the primary paper. The October 2026 fixed-point bounds (arXiv:2610.24595) concern existence and location of locked states, not dynamical convergence to them.
- **Test.** Prove the a.e. bound with constant 1, or disprove it on a set of positive product measure for some N. A bound CD with universal C settles the weak form; a bound growing with N does not.
- **Why it matters.** This is about the coupling needed to reach a locked rhythm despite frequency dispersion. The graph is fixed and complete: it is not the excluded minimum-connectivity problem for identical oscillators.
- **Lean.** Moderate statement: a finite-dimensional real ODE, product a.e. quantification, extended-real infimum and pairwise Tendsto. Use lifts: convergence of phase differences is not the assertion that each phase stops.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 63. Radius-two Kuramoto ring: a Gaussian law for twisted-state basin sizes

- **Status.** Open conjecture, not a result (screening list #138).
- **Setting.** Take n≥5 sites in ℤ/nℤ and θ̇ⱼ=¼∑ᵣ₌₁,₂[sin(θⱼ₊ᵣ−θⱼ)+sin(θⱼ₋ᵣ−θⱼ)] on the phase torus. Draw θ(0) from normalized product Haar measure. For −n/2<q≤n/2 let bₙ(q) be the probability that the distance to the twist orbit {θⱼ=c+2πqj/n} tends to zero.
- **Claim.** Does there exist σ₂>0 such that the measures ∑q bₙ(q)δ(q/√n) converge weakly on ℝ to the centered Gaussian of variance σ₂² as n→∞? Here δ(x) is a unit point mass. This fixed-radius limit is a precise version of the published basin-scaling question, not a claim about a fitted numerical constant.
- **Kind.** Theorem (open conjecture).
- **Sources.** Wiley, Strogatz & Girvan, The size of the sync basin, abstract: “the probability that the final state has q twists follows a Gaussian distribution with respect to q”; they report width proportional to √(n/k) and say they have not explained these observations beyond a “hand-waving argument”. Here k=2 neighbors on each side. Source: doi:10.1063/1.2165594.
- **Open check.** Open (check Nov 29, confidence medium): Groisman et al. (2025) (arXiv:2506.03419) cite Wiley et al. and give a central-limit argument for the nearest-neighbor cycle (their Eq. 1). Rossi et al. (2026) (arXiv:2609.02047), ref. [28], do treat k-neighbor rings, but their Eq. 20 is explicitly an estimate of relative basin weights from stability, checked by numerical integration. It is not a limit theorem for Haar basin measures at k=2.
- **Test.** Prove or refute the weak limit for the radius-two sine dynamics. The measure is not renormalized after discarding other outcomes: the claim includes ∑q bₙ(q)→1. A Gaussian fit or a calculation for nearest neighbors alone is insufficient.
- **Why it matters.** Linearization can identify stable traveling waves; it does not tell us how often randomly initialized oscillators select each wave. The proposed law predicts those basin weights.
- **Lean.** Moderate to hard statement: ZMod n for sites, a circle for phase, a distance-to-orbit limit and product Haar measure. Weak convergence can be stated by testing against all bounded continuous real functions.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 64. Bimodal Ott–Antonsen reduction: transverse stability of the standing wave

- **Status.** Open conjecture, not a result (screening list #139).
- **Setting.** Take the continuum Kuramoto model with equally weighted Lorentzian frequency peaks at ±ω₀ of equal half-width d, coupling K>0. On the equal-amplitude plane of the Ott–Antonsen reduction let q=ρ² and ψ be the phase difference. In time Kt/2, q′=q[1−Δ−q+(1−q)cos ψ], ψ′=w−(1+q)sin ψ, where Δ=4d/K and w=4ω₀/K.
- **Claim.** For every Δ,w>0 and every in-plane attracting standing-wave orbit (q,ψ) of period T with 0<q<1 and ψ winding once around the circle, prove or refute ∫₀ᵀ(q(t)+cos ψ(t))dt>0. By Eq. 43 this is exactly negativity of the Floquet exponent for perturbations breaking equality of the two amplitudes.
- **Kind.** Theorem (open conjecture).
- **Sources.** Martens et al., Exact results for the Kuramoto model with a bimodal frequency distribution, §IV.2, Eqs. 40–43: “Although we are not able to analytically demonstrate that ⟨λ⊥⟩ in (43) is negative”. They tested 2,500 parameter values. Source: arXiv:0809.2129.
- **Open check.** Open (check Nov 29, confidence high): Kuehn & Landi (2026) (arXiv:2608.24453), ref. [30], prove convergence of unstable manifolds of homogeneous all-to-all systems toward OA, not this sign for two frequency peaks. The earlier two-population equivalence paper (doi:10.1103/physreve.94.052211) expressly refers the transverse-stability question back to §IV of Martens et al. No all-parameter sign proof found.
- **Test.** An analytic sign proof for all such cycles, or parameters and a rigorously certified cycle with nonpositive integral. No assertion of attraction to the entire OA manifold, or of stability to every perturbation of a kinetic density, is needed.
- **Why it matters.** A wave can attract inside the imposed symmetry plane and still lose stability when the two subpopulations have unequal amplitudes. The inequality determines whether this happens.
- **Lean.** Relatively short statement: quantify differentiable real lifts with q(t+T)=q(t), ψ(t+T)=ψ(t)+2π, define local attraction on the cylinder, and use a real interval integral. No kinetic PDE is required to state the target.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 65. Pulse-coupled oscillators on the square lattice: is four the critical number of phases?

- **Status.** Open conjecture, not a result (screening list #140).
- **Setting.** On the four-neighbor graph of ℤ², give each site one of κ≥3 colors, initially independently and uniformly. At each synchronous step a site increments modulo κ, except that it holds its color if its color is greater than b=⌊(κ−1)/2⌋ and some neighbor has color b. Write Xₜ for the configuration after t steps.
- **Claim.** If κ=4, then for every finite A⊂ℤ², P(Xₜ is constant on A)→1. If κ≠4, then for every x∈ℤ², P(Xₜ₊κ₊₁(x)=Xₜ(x))→1. Both limits are as integer t→∞. They do not assert permanent agreement or eventual periodicity on almost every sample path.
- **Kind.** Theorem (open conjecture).
- **Sources.** Hanbaek Lyu, Time complexity of Synchronization of discrete pulse-coupled oscillators on trees, §1.2, Conjecture 1.1(i–ii), specifically the two displayed probability limits. This item is the d=2 case, not the synchronization theorem on finite trees. Source: arXiv:1610.00837.
- **Open check.** Open (check Nov 29, confidence high): Goyal et al., 2024 version (doi:10.21203/rs.3.rs-4210117/v1) study predicting synchrony on graphs; the full preprint bibliography (arXiv:2311.14910) explicitly cites Lyu’s arXiv:1610.00837. Their finite-graph experiments do not prove either infinite-lattice limit. Lyu’s own 2026 journal publication (oldcitypublishing.com) still presents lattice criticality as conjectural, in contrast to the tree theorems.
- **Test.** Prove both probability limits for the square lattice, or disprove a clause for a specified κ and finite set or site. Proving just the four-phase clustering clause would resolve a separately identifiable part.
- **Why it matters.** The same local inhibitory pulse rule would select clustering at four phases and locally repeating rhythms at other phase resolutions. The question concerns an infinite interacting system, not classification of finite simulated traces.
- **Lean.** Moderate statement with no ODE machinery: use ℤ×ℤ, Fin κ, iteration of a local map, and a countable product of finite uniform measures. Each event at finite t depends on only finitely many starting sites; this gives a direct route to measurability.
- **Related.** Infinite-lattice companion of the finite-grid FCA item (#102); same model from arXiv:1610.00837.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 66. Central-pattern-generator networks: generic hyperbolicity under shared cell rules

- **Status.** Open conjecture, not a result (screening list #141).
- **Setting.** Fix a finite strongly connected directed network with typed cells and arrows; each cell has state in ℝᵈ, d≥1. An admissible C¹ vector field uses only the cell’s own state and its input list. Type-preserving input isomorphisms must identify the corresponding response functions, including invariance under permutations of equivalent inputs. Use the topology of bounded C¹ perturbations: a neighborhood of f contains f+h for admissible h with sup‖h‖+sup‖Dh‖<ε.
- **Claim.** For every such network, is there a residual set of admissible fields f for which every nonconstant periodic orbit is hyperbolic? For its least period T, the derivative of the time-T flow must have a simple multiplier 1 from time translation, and no other multiplier on the unit circle. The target includes networks in which distinct cells must use the same response function.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ian Stewart, Overdetermined ODEs and rigid periodic states in network dynamics, §§1.6, 6.5, 6.10: “We suspect that this class of networks contains all exceptions”. The item specializes the periodic-orbit part of the generic-hyperbolicity question to strongly connected networks, avoiding the known multiple-component obstruction. Source: arXiv:2112.15415.
- **Open check.** Open (check Nov 29, confidence high): Joly & Percie du Sert (2025; revised 2026) (arXiv:2510.08187), introduction, ref. [28], Def. 2.8 and Thm. 2.17, distinguish known genericity for fully inhomogeneous networks from the problem with symmetries. Their theorem is about balanced synchrony patterns, not hyperbolicity of all periodic orbits. This is not a request to reprove a rigid-synchrony theorem.
- **Test.** A residual-set theorem in the admissible space for all the stated networks, or a strongly connected typed network for which that property is not generic. A single nongeneric field with a neutral orbit is not a counterexample.
- **Why it matters.** In a rhythm generator, a periodic orbit describes a repeatable motor pattern. Hyperbolicity lets the orbit persist under small changes in the cell rules. Ordinary genericity results that perturb each cell independently do not address identical cell types.
- **Lean.** Hard statement: finite typed input maps, a subtype of C¹ fields obeying their identities, its perturbation topology, residual sets and the variational equation around a periodic orbit. Hyperbolicity can be specified using the characteristic polynomial of its real monodromy matrix over ℂ.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 67. Gaussian-kernel spiral chimera: existence and core-radius asymptotics

- **Status.** Open conjecture, not a result (screening list #142).
- **Setting.** On ℝ² use identical phase oscillators with θ̇(x)=ω−∫G(|x−y|)sin(θ(x)−θ(y)+α)dy and G(r)=e^(−r²)/π. For a degree-one rotating mean field write Z=A(r)exp(i(arg x+Ψ(r))), Δ=ω−Ω, where Ω is its rotation frequency. The exact radial equation is A(r)e^{iΨ(r)}=ie^{−iα}∫₀∞K(r,s)e^{iΨ(s)}HΔ(A(s))ds, where K(r,s)=2s∫₀^π G(√(r²+s²−2rs cos u))cos u du and HΔ(a)=(Δ−√(Δ²−a²))/a uses the principal complex square root, with HΔ(0)=0 for Δ>0.
- **Claim.** Is there ε>0 and a family of solutions of this integral equation for every 0<α<ε, with continuous radial mean field, A(0)=0, 0<A(r)≤1 for r>0, Δ>0 and a radius ρ>0 such that A(r)<Δ for r<ρ and A(r)≥Δ for r≥ρ, with Δ/α→1 and ρ/α→2/√π as α↓0?
- **Kind.** Theorem (open conjecture).
- **Sources.** Martens, Laing & Strogatz, Solvable Model of Spiral Wave Chimeras, Eqs. 8–16: “We have been unable to solve (14) analytically”; following Eq. 16 they give “two testable predictions” for small α. The existence-and-limits statement is a rigorous formulation of those predictions, not a numbered conjecture. Source: arXiv:0910.5389.
- **Open check.** Open (check Nov 29, confidence medium): Liu & Uchida (2026) (arXiv:2511.21058) cite Martens et al., use the self-consistency equation, and derive small-lag predictions by perturbation analysis; they do not construct the exact branch with controlled error. The 2024 spiral existence theorem (arXiv:2401.15226) concerns a nonlocal complex Ginzburg–Landau amplitude equation, not this drifting/locked Gaussian phase model.
- **Test.** Construct exact self-consistent profiles with the two limits, or rule out such a family. A truncated perturbation series or a spiral in a different amplitude equation is not sufficient. Nonlinear attraction is not part of this target.
- **Why it matters.** This would construct, in one spatially extended oscillator model, both a drifting core and a phase-locked exterior, and determine their boundary from the phase lag. It does not assume every simulated spiral is an exact solution.
- **Lean.** Hard but expressible without time-dependent PDEs: define the real angular kernel and a complex-valued integral on the half-line; quantify the profiles, level crossing, and two one-sided limits. Stating it via the kernel integral avoids needing a modified Bessel function.
- **Area.** Synchronization and oscillators
- **Data.** None needed; this is a mathematical statement.

## 68. Local stability of the phase-locked firing order in a finite quadratic IF network

- **Status.** Open conjecture, not a result (screening list #143).
- **Setting.** All-to-all excitatory pulses, no delay. Each voltage follows x′=S+x² (S>0) from reset r to threshold u, with −1≤r<0<u≤1. A spike resets the emitter to r and adds ε>0 to every other voltage. Consider the branch on which no pulse absorbs another oscillator. Put G(x)=∫ᵣˣ dy/(S+y²) divided by ∫ᵣᵘ dy/(S+y²), and h(z)=G(G⁻¹(1−z)+ε) where the kick stays below u. For n+1 oscillators, write the post-spike phases as 0=φ₀<φ₁<⋯<φₙ<1. The next-spike map is Hᵢ(φ)=h(φₙ−φᵢ₋₁), 1≤i≤n.
- **Claim.** For every n≥3 and nε<u−r, let φ* be the unique interior fixed point of H. Are all complex eigenvalues of DH(φ*) of modulus strictly less than 1 if and only if r+u>0? This is the spectral version of the local QIF conjecture, restricted to networks of at least four oscillators and reset/threshold pairs straddling zero.
- **Kind.** Theorem (open conjecture).
- **Sources.** Mauroy et al., Global Analysis of Firing Maps (orbi.uliege.be), Conjecture 1; Mauroy, dissertation, ch. 6 (orbi.uliege.be), Conjecture 2 (“Local QIF conjecture”), especially (6.7)–(6.8). The linked Mauroy–Sepulchre paper explicitly calls it “a conjecture still prevailing in the finite dimensional case.” Source: doi:10.1109/cdc.2011.6160621.
- **Open check.** Open (check Nov 29, confidence medium): Carrillo et al. (2024), ref. [35] (arXiv:2404.13703) cites the dissertation. Its theorems concern a continuum equation, in particular monotone phase-response functions, not the Jacobian of this finite map. The earlier weak-coupling result (doi:10.1109/cdc.2011.6160621) is also for the continuum. The dissertation proves the three-cluster case (Prop. 6.4.1); I found no resolution for arbitrary finite n.
- **Test.** Prove the spectral equivalence for all the stated parameters, or give an admissible parameter choice with rigorously certified spectrum that violates it. A weak-coupling continuum calculation does not decide it.
- **Why it matters.** This would tell whether the location of just two voltage thresholds determines local stability of a firing order in every finite network size. Existence of the firing order is not the missing result.
- **Lean.** Moderate. Define H on the open, nonabsorbing region of a finite-dimensional real space. Use the Fréchet derivative and complex roots of the characteristic polynomial; the hybrid network itself need not be implemented.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 69. Recurrence at the double-root critical point of a discrete Hawkes spike-count process

- **Status.** Open conjecture, not a result (screening list #144).
- **Setting.** Start with X₋₁=X₀=0. Given the past, Xₙ₊₁ has Poisson law of mean max(0,1+2Xₙ−Xₙ₋₁). Thus Yₙ=(Xₙ,Xₙ₋₁) is a time-homogeneous Markov chain on pairs of natural numbers. The baseline is 1; the two memory coefficients are (2,−1).
- **Claim.** Decide whether P(∃n≥1 : Yₙ=(0,0) | Y₀=(0,0))=1. The source asks for the recurrence/transience classification; it does not conjecture a direction for this corner.
- **Kind.** Theorem (open conjecture).
- **Sources.** Costa, Maillard & Muraro, “Perspectives and open problems,” discussion of Fig. 8: “the case a = 2 presents large excursions away from 0 but deciphering transient or recurrent behavior is difficult.” The boundary discussed there is b=−a²/4 for a≥2. Source: doi:10.1017/jpr.2024.28.
- **Open check.** Open (check Nov 29, confidence high): Costa et al., September 2024 follow-up (arXiv:2409.01660) cites the primary paper as [4] and describes its p=2 classification as “excluding boundary cases.” Its general sufficient condition and its length-three results do not classify (2,−1). I found no subsequent return-probability theorem covering this point.
- **Test.** Prove that the return probability is 1, or prove that it is strictly below 1. A long simulated excursion, or nonexistence of a stationary probability alone, does not distinguish the alternatives.
- **Why it matters.** This point is on the boundary between controlled and escaping activity. Excitation from the last bin competes with inhibition from the preceding one; the classifications on either side do not determine the boundary.
- **Lean.** Moderate. Use the explicit Poisson transition kernel on ℕ×ℕ. One can avoid an infinite path-space construction by defining the probability of a return by step k recursively and asking whether its supremum is 1.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 70. All rational spike-count plateaux for a periodically forced LIF neuron with a dynamic threshold

- **Status.** Open conjecture, not a result (screening list #145).
- **Setting.** Granados–Huguet model, Fig. 11(c): V′=−V+0.1+I(t), 2θ′=−θ+0.08+exp(0.1(V−0.53)). At V=θ reset (V,θ) to (0,θ+0.3). The input has period T=0.5, amplitude A on the first half-period and zero on the second. Let P_A be the map from one forcing onset to the next.
- **Claim.** For each coprime 0<p<q, does there exist a nonempty open interval J⊂(0,∞) such that for every A∈J, P_A has an attracting orbit of least period q with either zero or one spike per forcing cycle and exactly p spikes in its q cycles? This is the all-rational-plateaux part of the proposed staircase, not a claim of global uniqueness or continuity.
- **Kind.** Theorem (open conjecture).
- **Sources.** Granados & Huguet, Fig. 11(c) and Discussion: “it still remains an open question whether it can occur in 2-dimensional maps and under which conditions.” Here “it” is period adding. The caption fixes b=0.1; the authors report numerical evidence, not the infinite staircase. Source: arXiv:1610.02930.
- **Open check.** Open (check Nov 29, confidence medium): Bartłomiejczyk, Belmonte-Beitia & Signerska-Rynkowska (2026), ref. [20] (arXiv:2609.32842) cites this paper. They prove uniqueness for the non-hybrid periodic response and at most one reset-free periodic orbit in the hybrid system. Neither result gives spiking orbits for every rational ratio on the Fig. 11(c) slice. I found no proof of that subclaim.
- **Test.** Prove existence of a plateau for every reduced p/q on this parameter slice, or prove that at least one such plateau is absent. Computing many periods or proving one periodic orbit exists is insufficient.
- **Why it matters.** The rational number p/q is a measurable prediction: spikes per input cycle on a locked response. The question is whether the second state variable preserves the complete family of locking ratios seen in scalar firing maps.
- **Lean.** Moderate to high. Define the flow on each half-period, the first threshold hit, the reset, and the stroboscopic map. Least period uses finite iterates; attraction is convergence under P_A iterated q steps, locally at a point of the orbit.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 71. Can infinitely many mean-field IF blow-up episodes accumulate in finite dilated time?

- **Status.** Open conjecture, not a result (screening list #146).
- **Setting.** Use the excitatory noisy LIF equation with diffusion a>0, coupling b>0, reset V_R<V_F, and initial probability density n⁰∈L¹(ℝ)∩L²(ℝ) with finite second moment. Take a limiting solution of Dou et al., Thm. 2.3, in cumulative-firing time τ. Specifically, the approximants obey ∂τnε+∂v[(b−vQε)nε]−aQε∂vvnε=δ_{V_R}−Qεφεnε, where φε(v)=1_{v≥V_F}/ε and Qε=(∫φεnε dv)⁻¹. In the limit use the continuous representative M(τ)=∫_[V_F,∞) n(τ,v)dv; I_bl={τ:M(τ)>0}.
- **Claim.** For every such subsequential limit and every finite L>0, does I_bl∩[0,L] have only finitely many connected components? This is about the positive-over-threshold-mass set in the dilated clock, not local finiteness of jumps for an arbitrary choice of continuation in physical time.
- **Kind.** Theorem (open conjecture).
- **Sources.** Dou, Perthame, Salort & Zhou, §7: “we don’t know if I_bl can have infinite number of connected components on a finite interval.” See §5 for I_bl and §6 for results on individual components. Source: arXiv:2409.14749.
- **Open check.** Open (check Nov 29, confidence high): Papadopoulos & Taillefumier (2025), §1.2 and ref. [12] (arXiv:2508.15961) studies a buffered time change and refractory periods, not local finiteness for these limits. Perthame, Rieutord & Salort (2026), ref. [14] (arXiv:2610.41497) studies blow-up for a whole-line model with superlinear drift. Neither settles the quoted finite-interval question.
- **Test.** Prove local finiteness for all admissible data and limits, or construct admissible data and a limit with infinitely many distinct components on some [0,L].
- **Why it matters.** A positive answer rules out accumulation of distinct blow-up episodes on compact intervals in this continuation. Describing what happens inside a single episode does not rule out accumulation.
- **Lean.** High. Encode the approximation and its weak limit with measure-valued curves and tests against smooth functions. Once M is specified with its continuous representative, the target is ordinary topology of an open subset of a real interval.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 72. Convergence to a uniform voltage plateau in a strongly excitatory delayed LIF population

- **Status.** Open conjecture, not a result (screening list #147).
- **Setting.** Fix the no-equilibrium example V_R=1, V_F=2, diffusion 1, connectivity b=2.2 and delay d=0.1. On v<2, the delayed density satisfies ∂ₜp+∂ᵥ[(−v+bN(t−d))p]−∂ᵥᵥp=N(t)δ₁, p(t,2)=0, N(t)=−∂ᵥp(t,2⁻). Use smooth nonnegative initial densities compactly supported below 2 with integral 1, and zero rate history on [−d,0].
- **Claim.** For every such initial density, does the global delayed solution converge weakly as t→∞ to the uniform probability law on [1,2]? Equivalently, for every bounded continuous f on ℝ, does ∫f(v)p(t,v)dv→∫₁²f(v)dv? This fixed-parameter, weak-convergence claim isolates one consequence of the plateau prediction.
- **Kind.** Theorem (open conjecture).
- **Sources.** Cáceres & Ramos-Lora, §4.2.2, Fig. 11, §4.4 and Conclusions: “The rigorous demonstration of the conjectures arising from our results is posed as future work.” Figure 11 is the b=2.2, d=0.1 example; the choice of weak convergence makes the profile claim precise. Source: arXiv:2011.05860.
- **Open check.** Open (check Nov 29, confidence high): Cáceres, Cañizo & Ramos-Lora (2024), ref. [37] (arXiv:2403.00971) proves the dynamical connection with its sequence of approximate equilibria for small b, not this b. Their 2025 analysis, Introduction, item 1 (doi:10.1007/s00220-025-05287-5) still says positive-delay solutions in the no-equilibrium regime are “expected to converge” to the uniform plateau. I found no later proof for this parameter choice.
- **Test.** Prove the limit for all the stated data, or produce admissible data and a bounded continuous test function for which it fails. Taking a limit of a family of static profiles is not the same as taking the limit of the evolving PDE.
- **Why it matters.** The candidate long-time profile is not an ordinary stationary density with finite firing rate. Proving convergence would explain what replaces equilibrium when transmission delay prevents a finite-time explosion.
- **Lean.** High for the PDE, modest for the target. Encode the threshold trace, the reset source and the delayed flux. State convergence using integrals of bounded continuous functions; no formalization of a simulated particle ensemble is needed.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 73. An exact positive image measure for the first spike at a logarithmic boundary

- **Status.** Open conjecture, not a result (screening list #148).
- **Setting.** A stochastic perfect IF neuron starts at reset 0 with voltage V(t)=B(t), standard Brownian motion, until the first hit of b(t)=log(2+t). Equivalently, use the fixed threshold log 2 and voltage B(t)−log((2+t)/2). Only the first interspike interval is at issue.
- **Claim.** Does there exist a nonnegative σ-finite Borel measure μ supported on [2 log 2,∞) such that, for every 0<t≤1, ∫ exp((θ log(2+t)−θ²/2)/t) μ(dθ)=1? This is a concrete case of inverse-method-of-images representability, not a question about whether the first-passage law exists.
- **Kind.** Theorem (open conjecture).
- **Sources.** Christensen, Hallmann & Klein, Introduction: “the still open question of the existence and characterisation of such a measure μ for a given curve b.” Section 5.3, Fig. 3, tests log(2+t) at t₀=1 numerically. This is a named test case of their open problem, not a separate numbered conjecture. Source: arXiv:2404.16615.
- **Open check.** Open (check Nov 29, confidence medium): Hernández-del-Valle (2026), Introduction and ref. [1] (arXiv:2610.30298) cites the source and uses signed images for convex monomial boundaries. It does not give a positive measure for this concave logarithm. The original Theorem 4.3 requires an exact equality of optimization values; §5.3 reports numerical agreement, not a proof of that equality. I found no exact resolution of this test case.
- **Test.** Prove existence of a positive measure satisfying the identity at every time in the interval, or prove nonexistence. A signed measure or a finite discretization that matches the identity to many digits does not suffice.
- **Why it matters.** Such a measure yields an exact Gaussian-image formula for the first-spike distribution over the interval. Numerical boundary crossing probabilities do not supply this representation.
- **Lean.** Moderate. The conjecture itself needs only Borel measures on ℝ, a nonnegative integral and Real.exp/Real.log. Brownian motion and stopping times are needed for the first-spike interpretation, not for the proposition to be proved.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 74. Exponential relaxation for an age-dependent spiking population without a small-coupling bound

- **Status.** Open conjecture, not a result (screening list #149).
- **Setting.** Here the state s≥0 is time since the last spike, not voltage. With refractory time σ>0, the hazard is h(s,u)=φ(u)1_{s>σ}, where φ is smooth and 0<p₀≤φ≤p∞. A unit-mass density solves ∂ₜn+∂ₛn+h(s,N)n=0 with n(t,0)=N(t)=∫h(s,N(t))n(t,s)ds. Assume ψ(u)=u/φ(u) has ψ′>0 throughout [0,p∞]. Let σN*+ψ(N*)=1 and n*(s)=N* exp(−φ(N*)max(s−σ,0)).
- **Claim.** For every solution with nonnegative unit-mass L¹ initial density in the regime above, do there exist C,c>0 such that ‖n(t,·)−n*‖₁+|N(t)−N*|≤C exp(−ct) for all t≥0? The constants may depend on the data and parameters. No separate smallness assumption on the Lipschitz constant of φ is allowed.
- **Kind.** Theorem (open conjecture).
- **Sources.** Cáceres, Perthame, Salort & Torres, Perspectives: “we conjecture that the convergence rate in Theorem 3 for the inhibitory and weakly excitatory case is exponential”. Theorem 3 specifies both L¹ convergence of n and convergence of N. Source: arXiv:2103.10737.
- **Open check.** Open (check Nov 29, confidence high): Carrillo & Roux (2025), §4.5, Thm. 4.23 and ref. [255] (arXiv:2501.06015) explicitly says “the speed of convergence is unknown in Theorem 4.23” and attributes the exponential conjecture to [255]. Cáceres, Cañizo & Torres (2025) (arXiv:2502.13553) obtains rates for delayed equations under a small activity-Lipschitz condition, not this full regime.
- **Test.** Prove the exponential bound under ψ′>0 alone (with the stated hazard assumptions), or exhibit admissible data whose convergence is not exponential. A small-connectivity perturbation theorem alone is not enough.
- **Why it matters.** Qualitative convergence of both the activity and the age distribution is already known. The missing rate would quantify recovery after a perturbation across an entire inhibitory and weakly excitatory regime.
- **Lean.** Moderate to high. Use L¹ densities on the nonnegative reals. The source’s characteristic formula and scalar delay identity for N give an alternative to defining a general weak transport solution in Lean.
- **Area.** Spiking neuron models
- **Data.** None needed; this is a mathematical statement.

## 75. A fold of firing cycles in the original Hodgkin–Huxley axon

- **Status.** Open conjecture, not a result (screening list #150).
- **Setting.** In depolarization-positive voltage u relative to rest, u′=J−120m³h(u−115)−36n⁴(u+12)−0.3(u−Eₗ). Each gate y satisfies y′=αᵧ(u)(1−y)−βᵧ(u)y. Write ψ(z)=z/(exp(z)−1), ψ(0)=1. The (α,β) pairs for m,n,h are (ψ((25−u)/10),4e^(−u/18)), (0.1ψ((10−u)/10),0.125e^(−u/80)), and (0.07e^(−u/20),1/(1+e^((30−u)/10))). Set Eₗ=10.613 and hold J constant.
- **Claim.** There is a J*∈(6.25,6.28) at which a periodic orbit undergoes a nondegenerate saddle-node of cycles. Locally there are two cycles for J>J*, one attracting and one of saddle type, and none for J<J*. These counts are local to the colliding pair, not global counts of all HH cycles.
- **Kind.** Theorem (open conjecture).
- **Sources.** Troy, §3, describes the numerically inferred meeting of the two families: “this family coalesces with the family of large amplitude stable solutions”. Troy’s estimated current was 6.8. The interval in this statement uses the later continuation with the stated leak convention, not Troy’s number as an exact constant. Source: doi:10.1090/qam/472116.
- **Open check.** Open (check Nov 29, confidence high): Hendrick (2026), preprint (doi:10.5281/zenodo.23096223) cites Troy and reports computer-assisted proofs of the Hopf points and bistability at J=8. Its §§8–11 (raw.githubusercontent.com) gives J≈6.260321 numerically for Eₗ=10.613 and says: “Other open steps are a proof of the fold of cycles”. He et al. (2024) (doi:10.12693/aphyspola.146.102) also compute a fold by continuation, not by a validated enclosure.
- **Test.** Enclose a periodic orbit and its current; prove a simple +1 multiplier of a transverse return map, its other multipliers inside the unit disk, and nonzero parameter and quadratic fold coefficients with the indicated unfolding. An equivalent analytic proof counts.
- **Why it matters.** This would locate the lower fold of the firing branch. Proving coexistence of rest and firing at a single current does not locate that fold.
- **Lean.** Moderate statement: define a real four-vector field, extend ψ continuously at zero, and define a local section and its first-return map. The demanding proof obligations are derivative enclosures and a fold test on the three-dimensional section.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 76. An isolated periodic orbit in the two-cell Matsuoka half-center

- **Status.** Open conjecture, not a result (screening list #151).
- **Setting.** For i,j∈{1,2}, j≠i, let zᵢ=max(xᵢ,0), τₓxᵢ′=−xᵢ−byᵢ−aᵢⱼzⱼ+sᵢ and τᵧyᵢ′=−yᵢ+zᵢ. Both drives and both inhibitory weights are positive. Put r=s₂/s₁.
- **Claim.** For every such circuit with τₓ>0, τᵧ>3τₓ, τₓ/τᵧ<b≤(τᵧ−τₓ)²/(4τₓτᵧ), √(a₁₂a₂₁)>1+τₓ/τᵧ, and a₂₁/(1+b)<r<(1+b)/a₁₂, there is a nonconstant isolated periodic orbit. Neither equality of the weights nor equality of the drives is assumed.
- **Kind.** Theorem (open conjecture).
- **Sources.** Muramatsu & Kori, discussion following the oscillation inequalities (10a–c): “these oscillations are empirically observed as limit cycles, which has not been mathematically guaranteed yet.” Source: doi:10.1063/5.0220075.
- **Open check.** Open (check Nov 29, confidence high): Muramatsu & Kori (2024) (arXiv:2405.08409) derive the fixed-point conditions and distinguish them from a limit-cycle theorem. Berg et al. (2026) (doi:10.1016/j.conb.2026.103284) directly cite this paper in their review of spinal motor control; they do not prove periodic-orbit existence under these inequalities.
- **Test.** Prove existence throughout the stated open oscillatory region, or give an admissible counterexample. Uniqueness, global attraction and a period formula are not required. A proof only on the symmetric subspace does not settle the asymmetric case.
- **Why it matters.** Bounded activity without a stable equilibrium need not be a rhythm. This would give the four-state circuit a theorem guaranteeing a repeating orbit in its proposed oscillatory region.
- **Lean.** Relatively short statement: max is continuous and Lipschitz. Use a trajectory ℝ→ℝ⁴, a period T>0, nonconstancy and an open tube containing no other periodic orbit as a subset. No nonsmooth derivative at a switching plane is needed to state it.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 77. A Smale horseshoe in unforced Hodgkin–Huxley

- **Status.** Open conjecture, not a result (screening list #152).
- **Setting.** Use the space-clamped squid-axon vector field of Guckenheimer & Oliva, p. 105, with its original gating rates, leak offset 10.599, and the constant stimulus labelled I=7.8617827403 in §2. In their voltage convention spikes point down. P is the first return to v=−4.5 with v increasing, in section coordinates (m,n,h).
- **Claim.** There exists a nonempty compact uniformly hyperbolic set Λ in the domain of P such that P(Λ)=Λ and P restricted to Λ is topologically conjugate to the bilateral full shift on {0,1}^ℤ.
- **Kind.** Theorem (open conjecture).
- **Sources.** Guckenheimer & Oliva, §1, p. 106: “we do not give a rigorous proof that chaos exists in this system.” Section 2 specifies the return section, parameter and two proposed horseshoe blocks. Source: doi:10.1137/S1111111101394040.
- **Open check.** Open (check Nov 29, confidence high): Hendrick (2026), preprint (doi:10.5281/zenodo.23096223) directly cites Guckenheimer & Oliva. The discussion and §11 (raw.githubusercontent.com) distinguish their numerical chaos result from the preprint’s validated periodic orbits and identify a proof of chaos as further work; no horseshoe is certified.
- **Test.** Prove the conjugacy and hyperbolicity for the specified return map, for example by certified covering and invariant-cone inequalities. A sampled stretching diagram, a positive numerical Lyapunov exponent, or chaos under periodic forcing does not suffice.
- **Why it matters.** It would establish deterministic chaos in the original autonomous four-state model. The invariant set need not attract spikes; the distinction matters for excitation thresholds.
- **Lean.** Define the shift on ℤ→Fin 2 with product topology, a first-return map on its partial domain, and a homeomorphism intertwining the two maps. Adding invariant stable/unstable splittings and uniform derivative estimates makes the formalization substantial.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 78. Where the FitzHugh–Nagumo two-pulse branch ends

- **Status.** Open conjecture, not a result (screening list #153).
- **Setting.** On ℝ, uₜ=uₓₓ+u(u−a)(1−u)−w and wₜ=ε(u−γw). In ξ=x+ct, c>0, profiles solve u′=v, v′=cv−u(u−a)(1−u)+w, w′=(ε/c)(u−γw). A pulse is a nonconstant orbit tending to (0,0,0) at both ends, modulo translation in ξ.
- **Claim.** Fix 0<γ<4. For all sufficiently small ε>0, the two-pulse end of the Carter–Sandstede Theorem 2.2 family, continued from its type-6 profiles, terminates on the Belyakov locus in the (a,c)-plane. That is, its limiting parameters have a repeated negative eigenvalue of the rest-state spatial Jacobian, on the boundary between a real stable pair and a complex stable pair; the same branch does not continue through that boundary as two-pulses.
- **Kind.** Theorem (open conjecture).
- **Sources.** Carter & Sandstede, Fig. 3 caption: “We conjecture that this branch of 2 pulses then terminates at the Belyakov transition” for sufficiently small ε. Remark 4.13 explains where the matching construction breaks down. Source: doi:10.1137/16m1080707.
- **Open check.** Open (check Nov 29, confidence high): Barrio, Ibáñez & Pérez (2024) (nature.com) cite the paper as ref. 32 and study the geometry of computed homoclinic bifurcation sets. They do not prove the endpoint in Remark 4.13. The subsequent spectral analysis of transitional pulses (arXiv:2005.11683) uses the already constructed family rather than completing its two-pulse end.
- **Test.** Continue that specific family to the stated eigenvalue collision and establish termination there, or prove another endpoint/continuation. Constructing other double pulses near some Belyakov point is not enough.
- **Why it matters.** The known theorem explains how one traveling action potential acquires a second large excursion. It stops short of explaining where this particular family ceases to exist.
- **Lean.** Use HasDerivAt for the three profile equations and limits at ±∞. Fix the translation by a section crossing, encode type-6 by the two excursion sections of the source, and continue in parameter–profile space. The eigenvalue collision itself is a polynomial condition.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 79. Sharp stability radius for a FitzHugh–Nagumo pulse on a cylindrical axon

- **Status.** Open conjecture, not a result (screening list #154).
- **Setting.** On the surface of radius ρ(x), let uₜ=Δₛu+u(u−α)(1−u)−w, wₜ=ε(u−γw). Fix 0<α<1/2 and small positive γ,ε in the fast-pulse regime. For ρ≡R, Δₛ=∂ₓₓ+R⁻²∂θθ. Let Φ(x−ct) be the fast pulse and M its axial translates. Use the H²,¹ graph norm: u,w,Δₛu,∂ₓw in L², with the reference-cylinder norm transported to a warped cylinder.
- **Claim.** Determine R*=sup{r>0 : for every 0<R<r both estimates below hold}, allowing R*=∞. (i) On the straight cylinder, every sufficiently small H²,¹ perturbation, including θ-dependent ones, decays exponentially to a translate of the fast pulse in the moving frame. (ii) If δ=‖ρ−R‖C²/R is sufficiently small, solutions starting near M exist globally and satisfy dist(U(t),M)≤C exp(−ηt) dist(U(0),M)+C′δ for all t≥0, with constants independent of that perturbation. The authors’ conjectured sufficient bound is R*≥1/√(1−α); they do not claim equality.
- **Kind.** Theorem (open conjecture).
- **Sources.** Karali, Tzirakis & Sigal, Introduction, “Results of [37]”: “However, the optimal interval of R for which the results of [37] hold is not known.” The preceding sentence conjectures the range R<1/√(1−α). Source: doi:10.1007/s00332-025-10152-9.
- **Open check.** Open (check Nov 29, confidence high): Talidou, Burchard & Sigal, Theorems 1.1–1.2 (arXiv:2004.06878) prove these two estimates for R≤1. Talidou (2025) (arXiv:2510.08028) cites the conjecture paper as ref. 12 and the pulse paper as ref. 23; its new stability theorem treats traveling fronts, still with R≤1. It does not determine the pulse radius.
- **Test.** Identify the sharp interval, including endpoint behavior if finite, by rigorous estimates or a proved equivalent criterion that determines its endpoint. Extending both estimates to R<1/√(1−α) settles the authors’ explicit lower-bound conjecture, not necessarily the sharp-radius problem.
- **Why it matters.** The usual one-dimensional stability theorem cannot answer the question about angular perturbations and robustness to a varying axon radius. A sharp interval separates a restriction of the proof from a genuine width effect.
- **Lean.** Heavy formalization: define the periodic cylinder, mixed Sobolev norm via weak derivatives, mild solutions and the translation orbit. The sharp endpoint can be an extended nonnegative real. The C² warping error and quantifiers over non-axisymmetric data must be retained.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 80. Does the two-to-three-spike homoclinic curve close in Hindmarsh–Rose?

- **Status.** Open conjecture, not a result (screening list #155).
- **Setting.** Use x′=y−x³+bx²−z+I, y′=1−5x²−y, z′=0.03[4(x+1.6)−z]. Only (b,I) vary. A homoclinic solution tends to the same saddle equilibrium in both time directions.
- **Claim.** At ε=0.03, the primary homoclinic branch hom⁽²˒³⁾ of Barrio–Ibáñez–Pérez, Fig. 11A, has as its parameter projection a single simple closed curve. In particular, the two ends of the continuation at the missing segment belong to the same isola, not to two curves meeting or crossing there. The claim concerns the one-round family whose large voltage excursions change from two on one side to three on the other, not every homoclinic orbit of this vector field. A figure-independent existence version asks for a continuous family of homoclinic profiles, modulo translation, over an embedding S¹→ℝ², with two disjoint nonempty open arcs on which the voltage has respectively two and three transverse upcrossings of a common level above the saddle voltage.
- **Kind.** Theorem (open conjecture).
- **Sources.** Barrio, Ibáñez & Pérez (2020), discussion of Fig. 11A: “it is perfectly logical to conjecture in this case that both sides of the curve are connected giving an isola”. They explicitly contrast ε=0.03 with ε=0.07, where the numerical continuation closed. Source: doi:10.1063/1.5138919.
- **Open check.** Open (check Nov 29, confidence medium): The authors’ 2024 Scientific Reports paper (nature.com) cites the primary study as ref. 1 and shows hom⁽²˒³⁾ again in Fig. 7(b). It explains that the surfaces are assembled from AUTO continuations at successive ε. This is further numerical evidence, not a validated closure or injectivity proof at ε=0.03.
- **Test.** Give a continuous injective parametrization S¹→ℝ² of the parameter loop, with certified homoclinic connections along it and identification of both traced sides of Fig. 11A; or establish that the component has different topology. A closed polyline through AUTO points is not a proof.
- **Why it matters.** This is a specific global step in the classification of spike adding. Local continuation around either sharp turn cannot distinguish a single loop from the alternative geometry in the authors’ Fig. 12.
- **Lean.** Use a phase condition to represent homoclinic profiles by maps ℝ→ℝ³. Encode a parameter loop as an embedding of the circle. For a repository statement, replace the figure label by certified transversal boxes on each of the two indicated continuation arcs; this branch identification is a real part of the problem.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 81. A three-spike maximal canard in piecewise-linear Morris–Lecar

- **Status.** Open conjecture, not a result (screening list #156).
- **Setting.** Let 0<ε<k<1, δ<0 and √ε<a<1. Let f be continuous, equal to −x on x≤−√ε, then affine with slopes δ,k,−1 on the intervals cut by √ε and 1. Set g(x)=min(1,max(0,(x−a)/(1−a))). The fast equations are εx′=f(x)−y+I, y′=g(x)−y. Append I′=σ, as in Eq. (7) of Penalva et al.; this is not the voltage-feedback equation (6). Write β=√ε(1−k+2δ), so f(x)=kx+β in the saddle strip √ε<x<a.
- **Claim.** For some fixed admissible ε,k,δ, there are aⱼ∈(√ε,1) and nonzero σⱼ→0 for which the unstable sheet of the saddle slow line connects back to its stable sheet after exactly three excursions into x>1. Concretely take an orbit segment starting in √ε<x<a on y=0, leaving that strip to the right and ending in the strip on x=y/(k+ε)−(I+β)/k−σε/k². Between the endpoints, {t:x(t)>1} has exactly three components with transverse entry and exit. This is a three-spike connection, not a periodic orbit of the drifting system.
- **Kind.** Theorem (open conjecture).
- **Sources.** Penalva et al., conclusion: “the existence of more than 2 spikes seems to require a more complex treatment, and we leave it for future work.” Sections 4–5 specify the matching problem from the unstable sheet back to the stable sheet. Source: doi:10.1007/s00332-024-10029-3.
- **Open check.** Open (check Nov 29, confidence high): Li et al. (2025) (doi:10.1016/j.chaos.2025.117633) cite Penalva et al. in a comparison of spike adding by solution continuation. Motta et al. (2026) (doi:10.1007/s11071-025-12143-7) also cite it but study a different adaptive piecewise-linear neuron. Neither establishes a three-excursion connection for Eq. (7).
- **Test.** Construct such a sequence of exact connections, for example by solving the piecewise-affine flight equations and proving the six crossing inequalities. Plots of three spikes in the feedback model do not address this statement.
- **Why it matters.** This is the first spike count not covered by the one- and two-spike matching results. It tests whether the same saddle slow manifold can organize a third spike.
- **Lean.** Moderate statement: piecewise functions, real matrix exponentials or HasDerivAt, ordered switching times, and strict inequalities on the open flight intervals. The displayed planes eliminate the need for an abstract slow-manifold library just to state the problem.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 82. The SNIC surface in the planar piecewise-linear Morris–Lecar model

- **Status.** Open conjecture, not a result (screening list #157).
- **Setting.** Let 0<ε<k<1, δ<0 and √ε<a<1. Let f be continuous, equal to −x on x≤−√ε, then affine with slopes δ,k,−1 on the intervals cut by √ε and 1. Set g(x)=min(1,max(0,(x−a)/(1−a))). The fast equations are εx′=f(x)−y+I, y′=g(x)−y. Here I is constant, k=0.52 and δ=−0.1. The nonsmooth saddle-node surface SN₁ has I=−√ε(1+2δ), where the equilibria coalesce at x=√ε.
- **Claim.** For k=0.52 and δ=−0.1 as in Fig. 4, the saddle-node homoclinic curve Γ on SN₁ is, locally along a nonempty arc, the relative boundary in SN₁ of a relatively open patch of saddle-nodes on invariant circles. At parameters in the patch there is an invariant Jordan curve consisting of the saddle-node and a single nonstationary orbit asymptotic to it at both ends; on the spiking side there are nearby periodic orbits whose periods diverge at the surface. Γ is the termination on SN₁ of the ordinary saddle-loop surface H₀ of Theorem 2 and Fig. 4.
- **Kind.** Theorem (open conjecture).
- **Sources.** Penalva et al., conclusion: “It remains to find the saddle-node on invariant circle bifurcation manifold, which we conjecture will also start at the saddle-node homoclinic orbit bifurcation curve.” Source: doi:10.1007/s00332-024-10029-3.
- **Open check.** Open (check Nov 29, confidence high): Pérez-Cervera & Teruel (2024) (doi:10.1016/j.cnsns.2024.108044) cite the paper in work on slow passage through a transcritical bifurcation. Li et al. (2025) (doi:10.1016/j.chaos.2025.117633) compare spike-adding continuations. Neither identifies the planar SNIC surface or proves its attachment to Γ.
- **Test.** Identify a patch and its boundary by matching the returning separatrix to the saddle-node in the planar flow. Establish the invariant circle and the adjacent infinite-period limit, or show that the proposed attachment fails. Finding only the equilibrium collision or the ordinary saddle loop is insufficient.
- **Why it matters.** This distinguishes two ways repetitive firing can start: a saddle-node anywhere in the phase plane is not necessarily a saddle-node on a global firing orbit.
- **Lean.** Use the same Lipschitz planar flow, an embedded circle, orbit limits, relative frontier inside SN₁ and a period-divergence limit. Define the saddle-node by the colliding equilibria on adjacent linear pieces, not by a smooth second-derivative test at the corner.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 83. A mixed-type torus canard in the Leidenator elliptic burster

- **Status.** Open conjecture, not a result (screening list #158).
- **Setting.** In polar coordinates r≥0, θ modulo 2π, use r′=r(μ+2r²−r⁴), θ′=1, μ′=ε(k−r²−αμ). Fix α=1/5, the value in Fig. 7 of Baspinar–Avitabile–Desroches. The equilibrium branch r=0 and the family of fast cycles μ=r⁴−2r² meet at the subcritical Hopf point.
- **Claim.** A concrete headless-canard subproblem: put b=1/2, q=b⁴−2b². For all sufficiently small ε>0 there are k(ε)→0 and a periodic orbit Cε of the (r,μ) system in r>0 such that Cε tends in Hausdorff distance to the union of three arcs: r=0 for q≤μ≤0; (r,r⁴−2r²) for 0≤r≤b; and μ=q for 0≤r≤b. Thus the orbit follows the attracting silent branch and the repelling fast-cycle branch before returning. Choice of b picks one member of the authors’ singular family.
- **Kind.** Theorem (open conjecture).
- **Sources.** Baspinar, Avitabile & Desroches, conclusion: “the question of rigorous existence of mixed-type TCs is very natural and we will consider it in a follow-up study.” Section 3.2, Case 4, and Figs. 5 and 7 distinguish the singular construction from computed nonsingular orbits. Source: doi:10.1063/5.0037204.
- **Open check.** Open (check Nov 29, confidence medium): Song & Liu (2025) (doi:10.1140/epjs/s11734-025-02041-9) cite the primary paper in a review of neuronal mixed-mode oscillations. Liu et al. (2026) (doi:10.1140/epjs/s11734-026-02224-y) cite it as ref. 88 in an analysis of asymptotic return maps. Neither gives a persistence theorem for the mixed-type Leidenator orbit. The specified headless member is a formalization of the open family, not a verbatim numbered conjecture.
- **Test.** Prove the existence and stated singular limit, or rule them out for the chosen itinerary. Lifting Cε by the angular circle gives a torus; no rational resonance or periodicity of every lifted trajectory is required.
- **Why it matters.** The missing result is passage from a singular concatenation at ε=0 to a nonsingular invariant torus. A simulation near the Hopf point cannot make that passage.
- **Lean.** Use positive-radius planar periodic-orbit images and Hausdorff distance between nonempty compact subsets of ℝ². These give a comparatively short statement despite the difficult singular limit; the angular variable can be restored by a product with the circle.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 84. Chaos in the potassium-slow Hodgkin–Huxley mixed-mode regime

- **Status.** Open conjecture, not a result (screening list #159).
- **Setting.** Use Kaklamanos–Popović–Kristiansen Eq. (7), not the standard-timescale HH system: e v′=Ī−(v−0.5)m³h−0.3(v+0.77)n⁴−0.0025(v+0.544), y′=(y∞(v)−y)/(τᵧ t̂ᵧ(v)), y=m,h,n, with the gate functions of Eqs. (3), (7)–(11). Take the n-slow Fig. 12 setting, e=0.0083, τₙ=100, with the nonslow gate multipliers fixed at one. The unscaled current is I=100gNa Ī.
- **Claim.** Decide whether there is a constant I∈[64.5,150] and a compact flow-invariant set K in ℝ×[0,1]³ on which the time-one map has positive topological entropy. This is a bounded-parameter version of the authors’ n-slow chaos question: the interval spans Fig. 12(b)–(d), from a mixed-mode trace into relaxation firing. It is not a claim that the trace in panel (b) is chaotic.
- **Kind.** Theorem (open conjecture).
- **Sources.** Kaklamanos, Popović & Kristiansen, end of §4: “it would be worth investigating whether chaotic dynamics can be realised in the corresponding Ī-regime.” They point to Fig. 12(b). The entropy criterion and closed test interval are the proposed formal version of their question. Source: arXiv:2203.02948.
- **Open check.** Open (check Nov 29, confidence medium): Lin et al. (2025) (doi:10.1016/j.matcom.2025.01.003) directly cite the source in their geometric analysis of a three-timescale *coupled reduced* HH system. That analysis does not decide positive entropy for the single four-state system specified here. The source itself distinguishes prior reports for h slow from the open n-slow question.
- **Test.** A single parameter and a rigorous positive-entropy invariant set suffice for a positive answer; for a negative answer, exclude such a set throughout the specified interval. A result for h slow, for a coupled reduction, or for a periodically forced cell does not settle it.
- **Why it matters.** This tests whether slowing potassium activation, rather than sodium inactivation, can produce genuinely chaotic dynamics in the single cell. An irregular sequence of small and large spikes need not have positive entropy.
- **Lean.** Define a time-one map of the smooth four-dimensional flow and quantify over nonempty invariant compact subsets of ℝ×[0,1]³. Entropy can be stated directly by exponential growth of finite separated sets, without a formal definition of a mixed-mode waveform.
- **Area.** Single-neuron excitable dynamics
- **Data.** None needed; this is a mathematical statement.

## 85. Does a bistable front still propagate when outgoing branches merge close to the junction?

- **Status.** Open conjecture, not a result (screening list #160).
- **Setting.** On a finite metric core with attached half-lines, let u_t=u_xx+f(u) on each edge, with continuous voltage and Σₑρₑ∂νuₑ=0 at each vertex. Each thickness ρₑ is positive and constant; all half-lines have the same thickness. For some 0<a<1, f∈C¹ has zeros 0,a,1, signs −,+ on (0,a),(a,1), derivative signs −,+,− at the zeros, and ∫₀¹f>0. For the entire solution arriving as a single traveling front along ray i, let vᵢ be its local limit as t→∞. Write i→j when vᵢ tends to 1 at infinity on ray j.
- **Claim.** Suppose i→jₖ for m≥2 distinct rays jₖ other than i. Keep a segment of arbitrary length Lₖ>0 on each jₖ, identify the distal ends of those segments, and attach one new half-line of the original common thickness there. Must i invade the new half-line for every choice of the Lₖ, without a symmetry assumption?
- **Kind.** Theorem (open conjecture).
- **Sources.** Matano & Jimbo, Remark 2.12 after Theorem 2.11: “Without such symmetry, we do not know if we can drop the length condition.” Source: arXiv:2505.24418.
- **Open check.** Open (check Nov 29, confidence high): Mori, Ogawa & Sintavanuruk (October 2026) (arXiv:2610.32917) cite Matano–Jimbo as [3] for the incoming entire solution and its stationary limit. They study fronts on a periodic necklace, not unification of outgoing rays. I found no resolution of Remark 2.12. Equal cut lengths with a symmetry permuting the outgoing rays are already covered by the original remark.
- **Test.** Prove the implication for arbitrary positive lengths, or give an admissible graph, f and lengths for which the original rays are invaded but the new ray is blocked. Sufficiently long segments are already covered by Theorem 2.11.
- **Why it matters.** This isolates a propagation-failure mechanism in a scalar active-cable model: can moving a junction turn successful transmission into blocking without changing the reaction law? Rejoining branches can create a cycle; this is not a claim about propagation at an isolated Y-junction.
- **Lean.** High setup cost. Represent each edge by an interval or half-line, impose one-sided derivatives at incidences, and define invasion by two successive limits. Quantifying over certified incoming solutions separates the statement from formalizing their existence.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 86. Which multiport measurements identify all rates of a passive compartment chain?

- **Status.** Open conjecture, not a result (screening list #161).
- **Setting.** On the labelled path 1,…,n, assign independent positive rates kᵢⱼ to both directions of each edge (j→i), and a positive leak ℓⱼ precisely at j∈L. Set Aᵢⱼ=kᵢⱼ on adjacent distinct vertices, zero on other off-diagonals, and Aⱼⱼ=−Σᵢkᵢⱼ−ℓⱼ, taking missing leaks as zero. With zero initial state, known inputs at I and observed states at O, the data are the full rational matrix Hθ(s)=P_O(s·Id−Aθ)⁻¹B_I. Both port sets are nonempty.
- **Claim.** Classify all ordered markings (I,O,L), uniformly in n, for which θ↦Hθ is generically locally identifiable when |I|>1 or |O|>1. Precisely: outside a proper algebraic subset of positive rate space, each θ has a neighborhood in which no other parameter vector has the same H.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ahmed et al., §6, “Discussion”: “A classification is known when there is only one input and one output (Proposition 2.21), but this problem is unresolved when there are multiple inputs or outputs.” Source: arXiv:2412.05283.
- **Open check.** Open (check Nov 29, confidence high): Meshkat & Shiu, Question 5.2 (2025 preprint, revised 2026) (arXiv:2507.04496) cite Ahmed et al. as [1] and ask how the one-input/one-output theorem extends to multiple inputs or outputs on bidirected trees. The multiport directed-cycle result in Ahmed et al. is not a theorem for bidirected paths.
- **Test.** Give an explicit necessary-and-sufficient condition in terms of the positions of inputs, outputs and leaks, and prove it for every path length. Running an existing Jacobian-rank test separately for particular marked paths is not a classification.
- **Why it matters.** It asks which compartment locations distinguish coupling from leakage, even with perfect measurements. In charge coordinates xⱼ=CⱼVⱼ a passive axial conductance gᵢⱼ yields a rate gᵢⱼ/Cⱼ. The target is identification of the rates with calibrated state outputs, not identification of all capacitances from uncalibrated voltages.
- **Lean.** Moderate. Use Fin n, finite sets of marked vertices, matrices over a rational-function field, and polynomial identities for transfer data. A generic full-rank minor gives a finite algebraic target once a proposed combinatorial criterion is supplied.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 87. Is 9/4 the sharp universal eigenvalue-ratio constant for a clamped cable tree?

- **Status.** Open conjecture, not a result (screening list #162).
- **Setting.** Let T be any finite compact metric tree with positive edge lengths and at least one edge. For −u″ on its edges impose Dirichlet conditions at every leaf, and continuity and Kirchhoff flux balance at all interior vertices. Order its eigenvalues 0<λ₁≤λ₂≤⋯ with multiplicity.
- **Claim.** Determine C*=sup{j²λₖ(T)/(k²λⱼ(T)): T as above, 1≤j<k}. In particular, is C*=9/4? The established bounds are 9/4≤C*≤4.
- **Kind.** Theorem (open conjecture).
- **Sources.** Harrell, Kennedy & Ramos, Open Problem 1.12(2), with Remark 1.6(2): “Is it 9/4, corresponding to the limit for equilateral stars as the number of edges diverges to ∞?” Source: arXiv:2603.26172.
- **Open check.** Open (check Nov 29, confidence medium): A September 2026 preprint on equality in the Pólya bound (doi:10.5281/zenodo.22946395) explicitly cites Harrell–Kennedy–Ramos. Its proposed result concerns Problem 1.12(3), equality in a lower bound for a single eigenvalue, not the two-index ratio in 1.12(2). I found no later proof of the sharp ratio; the forward-citation evidence here is a preprint.
- **Test.** A proof with C=9/4 settles sharpness, since equilateral stars approach that value. A certified tree and index pair exceeding it refutes the proposed value; determining the true sharp constant would then remain.
- **Why it matters.** For a uniform passive cable with V_t=D V_xx−gV, the modal decay rates are g+Dλₖ. The conjecture controls separation of the diffusion parts of those rates across all branching geometries; it is not a ratio claim about decay rates with the leak left in.
- **Lean.** High for a general proof: define the edgewise energy form, endpoint traces and its min–max eigenvalues. For a counterexample, a finite tree with a rigorously derived secular equation and certified eigenvalue indices would suffice.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 88. Which metric trees are uniquely determined by all-leaf measurements with nonstandard junction laws?

- **Status.** Open conjecture, not a result (screening list #163).
- **Setting.** Consider a finite compact metric tree T with labelled leaves. On each edge use −u″+qu with real continuous q. At each internal vertex allow a local self-adjoint law Aᵥu+Bᵥ∂νu=0, with rank[Aᵥ Bᵥ]=deg(v) and AᵥBᵥ*=BᵥAᵥ*. Require the law to couple the vertex rather than split it into independent blocks. For nonreal z, M_X(z) maps prescribed leaf values of a solution of −u″+qu=zu to its leaf derivatives; X denotes the whole model.
- **Claim.** Find a structural necessary-and-sufficient criterion on X for the following property: for every admissible Y with the same leaf labels, M_Y(z)=M_X(z) for every Im z>0 implies a leaf-label-preserving isometry of the underlying metric trees. Metric isometry ignores insertion of transparent degree-two subdivisions. The target is geometry, not uniqueness of a matrix representation of the vertex law.
- **Kind.** Theorem (open conjecture).
- **Sources.** Kurasov, §5, Conclusions (ams.org): “Certain sufficient conditions for trees to be reconstructable are known, but one needs a complete characterization of all such graphs as well as effective numerical algorithms.” Source: doi:10.1090/S0002-9939-2011-11077-3.
- **Open check.** Open (check Nov 29, confidence medium): Kurasov, Inverse Problems for Trees, §20.1 (doi:10.1007/978-3-662-67872-5_20) (2024 book edition, online 2023) directly cites the original as [335]; Observation 20.3 retains the cross counterexample and the chapter gives sufficient nonvanishing-scattering hypotheses. Farooq et al. (2025) (doi:10.1038/s41598-025-23400-5) cite the book, not the 2012 paper, and construct isoscattering examples, not a classification. The 2025 leaf-peeling posting (arXiv:2505.07466) cites the earlier star-reconstruction paper (staff.math.su.se). I could verify the direct citation in the book but not an independent 2024–26 journal article directly citing the 2012 paper; the status check is weaker here.
- **Test.** Prove both directions of an explicit condition on tree geometry, potentials and junction laws, not merely the definition in terms of M. It must account for known four-arm crosses on which alternating changes +t,−t,+t,−t in the arm lengths are invisible. Another such pair alone does not give the classification.
- **Why it matters.** This asks exactly when complete boundary measurements reveal branch locations and lengths. With ordinary Kirchhoff laws there are already reconstruction theorems. The unresolved class concerns generalized junctions; not every self-adjoint junction models a passive membrane.
- **Lean.** High. Represent a tree by intervals with labelled endpoints, encode the boundary conditions by finite complex matrices, and define M by the solution relation. The zero-potential subcase already contains the cross examples and permits explicit edge transfer matrices.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 89. Does balanced branching maximize terminal conductance for sufficiently many leaves?

- **Status.** Open conjecture, not a result (screening list #164).
- **Setting.** Give each edge of a finite tree unit conductance, with no shunts, and take all leaves as terminals. The Steklov operator sends terminal voltages to outward currents after harmonic extension to interior vertices. Write σ₂ for its smallest positive eigenvalue. For the candidate T*(ℓ,D), start with ℓ tokens at the root. Split s>1 tokens as evenly as possible among min(s,D) children at the root and min(s,D−1) elsewhere; stop each branch at one token.
- **Claim.** For every integer D≥3, does there exist ℓ₀(D) such that for every ℓ≥ℓ₀(D) and every finite tree T with ℓ leaves and maximum degree at most D, σ₂(T)≤σ₂(T*(ℓ,D))? Uniqueness of the maximizing tree is not part of the conjecture.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lin & Zhao, Definition 3.5 and Conjecture 3.6: “For sufficiently large ℓ,” the balanced tree attains the maximum. The construction above uses D−1 child slots below the root, as required by the degree cap and the floor/ceiling split in Definition 3.5. Source: arXiv:2407.08301.
- **Open check.** Open (check Nov 29, confidence high): Ai et al. (2026), numerical experiments and Problem 4.1 (arXiv:2603.26251) cite Lin–Zhao, prove σ₂≤D/ℓ, and report small-size failures of balanced optimality at (D,ℓ)=(3,8) and (4,6). They still ask for the maximizers. Their universal bound does not establish the eventual optimizer.
- **Test.** Prove the eventual inequality for each fixed D, or refute it with one fixed D and counterexamples for unbounded ℓ. A single small tree is not a disproof.
- **Why it matters.** For a shunt-free passive arbor, σ₂ is the minimum dissipated power for a unit-norm, mean-zero pattern of terminal voltages. The inequality predicts which branching layout maximizes that weakest terminal response.
- **Lean.** Moderate; a good finite-dimensional target. Use finite trees, the combinatorial Laplacian, its interior Schur complement, and the least Rayleigh quotient on mean-zero leaf vectors. The token construction recurses on a decreasing natural number.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 90. Which compartment tree maximizes terminal conductance at fixed matching number br+2?

- **Status.** Open conjecture, not a result (screening list #165).
- **Setting.** Use a finite unit-conductance tree, no shunts, all b leaves as terminals, and σ₂ the first positive eigenvalue of its voltage-to-current map. The matching number ν(T) is the maximum size of a set of pairwise vertex-disjoint edges. Define ES(b,p) as a spider with one central vertex: its b arms have lengths p+2, p+1, and p on each remaining arm, measured in edges.
- **Claim.** For integers b≥3 and r≥1, every tree T with b leaves and ν(T)=br+2 satisfies σ₂(T)≤σ₂(ES(b,2r)), with equality if and only if T is isomorphic to ES(b,2r).
- **Kind.** Theorem (open conjecture).
- **Sources.** Lin & Zhao, Conjecture 1.3: “The equality holds if and only if T is the extra special graph ES(b,2r).” Definition 2.4 specifies the spider for b≥3; the statement here uses that range. Source: arXiv:2508.13466.
- **Open check.** Open (check Nov 29, confidence medium): Ai et al. (2026), reference [10] (arXiv:2603.26251) cite this paper, but their extremal constraint is maximum degree and leaf count, not matching number. Their small counterexamples to a balanced-tree rule do not disprove Conjecture 1.3. I found no resolution of the inequality or its equality case.
- **Test.** Prove the inequality and the equality characterization, or give an exact counterexample to either. Computing the eigenvalues of ES itself is already done in Lemma 2.5.
- **Why it matters.** This is a distinct design constraint from a degree bound. It fixes how many disjoint pairs of compartments can be selected and predicts a specific, slightly asymmetric maximizer of the terminal electrical response.
- **Lean.** Moderate. Formalize matchings as finite edge sets and each spider arm as a path. The competitor inequality can use the leaf Rayleigh quotient; no continuum cable theory or radical formula for the spider eigenvalue is needed.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 91. Can an optimal branched wiring plan have arbitrarily long paths to its terminals?

- **Status.** Open conjecture, not a result (screening list #166).
- **Setting.** Fix 0<α<1 and compactly supported, mutually singular probability measures μ⁻,μ⁺ on ℝᵈ. A traffic plan P is a probability measure on 1-Lipschitz paths γ:[0,∞)→ℝᵈ with initial and final laws μ⁻,μ⁺. Set θ_P(x)=P{γ : x lies on γ}. Minimize Eα(P)=∫∫ θ_P(γ(t))^(α−1)|γ′(t)| dt dP(γ), integrating against arc length so stopped portions cost zero. Assume P is a finite-energy minimizer.
- **Claim.** For every such minimizer P, must there exist C<∞ such that length(γ)≤C for P-almost every γ? The constant may depend on the plan. The rooted wiring case singled out in the recent statement has μ⁻=δₛ and target support disjoint from s.
- **Kind.** Theorem (open conjecture).
- **Sources.** Bernot, Caselles & Morel, Optimal Transportation Networks, ch. 15, Problem 15.13. Prouff’s formulation in §2.1 of the 2026 open-problems report (arXiv:2611.03403) asks whether “the length function belongs to L^∞(Lip,P)” (notation normalized). Source: doi:10.1007/978-3-540-69315-4_15.
- **Open check.** Open (check Nov 29, confidence high): Teplitskaya, November 2026, §2.1 (arXiv:2611.03403) explicitly identifies Problem 15.13, derives only an L¹ estimate from finite energy, and discusses the Dirac-source case as a route to progress. Brasco & Santambrogio (cvgmt.sns.it) distinguish a positive result for regular target measures from the unrestricted problem.
- **Test.** Prove essential boundedness for every optimal plan under the stated hypotheses, or give compactly supported data and an optimal finite-energy plan with P{length>C}>0 for every C. Finite mean path length is known and is not enough.
- **Why it matters.** A common trunk is cheaper than separate routes in this model. The question is whether that economy can force unbounded detours in the distribution of soma-to-terminal distances, even when all terminals lie in a bounded region. It is a continuum wiring model, not a conjecture about finitely many paths in a finite tree.
- **Lean.** High. Define a measurable path space, endpoint pushforwards, path multiplicity, the extended-valued energy and its minimizers. The conclusion itself is short: ∃ C : ℝ, ∀ᵐ γ ∂P, length γ ≤ C.
- **Area.** Dendrites and neuronal trees
- **Data.** None needed; this is a mathematical statement.

## 92. Full-support equilibria under substitution into a CTLN skeleton

- **Status.** Open conjecture, not a result (screening list #167).
- **Setting.** A CTLN on a finite loopless digraph has equilibria x=[Wx+θ1]₊ (coordinatewise positive part), Wᵢᵢ=0, and Wᵢⱼ=−1+ε if j→i, −1−δ otherwise. Use the same θ,δ>0 and 0<ε<δ/(1+δ) in all networks. A graph is permitted if its own CTLN has an equilibrium with every coordinate strictly positive; stability is not required. Use the paper’s nondegenerate parameter choices: for every nonempty principal subsystem, I−Wσ and each matrix obtained from it by replacing one column by θ1 have nonzero determinant.
- **Claim.** Let H be a finite loopless digraph and replace each vertex i by a nonempty digraph Gᵢ. Keep internal edges; put all arrows from Gᵢ to Gⱼ if i→j in H and none otherwise. If H and every Gᵢ are permitted, then the resulting graph is permitted.
- **Kind.** Theorem (open conjecture).
- **Sources.** Curto, Geneson & Morrison, Conjecture 5.8: “Let G be a composite graph whose skeleton Ĝ is a permitted motif. Then G is a permitted motif if and only if every component Gᵢ is permitted.” Theorem 5.2 gives the forward implication; the statement above is the missing one. Source: arXiv:1804.00794.
- **Open check.** Open (check Nov 29, confidence high): Londoño Alvarez (2026) (arXiv:2606.07336) cites this paper. Its Theorem 1 restricts the possible components of an existing support; its exact gluing results concern particular architectures. Neither gives existence for an arbitrary permitted skeleton. I found no general proof or counterexample through 29 November 2026.
- **Test.** A proof for every permitted skeleton and all admissible components and parameters, or an explicit nondegenerate composite in which all the premises hold and no positive equilibrium exists.
- **Why it matters.** It would let one certify an equilibrium of a modular inhibitory circuit from the much smaller skeleton and component circuits. The converse alone cannot certify existence.
- **Lean.** Moderate setup. Represent vertices of the composite by a finite dependent sum and W by a real matrix. The conclusion is feasibility of (I−W)x=θ1 with x>0, so no ODE library is needed.
- **Related.** Same CTLN framework as #40 and #101, different question.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.
- **Result.** Disproved 2026-11-30, with a Lean-checked 5-node counterexample; true for skeletons on at most 3 vertices: [results/ctln-composite-skeleton/](../results/ctln-composite-skeleton/).

## 93. The dense-side vanishing window for directed flag H₁

- **Status.** Open conjecture, not a result (screening list #168).
- **Setting.** On n labelled vertices include each ordered nonloop arc independently with probability p; opposite arcs may coexist. A k-simplex is an ordered tuple of k+1 distinct vertices with all forward arcs present. The boundary is the alternating sum of deletions. β₁ is the rank of integral H₁, equivalently the dimension over ℚ after changing coefficients.
- **Claim.** Determine the set of α∈[−1/2,−1/4] for which limₙ Pr[β₁(dFl(Dₙ))=0]=1 when p=n^α. This is a threshold-classification problem, not an assertion that an endpoint is already known to be sharp.
- **Kind.** Theorem (open conjecture).
- **Sources.** Chaplin, journal Theorem 1.6 and §6, Table 1, row β₁(X⃗(G)): positive with high probability for −1<α<−1/2; zero with high probability for α<−1 or −1/4<α≤0. The question is the gap recorded by that row, not one of the paper’s numbered path-homology conjectures. Source: arXiv:2111.13493.
- **Open check.** Open (check Nov 29, confidence medium): Chaplin’s 2024 thesis, Theorem 2.1.5 (ora.ox.ac.uk), retains these bounds. Two citing works, the 2024 random-topology survey (doi:10.1007/s41468-024-00188-3) and the hippocampal homology paper (arXiv:2502.05680), discuss directed homology but do not give the missing directed-flag threshold. I found no later classification of this window.
- **Test.** Give the subset of the stated interval and prove both membership and nonmembership. No monotonicity assumption on β₁ is licensed. A threshold for the undirected clique complex or for path homology does not answer it.
- **Why it matters.** It supplies a null baseline for one-dimensional holes in a directed connectome. Lütgehetmann et al. (mdpi.com) applied this same construction to a Blue Brain neocortical column and to a directed Erdős–Rényi graph matched for size and density.
- **Lean.** Moderate–high. Only three finite rational chain spaces are needed. Encode β₁=0 as ker ∂₁=range ∂₂ using linear maps, then put the product Bernoulli measure on ordered arcs and state a limit along n. Do not use an unordered simplicial complex.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.

## 94. Short-cycle counts in the cortical small-world torus model

- **Status.** Open conjecture, not a result (screening list #169).
- **Setting.** Take the undirected nearest-neighbor square grid on (ℤ/Nℤ)² with periodic boundaries. Independently add each non-grid pair {u,v} at grid distance d>1 with probability c/(Nd), taking N large enough that these are probabilities. Count injective cycles without a distinguished start or orientation.
- **Claim.** For each fixed c>0 and integer k≥3, determine the leading asymptotic count in probability of simple k-cycles that use at least one added edge as N→∞. Precisely, find an explicit deterministic equivalent aₖ(N,c)>0 and prove Pr(|Xₖ/aₖ−1|>η)→0 for every η>0, or prove that no such equivalent exists. Xₖ is the total k-cycle count minus the deterministic grid count.
- **Kind.** Theorem (open conjecture).
- **Sources.** Janson, Kozma, Ruszinkó & Sokolov, §5, “Concluding remarks”: “What is the number of small cycles?” The fixed-k count and mode of asymptotic approximation above make that open question precise; the authors do not conjecture a particular constant. Source: arXiv:1507.07997.
- **Open check.** Open (check Nov 29, confidence medium): Kozma (2024) (doi:10.1109/ijcnn60899.2024.10650529) cites the graph in work on cortical synchronization. Goriachkin & Turova (2026) (doi:10.1016/j.spa.2026.104927) also cite it; their theorem is about scaling of critical component sizes in a long-range graph, not short cycles in the graph with the grid retained. I found no fixed-k count theorem answering this question.
- **Test.** A proved asymptotic for every fixed k, with its dependence on c, or a proof of nonconcentration where appropriate. The logarithmic diameter theorem or the marginal degree law alone does not determine these counts.
- **Why it matters.** The authors introduced this graph to model predominantly local connections and rarer long axons in cortical neuropil. Subtracting the known grid cycles isolates the motif count that the random long connections actually change.
- **Lean.** Moderate. Use pairs of ZMod N for vertices, a finite product of nonidentical Bernoulli measures for added edges, and injective maps from the k-cycle. Divide labelled embeddings by 2k before taking the limit.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.

## 95. All-or-almost-nothing recruitment in a random geometric threshold network

- **Status.** Open conjecture, not a result (screening list #170).
- **Setting.** Put a unit-intensity Poisson point process on the square flat torus of area n. Join points at torus distance <r, where πr²=a log n. Activate points independently with probability p. Thereafter active points stay active, and an inactive point joins once at least θa log n neighbors are active.
- **Claim.** Fix a>1 and p,θ∈[0,1] with θ≠(1+p)/2. Let V be the vertex set, A₀ the initial active set and A∞ its bootstrap closure. For every η>0, Pr(|A∞∖A₀|≥ηn AND |V∖A∞|≥ηn)→0. Thus a macroscopic number of newly activated vertices and a macroscopic number of never-activated vertices should not coexist.
- **Kind.** Theorem (open conjecture).
- **Sources.** Falgas-Ravry & Sarkar, Conjecture 1.2, “Almost no percolation/almost full percolation dichotomy.” Immediately after it: “We were unfortunately unable to resolve Conjecture 1.2 in full.” They prove it above the propagation boundary and below their sufficient local-growth threshold. Source: doi:10.1017/apr.2023.5.
- **Open check.** Open (check Nov 29, confidence high): Povill Clarós (2024) (hdl.handle.net) cites the paper and explicitly describes the intermediate regime as unknown. A 2026 proposed higher-dimensional extension (doi:10.5281/zenodo.23701336) concerns propagation from a forced active droplet, not this dichotomy for independent initial activations. I found no resolution of Conjecture 1.2.
- **Test.** Prove the probability limit throughout the stated parameter range, or give fixed parameters and η for which the probability stays bounded away from zero along a subsequence. No claim about the excluded line is required.
- **Why it matters.** This isolates a question about threshold recruitment with distance-limited connections: can a local activation spread to a positive fraction of a large sheet but leave another positive fraction silent? The authors cite neuronal activation as an application of bootstrap models; this is a spatial benchmark, not a claim about fitted cortical parameters.
- **Lean.** High probabilistic setup, finite dynamics. Sample M∼Poisson(n), then M independent uniform torus points and Bernoulli marks. Iterate the activation map M times and state the two-cardinality event. No infinite-time dynamical-systems construction is necessary.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.

## 96. Rapid mixing for the loopless directed degree-preserving switch chain

- **Status.** Open conjecture, not a result (screening list #171).
- **Setting.** States are n×n binary matrices with fixed row and column sums and zero diagonal. With probability 1/2 choose two rows and two columns uniformly and a uniform perfect matching F in that block; exchange F with its complement there if F is present, its complement absent, and both avoid the diagonal. With the other probability 1/2 choose three rows and three columns uniformly: choose a uniform ordered pair F,F′ of disjoint perfect matchings in the 3×3 block. Exchange F for F′ if F is present, F′ absent, both avoid the diagonal, and the remaining matching meets the diagonal. Any failed proposal leaves the state unchanged.
- **Claim.** There exist universal C,k>0 such that for every n≥3 and every realizable labelled in/out-degree sequence, the worst-start total-variation mixing time at distance 1/4 from uniform is at most Cnᵏ for the directed switch chain defined below.
- **Kind.** Theorem (open conjecture).
- **Sources.** Erdős et al., Conjecture 1.1 (KTV): “The switch Markov chain is rapidly mixing for any bipartite, directed, or unconstrained degree sequence.” Only the directed clause is proposed here, with the directed chain of §5. Source: arXiv:1903.06600.
- **Open check.** Open (check Nov 29, confidence high): Fu, Qin & Wang (2026) (arXiv:2606.22636) prove a spectral-gap bound for bipartite binary margins with no forbidden diagonal. That state space is not the loopless directed one. Erdős et al. (October 2026) (arXiv:2610.35777) cite the original framework and give sufficient conditions on directed degree-sequence regions, not a bound for all of them. I found no universal directed result.
- **Test.** Prove a polynomial bound uniform over all realizable directed margins, or give a family whose mixing time exceeds every polynomial. Irreducibility alone, a bound for one degree class, or a theorem allowing diagonal entries does not suffice.
- **Why it matters.** Degree-preserving rewiring is used to judge whether directed motifs in a connectome are unusual; see Matelsky et al. (doi:10.1101/2023.10.16.562590). The conjecture asks for a guarantee on the null sampler, not a motif count for one connectome. The three-edge moves matter: two-edge switches alone need not connect the state space.
- **Lean.** Moderate. States form a finite subtype of binary matrices. Write the transition probabilities by counting the proposals, take finite matrix powers, and define total variation as half the sum of absolute differences from the uniform mass.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.

## 97. The leading constant for zero forcing in a random regular network

- **Status.** Open conjecture, not a result (screening list #172).
- **Setting.** Gₙ,𝑑 is uniform over labelled simple undirected d-regular graphs. Initially color a set S black. A black vertex with exactly one white neighbor can force that neighbor black. Z(G) is the minimum size of an S from which all vertices can be forced.
- **Claim.** For every η>0 and every sufficiently large fixed integer d, limₙ Pr(|(d/log d)(1−Z(Gₙ,𝑑)/n)−(2+√2)|<η)=1, along n>d with nd even. The limit in graph size comes before taking d large; log is natural.
- **Kind.** Theorem (open conjecture).
- **Sources.** Bal et al., concluding remarks: “a central open problem is to determine the constant in front of log d/d and it seems reasonable to guess that it ought to be 2+√2.” Their bounds on the normalized deficit have limiting constants 1/2 and 4. Source: arXiv:1812.06477.
- **Open check.** Open (check Nov 29, confidence high): Two direct citers concern different random quantities: Curtis et al. (2024) (doi:10.1016/j.disc.2024.113944) study random initial sets rather than the minimum forcing set; Prałat & Singh (2025) (doi:10.1016/j.disc.2025.114644) study hopping forcing, a different move rule. I found no determination of the proposed constant for ordinary zero forcing in random regular graphs.
- **Test.** Prove this two-scale concentration statement or refute the proposed coefficient. Bounds on the order n log(d)/d of the deficit n−Z do not fix its coefficient.
- **Why it matters.** In the zero-forcing controllability theorem (arXiv:1403.4868), on the corresponding bidirected graph Z is the minimum number of dedicated input vertices needed for controllability for every matrix with that off-diagonal nonzero pattern. It gives a null-model benchmark for brain-network control (pmc.ncbi.nlm.nih.gov), not the driver count of a measured brain or of one particular weight matrix.
- **Lean.** Moderate. Use a finite simple graph, reachability between colorings under the forcing rule, and a minimum over vertex subsets. Put the uniform measure on the regular-graph subtype; express the parity restriction using a filter on n.
- **Area.** Connectomics and network structure
- **Data.** None needed; this is a mathematical statement.

## 98. Do equally rate-limited Poisson neurons optimally use equally many firing levels?

- **Status.** Open conjecture, not a result (screening list #173).
- **Setting.** Fix N ≥ 2, a split into ON and OFF neurons, and R > 0. The stimulus S is uniform on [0,1]. The mean counts fᵢ(S) lie in [0,R], with fᵢ nondecreasing for ON cells and nonincreasing for OFF cells. Use the ordered, nonoverlapping dynamic ranges of Shao et al.: the unsaturated ranges Dᵢ={s : 0<fᵢ(s)<R} are disjoint, with OFF ranges below ON ranges. Threshold values on stimulus-null sets are immaterial. Given S, counts Yᵢ are independent Poisson(fᵢ(S)). R includes the observation time.
- **Claim.** For every such population, if (f₁,…,f_N) maximizes I(S;Y₁,…,Y_N) among admissible tunings, then all fᵢ(S) have the same number of positive-probability firing levels. Count distinct mean counts, not values assigned at isolated thresholds. This is the Poisson version of the equal-step conjecture, not a claim that threshold locations coincide.
- **Kind.** Theorem (open conjecture).
- **Sources.** Shao, Meister & Gjorgjieva (2023), §III.E and Fig. 4: “all the activation functions have the same number of steps for a given noise level”; after describing numerical checks, “although we lack an analytical proof that this is universally true.” Source: doi:10.1103/PhysRevResearch.5.043205.
- **Open check.** Open (check Nov 29, confidence medium): Betancourt et al. (2026) (arXiv:2602.23324) cite the source in ref. 17. They derive discrete headings for a navigation channel, not equal alphabet sizes across jointly optimized Poisson neurons. No proof of the equal-step assertion was located; discreteness alone would not imply it.
- **Test.** Prove equality for every maximizing population and every R, including transition values, or exhibit a provably optimal population with unequal counts. Numerical maximization alone is not a counterexample.
- **Why it matters.** It would say whether identical count budgets force an otherwise heterogeneous population to divide its responses into equally many distinguishable levels.
- **Lean.** Use a finite vector of monotone measurable maps, a product Poisson kernel and mutual information as relative entropy. Define a level a by Pr[fᵢ(S)=a]>0. The ordered tuning class and probability kernels are the main formalization work.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 99. Growth rate of the optimal Poisson alphabet at high peak intensity

- **Status.** Open conjecture, not a result (screening list #174).
- **Setting.** A single count channel has input X∈[0,A], output Y|X=x ∼ Poisson(x), zero baseline and no average-input constraint. P_A^⋆ denotes the capacity-achieving Borel input law, maximizing I(X;Y). It is unique and finitely supported.
- **Claim.** Let N(A)=|supp(P_A^⋆)|. Determine its tight asymptotic order as A→∞: find an explicit scale g(A), independent of the unknown optimizer, and constants 0<c≤C<∞ such that c g(A)≤N(A)≤C g(A) for every sufficiently large A. No power law is assumed.
- **Kind.** Theorem (open conjecture).
- **Sources.** Barletta, Dytso & Shamai (2024), Conclusion: “An interesting future direction is to find the exact order of the size of the support.” Source: arXiv:2401.05045.
- **Open check.** Open (check Nov 29, confidence high): The source proves Ω(√A) and O(A), not matching bounds. Betancourt et al. (2026), ref. 11 (arXiv:2602.23324) cite it when discussing discrete capacity-achieving strategies, but analyze another channel. I found no subsequent matching-order result for this Poisson channel.
- **Test.** Matching upper and lower bounds on an independently specified growth scale. Another proof of finite support at fixed A, a numerical exponent, or a one-sided improvement is not a solution.
- **Why it matters.** The answer gives the number of distinct firing intensities needed for capacity as a neuron’s available spike-count range increases.
- **Lean.** Use the same kernel as for the forbidden interval. Define support cardinality for a maximizing measure, then state two eventually quantified inequalities at Filter.atTop.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 100. The bounded term in low-cost Poisson photon efficiency

- **Status.** Open conjecture, not a result (screening list #175).
- **Setting.** Fix c>0. For ε>0 impose X≥0 and E[X]≤ε, with no peak constraint. Given X=x, the count is Poisson(x+cε); thus the baseline scales with the budget. Write C(ε,c) for capacity in nats per use and use natural logs.
- **Claim.** Determine whether K(c)=lim_{ε↓0}{C(ε,c)/ε − log(1/ε) + log log(1/ε)} exists for each c>0 and, when it does, determine its value. If convergence fails, characterize the distinct limiting bounds. The first two terms are known; this is not the fixed-baseline problem.
- **Kind.** Theorem (open conjecture).
- **Sources.** Wang & Wornell, discussion after Theorem 1: “though we have not given an exact expression for the constant term”. The theorem bounds the displayed remainder rather than proving a limit for it. Source: arXiv:1401.5767.
- **Open check.** Open (check Nov 29, confidence medium): Barletta et al. (2024), ref. 14 (arXiv:2401.05045) cite Wang–Wornell but treat a peak constraint. Li (IEEE Transactions on Information Theory, 2025) (arXiv:2310.15756) settles a leading-order low-input capacity problem with fixed positive dark current, not the bounded term with dark current cε. I found no matching third-order converse and achievability result in the latter regime.
- **Test.** Identify the limit and prove matching o(1) errors in photon efficiency, or rigorously determine the liminf and limsup where it fails to converge.
- **Why it matters.** This is the first term at which the ratio of spontaneous to permitted signal counts can change information per expected signal count.
- **Lean.** Define capacity by a supremum over nonnegative laws with a first-moment bound. Use a real-valued normalized capacity and a right-hand limit at zero. The analytic burden is in the asymptotics, not the quantifiers.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 101. Fixed-density place fields from a modular grid code

- **Status.** Open conjecture, not a result (screening list #176).
- **Setting.** For n≥2 take three one-hot grid modules of periods m=(n,n+1,2n+1), which are pairwise coprime. There are L=∏ⱼmⱼ distinct locations t=0,…,L−1. A place cell fires at t iff ∑ⱼ w(j, t mod mⱼ) > b, with arbitrary real weights and threshold. Count distinct firing sets, not weight vectors.
- **Claim.** A concrete fixed-density case of Yim et al.’s counting problem: let Aₙ be the number of sets S⊆{0,…,L−1}, |S|=⌊L/100⌋, that are exactly the firing set of such a cell. Determine a sharp asymptotic equivalent F(n) for Aₙ as n→∞, expressed independently of enumerating the separable sets; i.e., prove Aₙ/F(n)→1.
- **Kind.** Theorem (open conjecture).
- **Sources.** Yim, Sadun, Fiete & Taillefumier, Discussion: “it remains an outstanding question of interest to examine the case of sparse but not ultra-sparse field arrangements in which the number of fields is proportional to the full range, with a constant small prefactor”. The periods and 1% density above specify one proof target, not parameters prescribed by the authors. Source: doi:10.7554/eLife.62702.
- **Open check.** Open (check Nov 29, confidence medium): Rooke et al., NeurIPS 2024 (proceedings.neurips.cc) cite Yim et al. in ref. 12 and study spatial resolution versus contextual storage. They do not count separable sets of prescribed weight. The source’s two-module count summed over weights and its very-small-fixed-weight results do not give the three-module proportional-weight asymptotic.
- **Test.** An independently evaluable asymptotic formula with relative error tending to zero; an exact counting formula together with that asymptotic would also solve it. Showing that the realizable fraction tends to zero does not count the realizable sets sharply.
- **Why it matters.** It measures how much freedom a single threshold readout has to position place fields at a fixed sparse activity fraction, rather than averaging over incompatible activity levels.
- **Lean.** Use Fin L for locations, Fin mⱼ for phase labels, and a finite set of subsets filtered by a cardinality condition and existential real inequalities. Only the final ratio limit needs analysis.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 102. Seven neurons: must a locally good code be open convex or closed convex?

- **Status.** Open conjecture, not a result (screening list #177).
- **Setting.** For receptive fields U₁,…,Uₙ⊆ℝᵈ define code(U)={{i : x∈Uᵢ} : x∈ℝᵈ}; equality specifies absent patterns as well as present ones. Use the usual silent-word convention ∅∈C. In Δ, the downward closure of C, the link of σ consists of the faces τ disjoint from σ with τ∪σ∈Δ. Locally good means that for each nonempty σ∈Δ∖C the geometric realization of its link is contractible.
- **Claim.** For every such C on at most seven neurons, either C has a realization by open convex fields in some ℝᵈ, or it has a realization by closed convex fields in some ℝᵉ. The disjunction is essential; the same fields need not work both ways.
- **Kind.** Theorem (open conjecture).
- **Sources.** Gambacini, Jeffs, Macdonald & Shiu, Conjecture 3.13: “Every locally good code on at most 7 neurons is open convex or closed convex.” Theorem 3.11 gives an eight-neuron counterexample to the unrestricted assertion. Source: doi:10.1007/s10013-021-00521-8.
- **Open check.** Open (check Nov 29, confidence medium): Jeffs, Lienkaemper & Youngs, published online 2025 (doi:10.1007/s00454-025-00760-3) cite this source and develop order-forcing. Their larger examples that exclude both types of realization do not meet the seven-neuron bound. The 2026 open-convexity counterexamples (yau-assets.yau-science-awards.org) concern open fields; excluding open fields alone does not refute this disjunction. I found no small counterexample excluding both.
- **Test.** Prove the disjunction for every locally good code through seven neurons, or give one such code with proofs ruling out both kinds of realizations in all dimensions.
- **Why it matters.** It asks for the smallest population where the local topology of coactivity patterns fails to guarantee even one of the two standard convex receptive-field models.
- **Lean.** Quantify over finite codes; form their downward complexes and links, and express contractibility of the finite geometric realization by a homotopy. This topological part takes more setup than the two convexity predicates.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.
- **Result.** Disproved on 2026-11-30 by a seven-neuron code: [results/seven-neuron-codes/](../results/seven-neuron-codes/).

## 103. Can closed embedding dimension exceed the number of neurons?

- **Status.** Open conjecture, not a result (screening list #178).
- **Setting.** For receptive fields U₁,…,Uₙ⊆ℝᵈ define code(U)={{i : x∈Uᵢ} : x∈ℝᵈ}; equality specifies absent patterns as well as present ones. For C⊆2^[n], let cdim(C) be the least d admitting a realization by closed convex fields; set it to ∞ if no such realization exists.
- **Claim.** There exist n and C⊆2^[n] such that n < cdim(C) < ∞.
- **Kind.** Theorem (open conjecture).
- **Sources.** R. Amzi Jeffs, “Open, Closed, and Non-Degenerate Embedding Dimensions of Neural Codes,” Conjecture 6.4: “There exists a code C ⊆ 2^[n] such that n < cdim(C) < ∞.” Source: arXiv:2111.01010.
- **Open check.** Open (check Nov 29, confidence high): Jeffs, Siegel, Staudinger & Wang (2026) (doi:10.2140/involve.2026.19.405) cite the source in ref. 12. They prove that the seven-neuron Fano-plane code has closed embedding dimension three. This is an exact dimension result, but not an example exceeding n. No such example or general upper bound n was located.
- **Test.** Exhibit one finite closed-convex code, prove it realizable somewhere and impossible in every dimension ≤n; alternatively prove that every closed-convex code on n neurons is realizable in dimension ≤n.
- **Why it matters.** This asks whether the size of a recorded population is itself a universal upper bound on the dimension needed to model its closed receptive fields.
- **Lean.** No infinity-valued minimum is needed: quantify over n,C,d and one realization in d, and negate realizability for every e≤n. EuclideanSpace ℝ (Fin d), IsClosed and Convex ℝ suffice for the geometry.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 104. Does every open-convex code admit a polytope realization?

- **Status.** Open conjecture, not a result (screening list #179).
- **Setting.** In the silent-word formulation, C contains ∅ and consists of the exact membership patterns of n open convex fields in Euclidean space. A polytope realization uses fields int(conv(Vᵢ)) for finite sets of points Vᵢ in a common Euclidean space. Recording ∅ avoids a convention about the outer boundary of the stimulus space.
- **Claim.** For every finite C containing ∅, if C has an open-convex realization, must it have a realization by interiors of convex polytopes with exactly the same codewords? The target dimension may be chosen anew. Reproducing just the nerve (the nonempty intersections) is insufficient.
- **Kind.** Theorem (open conjecture).
- **Sources.** Kunin, Lienkaemper & Rosen, §6.2, Question 6.3: “Can every convex code be realized with convex polytopes?” Their convention is open convexity; Theorem 1 characterizes the polytope subclass using representable oriented matroids. Source: doi:10.5070/c63160427.
- **Open check.** Open (check Nov 29, confidence high): Jeffs & Trang (2025 preprint), Conjecture 1.3 (arXiv:2512.04241) explicitly restate the conjecture and say that validity in higher dimensions is unknown. They characterize covering relations between codes. Bukh & Jeffs (arXiv:2207.06290) settle the planar case, not the universal statement.
- **Test.** Prove that a finite-polytope replacement always exists, or exhibit an open-convex code and rule out polytope realizations in all dimensions. This does not require a computable vertex bound.
- **Why it matters.** A positive answer would give every open-convex receptive-field pattern a description by finitely many vertices instead of arbitrary curved boundaries.
- **Lean.** Encode each Vᵢ by a finset of real vectors. Use convexHull, interior, and equality of realized atom sets. Quantify independently over the initial and final dimensions.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 105. Is open-convex receptive-field recognition decidable in dimension three?

- **Status.** Open conjecture, not a result (screening list #180).
- **Setting.** Input is n and a finite list of bit masks encoding C⊆2^[n], with ∅∈C. A YES instance is one for which C=code(U) for bounded open convex U₁,…,Uₙ⊆ℝ³, with patterns taken over all of ℝ³.
- **Claim.** Does there exist a total Turing-computable Boolean function on encoded inputs that returns true exactly on YES instances? The dimension is fixed at three; this is the open-field version of the recognition problem.
- **Kind.** Theorem (open conjecture).
- **Sources.** Bukh & Jeffs, “Planar Convex Codes are Decidable,” Epilogue: “It is entirely possible that recognizing 3-realizable convex codes is in fact an undecidable problem.” Their decision theorem treats open and closed bounded fields in dimension two. Source: arXiv:2207.06290.
- **Open check.** Open (check Nov 29, confidence medium): Jeffs & Trang (2025) (arXiv:2512.04241) cite the planar theorem and distinguish it from the unsolved higher-dimensional problem. Prabhakar (2026) (yau-assets.yau-science-awards.org) also cites Bukh–Jeffs and classifies particular finite code families; that is not a uniform decision algorithm in ℝ³. I found neither such an algorithm nor an undecidability proof.
- **Test.** Give a terminating, correct decision procedure on all finite inputs, or prove none exists. NP-hardness, proof search without a termination guarantee, and recognition of nerves alone do not decide this question.
- **Why it matters.** This distinguishes a hard but mechanically checkable model of three-dimensional place fields from one for which no general recognition algorithm exists.
- **Lean.** Encode finite codes by natural numbers and ask for a Computable Boolean characteristic function. Classical decidability of each proposition in Lean is not Turing computability. Euclidean dimension stays fixed.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 106. Are missing-pattern links collapsible for every oriented-matroid neural code?

- **Status.** Open conjecture, not a result (screening list #181).
- **Setting.** Let M be any finite oriented matroid on E, with covectors X:E→{−,0,+}. Its positive-support code is C={ {e : X(e)=+} : X a covector }, using all covectors, not only topes. Put Δ={τ⊆E : τ⊆c for some c∈C}. For σ∈Δ, lkΔ(σ)={τ : τ∩σ=∅, τ∪σ∈Δ}.
- **Claim.** For every such M and every missing codeword σ∈Δ∖C, does lkΔ(σ) simplicially collapse to a single vertex?
- **Kind.** Theorem (open conjecture).
- **Sources.** Kunin, Lienkaemper & Rosen, §6.3, Question 6.7, ask explicitly whether linkσ(Δ(L⁺M)) is collapsible for every missing σ. The same paragraph separates known contractibility for arbitrary M from known collapsibility for representable M. Source: doi:10.5070/c63160427.
- **Open check.** Open (check Nov 29, confidence medium): Jeffs & Trang (2025) (arXiv:2512.04241) cite the source and describe covering relations in the neural-code poset, not collapses in these links. I found no extension of the representable-case theorem to all oriented matroids. A proof of contractibility alone would repeat a known result.
- **Test.** Construct or prove existence of a finite sequence of elementary collapses for every such link, or give an oriented matroid with a missing pattern and prove its link is not collapsible. One failed choice of collapse sequence is not a counterexample.
- **Why it matters.** Representable oriented matroids model positive sides of hyperplane receptive fields. The question asks if an observable topological restriction of those codes survives passage to their combinatorial generalization.
- **Lean.** Define oriented matroids by finite sign-vector covector axioms. A face complex is a downward-closed finset; an elementary collapse deletes a free codimension-one face and its unique containing facet. Express collapsibility by finite transitive closure.
- **Area.** Neural coding and information
- **Data.** None needed; this is a mathematical statement.

## 107. Does a multidimensional online Kohonen map converge to a point?

- **Status.** Open conjecture, not a result (screening list #182).
- **Setting.** Fix d≥2 and n≥3. The neurons are the labeled sites G={1,…,n}ᵈ, not a chain embedded in ℝᵈ. Each holds wᵢ∈[0,1]ᵈ. Draw Xₜ independently and uniformly from the cube, take the Euclidean nearest prototype cₜ (lexicographically first in a tie), and update every site by wᵢ(t+1)=wᵢ(t)+(t+2)⁻¹ exp(−‖i−cₜ‖²/2)(Xₜ−wᵢ(t)). The neighborhood does not shrink.
- **Claim.** For every d and n as above, from Lebesgue-almost every initial array, is there almost surely a limit in ([0,1]ᵈ)ᴳ of the entire labeled array as t→∞? This fixes a distribution, neighborhood and gain in the classical open convergence problem. The limit need not be unique across runs or have square-grid geometry.
- **Kind.** Theorem (open conjecture).
- **Sources.** Cottrell, Fort & Pagès, §§5.1–5.2, multidimensional continuous setting: “although there is no mathematical proof of the convergence.” The Gaussian-neighborhood test above is a specialization, not a quotation. Source: doi:10.1016/s0925-2312(98)00034-4.
- **Open check.** Open (check Nov 29, confidence medium): Fort & Pagès (1995) (doi:10.1214/aoap/1177004611) derive multidimensional equilibrium stability/instability results, not this global stochastic theorem. Two 2024 papers citing the Cottrell–Fort–Pagès source are From Seeing to Recognising (doi:10.1109/lra.2024.3433201), on an extended SOM for posture identification, and Setting Vector Quantizer Resolution (doi:10.1007/978-3-031-67159-3_13), on density-based resolution selection. Neither proves point convergence of the classical positive-neighborhood grid.
- **Test.** Prove almost-sure point convergence with those quantifiers, or exhibit dimensions and a positive-measure set of starts with positive probability of nonconvergence. Convergence of the empirical distribution, or convergence conditional on reaching a basin, is not enough.
- **Why it matters.** This is the distinction between a map that looks organized at a late time and one whose prototypes actually settle. The usual one-dimensional proof exploits an ordered region; coordinate ordering need not be preserved on a grid.
- **Lean.** Use a finite product of Euclidean cubes, a measurable finite argmin with an explicit order, a product probability law, and almost-everywhere Tendsto. The recursion and the event are moderate to formalize; no notion of “organized” is needed.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 108. Local stability of the square-grid equilibrium of the Kohonen mean ODE

- **Status.** Open conjecture, not a result (screening list #183).
- **Setting.** For n≥3 and sites i=(i₁,i₂)∈{1,…,n}², use the 8-neighbor rule H(i,j)=1 if max(|i₁−j₁|,|i₂−j₂|)≤1 and 0 otherwise. Let c_w(x) be the nearest labeled prototype, with lexicographic ties. The deterministic drift is ẇᵢ=∫_[0,1]² H(i,c_w(x))(x−wᵢ) dx. For the scalar uniform-input chain define u₁<⋯<uₙ to be an ordered equilibrium of the analogous one-dimensional drift, with H₁(i,j)=1{|i−j|≤1}. The product configuration is w*_(a,b)=(uₐ,uᵦ).
- **Claim.** For every n≥3 and each such ordered scalar equilibrium, is w* locally asymptotically stable against arbitrary two-dimensional perturbations in the full space of n² labeled prototypes? Perturbations are not required to preserve the product form. The claim is about a particular equilibrium of a deterministic ODE, not convergence to some limit of stochastic iterates.
- **Kind.** Theorem (open conjecture).
- **Sources.** Cottrell, Fort & Pagès, §5.2 immediately after Theorem 10: “we have no result about the simplest case: the square grid equilibrium in the uniformly distributed case.” They single out two neighbors in each dimension. Source: arXiv:0704.1696.
- **Open check.** Open (check Nov 29, confidence high): Fort & Pagès (doi:10.1214/aoap/1177004611) give product equilibria and instability results for sufficiently elongated grids; the authors’ later account (doi:10.1016/s0925-2312(98)00034-4) distinguishes the square case. The 2024 extended-SOM (doi:10.1109/lra.2024.3433201) and vector-quantizer (doi:10.1007/978-3-031-67159-3_13) papers cite that account, not a stability proof. I found no proof or refutation for the uniform square and this fixed product neighborhood.
- **Test.** Prove Lyapunov stability and local attraction of w*, or exhibit an n and perturbations that violate either property. Existence alone, a numerical Jacobian, or a theorem only for highly rectangular grids is insufficient.
- **Why it matters.** Existence of a product equilibrium is known. Its transverse stability is what would make a square array a robust learned map rather than an artifact of initializing the dynamics exactly on a grid.
- **Lean.** Use a bounded Bochner integral of the finite Voronoi-winner update. Define local attraction and stability by quantifying over solutions of the resulting Euclidean ODE. No derivative of the moving Voronoi boundaries is needed in the statement.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 109. Does logarithmic cooling almost surely order a Kohonen chain?

- **Status.** Open conjecture, not a result (screening list #184).
- **Setting.** Place n≥3 labeled neurons on a path with scalar prototypes initially iid uniform on [0,1]. Independently draw uniform [0,1] stimuli. If c is the nearest prototype (smallest label breaks ties), move the winner and its existing immediate path neighbors toward the stimulus by the same fraction ηₜ=min{1/4,A/log(t+2)}. Other prototypes do not move.
- **Claim.** For every n, does there exist A=A(n)>0 such that, almost surely, at some finite t the labeled prototypes are strictly increasing or strictly decreasing? The conjectured scale is 1/log t; the cutoff only makes the early updates well defined.
- **Kind.** Theorem (open conjecture).
- **Sources.** Cottrell & Fort, conclusion of their 1987 paper; restated by Cottrell, Fort & Pagès, §3.1: “it seems that the re-organization occurs when the parameter εₜ has a 1/ln t order.” Source: arXiv:0704.1696.
- **Open check.** Open (check Nov 29, confidence medium): The original conjecture (numdam.org) is restated in the joint paper (doi:10.1016/s0925-2312(98)00034-4). Benaïm, Fort & Pagès (doi:10.1017/s0001867800008636) prove convergence *after* self-organization. The 2024 vector-quantizer paper (doi:10.1007/978-3-031-67159-3_13) and extended-SOM paper (doi:10.1109/lra.2024.3433201) cite the joint paper but do not prove logarithmic-gain reordering. I found no later hitting-time theorem for this schedule.
- **Test.** Prove finite hitting time with probability one for a gain of the specified form, or show for some n that every A leaves a positive probability of never ordering. Constant gain and initially ordered prototypes do not settle it.
- **Why it matters.** This asks whether noise persists long enough to repair an initially folded map. It concerns entry into the ordered region, not convergence once inside it.
- **Lean.** A measurable finite-dimensional stochastic recursion. The success event is the countable union over times of two open systems of inequalities. Relatively light statement; the annealing estimate is the hard part.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 110. Almost-global convergence of similarity matching for 0<τ<1/2

- **Status.** Open conjecture, not a result (screening list #185).
- **Setting.** A is a real positive-definite n×n matrix, 1≤k<n, and λₖ(A)>λₖ₊₁(A) in descending order. W is k×n, M is symmetric positive definite of size k, and F=M⁻¹W. The synaptic ODE is Ẇ=2FA−2W and τṀ=FAFᵀ−M.
- **Claim.** For every fixed 0<τ<1/2 and Lebesgue-almost every initial (W,M) in this domain, the distance of (W(t),M(t)) to E tends to zero. E is the set of equilibria for which FFᵀ=Iₖ and row(F) is the top-k eigenspace of A. Lebesgue measure for M is in its independent symmetric coordinates.
- **Kind.** Theorem (open conjecture).
- **Sources.** Lipshutz & Lipshutz, §7: “We conjecture that global convergence holds for all 0<τ≤1/2”. The endpoint τ=1/2 is their Theorem 1 and is excluded here. Source: doi:10.1162/neco.a.1524.
- **Open check.** Open (check Nov 29, confidence high): The 2026 paper (arXiv:2601.13170) cites the original stability analysis (doi:10.1162/neco_a_01018) and proves global attraction at τ=1/2, not on the open interval. Centorrino, Bullo & Russo (2025) (arXiv:2506.06134) also cite the earlier model; their separated-timescale analysis does not prove this finite-ratio ODE result. I found no later paper directly citing the 2026 conjecture and settling it.
- **Test.** Prove attraction to E up to a null set, or find an admissible τ and A for which its basin misses a set of positive measure. A single exceptional starting equilibrium does not refute the conjecture.
- **Why it matters.** Local stability identifies which equilibria could implement principal subspace learning. It does not say whether generic initial synapses reach them when inhibition and excitation learn at different rates.
- **Lean.** Finite real matrices, the open positive-definite cone inside symmetric matrices, spectral subspaces, and HasDerivAt suffice. State attraction with infimum distance: requiring convergence to one prespecified basis would change the theorem.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 111. Does the attracting BCM cycle end in a homoclinic orbit?

- **Status.** Open conjecture, not a result (screening list #186).
- **Setting.** Take the one-neuron Bienenstock–Cooper–Munro model with two equiprobable unit inputs separated by one radian. Put b=cos(1), τ=τθ/τw, and fᵢ=vᵢ(vᵢ−θ). In synaptic time, v̇₁=(f₁+bf₂)/2, v̇₂=(bf₁+f₂)/2, τθ̇=(v₁²+v₂²)/2−θ. Set τc=1/(1−b²).
- **Claim.** Does there exist a finite τH>τc and a continuous branch of orbitally asymptotically stable periodic orbits for τc<τ<τH, shrinking to (2,0,2) at τc and ending in a homoclinic orbit to (0,0,0) at τH? At the upper endpoint require the least periods to diverge and, after phase shifts, the trajectories to converge on compact time intervals to a nonconstant orbit tending to the origin at both time infinities. Exchange of v₁ and v₂ gives the other branch.
- **Kind.** Theorem (open conjecture).
- **Sources.** Udeigwe, Munro & Ermentrout, §3.5, Fig. 4A: “we believe that the branch is stable all the way up to the homoclinic.” They describe the orbit as appearing homoclinic. Source: doi:10.1186/s13408-017-0044-6.
- **Open check.** Open (check Nov 29, confidence high): Rate-Based Synaptic Plasticity Rules (2024) (doi:10.1090/noti3023) and An Analysis of the Cluster-Detecting Property of the BCM Neuron (2024) (doi:10.1142/S2972370124500028) cite the 2017 work. The former reviews the dynamics; the latter analyzes clustering. I found no global continuation or homoclinic proof for Fig. 4A in these or subsequent work.
- **Test.** Prove the branch continuation, attraction and endpoint, or rigorously refute one of them. The numerical estimate τH≈3.2 is a guide, not an exact parameter to prove.
- **Why it matters.** The threshold time constant determines whether selectivity is stationary or oscillatory. A collision with the nonhyperbolic origin would explain how the oscillations disappear; the local Hopf calculation does not explain that transition.
- **Lean.** An explicit polynomial vector field on ℝ³ with real parameter. Periodic solutions and convergence on compact intervals can be stated directly; orbital stability can be defined by distance to an orbit. Moderate statement, difficult global bifurcation proof.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 112. Can the biological and normalized Oja rules be coupled for all time?

- **Status.** Open conjecture, not a result (screening list #187).
- **Setting.** Let Xₜ be iid unit vectors in ℝᵈ, d≥2, with E[XXᵀ] having a simple largest eigenvalue. Initialize w₀=v₀ uniformly on the sphere independently of the stream. Write normed(z)=z/‖z‖ and ηₜ=h/(1+ht), h>0. On the SAME samples set yₜ=Xₜᵀwₜ, wₜ₊₁=wₜ+ηₜyₜ(Xₜ−yₜwₜ), and vₜ₊₁=normed(vₜ+ηₜ(Xₜᵀvₜ)Xₜ).
- **Claim.** For every such input law and ε>0, does Pr(∃t≥0 : ‖wₜ−vₜ‖>ε) tend to zero as h↓0? This makes “close for all t” quantitative for one decreasing-gain family. The biological state wₜ is not renormalized before the comparison.
- **Kind.** Theorem (open conjecture).
- **Sources.** Chou & Wang, introductory comparison of the two Oja rules: “for all t∈ℕ, the weight vectors from the two dynamics would be close to each other.” They explicitly leave coupling open; the gain and limit above specify a test case. Source: arXiv:1911.02363.
- **Open check.** Open (check Nov 29, confidence medium): Pham, Rinaldo & Sarkar (2026) (arXiv:2609.23332) cite Chou & Wang when comparing Oja variants and study normalized streaming PCA. Their asymptotic-equivalence remark and eigengap-adaptive analysis are not a synchronous bound on the two iterates for all times. I found no such bound.
- **Test.** A uniform-in-time probability bound vanishing with h, or an admissible law and ε for which the probability stays positive along some hⱼ↓0. Bounds for each fixed time horizon alone do not suffice.
- **Why it matters.** If the paths track one another, some analyses of explicit normalization could be transferred to a local synaptic rule. Having the same limiting principal direction does not imply this uniform path statement.
- **Lean.** Use the Euclidean sphere, an iid product space, two Nat recursions and a measurable countable union of bad events; take a one-sided real limit. Formalizing the statement is moderate.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 113. Can a persistent sparse-coding neuron have arbitrarily long silent intervals?

- **Status.** Open conjecture, not a result (screening list #188).
- **Setting.** In the original spiking locally competitive algorithm, take a finite dictionary Φ with nonnegative unit columns φᵢ∈ℝᵐ, a constant stimulus s, λ≥0, bᵢ=φᵢᵀs and wᵢⱼ=φᵢᵀφⱼ for i≠j. Start μᵢ(0)=bᵢ and vᵢ(0)<1. Between spikes, μ̇ᵢ=bᵢ−μᵢ and v̇ᵢ=μᵢ−λ (no lower voltage clamp). On hitting 1 a neuron resets to 0; each of its spikes subtracts wⱼᵢ from μⱼ for j≠i. Apply simultaneous spikes together.
- **Claim.** Does every trajectory admit B<∞ such that tᵢ,ₖ₊₁−tᵢ,ₖ≤B for every neuron and every pair of consecutive spikes it actually emits? A neuron may stop spiking. B may depend on the entire instance and trajectory; it need not be uniform across dictionaries.
- **Kind.** Theorem (open conjecture).
- **Sources.** Tang, Lin & Davies, Appendix, Assumption 1, immediately after Proposition 1: “whenever the numbers tᵢ,ₖ and tᵢ,ₖ₊₁ exist, tᵢ,ₖ₊₁−tᵢ,ₖ≤1/r.” It is assumed, not concluded. Source: arXiv:1705.05475.
- **Open check.** Open (check Nov 29, confidence medium): Du et al. (2024 preprint; Neurocomputing 2025) (arXiv:2407.03930) directly cite Tang et al. Their generalized construction chooses the input current using an inverse gain curve (Eq. 14). Its convergence theorem does not establish the missing upper bound for the original circuit. I found no proof or counterexample for Assumption 1 itself.
- **Test.** Derive the upper bound from the circuit equations, or give one finite dictionary, stimulus and start with an infinitely firing neuron whose gaps have unbounded supremum. This is a question about inference with a fixed dictionary, not training that dictionary.
- **Why it matters.** The sparse-coding convergence proof uses this upper gap bound to identify time-averaged spike rates with thresholded currents. A lower gap bound only prevents infinitely many spikes in finite time.
- **Lean.** Between events the flow is explicit. Define a locally finite spike-time sequence satisfying the integration and threshold/reset equations, then quantify over such solutions. The hybrid-event bookkeeping, not the inequality, is the main formalization cost.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 114. Are there spurious attracting directions in overcomplete fourth-cumulant learning?

- **Status.** Open conjecture, not a result (screening list #189).
- **Setting.** Let d grow, m=⌊d^(3/2)⌋, and a₁,…,aₘ be iid N(0,I_d). On the unit sphere set f(q)=Σⱼ(aⱼᵀq)⁴. The corresponding projected, cubic Hebbian ascent is q̇=(I−qqᵀ)Σⱼ(aⱼᵀq)³aⱼ. For sparse data X=Σⱼaⱼzⱼ with independent identically distributed Bernoulli–Gaussian coefficients, the fourth cumulant of qᵀX is a positive multiple of f(q).
- **Claim.** Does the probability tend to one that EVERY local maximum of f on the sphere lies in {q : f(q)≥(15/4)m}? This is the Ge–Ma open question with overcompleteness m≈d^(3/2) and their superlevel parameter ζ=1/4. In that superlevel set they already classify the local maxima near the signed dictionary atoms. Only maxima below it are at issue.
- **Kind.** Theorem (open conjecture).
- **Sources.** Ge & Ma, concluding discussion: “The immediate open question is whether there is any other spurious local maximum outside this superlevel set.” See also Qu et al., discussion of high-overcompleteness dictionary learning. Source: doi:10.1007/s10107-020-01579-x.
- **Open check.** Open (check Nov 29, confidence high): Kileel & Pereira (2025) (doi:10.1007/s11075-025-02165-y) cite Ge & Ma and analyze a *subspace* power method; Lin & Nguyen (2025) (doi:10.1007/s40314-024-03073-y) cite them in a tensor-approximation algorithm. Neither classifies all local maxima of this quartic. Qu et al. (arXiv:1912.02427) independently distinguish absence of spurious minima from descent merely avoiding them in overcomplete dictionary learning.
- **Test.** Prove that the probability of a local maximum below the threshold tends to zero, or rigorously show it does not. Do not count ordinary saddles as spurious maxima.
- **Why it matters.** This isolates a failure mode of a local learning rule: a stable maximum that does not encode an atom. Recovery by another decomposition algorithm, or ascent started in a high-value region, cannot exclude it.
- **Lean.** Use Gaussian product measure, the sphere subtype, and the neighborhood definition of a local maximum. Alternatively express the bad event as a first-order semialgebraic condition on the finite array and use its Borel measurability. The high-dimensional probability estimate is the difficult part.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 115. A deterministic large-network limit with active pair-based STDP

- **Status.** Open conjecture, not a result (screening list #190).
- **Setting.** For N neurons, Vᵢ∈{0,1} and age Sᵢ grows at speed 1. A 0→1 spike resets Sᵢ to 0 at rate 1+1/(1+exp(−Iᵢ)), where Iᵢ=N⁻¹ΣⱼWᵢⱼVⱼ; 1→0 occurs at rate 1 without resetting age. At a spike of i, independently for each j≠i, increment Wᵢⱼ with probability exp(−Sⱼ)/2 if Wᵢⱼ<1, and decrement Wⱼᵢ with probability exp(−Sⱼ)/2 if Wⱼᵢ>−1, using pre-spike values and independent marks. Start with V=W=0, iid Exp(1) ages and Wᵢᵢ permanently zero.
- **Claim.** For each T>0 put ξᵢ=N⁻¹Σⱼδ_(Vⱼ,Sⱼ,Wᵢⱼ), Xᵢ=(Vᵢ,Sᵢ,ξᵢ) and μᴺ=N⁻¹Σᵢδ_(Xᵢ|[0,T]). Does μᴺ converge weakly in probability to a deterministic probability law on càdlàg paths with the Skorokhod J₁ topology? Use weak topology on the probability-measure coordinate of Xᵢ. This bounded-weight test retains both STDP directions and feedback of weights onto spiking.
- **Kind.** Theorem (open conjecture).
- **Sources.** Helson, Tanré & Veltz, Discussion: “to prove the tightness [44] of the empirical distributions to conclude on their convergence to a unique deterministic limit.” Supplementary Assumption S1 assumes deterministic path-law convergence. Source: doi:10.1103/fh5w-3zx4.
- **Open check.** Open (check Nov 29, confidence medium): The 2025 preprint, revised in 2026 (arXiv:2510.02545) cites Helson’s earlier finite-network/slow–fast model (arXiv:1706.00364). Main Result 1 of the 2026 journal paper (doi:10.1103/fh5w-3zx4) is conditional on A1 and S1–S3. I found no independent 2024–Nov 2026 paper citing this new source that proves or refutes path-law convergence. The bounded rates and cutoffs above specify a test case, not conditions claimed sufficient by the authors.
- **Test.** Prove tightness and identify a unique deterministic subsequential limit, or disprove convergence to one such law. Deriving an equation conditional on convergence, or turning off plasticity, does not solve this problem.
- **Why it matters.** The age and incoming-weight distribution of a typical neuron contains correlations lost in a scalar firing-rate limit. Its convergence is a missing justification for reducing a plastic network to a single-neuron law.
- **Lean.** Hardest formalization here: construct or axiomatize the marked jump process, probability-measure-valued paths, J₁ topology and random empirical measures. All state spaces and transition rates are specified; no simulation observable is needed.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 116. Must bounded nonlinear Gauss–Newton target propagation converge?

- **Status.** Open conjecture, not a result (screening list #191).
- **Setting.** Take any finite full batch (xᵇ,yᵇ) of size B≥2. Use two tanh hidden layers and a linear readout, no biases: h₀=x, hᵢ=φᵢ(Wᵢhᵢ₋₁), i=1,2,3. For sample b set eᵇ=h₃ᵇ−yᵇ, Jᵢᵇ=D_{hᵢ}h₃ᵇ (J₃=I), and Hᵢᵇ=D_{Wᵢ}hᵢᵇ with hᵢ₋₁ᵇ held fixed. The undamped, ideal GNT flow is Ẇᵢ=−B⁻¹Σᵦ(Hᵢᵇ)* (Jᵢᵇ)† eᵇ. Here * is the Euclidean adjoint and † the Moore–Penrose inverse, taken per example, not on a stacked batch Jacobian.
- **Claim.** For all finite layer widths and all such data, must every global forward solution that stays in a compact subset of an open region on which all the Jᵢᵇ have constant rank converge to one zero of this update field? This is a bounded-trajectory version of the authors’ nonlinear convergence question, not a claim of interpolation.
- **Kind.** Theorem (open conjecture).
- **Sources.** Meulemans et al., supplement, “Does there exist an energy function for GNT?”: “it remains an open question whether general convergence can be proved for the nonlinear case”. See their per-example update, Eq. (132). Source: arXiv:2006.14331.
- **Open check.** Open (check Nov 29, confidence medium): Local Loss Optimization in the Infinite Width (arXiv:2411.02001) cites Meulemans et al. and studies parameterization/scaling. Trust Your Targets (2026) (arXiv:2610.26283) also cites them, distinguishes target steps from weight steps, and develops a trust-region method. Neither proves point convergence for the finite-width, full-batch, undamped GNT flow above.
- **Test.** Prove single-point convergence under the stated hypotheses, or produce a compact, rank-regular, nonconvergent trajectory (for instance, a periodic orbit). Solving only the linear network or single-example Gauss–Newton case would miss the issue.
- **Why it matters.** The rule uses targets to transmit credit and local gradients to change weights. Its parameter flow is not ordinary gradient flow; parameter convergence does not follow merely from the use of Gauss–Newton targets.
- **Lean.** Finite matrix spaces, Fréchet derivatives and an ODE. Define J† by its four Penrose equations if necessary. The compact constant-rank hypothesis avoids a hidden continuity assumption at rank changes.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 117. Is the directed equilibrium-propagation update a descent direction beyond the four-neuron example?

- **Status.** Open conjecture, not a result (screening list #192).
- **Setting.** Use the linear active-region model of directed equilibrium propagation (DEEP). Take one clamped bias s₀=1 and n≥3 free nodes, with independent trainable weights Wᵢⱼ>0 on all ordered pairs i≠j, including leak edges back to 0. For free j put Vⱼ(s)=ΣᵢWᵢⱼsᵢ−sⱼΣᵢWⱼᵢ. Let s* solve V=0; restrict to Hurwitz A=DₛV and 0<s*ⱼ<1. Let B=D_W V at s*, holding s* fixed. For the last free node and target y∈[0,1], set g=(s*ₙ−y)eₙ.
- **Claim.** Whenever g≠0, is ⟨BᵀA⁻¹g, BᵀA⁻ᵀg⟩ strictly positive? The first vector is the infinitesimal DEEP update from nudging V−β∇C=0, and the second is the true downhill derivative of C=(s*ₙ−y)²/2. This is a positive-weight, multiple-leak test of the authors’ general alignment question; no symmetry or near-symmetry is assumed.
- **Kind.** Theorem (open conjecture).
- **Sources.** Costa & Santos, §5 following Eq. (68): “Further research is necessary to determine more general conditions for the alignment”. Their explicit angle estimate is for a particular four-neuron network, not arbitrary depth or size. Source: doi:10.3390/math13111866.
- **Open check.** Open (check Nov 29, confidence medium): Scurria et al. (2026) (arXiv:2602.03670) directly cite Costa & Santos. Their method for nonconservative systems obtains gradients by a different procedure; it does not show that the original DEEP update has positive inner product with the downhill gradient. I found no sign theorem or counterexample for the class specified here.
- **Test.** Prove strict positivity for the stated class, or give a finite admissible network with nonpositive inner product. This is a descent-direction question, not a claim that all training trajectories converge to a global optimum.
- **Why it matters.** A stable inference fixed point does not guarantee a successful learning step. A sign theorem would guarantee local loss decrease; a negative example would identify a structural limitation even without inhibitory weights.
- **Lean.** This can be formalized without a general-purpose learning framework: finite real matrices, inverse and transpose, a linear equilibrium, and one strict polynomial/rational inequality. A finite witness could be verified by exact arithmetic.
- **Area.** Synaptic plasticity and learning rules
- **Data.** None needed; this is a mathematical statement.

## 118. Can a homogeneous nonlinear TD predictor repeatedly escape the reward bound?

- **Status.** Open conjecture, not a result (screening list #193).
- **Setting.** P is a finite irreducible aperiodic transition matrix, μ its stationary distribution, D=diag(μ), r the expected one-step reward vector, 0≤γ<1, and ‖v‖μ²=vᵀDv. A smooth V:ℝᵈ→ℝⁿ satisfies V(cθ)=cʰV(θ) for c>0, h>0, and ‖V(θ)‖μ≤C‖θ‖ˡ for C,l>0. The ODE is θ̇=DV(θ)ᵀD[r+γPV(θ)−V(θ)], where DV is the Jacobian. Do not assume a lower growth bound.
- **Claim.** Let B = ‖r‖μ/(1−γ). For every model below and every global solution of its expected TD(0) ODE, is it true that for every ε>0 there is T such that ‖V(θ(t))‖μ ≤ B+ε for all t≥T? This is the limsup version of Theorem 1, not convergence to the true value.
- **Kind.** Theorem (open conjecture).
- **Sources.** Brandfonbrener & Bruna, discussion of Theorem 1: “One direction for future work would be to extend the results from the liminf to limsup or even to show that the limit exists.” Source: arXiv:1905.12185.
- **Open check.** Open (check Nov 29, confidence high): Appendix A.2, Proposition 2 of the source already bounds the limsup under an additional coercive lower bound on ‖V(θ)‖μ. Settai, Kozuno & Ito (2026) (arXiv:2610.20014) cite this work but study a noisy mean-field TD model, not the finite-dimensional ODE under the one-sided hypothesis. I found no resolution of that case.
- **Test.** Prove the eventual bound, or exhibit a finite process, homogeneous predictor and global trajectory with limsup strictly above B. A proof for reversible P alone does not settle it.
- **Why it matters.** A bounded reward signal need not make a nonlinear prediction stable. The known theorem says the prediction returns near the bound; the proposed theorem says it eventually stays there. That distinction matters when interpreting persistent reward-prediction errors.
- **Lean.** Moderate statement: finite real matrices, Fréchet derivatives and a differentiable path on nonnegative time. The eventual-ε formulation avoids having to assume boundedness to use a real-valued limsup.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 119. Constant-gain nonlinear Zap Q-learning: does its limiting mean-square error scale as α?

- **Status.** Open conjecture, not a result (screening list #194).
- **Setting.** Use Chen et al., Eqs. (17)–(21). A finite, parameter-independent behavior chain supplies (s,a,s′); f=ζθ[r+γ max_b Qθ(s′,b)−Qθ(s,a)]. Let J be the sample Jacobian obtained by differentiating the selected greedy branch, with ties resolved by the fixed policy order in (17). Set H′=(1−β)H+βJ and θ′=θ−α(εI+H′ᵀH′)⁻¹H′ᵀf. A precise regular case uses an aperiodic chain, nonnegative eligibility ζ, deterministic initialization, iterates confined almost surely to a common deterministic compact set for all sufficiently small α, assumptions A1–A3 of the paper, and a differentiable nonsingular mean Jacobian at θ*. In particular Q and ζ are C² and Lipschitz, f is Lipschitz, ‖Ef‖ is coercive, and AᵀEf≠0 off the root for every generalized Jacobian A in (26).
- **Claim.** For each admissible model, fixed regularizer ε>0, and sufficiently large fixed k, do there exist C<∞ and α₀>0 such that for every 0<α<α₀, with β=kα, Lα=limₙ E‖θₙ−θ*‖² exists and Lα≤Cα? The target θ* is the unique root of the stationary mean update, not necessarily a representation of Q*.
- **Kind.** Theorem (open conjecture).
- **Sources.** Chen et al., immediately before and in Eq. (23): “it is conjectured that there exists” ᾱ>0 such that limₙ E[‖θₙ−θ*‖²]=O(α). The preceding sentence fixes β=kα with k≫1. Source: arXiv:1910.05405.
- **Open check.** Open (check Nov 29, confidence medium): The source proves a theorem for diminishing gains with βₙ/αₙ→∞. The citing paper The Projected Bellman Equation in Reinforcement Learning (2024) (doi:10.1109/tac.2024.3409647) proves existence and stability results for linear features and a particular exploration policy. Zhang & Xie (2024) (arXiv:2401.13884) analyze constant-gain ordinary tabular Q-learning, without the learned matrix H. Neither proves (23).
- **Test.** Prove existence of the long-time limit and the uniform linear-in-α bound in the stated regular case, or give a counterexample satisfying those hypotheses. Sending the gain to zero during one run is a different theorem.
- **Why it matters.** This quantifies the error that remains if learning never switches off. It is a benchmark for persistent reward-driven plasticity, not a claim that neurons implement the matrix inverse.
- **Lean.** Hard: define the coupled matrix/vector recursion on Markov paths, the tie selector, stationary expectations and the directional-derivative set (26). Use a limit at fixed α before quantifying over α. A deterministic bound on the iterates is a convenient precise bounded-iterate subcase.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 120. Finite-time convergence of quantile TD when the fixed point is a set

- **Status.** Open conjecture, not a result (screening list #195).
- **Setting.** At each of n states x draw (R,Y) independently each round, with R∈{0,1} and joint atom masses multiples of 1/D. Start θ₀=0, use m atoms, τᵢ=(2i−1)/(2m), and step ηₜ=(t+1)⁻¹ᐟ². Update θ(x,i) by ηₜ[τᵢ−m⁻¹∑ⱼ1{R+γθ(Y,j)<θ(x,i)}], using old coordinates. F consists of arrays q such that, for Z=R+γq(Y,J) with J independent uniform on {1,…,m}, Pr(Z<q(x,i))≤τᵢ≤Pr(Z≤q(x,i)) at every x,i. Take 0<γ,ε,δ<1.
- **Claim.** Determine the worst-case settling time T*(n,m,D,γ,ε,δ) for the finite-atomic model below, up to matching logarithmic factors. It is the least T such that for every admissible kernel and every t≥T, Pr[dist∞(θₜ,F)>ε]≤δ. In particular, is T* polynomial in n,m,D,(1−γ)⁻¹,ε⁻¹ and log(1/δ)? This discrete benchmark makes the paper’s rate question precise; the paper does not conjecture a particular polynomial.
- **Kind.** Theorem (open conjecture).
- **Sources.** Rowland et al., conclusion: “One such direction is to establish finite-sample bounds for the convergence of QTD predictions to the set of QDP fixed points.” Source: arXiv:2301.04462.
- **Open check.** Open (check Nov 29, confidence medium): The source’s Theorem 8 already proves almost-sure convergence in distance to F. Cheng et al. (2026), A Finite-Sample Analysis of Quantile Temporal-Difference Learning (arXiv:2608.27313) directly cite it and prove last-iterate rates under positive Lipschitz reward densities and a no-boundary-quantile assumption. Binary reward laws are outside their density assumption; their theorem does not give T* above.
- **Test.** Give matching bounds on T* for this class; a polynomial upper bound or super-polynomial lower bound would settle the narrower yes/no question. Qualitative almost-sure convergence or a positive-density result is not enough.
- **Why it matters.** Dopamine-based distributional RL motivates learning multiple predictions from the same outcome. With discrete rewards, a quantile can occupy an interval: measuring error to a single arbitrarily chosen point can make a correct predictor appear wrong. Dabney et al., Nature (doi:10.1038/s41586-019-1924-6).
- **Lean.** Moderate statement: finite probability mass functions, arrays indexed by Fin n × Fin m, two distinct CDF inequalities, and infimum distance to a set. Define T* as an extended natural, allowing ∞. The hard part is the finite-time bound near ties.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 121. Joint convergence of a learned source trace and the values it updates

- **Status.** Open conjecture, not a result (screening list #196).
- **Setting.** Let Xₜ follow a finite irreducible aperiodic chain P, 0<γ<1, with bounded Markov rewards of conditional mean r(i) given Xₜ=i. Start M=I, v=0. On i=Xₜ→j=Xₜ₊₁, let N(k) count occurrences of k through time t+1. Using old M,v, set v′=v+αₜ M[:,i](Rₜ₊₁+γv(j)−v(i)); replace only column j by (1−βₜ)M[:,j]+βₜ[eⱼ+γ N(j)M[:,i]/N(i)]. Here eⱼ is the coordinate vector, αₜ=(t+1)⁻ᵃ and βₜ=(t+1)⁻ᵇ. Both visited counts are positive.
- **Claim.** For the continuing, full-trace (λ=1) TD Source recursion below, do Mₜ→(I−γP)⁻¹ and vₜ→(I−γP)⁻¹r almost surely, for every 1/2<a<b≤1? Taking βₜ/αₜ→0 is a concrete interpretation of the author’s “sufficiently small” changes, not a stepsize theorem already in the paper.
- **Kind.** Theorem (open conjecture).
- **Sources.** Pitis, §4, “Learning and Using the Source Map,” introducing the changing map S₀: “we conjecture that convergence will occur if the changes to S₀ are sufficiently ‘small’.” The paper gives the column update in its TD Source pseudocode, lines 10–13. Source: doi:10.1609/aaai.v32i1.11813.
- **Open check.** Open (check Nov 29, confidence medium): The source’s value-convergence theorem holds for a fixed, sufficiently accurate source map. The citing 2024 T-maze study (doi:10.3390/s24196419) and 2025 noise-resilience study (mdpi.com) investigate predecessor and successor features experimentally. Neither proves convergence of the changing count-ratio columns coupled to the direct value update.
- **Test.** Prove both limits on the same sampled trajectory, or disprove the stated two-timescale version. Learning a successor matrix alone, or multiplying a learned matrix by known rewards at the end, does not establish convergence of the direct value update.
- **Why it matters.** Rows of (I−γP)⁻¹ predict future occupancy; its columns say which earlier states should receive credit for a current error. This asks whether an agent can learn that credit assignment while already using it. See Carvalho et al. on predictive representations (arXiv:2402.06590).
- **Lean.** Moderate statement, harder proof: represent the path, visit counts and two arrays by recursion. Use the matrix series ∑ₖγᵏPᵏ or the unique solution S=I+γPS, avoiding inverse conventions. The random count ratios are part of the algorithm and cannot be replaced by their stationary limits in the statement.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 122. Can off-policy differential TD with one global clock diverge almost surely?

- **Status.** Open conjecture, not a result (screening list #197).
- **Setting.** On a behavior-policy trajectory i,A,R,j, put ρ=π(A|i)/μ(A|i) and δ=R−Jₜ+vₜ(j)−vₜ(i). Update vₜ₊₁=vₜ+αₜρδ eᵢ and Jₜ₊₁=Jₜ+ηαₜρδ. The same αₜ is used regardless of which state is visited; ∑αₜ=∞ and ∑αₜ²<∞. In Example 4.5 of Antrobius & Zhang one can start with m=23, zero rewards and η=1/275, strictly inside the ODE instability interval.
- **Claim.** Does there exist a finite MDP, ergodic target and behavior chains with action coverage, bounded rewards, η>0, a deterministic initialization and positive deterministic Robbins–Monro gains such that the global-clock recursion below satisfies Pr[‖vₜ‖₂→∞]=1? The source gives a concrete 25-state candidate, not a proof of this sample-path assertion.
- **Kind.** Theorem (open conjecture).
- **Sources.** Antrobius & Zhang, discussion: “proving that differential TD with a global clock can diverge almost surely is still an open problem.” Source: arXiv:2605.06874.
- **Open check.** Open (check Nov 29, confidence medium): Forward check from Wan, Naik & Sutton (arXiv:2006.16318): Blaser, Wang & Zhang (Feb. 2026) (arXiv:2602.16629) prove global-clock convergence on policy and under sufficient off-policy conditions. Antrobius & Zhang (Nov. 2026 revision) (arXiv:2605.06874) cite both papers and show off-policy ODE instability, while explicitly distinguishing stochastic divergence. I found no subsequent paper citing that November revision that resolves the remaining question.
- **Test.** Give an admissible construction and prove almost-sure norm divergence of the sampled iterates, or rule it out throughout the stated class. An unstable eigenvalue of the mean ODE, divergence in expectation, or a long simulation is not sufficient.
- **Why it matters.** Average-reward learning separates reward rate from the relative value of a state. Reward rate also appears in models of response vigor and tonic dopamine. A sample-path counterexample would identify a limitation of using one shared learning clock. Niv et al. (doi:10.1007/s00213-006-0502-4).
- **Lean.** Moderate statement: finite policy kernels, a trajectory measure, importance weights and an almost-everywhere limit to +∞. Formalizing Example 4.5 also needs its rational transition matrices. The eigenvalue calculation and the probabilistic assertion are separate lemmas.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 123. Can averaged linear TD attain the minimax effective-horizon dependence?

- **Status.** Open conjecture, not a result (screening list #198).
- **Setting.** In a finite Markov reward process, take independent samples s∼μ, s′∼P(s,·) with μ stationary, deterministic rewards r(s)∈[0,1], and known features φ(s)∈ℝᵈ with ‖φ(s)‖₂≤1 and Σ=E[φφᵀ]⪰I/(2d). Initialize θ₀=0. Set θₜ₊₁=θₜ+ηₜφ(s)[r(s)+γφ(s′)ᵀθₜ−φ(s)ᵀθₜ]; θ̄_T=(θ₁+⋯+θ_T)/T. The target solves E[φ(s)(φ(s)−γφ(s′))ᵀ]θ*=E[φ(s)r(s)]; ‖u‖Σ²=uᵀΣu. The conditioning restriction fixes feature scale and includes the source’s hard examples.
- **Claim.** One normalized version of Li et al.’s conjecture: write H=(1−γ)⁻¹≥2. Do universal C>0 and q≥0 exist such that, for every d≥2, 0<ε<1 and T≥C dH³ε⁻² logᑫ(2dH/ε), a choice of TD stepsizes depending only on d,H,ε,T guarantees Pr[‖θ̄_T−θ*‖Σ>ε]≤1/8 uniformly over the class below? The substantive claim is the cubic worst-case horizon dependence for ordinary averaged TD, not the existence of a lower bound.
- **Kind.** Theorem (open conjecture).
- **Sources.** Li et al., §III-C, Remark 1: “We conjecture the minimax optimal dependency of 1/(1−γ) to be the same as that of the tabular setting and TD with LFA to be minimax optimal.” Corollary 1 and Theorem 2 identify the one-factor horizon gap. Source: arXiv:2305.19001.
- **Open check.** Open (check Nov 29, confidence medium): The citing Wu et al., Statistical Inference for Policy Evaluation with Temporal Difference Learning (arXiv:2410.16106) give covariance-dependent inference results; Samsonov et al. (COLT 2024) (arXiv:2310.14286) give high-probability linear-TD bounds, not the uniform matched horizon dependence. Peng (2026) (arXiv:2609.38880) obtains cubic-horizon bounds for tabular asynchronous TD; a guarantee on tabular coordinates does not cover general feature projections.
- **Test.** Prove the uniform upper bound for the stated TD recursion, or show that no permitted choice of stepsizes achieves it. The source already constructs a minimax lower bound of order dH³/ε²; reproducing it alone is not a solution.
- **Why it matters.** This asks how much experience a local linear prediction-error rule needs when rewards lie many steps in the future. A matching result would separate an intrinsic statistical cost from a cost of the learning rule.
- **Lean.** Hard: define a class quantified over finite state spaces, covariance domination, independent stationary transition pairs and a finite-sample tail probability. The projected target is a finite linear system; no encoding of all measurable estimators is needed to state the missing TD upper bound.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.

## 124. A conjectured sample-complexity lower bound for learning Q* without resets

- **Status.** Open conjecture, not a result (screening list #199).
- **Setting.** The learner interacts with an unknown H-step MDP from its initial distribution, with bounded rewards (normalize episode return to [0,1]). It knows a finite product class 𝒬=∏ₕ𝒬ₕ with Q*ₕ∈𝒬ₕ, but not which member is correct. Let dₕ^π(x,a) be the occupancy of (x,a) at step h. C_cov is the least C such that for each h there exists a distribution νₕ with dₕ^π(x,a)≤Cνₕ(x,a) for every Markov policy π and pair (x,a). No reset to a chosen visited state and no generative queries are allowed. Optimality is measured in expected episode return.
- **Claim.** No online learner and polynomial p can guarantee an ε-optimal policy with probability at least 3/4 on every finite episodic instance below in at most p(H,|A|,C_cov,1+log|𝒬|,1/ε) episodes. Equivalently, for every learner and proposed polynomial budget there is an instance and an ε∈(0,1) on which the failure probability exceeds 1/4 at that budget. There is deliberately no |X| argument: the question is whether representation and coverage can replace enumeration of states.
- **Kind.** Theorem (open conjecture).
- **Sources.** Mhammedi, Foster & Rakhlin, §3.2, “A conjecture”: “we conjecture that Q⋆-realizability and coverability alone are not sufficient for polynomial sample complexity in vanilla online RL.” Source: arXiv:2404.15417.
- **Open check.** Open (check Nov 29, confidence high): The original Theorem 3.1 gives a positive polynomial result with local simulator access. Two direct citers distinguish the unresolved case: Krishnamurthy, Li & Sekhari (2025) (arXiv:2504.05405) study agnostic policy-class learning under different access models; Liu, Snyder & Wei (2026) (arXiv:2602.12107) give offline lower bounds under coverage assumptions. Neither establishes the claimed lower bound for online interaction with a realizable Q-class.
- **Test.** Prove a super-polynomial worst-case episode lower bound under both assumptions, or refute the claim by giving a polynomial-sample online algorithm. An offline hardness example or a lower bound for an unrealizable Q-class is insufficient.
- **Why it matters.** This would separate learning from a stream of experience from learning with the ability to revisit selected states. That access distinction is relevant to theories of planning and replay, although replay of stored experience is not the same as a fresh simulator transition. Mattar & Daw (doi:10.1038/s41593-018-0232-z).
- **Lean.** Hard but finite-horizon: encode a randomized learner as kernels from finite histories to actions and output policies. Occupancy domination avoids division by zero. Quantify over polynomial budgets and use the trajectory law to express the single failure probability.
- **Area.** Reinforcement learning (TD and actor-critic)
- **Data.** None needed; this is a mathematical statement.
