# Novelty check: diluted one-pattern Hopfield memory, near-retrieval at every diverging mean degree

Checked 2026-11-30, before any proof work.

## The target

Benjamini, Chan, O'Donnell, Tamuz & Tan, "Convergence, unanimity and
disagreement in majority dynamics on unimodular graphs and random graphs",
Stoch. Proc. Appl. (2016), arXiv:1405.2486, Conjecture 1.5, second bullet:
on G(n, p) with np → ∞ and uniform initial opinions, the fraction of
vertices whose even-time limit is +1 lies in [0, ε] ∪ [1 − ε, 1] with high
probability. With J_ij = A_ij ξ_i ξ_j this is target 34 in
docs/candidates.md (multiply by ξ to pass between the two forms).

## What is known

- Benjamini et al. (2016): unanimity with probability at least 0.4 within
  four steps for p ≥ C n^(−1/2).
- Fountoulakis, Kang & Makai (Random Structures Algorithms 2020,
  arXiv:1910.05820): unanimity with high probability for p ≥ λ n^(−1/2).
- Chakraborti, Kim, Lee & Tran (Random Structures Algorithms 2023,
  arXiv:2105.12709): np ≥ n^(3/5) log n.
- Jaffe (cited by Goel & Sah): np ≥ n^(2/3) up to logarithms.
- Goel & Sah, "Majority dynamics on sparse random graphs" (arXiv:2609.14957,
  14 Sep 2026): full unanimity with high probability in O(1/ε) days whenever
  np ≥ n^ε for a fixed ε > 0. The abstract states the conjecture for every
  pN → ∞; the paper leaves every subpolynomial degree open.
- Kim & Tran (arXiv:2503.07447): new density limit for unanimity, still
  polynomial degree.
- Dumitriu, Ju & Wang (arXiv:2608.06159): a different model, with the graph
  resampled every round (p = b log N / N). Fresh randomness each round; it
  does not bear on the fixed-graph conjecture.
- Arkhipov (arXiv:2406.07026): simulations on random odd-regular graphs of
  fixed degree; about half the vertices end up oscillating. Fixed degree,
  not d → ∞.
- Gheissari, Sly & Sohn (arXiv:2505.15783): low-temperature Glauber dynamics
  on random regular graphs from a linear initial bias ε_d n; not
  synchronous majority dynamics from an unbiased start.
- Tran & Vu, Sah & Sawhney ("power of few/one"), Berkowitz & Devlin (CLT for
  majority dynamics): dense or polynomial-degree regimes, or a planted
  initial advantage.

## Verdict

Open. Nothing found proves or refutes near-consensus for subpolynomial
mean degree (for example np = log n or np = log log n). A result here is new
if it settles the conjecture for any subpolynomial range, disproves it, or
proves a component (for instance the endgame from a small bias) at
subpolynomial degree that is not already in the papers above. Expander-type
endgame lemmas exist for regular graphs (Gärtner & Zehmakan, LATIN 2018;
Zehmakan's work on G(n, p) above the connectivity threshold); any endgame
lemma here will be credited against them.

## What I searched

- Exa was unavailable (proxy error); Firecrawl web search, arXiv abstract
  pages and the Semantic Scholar citing list for arXiv:1405.2486 (55
  entries, through Oct 2026) were used instead.
- Queries: majority dynamics G(n,p) Benjamini conjecture sparse; majority
  dynamics slowly diverging degree; consensus sparse Erdős–Rényi majority.

## After the work (2026-11-30)

The independent review pointed to Zehmakan (Discrete Applied Math. 2020,
arXiv:1805.12172). Its Theorem 3 gives full consensus in O(1) rounds on
G(n, p) for p ≥ (1+ε) log n/n from a random start with bias ω(1/√(np)),
and its Theorem 9 is the expander version. Theorem A here uses the same
1/√d threshold and a standard first-moment method; what is new in this form
is that it holds for every d → ∞, below the connectivity threshold, and for
every configuration rather than a random start. Corollary B, Theorem C,
Corollary D and Proposition E are elementary. We read only the abstract of
Goel & Sah; their paper may contain an analogous reduction. None of this
settles the conjecture.
