# Novelty audit

Audit date: 2026-11-29, before any proof or search work. Done by an AI agent
(Firecrawl paper search and citation graph, full-text queries of the PDFs
below; Exa was unavailable).

## Verdict: open (before the work); new counterexample (after)

No proof or counterexample of the sufficiency direction was found. Target 37
in `docs/candidates.md` is still open as of this date. See the addendum at
the end for the check made after the counterexample was found.

## Target

Nozari and Cortés, "Hierarchical selective recruitment in linear-threshold
brain networks, Part I", arXiv:1809.01674 (IEEE TAC 66(3), 2021),
Conjecture IV.10, read in full text: "Consider the dynamics (4) and assume W
satisfies Assumption 1. The network has a unique GES equilibrium for all
d ∈ ℝⁿ if and only if −I+W ∈ H." The paper says "whose analytic
characterization remains an open problem" and reports that "any system
satisfying −I+W ∈ H was GES for all d" in its random simulations. Only the
"if" direction (total Hurwitzness is sufficient) is the target here.

## What is known

| Work | What it shows | Bearing |
| :-- | :-- | :-- |
| Nozari and Cortés, arXiv:1809.01674 (read) | Total Hurwitzness is necessary; existence and uniqueness of equilibria via P-matrix / LCP; GES under sufficient Lyapunov-type conditions | States the conjecture |
| McCreesh, Nozari and Cortés review, arXiv:2410.13710, IEEE CSM 2026 (read, via the candidates audit and a full-text query) | Defines totally Hurwitz and still attributes the conjecture to [6] = Nozari and Cortés | Still open in 2026 |
| Retnaraj, Betteti, Davydov, Bullo and Cortés, arXiv:2604.16710 (read, full-text query) | Even the stronger hypothesis "W − D is Lyapunov diagonally stable ⇒ GAS" is stated as an open conjecture (their Conjecture 1) for LTNs with heterogeneous leak; they prove it only for two limiting systems | A proof under total Hurwitzness alone would go well beyond current work |
| Davydov, Proskurnikov and Bullo, arXiv:2110.08298 (abstract) | Non-Euclidean contraction criteria (LP / Metzler Hurwitz) | Sufficient conditions only |
| Hahnloser, Seung and Slotine 2003 (abstract) | Symmetric W: copositivity criteria | For symmetric W the conjecture is easy (energy function), so the open case is non-symmetric W |
| Citing papers of arXiv:1809.01674 (citation graph, 10 found: McCreesh–Cortés 2022, Nozari–Planas–Cortés 2021 on oscillations, Wang–Cortés 2023 and 2025, Betteti et al. 2026, Davydov et al. 2021, and others) | None proves or refutes Conjecture IV.10 | — |

Searches run: "totally Hurwitz linear-threshold network global exponential
stability conjecture counterexample"; "linear-threshold network principal
submatrices Hurwitz not sufficient global stability periodic orbit
counterexample" (2024 onward); citers of arXiv:1809.01674.

## What would be new

Either a proof of sufficiency in some dimension n ≥ 3 (n = 2 follows from
Lyapunov diagonal stability, see below), or one explicit totally Hurwitz W
and input d for which the exponential estimate fails.

Known easy part, not claimed as new: for n = 2, a 2×2 matrix with all
principal minors of the right sign is Lyapunov diagonally stable, and LDS
gives GES. Any n = 2 write-up here is a check, not a result.

## Addendum, 2026-11-30: check after the counterexample

After finding the counterexample in PROOF.md we searched again for any
published totally Hurwitz linear-threshold network without a globally stable
equilibrium: Firecrawl paper search for "linear-threshold network oscillations
limit cycle with totally Hurwitz weight matrix, unique unstable equilibrium"
and "piecewise linear continuous switched system all modes Hurwitz unstable
focus ReLU recurrent neural network counterexample", and a full-text query of
Nozari, Planas and Cortés, arXiv:2103.00134. That paper builds oscillations
from switching regions whose coefficient matrix is not Hurwitz (for E–I pairs,
a > d + 2), so its networks are not totally Hurwitz. Nothing found refutes
Conjecture IV.10.

The mechanism (two Hurwitz modes glued continuously, unstable origin) is
classical for general bimodal systems (Carmona, Freire, Ponce and Torres
2005–2006), and is not claimed as new. What is new, as far as we found, is a
totally Hurwitz linear-threshold network, satisfying Assumption 1, whose
unique equilibrium is unstable, which disproves the sufficiency direction of
Conjecture IV.10.
