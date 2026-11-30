# Diluted one-pattern Hopfield memory: near-retrieval at every diverging mean degree (work in progress)

A single pattern ξ is stored on a sparse random graph G(n, d/n), and every
neuron takes the sign of its local field, keeping its value at a tie. After
multiplying by ξ this is majority dynamics on G(n, d/n) from a uniform
random start. Benjamini, Chan, O'Donnell, Tamuz and Tan conjectured that,
for every d → ∞, the limit agrees with ξ or −ξ except on a vanishing
fraction of sites with high probability. It is proved for d ≥ n^ε (Goel &
Sah 2026) and open below every power of n. This folder holds work on
target 34. Nothing is claimed yet.

Status: Open
Kind: Theorem
Verification: ⬜ No Lean formalization yet.

## Files

- [NOVELTY.md](NOVELTY.md): novelty check, committed before the work.
- [CLAIM.md](CLAIM.md): the statement.
- [METHODS.md](METHODS.md), [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
- [check.py](check.py): placeholder; runs the dynamics on a few small graphs.
