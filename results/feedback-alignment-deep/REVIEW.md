# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent Claude agent (Opus 5.5, high effort), not the drafting session | AI agent | PROOF.md Lemmas 1 to 7, Proposition 0, Theorems A and B; CLAIM.md, METHODS.md, NOVELTY.md; check.py and check-output.json, with its own reruns of the frozen-readout runs on eight more seeds; FeedbackAlignment.lean read (not built by the reviewer) | No error that breaks Theorem A or B; status should be Partial; the first numerical check of Theorem B did not reproduce on other seeds; several gaps, all fixed below |

This is an agent review, not a review by a person.

The reviewer re-derived every lemma, the constants of Lemma 4, the
conditioning in Lemmas 3 and 5, both width exponents, the bootstrap, the
Duhamel bound and Proposition 0, and found them correct.

## Findings and fixes

- **Status (overstatement).** "Proved" would overstate the result: Theorem A
  covers only the NTK parametrization with a trained readout, and works
  because the readout alone does random-features regression; in the
  fixed-readout regime of the backpropagation result the proof cites, FA
  makes no progress up to times of order m^(1/8). Fixed: status is Partial,
  and CLAIM.md states the proved statement and what is not covered.
- **Theorem B numerics did not reproduce (error in check.py).** On eight
  other seeds the frozen-readout loss ratio at width 4096 ranged from 0.85
  to 1.84 and at width 512 reached 262, so the old test "loss change falls
  with width" passed only for the recorded seed, and "ratio above 0.8"
  passed for growing losses. Fixed: check.py now runs four seeds per width,
  records ‖H‖ along the frozen run itself, and tests, run by run, the bound
  that the proof (and Lean) gives, |log ℓ(T)/ℓ(0)| ≤ 2 T max‖H‖, and tests
  medians against width. It records divergence at small width instead of
  passing it.
- **Kernel-flow check did not involve FA (error in check.py).** Readout-only
  training from the same initialization was as close to the NNGP kernel flow
  as FA, so that check measured only the concentration of G(0). Fixed:
  check.py now compares FA with readout-only training from the same
  initialization, which isolates the hidden-layer FA terms, and checks that
  this distance falls with width while backpropagation stays far.
- **Lean lemmas assume a smooth trajectory (overstatement).** The Lean
  statements need a derivative at every t ≥ 0, while the FA trajectory is
  only absolutely continuous. Fixed in wording: FORMALIZATION.md and the
  module say the Lean lemmas check the inequality chain for smooth
  trajectories and do not apply to the non-smooth flow as stated; "the
  deterministic core" is now "deterministic steps".
- **Depth dependence hidden (overstatement).** "For any depth, at polynomial
  width" hid the C^L factor and the decay of λ with depth. Fixed in PROOF.md
  and CLAIM.md.
- **Theorem A part 3 (gap).** ‖E(t)‖ ≤ ε_m was asserted without the
  term-by-term comparison, and ε_m ≤ λ/4 needs a larger constant than the
  one written. Fixed: PROOF.md section 6 now gives the comparison and says
  where C is enlarged.
- **Existence (gap).** Theorem A said "every FA trajectory exists" although
  solutions are not unique, and Theorem B did not argue existence on [0, T].
  Fixed: both now speak of maximal trajectories, and section 7 has the
  continuation argument.
- **Backpropagation contrast (overstatement).** The frozen-readout
  backpropagation results are cited under different hypotheses (gradient
  descent, other scaling, data separation; smooth activations). Fixed:
  labelled as a cited contrast in PROOF.md section 2.
- **Minor.** Theorem B now states the two-sided bound
  ‖e(t) − e(0)‖ ≤ (γ/2)‖e(0)‖; Remark 2's "order one" difference is marked
  heuristic; Remark 4 now names Lemma 3 (3) as well; the Lean flip lemma is
  now `no_flip` (|Δh| < |h(0)| keeps the sign and keeps h nonzero), which is
  the form Lemma 5 uses; the Lean docstring constant is 3λ/4 for G.
- **Not changed.** check.py runs gradient descent with small steps, not
  gradient flow; this is stated in its docstring and METHODS.md. One data
  set is used.
