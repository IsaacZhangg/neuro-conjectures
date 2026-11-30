# Lean scope for gluing fixed points around directional cycles

**Status: partial for the statement in CLAIM.md.** Lean checks the algebraic
core of PROOF.md for three components: the pair inequality of Lemma 2 and
Theorem 2's final step for N = 3 (the cycle system has exactly one solution,
and it is positive). The reduction to the components (Lemma 1), the link from
directionality to the hypotheses (H_i), and the general cyclic lemma
(Lemma 3, any N ≥ 3) stay in the written proof. So the mark is 🟡.

## Modules

- [CTLNDirectionalCycles](../../lean/NeuroConjectures/CTLNDirectionalCycles.lean)

## Main theorems

- `NeuroConjectures.CTLNDirectionalCycles.pair_ineq_one`: Lemma 2, part 1.
  If 1 − sα > 0 with s > 0, then α < 1/s.
- `NeuroConjectures.CTLNDirectionalCycles.pair_ineq`: Lemma 2, part 2. Take
  the 2 × 2 pair system with α > 0, γ > 0 and α < r_i, and assume its
  determinant and r_j − γ are nonzero (nondegeneracy). If its solution is not
  positive, then r_j < γ.
- `NeuroConjectures.CTLNDirectionalCycles.cycle3_exists` and `cycle3_unique`:
  for real numbers with 0 < α_i < r_i < γ_i (i = 1, 2, 3), the system
  r₁u₁ + γ₂u₂ + α₃u₃ = 1, α₁u₁ + r₂u₂ + γ₃u₃ = 1, γ₁u₁ + α₂u₂ + r₃u₃ = 1 has
  a positive solution, and every solution equals it.

The three-component proof is explicit. The Cramer numerators are sums of two
positive products, for example (r₂ − γ₂)(r₃ − γ₃) + (r₂ − α₂)(γ₃ − α₃), and
the determinant is a positive combination of them. PROOF.md's Lemma 3 covers
every N ≥ 3 by a different argument (invariant triangles), which is not
formalized.

## Differences from the source

- The Lean statements are about real numbers, not about graphs. The CTLN
  quantities enter through Lemma 1: r_i = 1/s_i, α_i = 1 + δ − (ε + δ)φ_i
  and γ_i = 1 + δ − (ε + δ)β_i (PROOF.md, "The cycle matrix"). For three
  components the cycle matrix has no other entries, so `cycle3_exists` is
  Theorem 2 for N = 3 once Lemma 1 and Lemma 2 are granted.
- Only α_i > 0 is assumed. In the CTLN, α_i ≥ 1 − ε > 0.

## What stays outside Lean

- Lemma 1 (reduction to the components) and the facts (FP) and (ND) about
  nondegenerate CTLNs.
- The step from directionality to (H_i), which uses the graphical domination
  theorem of Curto, Geneson and Morrison.
- Lemma 3 and Theorem 2 for N ≥ 4.
- The numerical checks in check.py and the exhaustive search in search/.

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
