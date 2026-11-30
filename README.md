# Neuro Conjectures

Reproducible tests of conjectures, predictions and hypotheses in neuroscience.
Each result states one exact claim from the literature, tests it with code that
anyone can rerun, and labels what the evidence does and does not show.

Neuroscience claims are mostly empirical, so "verified" here does not mean
"proved". A result is checked in one of three ways:

- **Theorem**: a mathematical statement from theoretical neuroscience, checked
  by a written proof and, where practical, a Lean 4 formalization.
- **Model claim**: a statement about a model (a network, a cable equation, a
  coding scheme), checked by deterministic simulation with recorded output.
- **Empirical claim**: a statement about real nervous systems, checked by a
  pre-registered reanalysis of public data (Allen Brain Observatory, DANDI,
  OpenNeuro, NeuroMorpho.org, CRCNS and similar).

Curated by Isaac Zhang with Claude (Anthropic) as AI co-curator. External
contributions are credited on each result.

All results are unrefereed. Internal review is not peer review. Nothing here is
medical advice.

[Full catalogue](CONTENTS.md) · [Open targets](docs/candidates.md) ·
[How results are checked](docs/verification.md) · [Lean status](docs/lean-status.md) ·
[Collection design](DESIGN.md) · [Setup](docs/setup.md) · [History](HISTORY.md)

## Results

