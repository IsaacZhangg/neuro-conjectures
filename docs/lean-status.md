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

As of 2026-11-30 two results have a Lean formalization (FiveFac127 is open
convex, ✅; strict saddles of the predictive coding energy, 🟡); every other
result is ⬜.

## All-pattern capacity of dense associative memory, Gaussian patterns

No Lean formalization. Written proof with constants certified by interval
arithmetic in check.py (computer-assisted part).
[Result](../results/dense-am-capacity/)

## Proper sources always die in threshold-linear networks

No Lean formalization. Written proof; the numerical checks in check.py are
sanity checks that the proof does not depend on.
[Result](../results/ctln-proper-sources/)

## Strict saddles of the predictive coding energy

🟡 Partially Lean-verified. Module
[PCStrictSaddles](../lean/NeuroConjectures/PCStrictSaddles.lean) proves the
counterexample (PROOF.md, Theorem 3): the equilibrated energy of a 1-1-1
network, derived in Lean as the minimum of the predictive coding energy over
the hidden activities, has a critical point with all second partial
derivatives zero that is neither a local minimum nor a local maximum. The
positive theorems (Theorems 2 and 4, Proposition 5, Corollary 6) are not
formalized. Scope and differences in
[FORMALIZATION.md](../results/pc-strict-saddles/FORMALIZATION.md).
[Result](../results/pc-strict-saddles/)

## SCS random network global stability

No Lean formalization. Written proofs of the g < 1/√2 bound and the
diagonal-weight barrier, with numerical spot checks that the proofs do not
depend on. [Result](../results/scs-global-stability/)

## Rigorous Hopfield energy-barrier bound

No Lean formalization. Written proofs with constants certified by exact
rational arithmetic, cross-checked with Arb (computer-assisted part).
[Result](../results/hopfield-rigorous-bound/)

## Tree committee machine capacity, K = 3

No Lean formalization. Written proof with Arb-certified constants
(computer-assisted part). [Result](../results/tree-committee-k3/)

## FiveFac127 is open convex

✅ Fully Lean-verified. Module
[FiveFac127](../lean/NeuroConjectures/FiveFac127.lean) proves that six
explicit subsets of `Fin 3 → ℝ`, each open and convex, have code exactly
FiveFac127, which decides the question of CLAIM.md. The extra result that no
realization exists in ℝ² is a written proof only. Scope and differences in
[FORMALIZATION.md](../results/fivefac127-convex/FORMALIZATION.md).
[Result](../results/fivefac127-convex/)

## Neuropeptide links and C. elegans signal propagation

Empirical claim; not a Lean target. [Result](../results/celegans-neuropeptides/)

## Hopfield network storage capacity (replication)

Model claim checked by simulation; not a Lean target.
[Result](../results/hopfield-capacity/)
