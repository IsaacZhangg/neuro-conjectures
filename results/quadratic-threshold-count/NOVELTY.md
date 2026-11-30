# Novelty check

Checked 2026-11-30 (Firecrawl research paper index: full-text passages of
arXiv:1803.10868, arXiv:2610.34378 and arXiv:2609.29756v2; citation and
related-paper search from arXiv:1803.10868; Firecrawl web search for
"polynomial threshold functions" counting, "degree two" and "Cover's
theorem"). Exa was unreachable from this session (proxy error), so it was
not used.

## Exact statement (target 52)

Baldi and Vershynin, "Polynomial threshold functions, hyperplane
arrangements, and random tensors" (arXiv:1803.10868), Conjecture 8.2 at
degree d = 2. On {−1,+1}ⁿ let Tₙ be the number of distinct functions
sign(p(x)) with p multilinear of degree at most 2 and p(x) ≠ 0 at every
vertex. With mₙ = 1 + n + C(n,2) and Qₙ = 2 Σ_{j<mₙ} C(2ⁿ − 1, j),
is lim Tₙ/Qₙ = 1? The upper bound Tₙ ≤ Qₙ is the classical Cover–Schläfli
count of regions of a central arrangement of 2ⁿ hyperplanes in R^{mₙ}.

## What is known

- Baldi and Vershynin prove log₂ Tₙ = (1 − o(1)) n mₙ for fixed degree, a
  log-scale statement. They say the multiplicative form "might be too strong
  and it possibly holds only after we take logarithms".
- Anthony (arXiv:2610.34378, 2026), Theorem A, proves log Tₙ ∼ log Qₙ for
  2 ≤ d, and Section 6 leaves the ratio Tₙ,d ∼ Qₙ,d open for fixed
  2 ≤ d < n/2. The multiplicative result he cites for d ≥ ⌈n/2⌉ does not
  cover fixed degree two. His lower bound counts "closed independent" sets
  over F₂, which reaches subsets of size m − O(n) only.
- Xie (arXiv:2609.29756v2, November 2026 revision) proves the sharp count
  T ∼ Q for linear threshold functions (d = 1), using the affine section
  T = 2·r(D) and a count of good (independent and closed) subsets. It
  treats linear features only and does not address the degree-two features
  xᵢxⱼ.
- Irmatov's earlier claims concern d = 1 only.
- Zuev (1989) gives the d = 1 count on a logarithmic scale; the bound
  r ≥ #flats used there is classical.
- No paper found proves or refutes the ratio limit at d = 2, and none
  computes Tₙ for d = 2 beyond n = 3.

## What we could not rule out

Full PDFs could not be downloaded from this session; passages were read
through the paper index. An unindexed preprint is not ruled out.

## Verdict

Open. A proof of Tₙ/Qₙ → 1, a refutation on an infinite subsequence, or a
sharp reduction of the conjecture to a simpler statement counts as new
work. Exact values of Tₙ for n ≥ 4 are new data but not by themselves a
result.