| Problem | Kind | Lean verification status |
| :-- | :-- | :-: |
| **1.** [All-pattern capacity of dense associative memory, Gaussian patterns](results/dense-am-capacity/) | Theorem | ⬜ |
| **2.** [Proper sources always die in threshold-linear networks (Curto–Morrison Open Question 13)](results/ctln-proper-sources/) | Theorem | ✅ |
| **2.** [SCS random network: silent state globally stable for g < 1/√2](results/scs-global-stability/) | Theorem | ⬜ |
| **2.** [Rigorous Hopfield energy-barrier bound, α ≥ 0.1295 for ±1 patterns](results/hopfield-rigorous-bound/) | Theorem | ⬜ |
| **2.** [Total Hurwitzness does not force global exponential stability (Nozari–Cortés Conjecture IV.10 disproved)](results/total-hurwitz-ges/) | Theorem | ⬜ |
| **2.** [Every union of local fixed points glues around a directional cycle (Parmelee et al. Conjecture 1.6 proved)](results/ctln-directional-cycles/) | Theorem | 🟡 |
| **7.** [Strict-saddle conjecture for predictive coding energy is false (explicit non-strict saddle)](results/pc-strict-saddles/) | Theorem | 🟡 |
| **7.** [Smoothed local Max-Cut on the complete graph is not quasi-linear: improving FLIP paths of length n^{3/2}/√log n (Angel–Bubeck–Peres–Wei Conjecture 1.7 disproved)](results/smoothed-flip-long-paths/) | Theorem | 🟡 |
| **7.** [Tree committee machine, K = 3: capacity at least 1.55 (new proved lower bound)](results/tree-committee-k3/) | Theorem | ⬜ |
| **7.** [A seven-neuron locally good code that is neither open nor closed convex (Gambacini–Jeffs–Macdonald–Shiu Conjecture 3.13 disproved)](results/seven-neuron-codes/) | Theorem | 🟡 |
| **7.** [A permitted skeleton with permitted components can give a composite CTLN that is not permitted: a 5-node counterexample for every legal parameter, and the conjecture holds for skeletons on at most 3 vertices (Curto–Geneson–Morrison Conjecture 5.8 disproved)](results/ctln-composite-skeleton/) | Theorem | 🟢 |
| **12.** [Six-neuron code FiveFac127 is open convex, with minimal dimension 3](results/fivefac127-convex/) | Theorem | ✅ |
| **12.** [Neuropeptide links and C. elegans signal propagation](results/celegans-neuropeptides/) | Empirical claim | ⬜ |
| **12.** [Convexity of four-maximal neural codes: a non-minimal L25 family classified (Jeffs' conjecture)](results/four-maximal-convexity/) | Theorem | ⬜ |
| **12.** [Fixed-activity Willshaw memory: the one-step erasure threshold holds for exactly c active neurons (Gripon et al. Remark 4.4 proved), with a Poisson law and no limit at the threshold](results/willshaw-fixed-weight-erasure/) | Theorem | 🟡 |
| **12.** [The unstable fixed point of a modern Hopfield network near a separated pattern polytope is unique, with Morse index dim P (Beise's open question, Theorem 3.1 and Section 5, answered Yes)](results/hopfield-unstable-fixed-point/) | Theorem | ⬜ |
| **17.** [Cap process of the assembly calculus in two or more dimensions: no cycles, balls are the only fixed points, convergence near a ball](results/cap-process-convergence/) | Theorem | 🟡 |
| **17.** [Quadratic threshold neurons: Baldi–Vershynin Conjecture 8.2 at degree two reduced to counting NBC bases, T₅ computed](results/quadratic-threshold-count/) | Theorem | 🟡 |
| **17.** [Feedback alignment reaches zero training loss in wide deep ReLU networks (NTK regime), through the readout alone; frozen-readout FA stalls](results/feedback-alignment-deep/) | Theorem | 🟡 |
| **17.** [Diagonal Lyapunov stability with unequal leak rates (Betteti et al. Conjecture 1, work in progress)](results/diagonal-lyapunov-leaks/) | Theorem | ⬜ |
| **17.** [Spherical exponential memory: the one-step angle is the eventual basin boundary from above always, and from both sides on part of the non-condensed regime (Lucibello–Mézard conjecture, partly proved)](results/spherical-exp-basin/) | Theorem | 🟡 |
| **17.** [Diluted one-pattern Hopfield memory: at every diverging degree a 1/√d bias is enough and near-retrieval needs ½ log n/log d steps (Benjamini et al. Conjecture 1.5, reduced; numerics suggest it may fail at slowly growing degree)](results/diluted-hopfield-near-retrieval/) | Theorem | 🟡 |
| **17.** [Stable memories of a symmetric threshold-linear network: M(5) = 6, M(6) ≤ 11, M(7) ≤ 21, and the Sperner bound is never sharp for n ≥ 6 (Curto–Morrison question, pushed further)](results/symmetric-tln-stable-count/) | Theorem | 🟡 |
| **17.** [Cross-entropy actor with an exact critic reaches the optimal value? (Laroche–Tachet des Combes conjecture, work in progress)](results/cross-entropy-actor/) | Theorem | ⬜ |

Numbers are approximate editorial importance ranks, based on how central the
question is, how much of it the result settles and what follows from it, not on
recency or Lean status. Equal numbers mean no clear difference in importance;
ties use competition ranking (1, 2, 2, 4). The status of each result (Proved,
Partial and so on) and its exact scope are in the [catalogue](CONTENTS.md).

## Replications

Unranked. These retest an established claim and are counted separately from
new results (see [DESIGN.md](DESIGN.md#replication-track)).

| Problem | Kind | Lean verification status |
| :-- | :-- | :-: |
| [Hopfield network storage capacity, α_c ≈ 0.138](results/hopfield-capacity/) | Model claim (replication) | ⬜ |

## Verification marks

- ✅ Fully Lean-verified.
- 🟢 Partially Lean-verified, with a computer-assisted proof.
- 🟡 Partially Lean-verified.
- ⬜ No Lean verification. Any essential computer-assisted proof is identified in the catalogue and result package.
- ★ Outside confirmation: an independent external review is documented at the result level. This is separate from Lean verification and is not journal peer review.

Three results have Lean files. The proper-source theorem for threshold-linear
networks is fully proved in Lean (✅). The FiveFac127 realization is fully
checked in Lean (✅; the extra ℝ² lower bound is a written proof only). The
predictive coding counterexample is checked in Lean (🟡, because its positive
theorems are not formalized). Every
other result is ⬜, and none has a documented outside review, so none has ★. The computer-assisted parts of the dense
associative memory, Hopfield energy-barrier and tree committee machine results
(certified constants) are named in each result's README and in
[CONTENTS.md](CONTENTS.md). Open targets in
[docs/candidates.md](docs/candidates.md) are conjectures, not results, and
carry no mark.

## Open targets

[docs/candidates.md](docs/candidates.md) lists 119 open conjectures from
theoretical and computational neuroscience (targets 6 to 124), each precise
enough to state in Lean 4, with its sources, the open check made at the time
and what counts as solving it. Start from its index.

## Layout

```
results/<slug>/       one folder per claim (see templates/result/)
lean/                 shared Lean 4 project (Mathlib), with an axiom audit
templates/result/     the files every result starts from
docs/candidates.md    screened open targets, with an index (119 open conjectures)
docs/verification.md  what each kind of check must contain
docs/lean-status.md   Lean status of every result
docs/setup.md         first run for a new contributor
scripts/              repository checks (catalogue, Markdown, quick checks, Lean)
tests/                tests for the repository checks
```

## Contributing

Open an issue to claim a target before starting, using the screening questions
in [DESIGN.md](DESIGN.md#screening-a-target). Copy `templates/result/` to
`results/<slug>/`, freeze your analysis plan in a commit before you touch the
data, then add the check and its recorded output. Before publishing, run the
checks in [docs/setup.md](docs/setup.md#run-the-repository-checks) and update
README.md, CONTENTS.md, docs/lean-status.md and HISTORY.md together. Agents
also follow [AGENTS.md](AGENTS.md).

## How to cite

See [CITATION.cff](CITATION.cff). For a specific result, also cite the original
paper that made the claim, which is listed in that result's `SOURCES.md`.

## Acknowledgements

The layout of this repository (ranked results table, verification marks,
shared Lean project with an axiom audit, Lean status page and setup guide) is
adapted from [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures)
by Cinna Davis and contributors, which is under the MIT License. The
verification-mark legend is theirs, used as written, and the Lean toolchain
and Mathlib versions are pinned to match theirs. The scripts here are written
for this repository.

## License

Code is under the MIT License ([LICENSE](LICENSE)). Text, figures and recorded
outputs are under CC BY 4.0. Each dataset keeps its own license, recorded in the
result that uses it.
