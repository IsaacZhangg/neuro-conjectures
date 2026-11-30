# Progress notes (work in progress, not a result yet)

Status: ⬜ in progress. Nothing here is claimed until README.md, CLAIM.md and PROOF.md exist.

## 2026-11-30

- Built exact combinatorial checkers (tools/): local obstructions, partial wheels,
  sprockets, split-cover certificates (Prabhakar 2026, Def. 7.2), and the absorption
  rule (Prabhakar 2026, Lemma 8.1). All reproduce the published examples (C24 sprocket,
  L24 D_max split-cover certificates and no partial wheel).
- Enumerated type-reduced minimal L25 (392 codes, 128 with k=1) and L26 (720 codes,
  384 with k=1) codes (tools/enum_l2526.py).
- Smallest L26 family, C = {abde,abc,acd,bce,ab,ac,ad,bc,be,a,b} (types 123,124,134,23,24):
  single-face additions c, abd, abe are unobstructed (c makes the code
  max-intersection-complete); D_max = Δ \ {c, abd, abe} is non-convex by the absorption
  rule. C ∪ {cd} is non-convex by the absorption rule (pair cd, bce; μ = ab).
  Exact polygon realization of C ∪ {abd} found (realizations/real_L26a_abd.json).
- Four 6-neuron L25 families (e.g. types 123,134,12,14,23,24): D_max is non-convex by
  the absorption rule, has no local obstruction and has no partial wheel.

## 2026-11-30, later

- L26 family: all 512 non-convex members have a "cut wheel" (tools/cutwheel.py), a wheel of
  every realization, so Jeffs' conjecture holds on all 4096 codes of the family. Exact
  realization of C ∪ {abe} added.
- Smallest L25 family C = {abcd,acef,abe,bdf,ab,ac,ae,bd,a,f}: exact realizations of
  C ∪ {ace} and C ∪ {acf}; C ∪ {b} is max-intersection-complete. Of the 2^18 non-convex
  members (avoid b, abd, ace, acf), the 2^17 avoiding aef have a cut wheel; the 2^17
  containing aef have no partial wheel, and every link code of C ∪ {aef} has a convex
  relative realization (realizations/tau_D1_boxes.json, link_D1_a.json), so no tuple is a
  wheel of every realization.
- C ∪ {abd}: Radon argument (tools/radon.py) shows no convex realization in the plane,
  also for the 2^17 supersets avoiding b, ace, acf, aef. Higher dimensions open.
