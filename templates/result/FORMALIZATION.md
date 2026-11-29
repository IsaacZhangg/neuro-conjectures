# Lean scope for <short name of the claim>

**Status: <complete | partial> for <the statement in CLAIM.md>.**
<One paragraph: what Lean proves, in the source's terms, and the mark this
earns (✅ full claim, 🟢 part of it with the rest computer-assisted, 🟡 part
of it).>

## Modules

- [<Module name>](../../lean/NeuroConjectures/<Module>.lean): <what it
  defines or proves>.

## Main theorem

`NeuroConjectures.<Namespace>.<theorem_name>`: <the statement in words>.

## Differences from the source

- <Every place the Lean statement differs from the source: definitions,
  parameter ranges, extra hypotheses. "None" only if there are none.>

## What stays outside Lean

- <Steps that remain in the written proof or rely on a computer-assisted
  check, with links.>

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
