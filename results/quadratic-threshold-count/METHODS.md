# Methods

## Model or data

Boolean functions on {−1,+1}ⁿ computed by degree-two polynomial threshold
gates. No data.

## Exact counts

Tₙ is the number of regions of the central arrangement with normals
φ(x) = (1, xᵢ, xᵢxⱼ), which is the number of NBC sets of the matroid of the
φ(x) (PROOF.md, Section 1).

- **Zaslavsky's formula, n ≤ 4.** check.py evaluates
  r = Σ_S (−1)^{|S| − rank S} over all subsets S of the 2ⁿ normals, with
  ranks taken mod p = 2⁶¹ − 1. Every minor of a ±1 matrix of size at most 11
  is below 2²¹ in absolute value (Hadamard), so mod-p ranks equal rational
  ranks.
- **Linear programs, n = 4 and 5.** [lp_check.py](lp_check.py) tests each of
  the 2¹⁶ sign patterns s for n = 4 for strict realizability by the linear
  program sᵢ⟨c, φ(xᵢ)⟩ ≥ 1 (HiGHS through SciPy), and 20,000 random patterns
  for n = 5. Output in [lp-check-output.json](lp-check-output.json). It
  takes several minutes, so it is separate from check.py.
- **NBC recursion, n ≤ 5.** [count_regions.c](count_regions.c) walks the
  points in a fixed order and adds a point to the current set S only while no
  later point lies in the span of S; the leaves are exactly the NBC sets for
  the reversed order, counted by size. Arithmetic is mod 2⁶¹ − 1 and exact for
  n ≤ 5 by the Hadamard bound (16⁸ = 2³² for 16 × 16 minors). For n = 5 the
  tree was split into 256 subtrees by the first 8 decisions; their recorded
  outputs are [t5_jobs.txt](t5_jobs.txt) and sum to
  T₅ = 1,414,120,376 with face numbers fₖ given in check-output.json.
  check.py recomputes four of the subtrees (all 256 with `--full`) and reruns
  n = 3 and n = 4 in the natural order and in a shuffled order.

Results: T₃ = Q₃ = 254; T₄ = 57,574 against Q₄ = 61,654 (ratio 0.9338);
T₅ = 1,414,120,376 against Q₅ = 2³¹ (ratio 0.6585). At n = 5 the face
numbers satisfy g_m = 0 and nonincreasing qₖ, the bounds of Theorem A hold,
and the number of broken circuits with 7 elements is 260, the number of
generalized 3-cubes.

## Monte Carlo for larger n

[mc_estimate.py](mc_estimate.py) estimates qₖ = gₖ / C(N − 1, k) for the top
levels k = m − 1, m − 2, … by sampling, using the probabilistic form of
PROOF.md, Section 4. For each sample S (a uniform k-subset of the cube minus
e₀ = (1, …, 1)) it computes whether S ∪ {e₀} is independent, the closure of
S, and the circuit of each extra point, all modulo two primes near 2³¹; a
dependency is recorded only when both primes find it, so an error needs both
primes to divide the same nonzero minor. The probability over the random
order that no extra point is the minimum of its circuit is computed exactly
when there is one extra point and by 4,000 random orders when there are
several. check.py tests the estimator at n = 5, level k = m − 1, against the
exact value (tolerance 4 standard errors); the recorded runs in mc_data agree
with the exact q₁₂ to q₁₅ to within 1.3 standard errors.

[mc_summary.py](mc_summary.py) collects the runs in [mc_data](mc_data/) into
[mc_results.json](mc_results.json). Each row gives 1 − qₖ with its standard
error and the generalized-3-cube prediction E[Y_k]/8 of PROOF.md, Section 6.
Theorem A then gives T/Q within [q, 1 − (1 − ρ)(1 − q)] at q = q_{m−1}.

