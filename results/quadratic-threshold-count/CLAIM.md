# Claim

## Statement tested

**Conjecture 8.2 of Baldi and Vershynin at degree two.** On {−1,+1}ⁿ let Tₙ
count the distinct functions sign(p(x)), where p has real coefficients, is
multilinear of degree at most two and is nonzero at every vertex. Put
mₙ = 1 + n + C(n,2) and Qₙ = 2 Σ_{j=0}^{mₙ−1} C(2ⁿ − 1, j). Then
lim_{n→∞} Tₙ/Qₙ = 1.

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 52.)

**Statement proved here.** None yet. Work in progress.

## Where it comes from

P. Baldi and R. Vershynin, "Polynomial threshold functions, hyperplane
arrangements, and random tensors", SIAM J. Math. Data Sci. 1(4) (2019);
arXiv:1803.10868, Conjecture 8.2 and Eq. (8.1).

## Operational definitions

- Tₙ equals the number of regions of the central arrangement in R^{mₙ} of
  the 2ⁿ hyperplanes φ(x)⊥, where φ(x) = (1, x₁, …, xₙ, x₁x₂, …, xₙ₋₁xₙ):
  a coefficient vector c gives the function x ↦ sign⟨c, φ(x)⟩, and two
  coefficient vectors give the same function exactly when they lie in the
  same region.
- Qₙ is the number of regions of a central arrangement of 2ⁿ hyperplanes in
  general position in R^{mₙ}, so Tₙ ≤ Qₙ always.
