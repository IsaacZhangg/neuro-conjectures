# Diagonal Lyapunov stability with unequal leak rates

Betteti, Retnaraj, Davydov, Cortés and Bullo conjectured (Conjecture 1 of
arXiv:2512.05252, restated as Conjecture 1 of arXiv:2604.16710, where it is
called long-standing) that a linear-threshold network
ẋ = −Dx + clip₀¹(Wx + u) whose matrix W − D is Lyapunov diagonally stable
has, for every input, a unique equilibrium that is Lyapunov stable and
attracts the whole box ∏[0, 1/dᵢ], even when the leak rates in D differ. It
was known when D and W commute (so for D ∝ I). We prove it for every positive
diagonal D.

Status: Proved
Kind: Theorem
Verification: 🟡 Partially Lean-verified (see [FORMALIZATION.md](FORMALIZATION.md)). The calculus and ODE steps are in the written proof, with numerical checks and recorded output.

## Result

**Theorem.** Let D = diag(dᵢ) with every dᵢ > 0 and let P be positive
diagonal with P(W − D) + (W − D)ᵀP = −2M, M ≻ 0. For every u the network has
exactly one equilibrium x* in X = ∏[0, 1/dᵢ], x* is Lyapunov stable relative
to X, and every solution starting in X converges to x*.

With y = Dx, g = (W − D)x + u and v = ẋ = clip(y + g) − y, the function

    V = Σᵢ pᵢ (gᵢvᵢ − vᵢ²/2)

(a weighted Fukushima regularized gap function) is C¹, at least
½Σᵢpᵢvᵢ², zero only at x*, and satisfies

    V̇ = −vᵀMv − Σᵢ pᵢdᵢ vᵢ(gᵢ − vᵢ) ≤ −vᵀMv.

The leak rates appear only in the second term, which has a fixed sign because
each vᵢ is the projection of gᵢ onto an interval containing 0. LaSalle's
principle finishes the proof.

Not covered: Betteti et al.'s more general form with other increasing,
slope-restricted activations, and exponential convergence.

## Files

- [CLAIM.md](CLAIM.md): the statement, decision rule and result.
- [PROOF.md](PROOF.md): the full proof.
- [NOVELTY.md](NOVELTY.md): what was known before and what is new.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module proves.
- [METHODS.md](METHODS.md): how the work was done, including the failed
  counterexample search.
- [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
- [check.py](check.py): numerical checks of every lemma and of convergence.
  `pip install -r requirements.txt`, then `python check.py` (about 15 s);
  output in [check-output.json](check-output.json).
