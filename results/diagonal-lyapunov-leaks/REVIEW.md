# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
|---|---|---|---|---|
| 2026-11-30 | Independent Claude agent (Opus 5.5, high effort) | AI agent | PROOF.md by hand, the Lean file's statements, its own fresh numerical tests, novelty | Proof correct; one overclaim fixed; novelty check of projection-network papers still open |

This is an independent agent review. No person has checked this result yet.

## Points raised

1. **Overclaim, fixed.** PROOF.md said Conjecture 1 of Betteti et al.
   holds. Their conjecture covers every activation meeting their
   Assumption 3; this proof covers clip₀¹ only. PROOF.md and the
   catalogue title now name Retnaraj et al.'s Conjecture 1 and say the
   general form is not covered.
2. **Scope of "global".** Both sources state the result on X, so the claim
   matches. Lyapunov stability in all of ℝⁿ, when x* lies on the boundary
   of X, is not proved. Remark still to add.
3. **Presentation.** Lemma 3's identity holds everywhere, its sign only on
   X; Remark 2 extends only to boxes and clip-type activations. Still to
   reword.
4. **Lean.** Statements match PROOF.md. `gap_max` proves only the upper
   bound; y and g are free scalars, not tied to Dx and Ax + u.
5. **Tests.** The reviewer's own tests (fresh environment) found formula (1)
   matching finite differences and V never increasing, in four families
   of networks. Some stiff families had not converged by the time horizon,
   with V still falling. Tests that break a hypothesis (non-LDS networks,
   full P, P = I) do make V rise, so the checks can fail.
6. **Novelty risk.** The network is a general projection neural network
   (Xia and Wang, IEEE TNN 15(2), 2004; Hu and Wang, IEEE TNN 18(6), 2007)
   with N = D and W = I. Follow-up (2026-11-30): Hu and Wang 2007 cover
   W = I only when N + αM is symmetric (their Lemma 5) or by quadratic
   Lyapunov functions (Theorems 1 and 2); their LDS result (Theorem 3)
   is for W = N⁻¹, which equalizes the leaks. A numerical test found no
   quadratic or Lur'e–Postnikov certificate for 13 of 40 random
   two-neuron LDS networks. Still to check: whether Xia and Wang 2004's
   projection network (2) and Theorems 3–4 allow a non-scalar diagonal
   time scale.
