# <Short name of the claim>

<One sentence stating the claim in plain words.>

Status: Open
Kind: <Theorem | Model claim | Empirical claim> <(replication) if it retests an established result>
Verification: ⬜ No Lean verification.

## Result

<What the check found, with the key numbers. Leave empty until the full run.>

## Files

- [CLAIM.md](CLAIM.md): exact statement and decision rule.
- [SOURCES.md](SOURCES.md): primary source and later work.
- [METHODS.md](METHODS.md): model or data, analysis plan, robustness checks.
- [check.py](check.py): entry point. `python check.py` / `python check.py --quick`.
- check-output.json: recorded full run (added after the run).
- [REVIEW.md](REVIEW.md): review record.
- [NOVELTY.md](NOVELTY.md): search for earlier work, and the verdict.
- FORMALIZATION.md: Lean scope, only if the result has Lean code (template in
  this folder; see lean/README.md).

## Scope and limits

<What this does not show. Species, area, dataset, model, sizes, definitions.>
