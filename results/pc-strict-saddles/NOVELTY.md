# Novelty check: strict saddles of the equilibrated predictive coding energy

Checked 2026-11-29, before any proof work.

## The target

Innocenti, Achour, Singh & Buckley, "Only strict saddles in the energy landscape
of predictive coding networks?", NeurIPS 2024 (arXiv:2408.11979; updated
version in J. Stat. Mech. 2025, 074002, doi:10.1088/1742-5468/ade2eb).
For deep linear networks the equilibrated energy is (their Theorem 1, Eq. 5)

F*(θ) = (1/2N) Σ_i (y_i − W_{L:1} x_i)ᵀ S⁻¹ (y_i − W_{L:1} x_i),
S = I + Σ_{ℓ=2}^{L} W_{L:ℓ} W_{L:ℓ}ᵀ.

They prove the origin (Theorem 2) and the zero-rank critical points with
W_L = 0 and W_{L−1:1} = 0 (Theorem 3) are strict saddles, and write: "Based on
these results, we conjecture that all the saddles of the equilibrated energy
are strict." Higher-rank saddles are supported only by experiments (their
Figure 6).

## What is known

- The two theorems above (origin, zero-rank saddles with W_L = 0). Nothing
  else about the critical points of F* is proved in the source.
- The source's Appendix A.3.3 asserts that W_L = 0 is a necessary condition
  for a critical point, for all data. That is not true in general (it fails
  for realizable data, including the global minima of its own A.3.7). Lemma 1
  and Theorem 2(a) in PROOF.md give the correct version, under Σ_res ≻ 0.
  (Added 2026-11-30, from the agent review.)
- The MSE loss of deep linear networks has non-strict saddles (Kawaguchi 2016;
  Achour, Malgouyres & Gerchinovitz 2021). That is the contrast the conjecture
  is about; it says nothing about F*.

## What I searched

- Exa web search for proofs, counterexamples or follow-ups of the conjecture,
  and for papers classifying critical points of the PC energy (2025 to 2026).
- Citation graph (papers citing arXiv:2408.11979) and paper-index search for
  "predictive coding equilibrated energy saddle Hessian strict".
- The same group's follow-ups: Innocenti et al. 2025 (μPC, arXiv:2505.13124),
  Innocenti's 2025 thesis (arXiv:2510.23323), Innocenti, Achour & Bogacz 2026
  (arXiv:2602.07697). None proves or refutes the conjecture; the thesis
  repeats that strictness was shown only for the saddles studied.
- Other citing work (ePC arXiv:2505.20137, Ishikawa et al. arXiv:2411.02001,
  surveys) does not study the saddle classification.

## Verdict

Open as of 2026-11-29. Any classification of the higher-rank critical points
of F*, a proof of the conjecture for a class of deep linear networks, or an
explicit non-strict saddle would be new.
