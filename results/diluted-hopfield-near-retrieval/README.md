# Diluted one-pattern Hopfield memory: near-retrieval at every diverging mean degree

A single pattern ξ is stored on a sparse random graph G(n, d/n), and every
neuron takes the sign of its local field, keeping its value at a tie. After
multiplying by ξ this is majority dynamics on G(n, d/n) from a uniform
random start. Benjamini, Chan, O'Donnell, Tamuz and Tan conjectured that,
for every d → ∞, the limit agrees with ξ or −ξ except on a vanishing
fraction of sites with high probability. It is proved for d ≥ n^ε (Goel &
Sah 2026) and open below every power of n.

This folder does not settle the conjecture. It proves three things that
hold at every diverging degree and gives numerical evidence on the open
part:

- **Endgame (Theorem A).** For every dₙ → ∞, w.h.p. the graph has this
  property: from any configuration whose magnetization reaches
  2κ(β)/√dₙ, the minority stays below βn forever. So the conjecture is
  equivalent to the magnetization ever reaching order 1/√d (Corollary B).
  This extends Zehmakan's random-start result for p ≥ (1+ε) log n/n to all
  diverging degrees and all configurations.
- **No early retrieval (Theorem C, Corollary D).** The magnetization stays
  o(1/√d) for (1/2 − η) log n/log d steps, so near-retrieval needs at
  least that many steps; at d = log n that is about ½ log n/log log n.
- **Diagonal form (Proposition E).** Failure of consensus at fixed large
  degree, uniformly in d, would refute the conjecture.
- **Numerics (METHODS.md).** At fixed d = 8 and 10, the consensus fraction
  falls as n grows (at d = 8: 81%, 47%, 6% at n = 10⁴, 10⁵, 10⁶). Failed
  runs freeze with essentially no amplification. This points to the
  conjecture possibly failing at very slowly growing d, but it is not
  proved, and growth of the amplification gain with d leaves the question
  open.

Status: Partial
Kind: Theorem
Verification: 🟡 Lean checks the deterministic step lemmas (Lemma 1,
monotonicity, oddness, locality); the probabilistic theorems are written
proofs with an independent AI agent review.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement tested and what is proved here.
- [PROOF.md](PROOF.md): Lemmas 1 to 5, Theorems A and C, Corollaries B and
  D, Proposition E.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module checks.
- [METHODS.md](METHODS.md): exact small-graph checks, fixed-degree scans
  and damage-spreading runs.
- [check.py](check.py) and [check-output.json](check-output.json): the
  checks and recorded results; `python check.py --quick` for CI.
- [REVIEW.md](REVIEW.md), [SOURCES.md](SOURCES.md),
  [requirements.txt](requirements.txt).
