# Novelty audit

Audit date: 2026-11-30, before the proof, the checks and the write-up. Done by
an AI agent (Firecrawl web, paper and citation search; Exa was unavailable).
The idea for the construction below was sketched in the minutes before this
file was committed; nothing had been written or run for it.

## Verdict: open

No proof or disproof of the target was found, and no rigorous superlinear
lower bound for single-flip local search on the complete graph with smoothed
weights at bounded density φ = O(1).

## Target

Angel, Bubeck, Peres and Wei, "Local max-cut in smoothed polynomial time",
STOC 2017, arXiv:1610.04807 (read). Model, verbatim: "assume the edge weights
X = (X_e) are independent random variables with |X| ≤ 1 and density bounded
above by φ." Conjecture 1.7, verbatim: "With high probability any
implementation of FLIP terminates in at most n(φ log n)^c steps where c > 0 is
a universal constant." The weights need not be identically distributed
("one should think of X_e as the original edge weight w(e) plus some
independent small noise"). Target 35 in docs/candidates.md.

## What is known

| Work | What it shows | Bearing |
| :-- | :-- | :-- |
| Angel, Bubeck, Peres, Wei, arXiv:1610.04807 (read) | On K_n, whp every FLIP run ends in O(φ⁵ n^{15+η}) steps | States the conjecture |
| Bibak, Carlson, Chandrasekaran, arXiv:1807.05665, ACM TALG 2021 (abstract and citing text) | O(φ n^{7.83}) on K_n | Best known upper bound; no lower bound |
| Chen, Guo, Vlatakis-Gkaragkounis, Yannakakis, Zhang, arXiv:1911.10381 (abstract) | φ n^{O(√log n)} on general graphs | Upper bound only |
| Etscheid, Röglin (SODA 2014); Elsässer, Tscheuschner, arXiv:1004.5329; Schwartzman, arXiv:2311.00182; Boodaghians, Kulkarni, Mehta, arXiv:1809.02280; Giannakopoulos, Grosz, Melissourgos, arXiv:2211.07547 | Upper bounds in other graph classes or frameworks | No lower bound on K_n |
| Michel, Scott, arXiv:2310.19594 (abstract and introduction) | 2^{Ω(√n)} smoothed lower bound for 3-FLIP on a sparse graph; quotes O(φ n^{7.83}) as the best K_n bound | Nothing for 1-FLIP on K_n |
| Kaul, West, SIAM J. Discrete Math. 22 (2008), via Michel–Scott | Unweighted graphs with quadratic-length improving 1-flip sequences | Survives noise only of relative size about 1/n on K_n, so φ ≳ n; no conflict with the conjecture at φ = O(1) |
| Bussolari, Contucci, Degli Esposti, Giardinà, cond-mat/0210545 (abstract); Erba, Behrens, Krzakala, Zdeborová, arXiv:2405.04267; Liu, Kunisky, arXiv:2511.17428 | Numerics: "reluctant" zero-temperature SK dynamics (flip the unstable spin with the smallest gain) takes about 0.11 N² flips; exponent about 2.08 for uniform couplings | Numerical evidence against the conjecture even for i.i.d. weights; none of these papers cites ABPW, none is a proof |

Searches run: "local max-cut FLIP complete graph smoothed lower bound";
"smoothed quasi-linear local max cut conjecture"; citing papers of
arXiv:1610.04807 and arXiv:1807.05665; "reluctant algorithm SK number of
flips"; "longest monotone path Sherrington-Kirkpatrick".

## What would be new

Any rigorous proof that some admissible family of edge laws with bounded φ
has, with probability tending to 1, an improving single-flip path of length
n^{1+δ} (or n·ω(polylog n)) on K_n. That refutes Conjecture 1.7. A proof of
the conjecture would also be new. A refutation for i.i.d. weights would be
new and stronger still.
