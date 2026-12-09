# Shared Lean 4 project

[Home](../README.md) · [Lean status](../docs/lean-status.md) · [How results are checked](../docs/verification.md)

One Lake package, `neuro_conjectures`, holds every Lean formalization in the
repository. It pins Lean 4.35.0 (`lean-toolchain`) and Mathlib v4.35.0
(`lakefile.toml`, exact revisions in `lake-manifest.json`).

```
lean/
  NeuroConjectures.lean      root module: imports every formalization module
  NeuroConjectures/          one or more modules per result
  ProofAudit.lean            axiom audit, fails the build on sorry or extra axioms
```

`NeuroConjectures/PCStrictSaddles.lean` formalizes the counterexample of
[results/pc-strict-saddles/](../results/pc-strict-saddles/).
`NeuroConjectures/CTLNProperSources.lean` proves the proper-source theorem of
[results/ctln-proper-sources/](../results/ctln-proper-sources/).
`NeuroConjectures/FiveFac127.lean` proves the ℝ³ realization of
[results/fivefac127-convex/](../results/fivefac127-convex/).
`NeuroConjectures/CapEnergy.lean` proves the no-cycle theorem (finite form) of
[results/cap-process-convergence/](../results/cap-process-convergence/).
`NeuroConjectures/CTLNDirectionalCycles.lean` proves the pair inequality and
the three-component core of
[results/ctln-directional-cycles/](../results/ctln-directional-cycles/).
`NeuroConjectures/CTLNCompositeSkeleton.lean` proves the counterexample of
[results/ctln-composite-skeleton/](../results/ctln-composite-skeleton/).
`NeuroConjectures/QuadraticThreshold.lean` proves the circuit-size bound, the
parity case and the face-fraction step of
[results/quadratic-threshold-count/](../results/quadratic-threshold-count/).
`NeuroConjectures/SevenNeuronCodes.lean` proves the closed-convexity half,
the restriction step and the collapse certificates of
[results/seven-neuron-codes/](../results/seven-neuron-codes/).
`NeuroConjectures/FeedbackAlignment.lean` proves the error-decay,
frozen-readout and sign-flip steps of
[results/feedback-alignment-deep/](../results/feedback-alignment-deep/).
`NeuroConjectures/WillshawDecoder.lean` proves the decoder reduction and the
monotonicity step of
[results/willshaw-fixed-weight-erasure/](../results/willshaw-fixed-weight-erasure/).
`NeuroConjectures/MajorityDynamics.lean` proves the deterministic step lemmas
(Lemma 1, monotonicity, oddness, locality) of
[results/diluted-hopfield-near-retrieval/](../results/diluted-hopfield-near-retrieval/).
`NeuroConjectures/SphericalExpEnergy.lean` proves the energy descent, the
energy bound near the pattern, the invariant ball and the slope bound of
[results/spherical-exp-basin/](../results/spherical-exp-basin/).
`NeuroConjectures/DenseAMDynamics.lean` proves the deterministic steps of the
retrieval dynamics (margin implies a contraction with a unique fixed point,
the chord inequalities, the leaving lemma and two of the three exit cases) of
[results/dense-am-capacity/](../results/dense-am-capacity/).
`NeuroConjectures/Basic.lean` states no result; it only checks that the
toolchain and Mathlib build.

## Adding a formalization

1. Put the modules under `NeuroConjectures/`, named after the result (for
   example `NeuroConjectures/DenseAMCapacity.lean`), and import them from
   `NeuroConjectures.lean`.
2. State the theorem in the source's own terms. Where the Lean statement
   differs from the source (a definition, a range of parameters, an extra
   hypothesis), say so in the result's `FORMALIZATION.md`.
3. Do not use `sorry`, `native_decide` or new `axiom` declarations.
   `ProofAudit.lean` collects the axioms of every declaration in a
   `NeuroConjectures` module and fails unless they are only `propext`,
   `Classical.choice` and `Quot.sound`.
4. Add `FORMALIZATION.md` to the result folder (template in
   `templates/result/`), linking each module with a relative link such as
   `../../lean/NeuroConjectures/DenseAMCapacity.lean`, and update
   [docs/lean-status.md](../docs/lean-status.md), the result's
   `Verification:` line and the README mark together.

## Reproduce

Install [elan](https://github.com/leanprover/elan#installation) with its
official instructions, then open a new shell so `lake` is on PATH. The
committed `lean-toolchain` selects the Lean version; do not use a globally
installed one. From the repository root:

```sh
bash scripts/verify_lean.sh
```

This downloads the Mathlib build cache (several GB, needs network access),
builds `NeuroConjectures` and runs the axiom audit. CI runs the same script in
`.github/workflows/lean.yml`.
