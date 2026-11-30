# Spherical exponential memory: the one-step angle is the eventual basin boundary from above always, and from both sides on part of the non-condensed regime

Lucibello and Mézard computed the cosine φ above which a spherical pattern
in an exponential-capacity dense associative memory (softmax update,
e^{αN} patterns) is recovered in one step, and conjectured that this
one-step boundary is the true size of its basin: a typical start at cosine
u eventually reaches the pattern if u > φ and never does if u < φ. We prove
the u > φ side in the whole retrieval regime, and the u < φ side in part of
it: whenever the first step is not condensed (λ below the condensation
point λ_c = b e^{2α}) and either λ < 1 or the spurious state the dynamics
falls into has lower energy than the pattern. There the conjecture holds
exactly, for the unit-step iteration T as formulated in CLAIM.md (the
source states it for the gradient flow with or without projection). The u < φ side stays open in the condensed regime and in one
window of λ.

Status: Partial
Kind: Theorem
Verification: 🟡 Partially Lean-verified: the energy descent (Lemma 3), the energy bound near the pattern (Lemma 4) and the step of Theorem B1 it gives, the invariant ball of Theorem A and the slope bound of Lemma 7 are proved in Lean for any finite family of patterns (see FORMALIZATION.md); the probabilistic steps are a written proof that passed an independent agent review (no outside review). check.py checks the closed forms and inequalities the proof uses and runs finite-N simulations.

## Result

Setting and notation as in [CLAIM.md](CLAIM.md): b = √(1 − e^{−2α}),
φ = max_{|s|≤b} {s + [α + ½log(1 − s²)]/λ}, retrieval regime φ < 1.

- **Theorem A (u > φ).** For every λ with φ < 1 and every u ∈ (φ, 1), whp
  all iterates from step 1 on are within 2√N e^{−cN} of ξ¹. The first step
  lands exponentially close to ξ¹, and a ball of radius ε√N around ξ¹ is
  mapped into itself.
- **Theorem B (u < φ).** If u < φ and either λ < min(1, λ_c), or
  1 ≤ λ < λ_c and 1 + log λ < 2α, then whp the iterates stay at distance at
  least η₀√N from ξ¹ at every step (D_N ≥ η₀). For any fixed number of steps the iterates
  follow the ray r_t x₀ with r_{t+1} = s*(λr_t), the mean overlap of a
  non-condensed Gibbs measure. For λ < 1 the ray shrinks to 0 and a small
  ball around the origin is invariant (a uniform free-energy estimate near
  the origin). Otherwise the ray tends to √(1 − 1/λ) x₀, and when its energy
  is below −N/2, the energy of the pattern, the descent of the softmax
  energy keeps the iterates away forever.

Both sides together settle the conjecture on
R_B = {λ < min(1, λ_c)} ∪ {1 ≤ λ < λ_c, 1 + log λ < 2α}. For
α < ½ log((1 + √5)/2) ≈ 0.2406 that is the whole non-condensed retrieval
regime. On a grid of the retrieval regime with α ∈ [0.01, 1] and
λ ∈ [0.02, 20] (check-output.json), R_B is 19% of the points; 66% are
condensed and 15% are in the open window.

Not covered: u < φ for λ ≥ λ_c, where the first step lands on a random
mixture of the patterns closest to x₀ (PROOF.md, section 4, has a heuristic
for why the iterates then go to one of those patterns), and for
1 ≤ λ < λ_c with 1 + log λ ≥ 2α, where the ray's limit is a marginally
stable spurious state above the pattern's energy.

## Novelty

The conjecture is stated as open in the source (§IV, Appendix C.3), and the
search in [NOVELTY.md](NOVELTY.md) found no proof of either side. Theorem A
turns the one-step computation into a statement about the whole trajectory
with a short invariance argument; Theorem B, the ray approximation and the
two mechanisms that keep the iterates away, are new as far as we found.

## Files

- [CLAIM.md](CLAIM.md): the statement and what is proved.
- [PROOF.md](PROOF.md): the proofs.
- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [METHODS.md](METHODS.md), [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
- [check.py](check.py) and [check-output.json](check-output.json): checks
  of the closed forms and inequalities, and simulations at N = 50.
