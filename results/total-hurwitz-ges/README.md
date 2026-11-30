# Total Hurwitzness does not force global exponential stability

Nozari and Cortés conjectured that a linear-threshold network whose matrix
−I+W has every principal submatrix Hurwitz has, for every input, a unique
globally exponentially stable equilibrium. We give a 3-neuron counterexample
with simple rational weights: the equilibrium is unique but unstable, and the
network oscillates.

Status: Disproved
Kind: Theorem
Verification: ⬜ No Lean verification. Written proof with a computer-assisted step: exact rational checks and an Arb ball-arithmetic certificate of an expanding invariant cross-section, run by check.py.

## Result

**Theorem 1** (PROOF.md). For

    W = [[ 9/10, −2,   1/10],
         [ 2,     9/10, −5 ],
         [ −10,   5,    −3 ]],      d = (51/50, −7/20, −1/2),

every nonempty principal submatrix of −I+W is Hurwitz, Assumption 1 holds,
and x* = (1/5, 1/2, 0) is the only equilibrium, for ReLU and for caps
m = (1, 1, 1). Yet x* is not Lyapunov stable: starts at distance 2ε from x*,
for every small ε, reach distance 1/20. So the sufficiency direction of
Conjecture IV.10 (arXiv:1809.01674) is false.

How it works: x* sits exactly on neuron 3's threshold, with neurons 1 and 2
in their linear range. Near x* the network is a continuous switching system
between two Hurwitz matrices (−I+W when neuron 3 is active, the same with
neuron 3's row replaced by −e₃ᵀ when it is silent). A cross-section of the
switching plane maps into itself under one turn, with expansion at least 1.36
(certified with Arb ball arithmetic), so small perturbations grow. In
simulation all 8 random starts end on one periodic orbit about 0.11 from x*.

**Novelty:** new as far as we found (NOVELTY.md). The conjecture was still
cited as open in 2026. The mechanism, two stable modes glued into an unstable
system, is classical for general piecewise-linear systems (Carmona, Freire,
Ponce and Torres); realising it in a totally Hurwitz linear-threshold network
is what refutes the conjecture.

## Files

- [CLAIM.md](CLAIM.md): the conjecture, the statement proved and the decision rule.
- [PROOF.md](PROOF.md): the full proof.
- [NOVELTY.md](NOVELTY.md): audit before the work, and an addendum after it.
- [SOURCES.md](SOURCES.md): references and searches.
- [METHODS.md](METHODS.md): how the example was found and what check.py does.
- [check.py](check.py): `pip install -r requirements.txt`, then
  `python check.py --quick` (exact checks and certificate, about 2 seconds) or
  `python check.py` (adds simulations, about 15 seconds).
  Helpers: exact_checks.py, cone_certificate.py, simulate.py.
- [check-output.json](check-output.json): recorded full run.
- [REVIEW.md](REVIEW.md): review record.

## Scope and limits

- One input d is proved. Whether GES also fails for an open set of inputs is
  not proved; simulations with d shifted slightly (x* then off the threshold)
  still oscillate, which suggests it does.
- The periodic orbit is seen only in simulation; the proof shows instability
  of x*, not the orbit.
- The necessity direction of the conjecture (proved by Nozari and Cortés) is
  untouched. A numerical search finds no diagonal Lyapunov weight for this
  −I+W (it is not Lyapunov diagonally stable), consistent with the known
  result that such stability gives GES.
- Computer-assisted: relies on Arb's matrix exponential through python-flint.
  No Lean formalization.
- Agent-drafted (Claude); see REVIEW.md for the agent review. Not yet checked
  by a person.
