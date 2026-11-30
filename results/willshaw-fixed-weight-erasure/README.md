# Fixed-activity Willshaw memory: the one-step erasure threshold

Gripon, Heusel, Löwe and Vermet proved a sharp one-step retrieval threshold
for the Willshaw memory with Bernoulli patterns and erasures (Theorem 4.3 of
arXiv:1512.08892), and expected the same threshold when every stored message
has exactly c active neurons, but noted that the independence their proof
uses is missing there (Remark 4.4). This folder proves that threshold for the
fixed-weight model, and sharpens it.

Status: Proved
Kind: Theorem
Verification: 🟡 Partial Lean formalization: the decoder reduction (Lemma 1) and the monotonicity used for Poissonization build in Lean (see [FORMALIZATION.md](FORMALIZATION.md)); the probabilistic part is a written proof with exact and Monte Carlo checks, agent-reviewed, no outside review.

## Result

Take c = ⌊log N⌋ and M = ⌊αN²/(log N)²⌋ uniform c-subsets, erase ⌊ρc⌋
elements of S₁ and decode by the maximal score with ties kept
([CLAIM.md](CLAIM.md)). Let α_ρ = −log(1 − e^{−1/(1−ρ)}).

- **Theorem A (the conjecture).** For every fixed 0 ≤ ρ < 1,
  Pr[T(R) = S₁] → 1 for α < α_ρ and → 0 for α > α_ρ.
- **Theorem B (more than asked).** For every α and ρ,
  Pr[T(R) = S₁] = exp(−ν_N) + o(1) with
  ν_N = (N − c)(1 − exp(−Mc(c − 1)/N²))^r, r = c − ⌊ρc⌋, and the number of
  spurious neurons is asymptotically Poisson(ν_N).
- **Corollary C (at the threshold).** At α = α_ρ the success probability
  stays between exp(−e) and a constant below 1, and has no limit as
  N → ∞, for every ρ: it oscillates with the fractional parts of log N and
  ρ⌊log N⌋.

All three hold for any rule that picks the erased elements without looking
at the other messages, not only uniform erasures. The proof conditions on S₁
and R and Poissonizes the number of other messages, which replaces the
independence the source lacked ([METHODS.md](METHODS.md)).

Convergence is slow: just below the threshold the expected number of
spurious neurons decays only like a small negative power of N, so the
limits are visible numerically mainly through the exact computation up to
N = 10³⁰.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement and decision rule.
- [PROOF.md](PROOF.md): the proofs of Lemma 1, Proposition 2 and
  Theorems A, B and C.
- [METHODS.md](METHODS.md): how the proof goes and what the checks test.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module covers.
- [check.py](check.py) and [check-output.json](check-output.json): brute
  force, exact and Monte Carlo checks, with recorded output.
  `python check.py --quick` or `python check.py`.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
