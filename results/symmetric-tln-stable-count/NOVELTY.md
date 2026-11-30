# Novelty check: sharp number of stable memories in a symmetric TLN (target 39)

Checked 2026-11-30, before the main work. Searches: Firecrawl web and paper
search (Exa was unavailable), the citation graph of Curto & Morrison
(arXiv:1512.00897), and the evolutionary-game and quadratic-programming
literature. Full notes in [SOURCES.md](SOURCES.md).

## The problem is an old one in another guise

For W = Wᵀ with zero diagonal and drive 1, the asymptotically stable
equilibria of ẋ = −x + [Wx + 1]₊ are exactly the strict local minima of
E(x) = ½xᵀ(I − W)x − 1ᵀx on the nonnegative orthant (E is a strict Lyapunov
function). Radial projection sends them one-to-one to the strict local
maximizers of yᵀBy on the simplex with B = J − (I − W), a symmetric matrix
with zero diagonal. So M(n) is the largest number of evolutionarily stable
strategies (ESSs) of an n × n partnership game whose payoff matrix has
constant diagonal, equivalently of a standard quadratic program (StQP) with
constant diagonal. The network papers we read do not cite this literature.

## What is already known

- Antichain (Sperner) bound: Bishop–Cannings for ESSs; Curto & Morrison
  2016 for TLNs; Hong & Pego 2021 for Lotka–Volterra systems. Hong & Pego
  (arXiv:2102.00611): "We do not know whether the bound … from Sperner's
  lemma is sharp."
- No-triangle rule (Vickers & Cannings, Patterns of ESSs I, as restated in
  Bishop, Broom & Southwell 2020, Dyn. Games Appl., §4.1, "Exclusion rule 2"):
  Q ∪ {1,2}, Q ∪ {1,3}, Q ∪ {2,3} cannot all be ESS supports, for any matrix
  game. So the Sperner bound already fails for n = 4 and n = 5.
- Small n: the maximum is 3 for n = 3 and 4 for n = 4 (Su, Sesanker & Lui,
  arXiv:1108.5110, symmetric matrices; full n = 4 pattern lists in the 2020
  survey). For n = 5 the value 6 is stated, but Su–Sesanker–Lui's argument is
  partly simulation-based and the survey says Cannings and Vickers settled
  the maximal n = 5 patterns "subject to two unknown cases".
- Lower bounds: ⌊n²/4⌋ from complete bipartite pair patterns (zero
  diagonal); 14 for n = 7 and 15120 for n = 24 from zero-diagonal circulants
  (Bomze, Schachinger & Ullrich, Math. Oper. Res. 2018, Table 1), so M(n)
  grows at least like 1.4933ⁿ. The survey: "The above bounds for γ … are still
  very wide", 1.4933 ≤ γ ≤ 2.
- No exact value for n ≥ 6, and no upper bound below Sperner beyond the
  small-n classifications, was found anywhere. Papers citing Curto & Morrison
  (Curto–Geneson–Morrison 2024, Geneson 2026 and others) treat combinatorial
  or non-symmetric networks, not M(n).

## Verdict

Open. The exact function M(n) is not known for any n ≥ 6, and its known
values for n ≤ 5 come from the ESS literature, with n = 5 not fully rigorous.
A full solution (M(n) for every n) is out of reach of anything we found. What
would be new and in scope ("push the boundary"):

1. a fully rigorous M(5) for the symmetric TLN class;
2. exact M(n) for some n ≥ 6;
3. exclusion rules that use the zero diagonal and the uniform drive (they
   would not hold for general games);
4. an upper bound below the Sperner bound for every n, or asymptotically.

The no-triangle rule and M(4) = 4 are not ours; we will credit them and give
self-contained proofs in TLN language only where the argument needs them.

## Outcome (added after the work)

Items 1, 3 and 4 were reached and item 2 was not (PROOF.md):

- M(5) = 6 with a complete proof for this model (exhaustive search under two
  proved rules, plus an exact construction).
- A new exclusion rule using the zero diagonal and uniform drive (Lemma 3,
  the co-neighbour rule). We did not find it in the sources we read.
- An upper bound below Sperner for n = 4 and every n ≥ 6, smaller by a factor
  O(n^{−1/2}) (Theorem 2). It comes from counting the known no-triangle rule
  against each level and the LYM inequality. We found no published bound
  below Sperner, but we could read only the abstracts of Broom 2000 and
  Broom–Cannings–Vickers 1993, which bound the number of ESSs by support
  size. Our gain is polynomial, so it does not change the exponential rates
  those papers study, but a level-wise count like (★) in PROOF.md may already
  appear there. Until those two papers are read, treat the novelty of
  Theorem 2 and of Lemma 3 as "not found", not as certain.
- New bounds 9 ≤ M(6) ≤ 11 and 14 ≤ M(7) ≤ 21; the lower bounds are known.
