# Strict saddles of the predictive coding energy: the conjecture is false

Innocenti et al. (2024) conjectured that every saddle of the equilibrated
predictive coding energy of a deep linear network is strict. We give explicit
non-strict saddles, the smallest in a 1-1-1 network on two data points, and
prove the conjecture for generic noisy data and for networks with a wide last
hidden layer.

Status: Disproved
Kind: Theorem
Verification: 🟡 Partially Lean-verified: the counterexample (Theorem 3) is proved in Lean; the other theorems have written proofs and numerical checks with recorded output. Agent review only.

## Result

**Counterexample (Theorem 3).** One input, one hidden unit, one output, data
x = (1, −1), y = (1, 1). The equilibrated energy is

F*(w_1, w_2) = (1 + w_1² w_2²) / (2(1 + w_2²)).

At (w_1, w_2) = (1, 0) the gradient and the Hessian are both zero, and
F* − ½ = w_2²(w_1² − 1)/(2(1 + w_2²)) takes both signs in every
neighbourhood. So (1, 0) is a saddle whose Hessian has no negative
eigenvalue.

**Every depth (Theorem 4).** The same happens for any depth whenever
XYᵀ = 0 (Σxy = 0) and Σyy ≠ 0, and the last hidden layer is no wider than
rank X and every earlier hidden layer.

**Where the conjecture is true.**

- Generic noisy data (residual covariance Σ_res ≻ 0, Σxy ≠ 0), any
  architecture: every critical point has W_L = 0 and a Hessian with a negative
  eigenvalue, so every saddle is strict and there are no local minima at all
  (Theorem 2).
- Any data, when the last hidden layer is wider than the input or than some
  earlier hidden layer: every critical point is a global minimum or has a
  negative Hessian eigenvalue (Corollary 6).

For data with XYᵀ = 0 and Σyy ≠ 0 the two results meet: a non-strict saddle
exists if and only if n_{L−1} ≤ min(rank X, n_1, …, n_{L−2}).

## Files

- [CLAIM.md](CLAIM.md): the conjecture, the reading used, the decision rule.
- [PROOF.md](PROOF.md): full proofs.
- [NOVELTY.md](NOVELTY.md): what was known and what was searched.
- [SOURCES.md](SOURCES.md): references.
- [METHODS.md](METHODS.md): how the results were found and what check.py
  checks.
- [check.py](check.py): numerical checks. `pip install -r requirements.txt`,
  then `python check.py` (full) or `python check.py --quick`.
- [check-output.json](check-output.json): recorded full run.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module proves.
- [REVIEW.md](REVIEW.md): review record.

## Scope and limits

- The counterexamples need degenerate data, XYᵀ = 0. For such data the
  non-strict saddles sit at global minimisers of the squared-error loss
  (P = 0), so they are created by the equilibration and do not bear on the
  source's motivating picture, that saddles of the loss become strict in the
  equilibrated energy. The data do satisfy the source's standing assumption
  Σyy ≻ 0, and the conjecture as written has no data condition.
- They are not robust: any small change of the data that makes Σxy ≠ 0 and
  Σ_res ≻ 0 leaves only strict saddles (Theorem 2). So the conjecture is false
  as stated but true for generic noisy data.
- Not settled: data with Σxy ≠ 0 and singular Σ_res (for example exactly
  realizable targets Y = TX) when the last hidden layer is narrow. Numerical
  searches found only strict saddles there.
- Deep linear networks only, as in the source. Nonlinear networks are not
  treated.
- Lean checks only the 1-1-1 counterexample, which is enough for the
  disproof; the positive theorems are written proofs only.
- Agent-drafted proof (Claude), agent review only; not yet checked by a person.
