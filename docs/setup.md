# New contributor setup

[Home](../README.md) · [How results are checked](verification.md) · [Lean project](../lean/README.md)

Start here for a first working run of the repository checks. You do not need
Lean, a GitHub account or API keys for them. Each result's own check has its
own pinned requirements, described in [verification.md](verification.md).

## Install

You need Git, Python 3.12 or newer and [uv](https://docs.astral.sh/uv/).
On Ubuntu 24.04:

```sh
sudo apt-get update
sudo apt-get install --no-install-recommends -y git python3
curl -LsSf https://astral.sh/uv/install.sh | sh
git clone https://github.com/IsaacZhangg/neuro-conjectures.git
cd neuro-conjectures
```

Use `uv venv` for any Python environment you make here, not the system
Python. The repository checks below need only the standard library.

## Run the repository checks

From the repository root:

```sh
python3 -m unittest discover -s tests &&
python3 scripts/check_catalogue.py &&
python3 scripts/check_markdown.py
```

Each command must exit with status 0. The first runs the tests of the checks
themselves. `check_catalogue.py` checks that the README table, CONTENTS.md,
docs/lean-status.md and the result folders agree, that the ranks and
verification marks are valid, and that the target numbers in
docs/candidates.md run without gaps and match its index. `check_markdown.py`
checks every Markdown file for broken links, anchors and tables.

After adding or renaming a target in docs/candidates.md, rebuild its index:

```sh
python3 scripts/build_candidate_index.py
```

## Run every result's check in quick mode

```sh
scripts/quick_checks.sh
```

This builds one uv environment per result from that result's
`requirements.txt` (results pin different versions) and runs
`check.py --quick` in each. It takes a few minutes the first time. Quick mode
is a smoke test that the code runs; only the full run sets a status.

## Lean

Lean is needed only to build or add a formalization. See
[lean/README.md](../lean/README.md); the full build downloads the Mathlib
cache (several GB).

## What CI runs

`.github/workflows/checks.yml` runs the quick checks, the tests and the
Markdown check on every push, and the catalogue check on `main` and pull
requests. `.github/workflows/lean.yml` builds the Lean project and runs the
axiom audit whenever anything under `lean/` changes.
