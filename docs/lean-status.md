# Lean verification status

[Home](../README.md) · [Catalogue](../CONTENTS.md) · [How results are checked](verification.md) · [Lean project](../lean/README.md)

What each result's Lean code proves, if it has any. The mark in the README
table follows from this page: ✅ only when Lean proves the full claim, 🟢 or 🟡
when it proves part of it (🟢 when the rest rests on a computer-assisted
proof), ⬜ otherwise. A ✅, 🟢 or 🟡 needs a `FORMALIZATION.md` in the result
folder that names the Lean modules under [lean/](../lean/), says what they
prove, what they assume and where they differ from the source's statement.
`scripts/check_catalogue.py` checks that the file exists and links Lean files
that are present, and the Lean workflow builds them and audits their axioms.

As of 2026-11-29 no result has a Lean formalization, so every result is ⬜.

## All-pattern capacity of dense associative memory, Gaussian patterns

No Lean formalization. Written proof with constants certified by interval
arithmetic in check.py (computer-assisted part).
[Result](../results/dense-am-capacity/)

## Proper sources always die in threshold-linear networks

No Lean formalization. Written proof; the numerical checks in check.py are
sanity checks that the proof does not depend on.
[Result](../results/ctln-proper-sources/)

## SCS random network global stability

No Lean formalization. Written proofs of the g < 1/√2 bound and the
diagonal-weight barrier, with numerical spot checks that the proofs do not
depend on. [Result](../results/scs-global-stability/)

## Rigorous Hopfield energy-barrier bound

No Lean formalization. Written proofs with constants certified by exact
rational arithmetic, cross-checked with Arb (computer-assisted part).
[Result](../results/hopfield-rigorous-bound/)

## Total Hurwitzness does not force global exponential stability

No Lean formalization. Written proof with a computer-assisted step: exact
rational checks and an Arb ball-arithmetic certificate in check.py, which the
proof depends on.
[Result](../results/total-hurwitz-ges/)

## Tree committee machine capacity, K = 3

No Lean formalization. Written proof with Arb-certified constants
(computer-assisted part). [Result](../results/tree-committee-k3/)

## Neuropeptide links and C. elegans signal propagation

Empirical claim; not a Lean target. [Result](../results/celegans-neuropeptides/)

## Hopfield network storage capacity (replication)

Model claim checked by simulation; not a Lean target.
[Result](../results/hopfield-capacity/)
