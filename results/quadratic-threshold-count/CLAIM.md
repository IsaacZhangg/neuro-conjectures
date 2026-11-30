# Claim

## Statement tested

**Conjecture 8.2 of Baldi and Vershynin at degree two.** On {−1,+1}ⁿ let Tₙ
count the distinct functions sign(p(x)), where p has real coefficients, is
multilinear of degree at most two and is nonzero at every vertex. Put
mₙ = 1 + n + C(n,2) and Qₙ = 2 Σ_{j=0}^{mₙ−1} C(2ⁿ − 1, j). Then
lim_{n→∞} Tₙ/Qₙ = 1.

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 52.)

**Statement proved here.** The conjecture is not settled. Proved here, in
[PROOF.md](PROOF.md):

1. *Reduction (Theorem A).* Let μₙ be the number of NBC bases of the matroid
   of the vectors φ(x), x ∈ {−1,+1}ⁿ (equivalently |χ(0)| for its
   characteristic polynomial χ), qₙ = μₙ / C(2ⁿ − 1, mₙ − 1) and
   ρₙ = (mₙ − 1)/(2ⁿ − mₙ + 1). For every n,
   (1 − ρₙ)(1 − qₙ) ≤ 1 − Tₙ/Qₙ ≤ 1 − qₙ (the lower bound has content once
   ρₙ < 1, that is n ≥ 5). Hence the conjecture holds if and
   only if μₙ ∼ C(2ⁿ − 1, mₙ − 1).
2. *Sufficient condition (Corollary B).* If mₙ distinct uniformly random
   points of {−1,+1}ⁿ have linearly dependent vectors φ(x) with probability
   o(2⁻ⁿ), the conjecture holds.
3. *No small circuits (Lemma C).* Every linear dependency among the φ(x)
   involves at least 8 points, and the 8 points of every generalized 3-cube
   form a circuit.
4. *Exact values (Proposition D, computer-assisted).* T₃ = Q₃ = 254,
   T₄ = 57,574 (Q₄ = 61,654) and T₅ = 1,414,120,376 (Q₅ = 2³¹).

Monte Carlo estimates of qₙ for 6 ≤ n ≤ 13 ([METHODS.md](METHODS.md)) approach
the generalized-3-cube prediction E[Y]/8 of PROOF.md, Section 6 (ratio 2.4 at
n = 8, 1.2 at n = 10, 1.1 to 1.2 at n = 11 to 13), whose asymptotic form is
n¹⁴/(6144 · 16ⁿ). That
rate, and with it the conjecture, is stated as a conjecture (PROOF.md,
Section 6), not proved.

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
