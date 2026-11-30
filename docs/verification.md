# How results are checked

[Home](../README.md) · [Catalogue](../CONTENTS.md) · [Lean status](lean-status.md) · [Setup](setup.md)

Every result folder must let a stranger rerun the check and see the same
numbers. This page lists what each kind of check must contain.

## Common to every result

- `README.md` with the claim in one sentence, `Status:` line, scope, and limits.
- `CLAIM.md`: the exact statement being tested and the decision rule.
- `SOURCES.md`: primary source with page, equation or figure number, plus any
  later papers that retest, refine or dispute it, and the date sources were
  checked.
- `METHODS.md`: model or dataset, parameters, analysis plan, robustness checks,
  deviations from plan.
- `check.py` (or another single entry point) that exits 0 when the decision
  rule passes and 1 when it fails, and writes `check-output.json`.
- `check-output.json`: the recorded output of the full run, with software
  versions, seed and runtime.
- `REVIEW.md`: who reviewed what, and whether the reviewer was a person or an
  AI agent.
- Pinned dependencies (`requirements.txt` at the root, or one in the folder).

A `--quick` mode that finishes in under a minute is required so CI can run
every result on every pull request. Quick mode is a smoke test that the code
runs; only the full run sets the status.

## Theorems

- A complete written proof in `PROOF.md`, stating every assumption.
- Optional Lean 4 formalization. Mark clearly what the Lean code proves, what
  it assumes as an axiom, and where it differs from the paper's statement.
  The README's verification mark depends on it: ✅ only when the Lean code
  builds and proves the full claim, 🟢 or 🟡 when it proves part of it (🟢 if
  the rest rests on a computer-assisted proof), and ⬜ otherwise. Name any
  essential computer-assisted step on the result's `Verification:` line.
- Where the Lean code lives: modules go in the shared project under
  [lean/](../lean/README.md) (`lean/NeuroConjectures/`), and the result folder
  gets a `FORMALIZATION.md` that links them and states their exact scope.
  Results started before 2026-11-29 may instead keep `.lean` files in their
  own `lean/` folder; `scripts/check_catalogue.py` accepts both. The shared
  project's axiom audit (`lean/ProofAudit.lean`) rejects `sorry`,
  `native_decide` and any axiom beyond `propext`, `Classical.choice` and
  `Quot.sound`. Record the Lean status of every result in
  [lean-status.md](lean-status.md).
- Numerical spot checks are welcome but never replace the proof.

## Model claims (simulation)

- Fixed random seeds, deterministic code, recorded output.
- State the exact model: equations, update rule, parameters, initial
  conditions. Small modelling choices (synchronous vs asynchronous updates,
  self-couplings) can change results, so name them.
- Finite-size and finite-time limits. If the claim is asymptotic (N → ∞), show
  several sizes and say how you extrapolated and why.
- The decision rule (target value and tolerance) is set in `CLAIM.md` before the
  full run.

## Empirical claims (reanalysis of public data)

- Name each dataset with a persistent identifier (DOI, DANDI ID, OpenNeuro
  accession, NeuroMorpho archive) and the exact version or download date.
- `METHODS.md` and the decision rule are committed before the analysis reads the
  data. The git history is the evidence.
- Separate the planned analysis from exploratory follow-ups. Only the planned
  one sets the status.
- Report effect sizes with uncertainty (confidence or credible intervals,
  bootstrap over animals or sessions, not over neurons when neurons share an
  animal).
- Robustness: at least one reasonable alternative analysis choice (a different
  preprocessing step, fitting range or inclusion rule). If the conclusion flips,
  the status is Contested.
- Do not commit raw data. Commit a download script with checksums.
- Respect dataset licenses and terms of use. Never use data that identifies a
  person.

## What a check cannot show

- A simulation shows what a model does, not what a brain does.
- A reanalysis shows what one dataset shows. It cannot establish mechanism or
  causation on its own.
- A failed replication may reflect a difference in data or methods rather than
  a false claim. Say which differences you know about.

## Rerunning each result

Run from the result's folder, in an environment built from its
`requirements.txt` (or the root one if it has none); `scripts/quick_checks.sh`
does this for every result in quick mode. Leave out `--quick` for the full run
that the recorded output comes from.

| Result | Entry point |
| :-- | :-- |
| [celegans-neuropeptides](../results/celegans-neuropeptides/) | `python check.py --quick`; other scripts: `fetch_data.py`, `followup_proximity.py` (see the result's README) |
| [dense-am-capacity](../results/dense-am-capacity/) | `python check.py --quick` |
| [hopfield-capacity](../results/hopfield-capacity/) | `python check.py --quick` |
| [hopfield-rigorous-bound](../results/hopfield-rigorous-bound/) | `python check.py --quick`; other scripts: `check_pm1.py`, `check_refstate.py`, `mc_refstate.py` (see the result's README) |
| [pc-strict-saddles](../results/pc-strict-saddles/) | `python check.py --quick`; Lean module `NeuroConjectures/PCStrictSaddles.lean` (see FORMALIZATION.md) |
| [scs-global-stability](../results/scs-global-stability/) | `python check.py --quick`; other scripts: `barrier_check.py` (see the result's README) |
| [tree-committee-k3](../results/tree-committee-k3/) | `python check.py --quick`; other scripts: `sim_pipeline.py` (see the result's README) |
