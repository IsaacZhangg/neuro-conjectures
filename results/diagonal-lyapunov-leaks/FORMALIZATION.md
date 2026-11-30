# Lean scope for diagonal Lyapunov stability with unequal leaks

**Status: partial (🟡).** Lean proves the pointwise and algebraic facts the
proof rests on. The calculus and ODE steps (that V is C¹ with the stated
partial derivatives, the chain rule along solutions, Lyapunov stability and
LaSalle's invariance principle) are in the written proof only.

## Module

[DiagonalLyapunovLeaks](../../lean/NeuroConjectures/DiagonalLyapunovLeaks.lean),
namespace `NeuroConjectures.DiagonalLyapunovLeaks`.

| Lean name | PROOF.md |
| :-- | :-- |
| `clip_cases`, `clip_lip` | clip is nondecreasing and 1-Lipschitz, (clip a − clip b)² ≤ (clip a − clip b)(a − b) |
| `vel_mul_nonneg` | Lemma 1: y ∈ [0, 1] ⇒ v(g − v) ≥ 0, with v = clip(y + g) − y |
| `gap_ge_half_sq`, `gap_nonneg` | Lemma 2, one coordinate: g v − v²/2 ≥ v²/2 ≥ 0 |
| `gap_max` | the gap term is the maximum over z ∈ [0, 1] of g(z − y) − (z − y)²/2 |
| `lyap_derivative_le`, `lyap_derivative_nonpos` | Lemma 3, algebraic part: Σ pᵢ(vᵢ(Av)ᵢ − dᵢvᵢ(gᵢ − vᵢ)) ≤ Σ pᵢvᵢ(Av)ᵢ ≤ 0 |
| `equilibrium_unique` | uniqueness of the equilibrium under the LDS condition |

## Differences from the source

- Vectors are functions `Fin n → ℝ` and matrices are `Fin n → Fin n → ℝ`
  with the product written as a sum; the LDS hypothesis is stated as the
  quadratic form Σᵢ pᵢwᵢ((Ww)ᵢ − dᵢwᵢ) being negative (for uniqueness) or
  nonpositive (for the derivative bound) rather than as a matrix inequality.
  These are the same condition.
- `lyap_derivative_le` bounds the expression that PROOF.md (Lemma 3) shows is
  dV/dt; the identification of that expression with dV/dt is not formalized.
- Existence of an equilibrium (Brouwer), Lyapunov stability and convergence of
  every solution in X are not formalized.
