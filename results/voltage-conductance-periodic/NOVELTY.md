# Novelty audit: target 24, self-sustained oscillations in the voltage–conductance equation

Audit date: 2026-11-29. Done by an AI agent (Claude, Opus 5.5). Exa was
unavailable (connection failure); searches used Firecrawl web search, a clone
of the AIM catalogue repository (github.com/MColbrook/AIM, HEAD b2ec0fa,
Nov 7 2026) and a fetch of its open pull request #190 (head ac2eded).

## Verdict: a complete solution is already claimed (unreviewed)

The existence question in target 24 (AIM problem 354) has a full proposed
affirmative proof, submitted to the AIM catalogue on Nov 12, 2026 as pull
request #190 by Kaiwen Jin (AI-assisted). The AIM catalogue still lists 354 as
open because the pull request has no review yet. Proving existence again here
would repeat a claimed result, which the novelty rule for this repository
excludes. Work on target 24 stops at this audit.

## What is claimed and by whom

| Work | What it shows | Rigour | Scope |
| :-- | :-- | :-- | :-- |
| K. Jin, "Periodic probability densities for the full voltage–conductance equation", AIM PR #190, Nov 12 2026, 27 pp. (introduction, README and target comparison read) | Theorem 1.1: with v_E = 2, v_F = 1, y_L = 1 there are positive y_*, a_*, c, T and a nonnegative T-periodic mass-one distributional density with nonconstant firing rate, satisfying the AIM 354 traces, entropy and second-moment bounds | Analytic proof, extensive AI assistance, AI reader and referee passes only; no human review, no numerics, no formal proof | Existential parameters, chosen in a small-conductance-noise regime with mean above the firing threshold. No explicit parameter values, no stability |
| AIM catalogue, problem 354 page and audit 2026-11-03 (read) | Lists 354 as open; Nov 3 audit found no resolution | Literature review | Predates PR #190 |
| Fonte Sanchez, Mischler & Salort, arXiv:2607.22112 (from AIM audit) | Global weak existence for general connectivity | Proved | No periodic orbit |
| Carrillo & Roux 2025, MMMAS 35, §7.6 (from AIM page) | States periodic-solution existence as open | Survey | |
| Cáceres, Carrillo & Tao 2011, JCP 230 (from AIM page) | Oscillatory regimes seen numerically | Numerical | So numerical oscillations alone are not new |

Sibling AIM 353 (delayed NNLIF) was marked solved by AIM on Oct 2, 2026, also
with an AI-written proof under an AI-audit convention.

## What remains open

- Independent review of PR #190. This would be verification of a claimed
  result, which is not this repository's goal, so it is not pursued here.
- Explicit parameter values with a rigorous (for example computer-assisted)
  certificate of a periodic solution. PR #190 says it supplies none.
- Stability of the periodic solutions. PR #190 says it does not address it.
- Existence at prescribed or biologically typical parameters, rather than an
  existential choice in a small-noise regime.

These are genuine frontier pushes, but each needs a certified spectral or
bifurcation computation for a two-dimensional transport–diffusion equation with
a boundary reset, which is far heavier than the other open targets. They are
recorded here for a later attempt.
