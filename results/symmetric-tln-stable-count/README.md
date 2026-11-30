# Stable memories in symmetric threshold-linear networks

How many stable activity patterns can one symmetric threshold-linear network
ẋ = −x + [Wx + 1]₊ (zero self-coupling) store? Curto and Morrison proved
M(n) ≤ C(n, ⌊n/2⌋) and noted that the bound may not be tight. This folder
pushes the question further without settling it.

Status: Partial
Kind: Theorem
Verification: 🟡 Partial Lean formalization: the algebraic cores of the two exclusion rules build in Lean (see [FORMALIZATION.md](FORMALIZATION.md)); the reduction to the rules, the exhaustive searches and the counting bound are a written proof with a runnable check, agent-reviewed, no outside review.

## Result

- **Exact small values.** M(4) = 4 and M(5) = 6, with complete proofs. The
  value 6 was known for evolutionarily stable strategies only with gaps.
- **Sperner is never sharp from n = 6 on.** M(n) ≤ L(n) < 2ⁿ⁺²/(n + 1) for
  every n ≥ 2. L(n) is below C(n, ⌊n/2⌋) for n = 4 and all n ≥ 6, and smaller by a
  factor O(n^{−1/2}). For n = 6, …, 10 the bound is 17, 33, 61, 114 and 224,
  against Sperner's 20, 35, 70, 126 and 252.
- **New bounds:** 9 ≤ M(6) ≤ 11 and 14 ≤ M(7) ≤ 21. The lower bounds are known
  constructions, rechecked exactly.
- **A new exclusion rule.** If the pairs {a, b} and {a, c} are both stable
  memories, then W_bc ≤ −1, and no stable memory contains both b and c
  (Lemma 3). It uses the zero diagonal and the common drive.

The proofs rest on two rules: the no-triangle rule of Vickers and Cannings,
reproved for this model, and the new co-neighbour rule. Each rule is
combined with exhaustive search for small n, and with level counting plus the
LYM inequality for every n. The exact value of M(n) is still open for
n ≥ 6. Proofs are in [PROOF.md](PROOF.md).

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work, with
  the outcome.
- [CLAIM.md](CLAIM.md): the statement and what is proved.
- [PROOF.md](PROOF.md): the proofs.
- [METHODS.md](METHODS.md): plan and deviations.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module covers.
- [check.py](check.py) and [check-output.json](check-output.json):
  - exact rational checks of the constructions;
  - the exhaustive searches and integer programs;
  - the level bound for n ≤ 200;
  - random-network tests of the lemmas over three seeds.

  Run `python check.py --quick` (about a second) or `python check.py`
  (about 75 s).
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
