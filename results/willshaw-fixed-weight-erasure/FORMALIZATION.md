# Lean scope for the fixed-weight Willshaw erasure threshold

**Status: partial for the statement in CLAIM.md.**
Lean proves the deterministic part of the argument: for any family of stored
messages and any cue R contained in the stored message S₁, the one-step
decoder returns S₁ together with exactly the outside neurons that share
another message with every element of R (Lemma 1 of PROOF.md), so retrieval
succeeds iff no such neuron exists. It also proves that adding messages can
only enlarge that set, the monotonicity the Poissonization step uses. The
probabilistic statements (Proposition 2, Theorems A to C) are not
formalized. This earns 🟡.

## Modules

- [WillshawDecoder](../../lean/NeuroConjectures/WillshawDecoder.lean):
  defines the score, the decoder with ties kept and the spurious set, and
  proves Lemma 1 and the monotonicity.

## Main theorem

`NeuroConjectures.WillshawDecoder.decode_eq`: if `R ⊆ S μ₀` then
`decode S R = S μ₀ ∪ spurious S μ₀ R`. With it,
`decode_eq_self_iff` (retrieval succeeds iff the spurious set is empty) and
`spurious_mono` (the spurious set grows when messages are added).

## Differences from the source

- Messages are any finite family of subsets of `Fin N`, with no size or
  randomness assumption; the source's fixed size c and uniform sampling are
  not needed for Lemma 1.
- J is represented by the relation "some message contains both i and j",
  which is the source's J_ij = 1 (including i = j).

## What stays outside Lean

- Proposition 2 (the joint probabilities by Poissonization) and Theorems A,
  B and C are a written proof in [PROOF.md](PROOF.md), checked numerically
  by [check.py](check.py).

## Reproduce

From the repository root: `bash scripts/verify_lean.sh` (see
[lean/README.md](../../lean/README.md)). It builds every module and fails if
any declaration uses `sorry`, `native_decide` or a nonstandard axiom.
