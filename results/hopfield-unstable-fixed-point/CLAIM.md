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

## Answer

Yes. Under Beise's hypotheses the circumcenter c of P lies in relint P
(Lemma 2 of [PROOF.md](PROOF.md)), and for every η with c ∈ relint P_η (all
η ∈ (η_c, 1)) and β(ε) = max(β₀, K log(1/ε)), f_{β(ε)} has exactly one fixed
point in P_η + εC for every small ε. Only the separation of J is needed for
"at most one"; facet separation is used only to place c inside P. For η with
c ∉ P_η there is no fixed point at large β.
