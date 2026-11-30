# Novelty check

Checked 2026-11-30, before any other work on target 102. Tools: Exa web
search (three queries), the Firecrawl research paper index (one query,
papers from 2021 on), and full text of arXiv:1912.00963v3 read through Exa.
arXiv's own server refused direct downloads from this session.

## Exact statement (target 102)

Gambacini, Jeffs, Macdonald and Shiu, "Non-monotonicity of closed convexity
in neural codes", Vietnam J. Math. 50 (2022) 359-373
(doi:10.1007/s10013-021-00521-8, arXiv:1912.00963), Conjecture 3.13:
"Every locally good code on at most 7 neurons is open convex or closed
convex." Their Theorem 3.11 gives an 8-neuron locally good code that is
neither; it glues a 5-neuron code that is not open convex (C4 of Goldrup and
Phillipson) to a 5-neuron code that is not closed convex (C10), sharing two
neurons.

## What is known

- n <= 4: every locally good code is open convex (Curto et al. 2017).
- n = 5: open convexity is settled (Goldrup and Phillipson 2020; Ruys de
  Perez, Matusevich and Shiu, "Wheels", Prop. 6.11). The paper itself says the
  only 5-neuron codes left for Conjecture 3.13 are those whose complex is the
  complex of C4. C4 itself is closed convex (Cruz et al. 2019).
- Codes that are neither open nor closed convex: the 8-neuron codes of
  Theorem 3.11 and Remark 3.12; Gambacini and Macdonald's 2019 REU report
  (an 8-neuron code, Theorem 6.4, built the same way); Jeffs and Novik's
  examples (at least 8 neurons, per the paper); Jeffs, Lienkaemper and Youngs,
  "Order-forcing in neural codes", DCG 2025 (codes R and T, with 14 and 14
  neurons). None has at most 7 neurons.
- Later citing work found: Jeffs 2021 (embedding dimension vectors,
  arXiv:2111.01010), Ruys de Perez-Matusevich-Shiu (six-neuron open
  convexity), Ahmed et al. 2025 (four maximal codewords), Jeffs-Trang 2025
  (covering relations in P_Code), Bukh-Jeffs 2022 (planar decidability).
  Added after the agent review: Chan, Johnston, Lent, Ruys de Perez and Shiu,
  SIAM J. Discrete Math. 37 (2023), whose examples that are neither open nor
  closed convex have 8 neurons. None
  addresses Conjecture 3.13 or gives a code on at most 7 neurons that is
  neither open nor closed convex.

## Verdict

Open as of 2026-11-30. A proof of the disjunction for all codes on at most
7 neurons, or one locally good code on at most 7 neurons that is neither open
nor closed convex, would be new. A partial result (the conjecture for a
stated class, or a counterexample) would also be new as far as found.
