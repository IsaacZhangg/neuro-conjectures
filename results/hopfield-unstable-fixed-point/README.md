# The unstable fixed point near a separated pattern polytope is unique

Beise (Theorem 3.1 of arXiv:2603.27804) proved that, when a group J of stored
patterns and every facet of their polytope P are separated from the other
patterns, the modern continuous Hopfield map f_β has a fixed point in a thin
prism around a shrunken copy P_η of P, and that it is unstable. He left open
whether that fixed point is unique (Section 5), noting that extra assumptions
might be needed. They are not: the fixed point is unique, it sits within
O(1/β) of the circumcenter of P, and its Morse index is exactly dim P.

Status: Proved
Kind: Theorem
Verification: ⬜ No Lean formalization. Written proof with multi-seed numerical checks and recorded output.

## Result

**Theorem 1.** If J is separated, then for every η ∈ (0, 1) there are ε₀, β₀
and K such that for 0 < ε ≤ ε₀ and β ≥ max(β₀, K log(1/ε)), f_β has at most
one fixed point in P_η + εC: exactly one if the circumcenter c of P lies in
relint P_η, none if c ∉ P_η.

**Lemma 2.** If every facet of P is separated, then c ∈ relint P. So under
Beise's hypotheses every η close enough to 1 works, and the answer to the
open question is **Yes**, with β(ε) = O(log(1/ε)).

**Theorem 2.** That fixed point is a nondegenerate saddle of the energy of
Morse index dim P (dim P Jacobian eigenvalues of order β, the rest near 0).

**Theorem 3.** If every critical point of the distance function to the
pattern set is nondegenerate, then for large β the fixed points of f_β in all
of ℝᵈ correspond one to one to those critical points, with matching indices.

The facet hypothesis is used only to place c inside P, and is strictly
stronger than that: a tetrahedron with c ∈ relint P and a non-separated facet
is in [PROOF.md](PROOF.md).

The proof splits x − c into a part y along P and a part z across it. The
outside patterns carry weight at most (n − |J|)e^{−βγ}, so the equation along
P becomes ∇Φ(βy) ≈ y for the log-sum-exp potential Φ of the centred vertices.
Since ∇Φ maps onto the interior of P − c, βy stays bounded, and in the
variable u = βy the equation is a contraction near the minimizer of Φ.

Open: degenerate critical points (c on the boundary of a face, or extra
patterns tied there) and the boundary case c ∈ relbd P_η.

## Files

- [CLAIM.md](CLAIM.md): the statement, decision rule and answer.
- [PROOF.md](PROOF.md): Lemmas 1 and 2, Theorems 1 to 3, the example.
- [METHODS.md](METHODS.md): proof outline and what each numerical check does.
- [check.py](check.py) and [fplib.py](fplib.py): numerical checks
  (`uv venv && uv pip install -r requirements.txt`, then `python check.py --quick`
  or `python check.py`); [check-output.json](check-output.json) is the full run.
- [NOVELTY.md](NOVELTY.md), [SOURCES.md](SOURCES.md), [REVIEW.md](REVIEW.md).
