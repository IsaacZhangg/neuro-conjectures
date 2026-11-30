# Convexity of four-maximal neural codes: a non-minimal L25 family classified

Jeffs conjectured that a neural code with at most four maximal codewords is
convex exactly when it has no local obstructions and no wheels. The open cases
are non-minimal codes in the nerve classes L24 to L28. We classify one whole
family of non-minimal L25 codes (4,194,304 codes): which members are convex,
which non-convex members have a wheel, and the exact embedding dimension of
one of them. We also re-derive a known L26 family (4096 codes) with a new
short certificate.

Status: Partial
Kind: Theorem
Verification: ⬜ No Lean verification. Computer-assisted part: check.py runs every finite check exactly (set combinatorics, GF(2) homology, rational arithmetic). Written proof and recorded output; agent review only.

## Result

**Theorem B (L25 family, new).** Let C₂₅ = {abcd, acef, abe, bdf, ab, ac, ae,
bd, a, f, ∅}. Every code D with C₂₅ ⊆ D ⊆ Δ(C₂₅) has no local obstruction, and
D is convex if and only if it contains b, abd, ace or acf.

- C₂₅ ∪ {abd} is convex in ℝ^3 (exact polyhedra) and not in ℝ^2 (a Radon
  argument), so its embedding dimension is exactly 3. The same Radon argument
  shows that no code of the family avoiding ace, acf and aef is convex in
  ℝ^2, including the max-intersection-complete code C₂₅ ∪ {b}.
- The 131,072 non-convex codes without aef have the wheel (ae, ac, f, b). It
  is not a wheel frame, a sprocket or a wire wheel.
- The 131,072 non-convex codes with aef have no partial wheel, and no tuple is
  a wheel of every realization. In the literal definition of a wheel of a code
  (Ruys de Perez, Matusevich and Shiu) they are counterexamples to the
  conjecture. In the weaker reading that every realization has some wheel,
  which Prabhakar (2026) uses, they are not. That reading is weak: a
  realization of a non-convex code has some non-convex set U_j, and then any
  tuple with rim j and the two combinatorial conditions P(i), P(ii) is
  a wheel of it.

**Theorem A (L26 family, known).** C₂₆ = {abde, abc, acd, bce, ab, ac, ad, bc,
be, a, b, ∅} is, after renaming neurons (c→1, d→2, a→3, b→4, e→5), the code C⋆
of Lienkaemper, Shiu and Woodstock, the first non-convex code with no local
obstruction. Ruys de Perez, Matusevich and Shiu (Proposition 6.11(ii))
already proved that a code with this complex is convex iff it contains c, abd
or abe (their 1, 234, 345), and that the others have a wheel frame
(Proposition 4.16). We re-derive this with a short certificate: (ad, ab, be,
c) is a wheel of every realization of each non-convex member. A brute force
over all 512 non-convex codes shows that 384 of them have no sprocket and no
wire wheel; they still have RdP's wheel frame.

How it works: the convex side comes from max-intersection-complete codes,
exact polygon and polyhedron realizations, and monotonicity (adding codewords
keeps a code convex). The non-convex side uses one idea twice. On a segment
inside a convex set U_τ, consecutive codewords are comparable, so if the
codewords containing τ split into two groups that only a codeword containing
σ₂ can join, the segment must cross U_σ₂. This is the order-forcing idea of
Jeffs, Lienkaemper and Youngs (2020), applied inside U_τ. It certifies a wheel
(we call it a "cut wheel") and, with an absorption lemma, gives a direct
non-convexity certificate. Every certificate is checked at the largest code of
its region and passes to smaller codes.

**Novelty:** Theorem B is new as far as we found (NOVELTY.md); non-minimal L25
codes had not been studied. Theorem A is RdP's result for C⋆, credited above.
The conjecture as stated is already claimed disproved in L28 (Prabhakar 2026,
unrefereed); this result does not repeat that.

## Files

- [CLAIM.md](CLAIM.md): the conjecture, the statements proved, the decision rule.
- [PROOF.md](PROOF.md): lemmas, Theorems A and B, and what is not covered.
- [NOVELTY.md](NOVELTY.md): what was known before and what is new.
- [SOURCES.md](SOURCES.md): references and searches.
- [METHODS.md](METHODS.md): how the families, witnesses and certificates were found.
- [check.py](check.py) with [fourmax.py](fourmax.py): standard library only.
  `python check.py --quick` (about 10 seconds) checks every certificate at the
  extreme codes; `python check.py` (about a minute) adds a brute-force pass over
  all 4096 L26 codes and 300 random non-convex L25 codes.
- [check-output.json](check-output.json): recorded full run.
- [realizations/](realizations/): exact rational polygons, polyhedra and boxes.
- [tools/](tools/): exploratory search scripts (not needed by check.py).
- [REVIEW.md](REVIEW.md): review record.

## Scope and limits

- One new family. Other non-minimal L25 codes, and the classes L24, L27 and
  L28, are not covered. The L26 family is RdP's (Theorem A).
- Supersets of C₂₅ ∪ {abd} are convex, but their dimension is not determined.
- The counterexamples of Theorem B count only in the literal reading of "has
  a wheel". Prabhakar's non-minimal L24 code D_max has the same status.
