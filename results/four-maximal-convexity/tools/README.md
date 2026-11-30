# Exploratory tools

Scripts used to find the families, witnesses and certificates. check.py does
not use them. They were run with Python 3.13, numpy 2.5.5, scipy 1.18.1 and
python-sat 1.9.dev25 (boxes.py imports pysat).

- codes.py: complexes, links, minimal codes, partial wheels, sprockets,
  split-cover certificates (Prabhakar 2026, Definition 7.2).
- enum_l2526.py: enumerates minimal L25 and L26 codes up to neuron types.
- classify.py, survey.py: first passes over families.
- absorb.py: the absorption rule (Prabhakar 2026, Lemma 8.1).
- cutwheel.py: the cut-wheel search (PROOF.md, Proposition 3).
- radon.py: the Radon test (PROOF.md, Lemma 5).
- boxes.py: SAT search for realizations by integer boxes.
- tauconvex.py: box realizations of link codes (PROOF.md, Lemma 7).
- polysearch.py: simulated annealing for polygon realizations, with an exact
  rational check.
- exact3d.py, abd3d.py: exact code of polyhedra in ℝ^3, and the hand-built
  realization of C₂₅ ∪ {abd}.
