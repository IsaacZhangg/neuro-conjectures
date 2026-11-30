# Exhaustive search, three components

These scripts enumerate every labeled simply-embedded directional 3-cycle
whose components have 1 to 3 nodes (4,164 component types: internal graph,
forward senders, back senders). For each one they test every choice of local
fixed point supports with the reduced 3 × 3 system of Lemma 1 (PROOF.md).
They need numba and scipy as well as numpy.

    python exh_pairs.py     # directional pairs table, pairs3.pkl
    python exh_count.py     # cycle adjacency, D.npy and blocks3.pkl
    python exh3.py EPS DELTA

Recorded output, one line per parameter setting, in
[exhaustive-output.txt](exhaustive-output.txt). "cycles" counts labeled
cycles (each unlabeled cycle up to rotation appears 3 times); "nontrivial"
counts those with a component carrying two or more fixed points; "min_c" is
the smallest glued coefficient found. No failure was found at any setting,
as Theorem 1 predicts.
