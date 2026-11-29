# Instructions for coding agents

These rules apply to any AI agent working in this repository.

- Read DESIGN.md and docs/verification.md before starting, and docs/setup.md
  for the checks to run.
- Claim a target in an issue before working on it, and check the catalogue and
  open issues for the same claim under another name.
- Never change a claim's wording, quantities or conditions to make it pass.
  If the original claim is vague, write the precise version in CLAIM.md and say
  that it is your reading.
- For empirical claims, commit METHODS.md and the decision rule before any code
  reads the data. Do not tune the analysis after seeing results without
  recording it under "Deviations from plan".
- Record what you could not check. "Not verified" is an acceptable line;
  an unsupported "verified" is not.
- Do not commit raw data, credentials, or anything that could identify a person.
- An agent review is labelled as such in REVIEW.md and cannot by itself earn ★ (outside confirmation).
- Verification marks (✅, 🟢, 🟡, ⬜, ★) are defined in README.md. Give ✅, 🟢
  or 🟡 only for Lean files that build: modules in the shared project under
  `lean/NeuroConjectures/`, linked from the result's `FORMALIZATION.md` (older
  results may keep them in the result's own `lean/` folder). Give ★ only for
  an outside review recorded in REVIEW.md on a line starting
  `Outside review:`. `scripts/check_catalogue.py` checks this.
- Before publishing, whether you push to main or open a pull request: run
  every touched check in quick mode (`scripts/quick_checks.sh` runs them the
  way CI does, one uv environment per result built from its own
  requirements.txt), `python scripts/check_catalogue.py`,
  `python scripts/check_markdown.py` and `python -m unittest discover -s tests`,
  and update README.md, CONTENTS.md, docs/lean-status.md and HISTORY.md
  together.

## Publishing a result

- A new result goes in the README Results table with an importance rank (see
  DESIGN.md, "Ranking"), or in the Replications table if it retests an
  established claim. Add its row to CONTENTS.md with the same rank, its status
  and exact scope, its section to docs/lean-status.md, and a dated entry at the
  top of HISTORY.md.
- If a later search finds that someone else settled the claim first, do not
  delete the result. Credit the earlier work in NOVELTY.md and the result's
  README, move the result from the ranked table to the README's unranked
  "Earlier resolutions" table, and record the change in HISTORY.md (see
  DESIGN.md, "Prior resolutions").
- Keep the target numbers in docs/candidates.md. When a target becomes a
  result, leave its entry and add a line pointing to the result folder. After
  adding a target, run `python scripts/build_candidate_index.py`.

## Lean

- Formalizations go in the shared Lake project in `lean/` (see
  lean/README.md). Import each new module from `lean/NeuroConjectures.lean` so
  the build and the axiom audit cover it.
- No `sorry`, `native_decide` or new `axiom`. `lean/ProofAudit.lean` fails the
  build if any project declaration depends on an axiom other than `propext`,
  `Classical.choice` and `Quot.sound`.
- State the theorem in the source's own terms, and write down every place the
  Lean statement differs from it in FORMALIZATION.md. A Lean proof of a
  weaker or different statement earns 🟡 at most, never ✅.
- Do not change the Lean or Mathlib version in one result's work; change it
  for the whole project in its own commit and rebuild everything.
