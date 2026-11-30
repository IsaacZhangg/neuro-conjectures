# Sources

Checked 2026-11-30.

## Primary

- E. Nozari and J. Cortés. Hierarchical selective recruitment in
  linear-threshold brain networks, Part I: Single-layer dynamics and
  selective inhibition. IEEE Transactions on Automatic Control 66(3), 2021.
  arXiv:1809.01674. Statement location: Conjecture IV.10, with dynamics (4),
  Assumption 1 and the class H of totally Hurwitz matrices.

## Later work that retests, refines or disputes it

- M. McCreesh, E. Nozari and J. Cortés, review of linear-threshold network
  dynamics, arXiv:2410.13710 (IEEE Control Systems Magazine 2026): still
  attributes the conjecture to Nozari and Cortés.
- Retnaraj, Betteti, Davydov, Bullo and Cortés, arXiv:2604.16710: state the
  stronger "Lyapunov diagonally stable implies GAS" as an open conjecture
  for heterogeneous leaks.
- E. Nozari, R. Planas and J. Cortés, Structural characterization of
  oscillations in brain networks with rate dynamics, arXiv:2103.00134: uses
  the lack of stable equilibria (judged from switching regions) as a proxy
  for oscillations; see PROOF.md, Remark 3.
- None of these proves or refutes Conjecture IV.10. See NOVELTY.md.

## Background used in the proof

- V. Carmona, E. Freire, E. Ponce and F. Torres. The continuous matching of
  two stable linear systems can be unstable. Discrete and Continuous
  Dynamical Systems 16(3):689–703, 2006 (and related 2005 work): continuous
  bimodal piecewise-linear systems in ℝ³ with two Hurwitz modes and an
  unstable origin. Our construction realises this mechanism inside a totally
  Hurwitz linear-threshold network.
- F. Johansson, Arb: efficient arbitrary-precision midpoint-radius interval
  arithmetic, IEEE Transactions on Computers 66(8), 2017, used through
  python-flint.

## Datasets

None.

## Searches run

See NOVELTY.md (before the work) and its addendum (after the counterexample
was found): Firecrawl paper search and citation graph; Exa was unavailable.
