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

As of 2026-11-30 three results have a Lean formalization: proper sources in
threshold-linear networks (✅), strict saddles of the predictive coding
energy (🟡) and the cap process (🟡). Every other result is ⬜.

## All-pattern capacity of dense associative memory, Gaussian patterns

No Lean formalization. Written proof with constants certified by interval
arithmetic in check.py (computer-assisted part).
[Result](../results/dense-am-capacity/)

## Proper sources always die in threshold-linear networks

✅ Lean proves the full claim: in every CTLN with legal parameters, the
activity of a proper source tends to zero from every nonnegative initial
condition (`NeuroConjectures.CTLNProperSources.ctln_proper_source_dies`, in
[CTLNProperSources.lean](../lean/NeuroConjectures/CTLNProperSources.lean)),
and the general threshold-linear theorem behind it. Solutions are assumed
given (existence is standard, not formalized), and the decay rates stay in
the written proof. Details in
[FORMALIZATION.md](../results/ctln-proper-sources/FORMALIZATION.md).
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

## Total Hurwitzness does not force global exponential stability

No Lean formalization. Written proof with a computer-assisted step: exact
rational checks and an Arb ball-arithmetic certificate in check.py, which the
proof depends on.
[Result](../results/total-hurwitz-ges/)

## Tree committee machine capacity, K = 3

No Lean formalization. Written proof with Arb-certified constants
(computer-assisted part). [Result](../results/tree-committee-k3/)

## Gluing fixed points around directional cycles

Work in progress. No Lean formalization yet.
[Result](../results/ctln-directional-cycles/)

## Cap process convergence in two or more dimensions

🟡 Partially Lean-verified. Module
[CapEnergy](../lean/NeuroConjectures/CapEnergy.lean) proves Theorem A in its
finite form: for the cap process on finitely many neurons with a symmetric
positive definite weight matrix, the energy increases strictly at every step
that changes the set, so every periodic orbit is a fixed point
(`NeuroConjectures.CapEnergy.cap_orbit_periodic_is_fixed`). The continuum
theorems (no cycles on R^d, fixed points are balls, convergence near a ball)
and the torus proposition stay in the written proof. Details in
[FORMALIZATION.md](../results/cap-process-convergence/FORMALIZATION.md).
[Result](../results/cap-process-convergence/)

## Neuropeptide links and C. elegans signal propagation

Empirical claim; not a Lean target. [Result](../results/celegans-neuropeptides/)

## Hopfield network storage capacity (replication)

Model claim checked by simulation; not a Lean target.
[Result](../results/hopfield-capacity/)
