# All-pattern capacity of dense associative memory with Gaussian patterns

Can a dense associative memory (modern Hopfield network) with e^{αN} Gaussian
patterns retrieve every pattern at once exactly up to the union-bound threshold
of Lucibello and Mézard, which is (log 2)/4 at large λ?

Status: Proved
Kind: Theorem
Verification: 🟡 Partially Lean-verified: the deterministic steps of the dynamical extension (a static margin implies a contraction with a unique fixed point; the chord inequalities, the leaving lemma and exit cases (O) and (B)) are proved in Lean for any finite family of patterns (see [FORMALIZATION.md](FORMALIZATION.md)); the threshold theorem of CLAIM.md and every probabilistic step are a written proof and are not formalized. Computer-assisted part: check.py certifies the constants (λ_x and h(1/2)) with interval arithmetic (python-flint / Arb). Runnable check with recorded output; the static proof is agent-reviewed, the dynamical extension is not independently reviewed; not yet run by CI; no outside review.

## Result

Yes, under the static retrieval criterion. For every λ ∈ (0, ∞], the
all-pattern threshold equals the union bound: α_c(λ) = min(α_a(λ), (log 2)/4),
with a sharp transition (P(all retrieved) → 1 below, → 0 above). So
α_c = (log 2)/4 for all λ ≥ λ_x ≈ 0.70092, including λ = ∞, and
α_c(λ) = α_a(λ) < (log 2)/4 below λ_x (α_a is given by a Lambert-W formula).
The matching upper bound comes from one competitor beating a short pattern of
squared norm about N/2, the same configuration the union bound picks, found
by a second-moment estimate. Proof in [PROOF.md](PROOF.md).

## Dynamical extension (second version of the write-up)

This part is outside the frozen claim of CLAIM.md. It is in the second version
of the write-up ([note/](note/README.md), Section 7), and it has not been
independently reviewed, by an agent or by a person.

Let T(x) = Σ_μ a_μ(x) ξ^μ with a(x) = softmax(λ x·ξ^μ) be the update of
Ramsauer et al. (for λ = ∞, T(x) is the pattern with the largest overlap), and
let B_μ(ρ) be the ball of radius ρ√N around ξ^μ. The same threshold governs
the dynamics, for every λ ∈ (0, ∞] (Theorem 3 of the write-up):

- If α < α_c(λ), there are ρ > 0 and c > 0 such that, with probability tending
  to 1, for every pattern μ the map T sends B_μ(ρ) into itself and is
  Lipschitz there with constant at most e^{−cN}. So T has exactly one fixed
  point in B_μ(ρ), it lies within e^{−cN} of ξ^μ, one update from any point of
  the ball lands within e^{−cN} of ξ^μ, and every start in the ball converges
  to the fixed point. The balls of different patterns are disjoint.
- If α > α_c(λ), there is ρ > 0 such that, with probability tending to 1,
  some pattern μ has T(B_μ(ρ)) ∩ B_μ(ρ) = ∅. Then T has no fixed point in
  B_μ(ρ) and no trajectory has a limit point there.

Pattern by pattern (Theorem 4): a static margin γN gives the first conclusion
for that pattern at every λ. A static deficit γN gives the second if λ > 1,
or if the closest competitor dominates the noise, or if λ < 1 and the bulk of
the patterns dominates it. Two cases are open: λ = 1 with bulk-dominated
noise, and λ < 1 with bulk and closest competitor nearly tied (Remark 22).
Neither occurs at the patterns used for the threshold.

The failure side excludes fixed points only within radius ρ√N for a small ρ;
it does not say where the trajectory goes.

## Files

- [CLAIM.md](CLAIM.md): exact statement and decision rule.
- [SOURCES.md](SOURCES.md): primary source and later work.
- [NOVELTY.md](NOVELTY.md): what was already known, what is new, verdict.
- [METHODS.md](METHODS.md): proof plan, constants, numerical support.
- [check.py](check.py): entry point. `python check.py` / `python check.py --quick`.
- [PROOF.md](PROOF.md): the proof of the static threshold.
- [note/](note/README.md): the write-up as a paper (second version, PDF and
  source), with the dynamical extension, its figures and simulation code.
- [FORMALIZATION.md](FORMALIZATION.md): what the Lean module proves and where
  it differs from the write-up.
- [check-output.json](check-output.json): recorded full run.
- [REVIEW.md](REVIEW.md): review record.

## Scope and limits

The claim and its status are for the static signal-dominance definition of
retrieval (Lucibello and Mézard eqs. 6 and 86), iid standard Gaussian
patterns, N → ∞ with P = ⌊e^{αN}⌋. The dynamical definition (convergence of
the update rule from a nearby start, which is how the paper first defines
retrieval) is treated only in the extension above, which is not part of the
claim. Not spherical or binary patterns. Lean covers deterministic steps of
the extension only, for an arbitrary finite family of patterns; nothing
probabilistic is formalized. Two independent reviews of the static proof, both
by AI agents; no review of the extension; no human review.
