# Claim

## Statement tested

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 33.)
Fix α, λ > 0. Draw P = ⌊exp(αN)⌋ independent uniform patterns ξ^μ on the
radius-√N sphere. Use the unprojected unit gradient step
T(x) = Σ_μ ξ^μ exp(λ⟨x,ξ^μ⟩) / Σ_μ exp(λ⟨x,ξ^μ⟩). Given ξ¹, draw v uniformly
from the radius-√N sphere in (ξ¹)⊥, independently of the other patterns,
and set x₀ = uξ¹ + √(1−u²)v. Put b = √(1−exp(−2α)) and
φ = max_{|s|≤b} {s + [α + ½log(1−s²)]/λ}. In the retrieval regime φ < 1,
fix −1 < u < 1, u ≠ φ, and let D_N = limsup_{t→∞} ‖Tᵗ(x₀) − ξ¹‖/√N.
Is lim_{η↓0} liminf_N Pr[D_N < η] = lim_{η↓0} limsup_N Pr[D_N < η] = 𝟙{u > φ}?

**Statement proved here.** Partial: one side everywhere, both sides on part
of the retrieval regime. With λ_c = b e^{2α} (the condensation point, where
φ reaches b):

- **Theorem A (success side, every λ with φ < 1).** If φ < u < 1, then whp
  every iterate Tᵗ(x₀), t ≥ 1, lies within 2√N e^{−cN} of ξ¹. So
  Pr[D_N < η] → 1 for every η > 0.
- **Theorem B (failure side, part of the regime).** If u < φ and either
  λ < min(1, λ_c), or 1 ≤ λ < λ_c and 1 + log λ < 2α, then there is η₀ > 0
  with Pr[D_N ≥ η₀] → 1 (η₀ = ½ in the first case).

So the answer is yes, the limit is 𝟙{u > φ}, for every (α, λ) in
R_B = {λ < min(1, λ_c)} ∪ {1 ≤ λ < λ_c, 1 + log λ < 2α} with φ < 1. Since
λ_c < 1 exactly when α < ½ log((1 + √5)/2) ≈ 0.2406, this includes the
whole non-condensed retrieval regime for such α. Open: u < φ in the
condensed regime λ ≥ λ_c (where φ = b), and in the window 1 ≤ λ < λ_c with
1 + log λ ≥ 2α. "Whp" means with probability tending to 1 as N → ∞; the
probability is over the patterns and v. Proofs in [PROOF.md](PROOF.md).

## Where it comes from

C. Lucibello and M. Mézard, Phys. Rev. Lett. 132 (2024) 077301,
arXiv:2304.14964, §IV and Appendix C.3.
