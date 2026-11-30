# Novelty check: cross-entropy actor with an exact critic (target 29)

Checked 2026-11-30, before the main work. Searches: Firecrawl web and
research search (Exa was unavailable), and the Semantic Scholar citation
graph of Laroche & Tachet des Combes (arXiv:2202.07496, AISTATS 2022).

## The open question

Laroche & Tachet des Combes define the cross-entropy update U_CE (their
Eq. 10 and the per-coordinate form after it): θ(s, a) ← θ(s, a) +
η d(s) (1{a = a_q(s)} − π_θ(a|s)), where a_q(s) maximizes the current q.
Their Proposition 1 shows that one U_CE step can lower the value. In §3.1
they write: "We conjecture its convergence and global optimality to be true,
but they remain an open problem." They then prove convergence to global
optimality (Theorem 3) only for the modified update U_MCE, which penalizes
every non-greedy action by the same amount, from any θ₀ when the optimal
policy is unique and Σₜ ηₜ dₜ(s) = ∞.

## Later work

Semantic Scholar lists three citing papers (checked 2026-11-30):

- Su, Chen, Hsieh & Liu, Coordinate ascent for off-policy RL with global
  convergence guarantees (arXiv:2212.05237): cites the paper for the
  cross-entropy idea only; analyses its own coordinate-ascent method.
- Nikishin et al., The primacy bias in deep RL (ICML 2022): no analysis of
  U_CE.
- Yang, Li & Wang, Selective amnesia: observation unlearning in RL (AAMAS
  2026, doi:10.65109/SOOJ3168): unlearning, no convergence analysis of U_CE.

Web and research searches for convergence or counterexamples of the
unmodified cross-entropy update with an exact critic found nothing else.
GreedyAC (Neumann et al., ICLR 2023) uses a conditional cross-entropy method
with sampled top actions, a different update.

## One observation that is not new work

With two actions per state U_CE and U_MCE are the same update (the single
non-greedy action loses η d(s) π(b|s) = η d(s)(1 − π(g|s)) in both), so
Theorem 3 already covers |A| = 2. Any counterexample needs at least three
actions at some state.

## Verdict

Open as far as we found (confidence high). Work here aims at a proof for all
finite MDPs or a counterexample with at least three actions.
