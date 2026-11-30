# Methods

This is a theorem, not an empirical claim, so there is no data and no
decision rule beyond CLAIM.md. This file says how the statements were found
and what the checker does.

## Finding the families

1. tools/enum_l2526.py listed the minimal codes of the nerves L25 and L26 up
   to neuron types, and tools/survey.py sorted each family by which single
   free face makes the code convex. C₂₅ and C₂₆ are minimal codes with
   k(C) = 1 (one pairwise facet intersection inside a third facet), so their
   minimal code is not convex and the supersets are the open question.
2. For each free face s, the code C ∪ {s} was tested for convexity: first by
   max-intersection-completeness, then by searching for a realization
   (tools/polysearch.py, simulated annealing over convex polygons with an
   exact rational check; tools/boxes.py, a SAT search over integer boxes).
   This found the convex witnesses c, abd, abe for L26 and b, ace, acf for
   L25. C₂₅ ∪ {abd} had no planar witness; tools/radon.py found the Radon
   obstruction in ℝ², and tools/abd3d.py builds the realization in ℝ³ by hand
   (12 planes), checked exactly by tools/exact3d.py.
3. On the side without a witness, tools/cutwheel.py, tools/absorb.py and the
   sprocket and wire-wheel searches in tools/codes.py looked for wheels and
   absorption certificates at the largest code D_max of that side.
   tools/tauconvex.py found the box realizations of the link codes used for
   the L25 codes that contain aef.

None of these searches is part of the proof. Each witness and certificate
they found is stored or re-derived in check.py and checked exactly.

## What check.py checks

- Both families: four maximal codewords; C_min(Δ) ⊆ C.
- Convex side: MIC for C ∪ {c} and C ∪ {b}; exact polygon realizations
  (rational arithmetic, every cell of the line arrangement evaluated) for the
  other witnesses; an exact polyhedral realization in ℝ³ for C₂₅ ∪ {abd}.
- Non-convex side, at the largest code of each region: the cut wheel
  (Proposition 3), the absorption certificate (Lemma 4), no partial wheel at
  D1 and box realizations of every link code of D1 (Lemma 7), the six
  singleton rims at D_max (reading (2)), and the Radon obstruction (Lemma 5).
  Lemma 6 passes these down to every smaller code.
- Controls: the sprocket search finds the published sprocket of C2 and the
  wire-wheel search finds the published wire wheel of C_TL.
- Full mode also checks all 4096 L26 codes one by one and 300 random L25
  codes (seed 20261130) directly, without Lemma 6.

`python check.py --quick` takes about 10 seconds; `python check.py` about a
minute. Both use the standard library only.

## Deviations from plan

The first plan was to look for a counterexample to the conjecture inside
L25 and L26. The L25 codes containing aef turned out to depend on how
"has no wheels" is read (CLAIM.md), so the result states both readings
instead of choosing one.
