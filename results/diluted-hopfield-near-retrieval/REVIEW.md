# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Independent Claude agent (Opus 5.5, high effort), not the author session | AI agent | PROOF.md, line by line; prior literature | Mathematically sound. One false sentence (Lean was claimed before the module existed), one gap (existence of the period-2 limit) and nine minor points. All fixed in PROOF.md. |
| 2026-11-30 | Lean CI | Machine check | lean/NeuroConjectures/MajorityDynamics.lean | Builds; no sorry, no extra axioms. |

## What the agent review found and how it was fixed

- The Lean sentence now points to FORMALIZATION.md, written after the
  module built.
- The even-time limit is justified: ties are the sign of (A + ½I)y, a
  symmetric threshold network, so Goles–Olivos gives period at most 2.
- The Bernstein step in Lemma 4 is spelled out (f(λ) is increasing; the
  bound on the denominator is explicit).
- The ball around i is renamed Ballₜ(i), so it no longer clashes with the
  minus set Bₜ.
- Which results need d → ∞ is stated in the notation.
- Corollary D now states the unconditional form: for every fixed ε < 1/2,
  Pr[min(q, 1−q) ≤ ε and Tₙ ≤ tₙ] → 0.
- The (1/2 − o(1)) claim at d = log n now says it needs η → 0 diagonally.
- Proposition E's remark now asks for the same ε and c at every d, and
  notes that isolated vertices alone give no uniform ε.
- A remark records how large the constants in Theorem A are.

## Novelty, from the review

Theorem A is credited as an extension of Zehmakan (2020), Theorems 3 and 9:
new in holding at every diverging degree and from every configuration, not
new in method. Corollary B is the useful reformulation. Theorem C,
Corollary D and Proposition E are elementary.
