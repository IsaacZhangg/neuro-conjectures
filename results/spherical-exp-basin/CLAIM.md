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

**Statement proved here.** None yet. Work in progress.

## Where it comes from

C. Lucibello and M. Mézard, Phys. Rev. Lett. 132 (2024) 077301,
arXiv:2304.14964, §IV and Appendix C.3.
