# Methods

## Proof

PROOF.md gives the explicit construction and the full proof of Theorem 1.
The proof is a short probabilistic argument: an explicit flip path, fixed in
advance, plus Hoeffding's inequality and a union bound over its at most n²
steps.

## Check (check.py)

Part A runs the construction of PROOF.md with sampled noise and recomputes the
field of every flipping vertex at the moment it flips, including the effect
of the vertices of the same sweep that flipped before it. It fails if any flip
is not strictly improving.

- **Theorem parameters**: φ = 5 at n = 1500, 3000 and 6000, and φ = 10 at
  n = 3000 and 6000, with block size s = ⌊Λ/ω⌋ + 1 and
  Λ = w√(6 n ln n) exactly as in the proof. At φ ≤ 2 the theorem's constants
  need larger n than fit in memory here, so these runs use the same
  construction with a smaller block size, s = ⌊5w√n/ω⌋ + 1, not covered by
  the union bound. Every flip is still checked directly: φ = 2 at n = 3000 and
  6000, and φ = 1 at n = 6000.
- **Seeds**: 4 seeds per setting (quick mode: 2 seeds, two settings at
  n = 1500).
- **Recorded per run**: path length, length / n, length / (n^{3/2}/√ln n), the
  smallest gain, the largest noise field seen, and the two clean margins.

Part B is numerical evidence only and is not used in the proof. It runs
reluctant descent (flip the improving vertex with the smallest gain, as in
Parisi 1995 and Bussolari et al. 2003) from a random start, with i.i.d.
Uniform[−1, 1] weights. This is the φ = 1/2 case that Theorem 1 does not cover.
It uses n = 100, 200, 400 and 800, with 4 seeds each, and fits the exponent of
the mean flip count.

Light numerics only: the full run takes under a minute on one CPU, so Colab
was not needed.

## Results (check-output.json)

- Every flip of every run is strictly improving (flags
  `theorem_runs_all_improving` and `practical_runs_all_improving`), and every
  theorem run is at least the proved length c_φ n^{3/2}/√ln n
  (`theorem_runs_meet_length_bound`). The largest noise field seen
  is at most about 40% of Λ in the theorem-parameter runs, so the union bound
  is loose, as expected.
- With theorem parameters the length grows faster than n. At φ = 5, length / n
  is 2.98, 3.62 and 5.67 at n = 1500, 3000 and 6000. At φ = 10 it is 8.32 and
  10.98 at n = 3000 and 6000. Length / (n^{3/2}/√ln n) stays roughly constant,
  as the proof predicts.
- Reluctant descent with i.i.d. uniform weights takes about 0.10 to 0.11 n²
  flips at n = 400 and 800, with a fitted exponent of 2.08. This matches Erba
  et al. (2024), who report about 0.11 N², and Liu and Kunisky (2025/26), who
  fit 2.077 for uniform couplings. It suggests that even the i.i.d. version of
  the conjecture fails, but it proves nothing.
