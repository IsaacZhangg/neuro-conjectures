# Smoothed local Max-Cut on the complete graph is not quasi-linear

Angel, Bubeck, Peres and Wei conjectured (Conjecture 1.7 of arXiv:1610.04807)
that on the complete graph K_n, with independent edge weights in [−1, 1] of
density at most φ, with high probability every run of FLIP ends within
n(φ log n)^c steps, for a universal c. FLIP is the same thing as
asynchronous descent of a symmetric Hopfield network (J = −X): flip one spin
at a time, each flip strictly lowering the energy.

**Result: the conjecture is false.** For every fixed φ > 1/2 there are edge
laws (each uniform on an interval of length 1/φ inside [−1, 1], so density
exactly φ) under which, with probability at least 1 − 2/n, some strictly
improving flip path has length at least c_φ n^{3/2}/√(ln n). That is far
beyond n(φ log n)^c for any c.

Status: Disproved
Kind: Theorem
Verification: 🟡 Partially Lean-verified (the one-flip energy identity,
Lemma B, and the arithmetic of Lemmas A and C; the construction itself and
the Hoeffding step are written proofs).

## The idea in one paragraph

Three groups of about n/3 vertices: a fixed reservoir F, a chain of small
blocks A_1, …, A_m, and a large follower group B. Each block has
s ≈ √(n log n) vertices, just enough that flipping it moves the field on
every B vertex by more than the random noise. Consecutive blocks are tied to
B with opposite signs, so each time one block falls toward the reservoir, the
whole of B wants to flip the other way. B sweeps back and forth once per
block, m ≈ √(n/log n) times, giving about n^{3/2}/√(log n) improving flips.
The energy for all of it comes from the reservoir edges F–A.

## Scope

- Proved: the conjecture as stated, with independent but not identically
  distributed weights (the paper's smoothed model, "the original edge weight
  plus some independent small noise"), for every fixed φ > 1/2 (and for φ growing like
  n^{o(1)}; not for φ ≥ n^δ).
- Not proved: the i.i.d. Uniform[−1, 1] case (φ = 1/2, no adversarial means).
  Numerics here (reluctant descent, 4 seeds per size, fitted exponent 2.08)
  and in the physics literature (about 0.11 n² flips) suggest that the
  conjecture fails there too, with paths of length about n².
- Open: the true worst-case exponent, between 3/2 (this construction) and
  7.83 (Bibak, Carlson and Chandrasekaran's upper bound).

## Files

- [CLAIM.md](CLAIM.md): the conjecture verbatim and the exact theorem.
- [PROOF.md](PROOF.md): the construction and the full proof.
- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [METHODS.md](METHODS.md), [check.py](check.py),
  [check-output.json](check-output.json): every flip of the construction
  checked at n up to 6000, plus the i.i.d. reluctant numerics.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module covers.
- [REVIEW.md](REVIEW.md), [SOURCES.md](SOURCES.md).
