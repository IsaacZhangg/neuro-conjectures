# Methods

## Plan (fixed before the search)

A counterexample must have a restriction that is not open convex and a
restriction (or a direct argument) that is not closed convex, and it must stay
locally good. The plan was to glue a five-neuron code that is not open convex
to one that is not closed convex over as many shared neurons as possible, by
fiber product, and test local goodness exactly. The decision rule is in
CLAIM.md.

## What the code does

All computation is exact set arithmetic on bitmasks (Python standard library,
`codes.py`).

1. **Local goodness.** For every intersection of facets of Δ(C) that is not a
   codeword, the link is computed. A greedy search for elementary collapses
   (remove a free face together with its unique coface) is run; if it reaches
   a single vertex the link is contractible, and the sequence is recorded and
   replayed by an independent checker (`verify_collapse`). If it gets stuck,
   reduced Betti numbers over GF(2) are computed: a nonzero one is a local
   obstruction; all zero leaves the face undecided. For the codes reported
   here no face was undecided.
2. **Not closed convex.** `descent_certificates` searches for codewords and
   neurons (τ, α, β, i, j, k, l) satisfying the covering conditions of the
   argument in PROOF.md, Section 4 (written out in the docstring). Each
   certificate is a complete proof that the code is not closed convex. As a
   sanity check, it finds none for C4 and for Example 2.2 of the primary
   source, which are closed convex.
3. **Search** (`tools/glue_search.py`). For each code N of the 512-member
   family on Δ(C4) that is not open convex, each M in {C6, C10, C15}, each
   choice of shared neurons S in N and each way of placing M's neurons on S
   and two new neurons, if N|_S equals M|_S the fiber product is formed and
   tested for local goodness. Overlap 4 (six neurons in total) is run the same
   way.
4. **Six neurons** (`tools/six_par.py`). Every six-neuron code whose
   restriction to neurons 1 to 5 is exactly C4 (each nonempty C4 word appears
   without neuron 6, with it, or both, and {6} is in or out: 2·3¹¹ = 354,294
   codes) is tested for a descent certificate and then for local goodness.
   Result: none passes both (run on 2026-11-30, 4 processes, about 20
   minutes; output `tools/six_c4_output.json`, an empty list).

## Deviations from plan

None in the method. The six-neuron search (item 4) was added after the
seven-neuron counterexample was found, to probe the remaining case.
