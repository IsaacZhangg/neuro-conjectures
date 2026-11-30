# Methods

## Model or data

Majority dynamics on G(n, d/n) as in CLAIM.md, with yᵢ = ξᵢσᵢ. No data.
All runs use NumPy in the cloud workspace (no GPU, nothing compute-heavy
enough for Colab). check.py runs the same model and the same experiments; `--quick` runs a
small version for CI. The tables below come from the first runs, whose
per-run results are in check-output.json; a full run of check.py uses its
own seeds and gives the same picture, not the same digits.

## Exact checks on small graphs

On G(9, 0.4) and G(11, 0.3), over all 2ⁿ starting configurations, check.py
verifies Lemma 1 (every vertex that is −1 after a step had at least half
its neighbours at −1), monotonicity and oddness of the step map, that
E[yᵢ(t)yⱼ(t) | G] = 0 exactly when dist(i, j) > 2t, and the bound
E[Sₜ² | G] ≤ Σᵢ |Ball_{2t}(i)| of Theorem C. All pass.

## Fixed degree, growing n

For each (n, d) we draw independent graphs and starts (seed s draws both),
run until the configuration repeats with period 1 or 2, and call a run a
consensus if min(qₙ, 1 − qₙ) < 0.05. Z = S₀/√n is the initial bias in units
of its standard deviation.

| d | n | runs | consensus | largest \|Z\| among failures | smallest \|Z\| among successes |
| :-- | :-- | :-- | :-- | :-- | :-- |
| 8 | 10⁴ | 96 | 78 | 1.20 | 0.04 |
| 8 | 10⁵ | 64 | 30 | 1.09 | 0.13 |
| 8 | 10⁶ | 32 | 2 | 2.26 | 2.39 |
| 10 | 10⁴ | 96 | 90 | 0.82 | 0.00 |
| 10 | 10⁵ | 64 | 56 | 0.66 | 0.01 |
| 10 | 10⁶ | 24 | 13 | 0.96 | 0.75 |

What the table shows:

- At fixed d the consensus fraction falls as n grows: at d = 8 from 81% to
  47% to 6%, at d = 10 from 94% to 88% to 54%.
- Runs split sharply. A failure ends with min(qₙ, 1 − qₙ) ≈ 0.49 (median
  0.484 to 0.491 in every row), so the initial bias is barely amplified at
  all. A success ends with q within 10⁻⁴ of 0 or 1.
- Which way a run goes is decided by |Z|. At d = 8, n = 10⁶, only the two
  runs with |Z| > 2.3 reached consensus. Since |Z| is of order 1 for a
  uniform start, a threshold on |Z| that grows with n means consensus
  becomes rare.
- Failed runs freeze: the fraction of vertices still changing decays
  roughly geometrically and reaches 0 after a few dozen steps.

## Damage spreading

To measure how strongly the dynamics amplifies a bias, check.py runs two
coupled copies from y and y′ = y with K random −1 vertices flipped to +1
(n = 4·10⁶ and K = 400 unless noted). By monotonicity y′(t) ≥ y(t) for all t, and the gain
Gₜ = |{i : y′ᵢ(t) ≠ yᵢ(t)}|/K is the number of sites one flip eventually
changes. Gₜ rises and then saturates at a value G∞:

| d | G∞ (seeds 0, 1) |
| :-- | :-- |
| 6 | 11.4, 12.4 |
| 8 | 34.1 to 34.4 (one seed, n = 10⁶, K = 300; oscillates with period 2) |
| 10 | 70.8; 137 (see below) |
| 12 | 165; seed 0 went to consensus |
| 14 | both seeds went to consensus at n = 4·10⁶, so no G∞ |

The second d = 10 run reached a global magnetization of 0.033 before
freezing, and seed 0 at d = 12 went to consensus, which makes the coupled
difference grow with the whole system; those two runs are not measurements
of G∞ for a frozen system. At d = 14 both runs went to consensus, a reminder
that at moderate d the sizes reachable here may not show the fixed-d trend.

A finite G∞ means an initial bias of order n^{−1/2} produces a final bias
of order G∞·n^{−1/2}, which tends to 0 at fixed d. That is the mechanism
behind the shrinking consensus fraction.

## How to read this

The numbers suggest that for each fixed d, Pr[consensus] → 0 as n → ∞. If
that held uniformly as required by Proposition E (PROOF.md), the conjecture
would fail for some very slowly diverging dₙ. This is numerical evidence
only, and it has a caveat. log G∞ grows with slope about 3.5 in log d at
small d and about 4.7 between d = 10 and 12. A fixed power law G∞ ≈ d^a
would contradict Goel and Sah's theorem at d = n^ε, so G∞ has to grow
faster than any power of d. The data are consistent with that, and with
the conjecture holding once log G∞ exceeds ½ log n. Telling these apart
needs either a proof or much larger n.