| n | k | samples | 1 − qₖ (± s.e.) | 3-cube prediction | ratio | T/Q interval (Theorem A at the estimate) |
| --: | --: | --: | :-- | :-- | --: | :-- |
| 5 | 15 | 4,000 | 0.69381 ± 0.00520 | 0.31813 | 2.18 | 0.3062 to 0.9184 |
| 5 | 14 | 4,000 | 0.39518 ± 0.00567 | 0.18027 | 2.19 |  |
| 5 | 13 | 4,000 | 0.19555 ± 0.00446 | 0.09544 | 2.05 |  |
| 5 | 12 | 4,000 | 0.08337 ± 0.00298 | 0.04650 | 1.79 |  |
| 6 | 21 | 5,000 | 0.74932 ± 0.00409 | 0.38618 | 1.94 | 0.2507 to 0.6166 |
| 6 | 20 | 5,000 | 0.49611 ± 0.00473 | 0.26359 | 1.88 |  |
| 7 | 28 | 5,000 | 0.61957 ± 0.00457 | 0.27893 | 2.22 | 0.3804 to 0.5539 |
| 7 | 27 | 5,000 | 0.41372 ± 0.00454 | 0.21131 | 1.96 |  |
| 8 | 36 | 20,000 | 0.32827 ± 0.00219 | 0.13870 | 2.37 | 0.6717 to 0.7254 |
| 9 | 45 | 20,000 | 0.08625 ± 0.00112 | 0.05205 | 1.66 | 0.9137 to 0.9221 |
| 9 | 44 | 20,000 | 0.05955 ± 0.00085 | 0.04404 | 1.35 |  |
| 9 | 43 | 20,000 | 0.04932 ± 0.00074 | 0.03712 | 1.33 |  |
| 10 | 55 | 20,000 | 0.01908 ± 0.00044 | 0.01570 | 1.22 | 0.9809 to 0.9820 |
| 10 | 54 | 20,000 | 0.01587 ± 0.00040 | 0.01372 | 1.16 |  |
| 10 | 53 | 20,000 | 0.01322 ± 0.00035 | 0.01195 | 1.11 |  |
| 11 | 66 | 10,000 | 0.00422 ± 0.00023 | 0.00399 | 1.06 | 0.9958 to 0.9959 |
| 11 | 65 | 10,000 | 0.00395 ± 0.00024 | 0.00357 | 1.11 |  |
| 12 | 78 | 10,000 | 0.00105 ± 0.00015 | 0.00088 | 1.19 | 0.9990 to 0.9990 |
| 12 | 78 | 40,000 | 0.00099 ± 0.00006 | 0.00088 | 1.13 | 0.9990 to 0.9990 |
| 12 | 77 | 10,000 | 0.00056 ± 0.00008 | 0.00080 | 0.70 |  |
| 13 | 91 | 10,000 | 0.00020 ± 0.00005 | 0.00017 | 1.15 | 0.9998 to 0.9998 |
| 13 | 90 | 10,000 | 0.00018 ± 0.00005 | 0.00016 | 1.09 |  |

k = m − 1 is the top level qₙ of Theorem A. The n = 5 rows are a test of the
estimator against the exact values (1 − q₁₅ = 0.6907). The n = 8 run was
stopped after its top level, and its file was rebuilt from the run log. At
n ≥ 12 a level rests on 5 to 100 events, so its error is closer to Poisson
than the quoted standard error suggests.

The ratio of the observed deficit to the 3-cube prediction falls toward 1 as
n grows, and circuits of size 8 dominate the circuit-size counts. This is the
evidence for the rate conjecture of PROOF.md, Section 6,
1 − Tₙ/Qₙ ∼ n¹⁴/(6144 · 16ⁿ), which would imply the Baldi–Vershynin
conjecture at degree two. It is evidence, not a proof.

Runs were made in this cloud container (four cores) with NumPy; seeds are in
the file names.

## Uncertainty

The exact counts are exact. The Monte Carlo values are estimates with the
stated standard errors, plus the sampling error of the 4,000 random orders in
the "several extra points" case, which is small against the standard error.
Nothing here bounds 1 − qₙ for any n beyond 5.
