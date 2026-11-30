# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent Claude agent (Opus 5.5, high effort), not the drafting session | AI agent | PROOF.md Theorems A, B, C(i), C(ii), torus proposition; CLAIM.md, README.md, FORMALIZATION.md; CapEnergy.lean read (not built by the reviewer); check.py --quick rerun | No errors found; three fixable gaps and several overstatements, all fixed below |

This is an agent review, not a review by a person.

## Findings and fixes

- **Analyticity hypothesis (gap).** The draft's hypothesis "g is
  real-analytic" does not by itself make g * 1_A analytic. Fixed: Theorem C is
  stated for Gaussian scale mixtures with compact scale set, and PROOF.md
  Section 1 proves that g * f is entire for them.
- **Form of Lions' dichotomy (gap).** The draft used a fixed radius with
  |N_t| → 0; Lions' lemma gives an ε-dependent radius and |N_t| ≤ ε. Fixed:
  Theorem C(ii) now runs the argument with ε and lets ε → 0.
- **Canonical choices (gap).** R_0 must be chosen as a function of E_0 for the
  monotonicity of Θ, E_1 must lie in (0, e(α)), and the case η_2 > α/2 (empty
  interval) needed a sentence. Fixed in PROOF.md.
- **Goles remark.** Period at most 2 needs unique caps; now said. Not used.
- **Overstatements.** README now lists the hypotheses of Theorems A to C,
  credits Theorem B as close to known nonlocal symmetry results, and the
  review line matches this file. Positive definiteness of a sampled Gaussian
  needs distinct points; now said.
- **Lean.** The reviewer could not build the module. It was built in CI
  (lean workflow, axiom audit passed) before the merge.

Verdict of the review: Theorems A, B, C(i), C(ii) and the torus proposition
are sound after these fixes, and Status Partial is accurate.
