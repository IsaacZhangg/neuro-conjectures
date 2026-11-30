# Proper sources always die in threshold-linear networks

In a combinatorial threshold-linear network (CTLN), a proper source is a
neuron that receives no excitatory edges but sends at least one. Curto and
Morrison observed in simulations that such neurons always fall silent and
asked for a proof (Open Question 13, 2023). It was known only for acyclic
graphs. We prove it for every graph, every legal parameter choice and every
initial condition, including networks with limit cycles or chaotic attractors.

Status: Proved
Kind: Theorem
Verification: ✅ Fully Lean-verified (see [FORMALIZATION.md](FORMALIZATION.md)). The rate statements stay in the written proof, with numerical checks of every lemma inequality and recorded output.

## Result

**Theorem 1.** In a CTLN with legal parameters (δ > 0, θ > 0,
0 < ε < δ/(1 + δ)), if j is a proper source then x_j(t) → 0 as t → ∞ for every
initial condition in the nonnegative orthant.

It follows from a more general theorem (Theorem 2 in PROOF.md) for
threshold-linear networks with off-diagonal weights in [-1 - δ, 0]: a node
that receives the strongest inhibition from every other node, inhibits some
node i at strength below 1, and has the smallest external input, decays to
zero. The upper bound ε < δ/(1 + δ) is not needed.

The proof compares the source u with one out-neighbour w. Total activity stays
above θ/(1 + δ); this caps the source's input at (1 + δ)u and gives w an input
at least as large as u's whenever the source is driven. Either w stays below u
forever, and then u + (2δ/ε)(u - w) decays exponentially, or the ratio w/u
reaches 1, after which it can only grow and log u - w/u falls at rate at least
ε, so u = O(1/t).

## Files

- [CLAIM.md](CLAIM.md): the open question and the exact statement proved.
- [PROOF.md](PROOF.md): the full proof.
- [NOVELTY.md](NOVELTY.md): what was already known and what is new.
- [SOURCES.md](SOURCES.md): references and searches.
- [METHODS.md](METHODS.md): plan, numerical checks, deviations.
- [check.py](check.py): numerical checks. `pip install -r requirements.txt`,
  then `python check.py --quick` (about 30 seconds) or `python check.py`.
- [check-output.json](check-output.json): recorded run.
- [REVIEW.md](REVIEW.md): review record.

## Limits

- The rate: exponential in one case, O(1/t) proved in the other. Simulations
  suggest exponential decay always; that is not proved.
- Merely dominated nodes (which receive excitation from some nodes) are not
  covered; the proof needs uniform strongest inhibition into the source.
- Agent-drafted proof (Claude), reviewed by an independent agent; not yet
  checked by a person.
