# How many dichotomies a quadratic threshold neuron realizes

Baldi and Vershynin conjectured (Conjecture 8.2 of arXiv:1803.10868) that
the number Tₙ of Boolean functions on {−1,+1}ⁿ computed by the sign of a
degree-two multilinear polynomial is asymptotic to the general-position
count Qₙ, not only on a logarithmic scale. This folder does not settle the
conjecture. It reduces it to one quantity, the number μₙ of NBC bases of the
matroid of degree-two feature vectors of the cube: the conjecture holds if
and only if μₙ ∼ C(2ⁿ − 1, mₙ − 1), with explicit two-sided bounds on
1 − Tₙ/Qₙ in terms of μₙ. It also gives a sufficient condition (a
singularity bound of o(2⁻ⁿ) for random point sets), shows that every circuit
has at least 8 points, computes T₅ exactly, and gives Monte Carlo evidence up
to n = 13 for the rate 1 − Tₙ/Qₙ ∼ n¹⁴/(6144 · 16ⁿ).

Status: Partial
Kind: Theorem
Verification: 🟡 Lean proves the circuit-size bound of Lemma C (stated as a Fourier support bound), that three-bit parity is not a quadratic threshold function, and the face-fraction step behind Theorem A; the matroid steps and the exact counts T₄ and T₅ (computer-assisted) are not formalized.

## Main points

- **Theorem A (reduction):** (1 − ρₙ)(1 − qₙ) ≤ 1 − Tₙ/Qₙ ≤ 1 − qₙ, where
  qₙ = μₙ / C(2ⁿ − 1, mₙ − 1) is the probability that a random mₙ-set
  through a fixed point is an NBC basis and ρₙ → 0.
- **Exact values:** T₃ = Q₃ = 254, T₄ = 57,574 (ratio 0.934),
  T₅ = 1,414,120,376 (ratio 0.659), the last from a C program that counts NBC
  sets, cross-checked by linear programs (all patterns for n = 4, 20,000
  random patterns for n = 5).
- **Evidence for the conjecture:** the Monte Carlo deficit 1 − qₙ falls from
  0.086 at n = 9 to 0.0002 at n = 13 and tracks the generalized-3-cube
  prediction E[Y]/8 ever more closely (see METHODS.md for the table).
- **What is missing:** a proof that random mₙ-subsets of the cube are
  independent with probability 1 − o(2⁻ⁿ), or any other proof that
  qₙ → 1.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the conjecture and what is proved here.
- [PROOF.md](PROOF.md): Theorem A, Corollary B, Lemma C and the conjectured
  rate.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module proves.
- [METHODS.md](METHODS.md): exact counts, Monte Carlo and the results table.
- [check.py](check.py) and [check-output.json](check-output.json): checks of
  the exact values and of the Monte Carlo estimator at n = 5, with recorded
  output; [lp_check.py](lp_check.py) and
  [lp-check-output.json](lp-check-output.json): linear-programming checks.
- [count_regions.c](count_regions.c) and [t5_jobs.txt](t5_jobs.txt): the NBC
  counter and its recorded n = 5 run.
- [mc_estimate.py](mc_estimate.py), [mc_summary.py](mc_summary.py),
  [mc_data/](mc_data/) and [mc_results.json](mc_results.json): Monte Carlo
  runs.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
