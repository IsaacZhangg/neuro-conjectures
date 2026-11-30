# Claim

Target 36 of [docs/candidates.md](../../docs/candidates.md), from Beise,
arXiv:2603.27804, Theorem 3.1 and Section 5.

Unit vectors w₁, …, wₙ ∈ ℝᵈ, pairwise distinct;
f_β(x) = Σⱼ wⱼ exp(β⟨wⱼ, x⟩) / Σⱼ exp(β⟨wⱼ, x⟩). J ⊂ [n], |J| > 1,
P = conv{wⱼ : j ∈ J}. J and the index set of every facet of P are separated
(Beise's CIPS): for each v in the hull, max over the set of ⟨wⱼ, v⟩ exceeds
⟨w_k, v⟩ for every k outside it. b = mean of the vertices of P,
P_η = b + η(P − b), C = closed unit ℓ¹ ball of an orthonormal basis of the
orthogonal complement of span(P − P).

Question: are there 0 < η < 1 and β(ε) → ∞ such that, for all small ε > 0,
f_{β(ε)} has exactly one fixed point in P_η + εC?

Decision rule: a proof of the singleton statement settles it Yes; a
configuration meeting the hypotheses for which every admissible choice of η
and β(ε) fails settles it No. Several fixed points at one finite β do not
refute it.
