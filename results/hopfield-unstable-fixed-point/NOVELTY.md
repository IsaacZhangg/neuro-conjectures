# Novelty check

Target 36 in [docs/candidates.md](../../docs/candidates.md): is the fixed
point of the modern continuous Hopfield map f_β inside the prism
(P_η)^ε = P_η + εC(P⊥) unique, for suitable η and β(ε) → ∞, under the
separation hypotheses of Beise's Theorem 3.1?

Checked 2026-11-30, before the main work.

## Source

- H.-P. Beise, *On Unstable Fixed Points in Modern Continuous Hopfield
  Networks*, arXiv:2603.27804 (v2, April 2026). Theorem 3.1 proves that the
  prism contains at least one fixed point (Poincaré–Miranda argument) and that
  every fixed point there is unstable once |J| > 1 and β is large. Section 5
  says the proof does not show these fixed points are unique and leaves the
  question open, noting that additional assumptions may be needed. Read via
  the paper's full text (Theorem 3.1, its proof and Lemma 2.4).

## Later work searched

- Villatoro, arXiv:2608.21304 (Aug 2026), basin-preserving discretizations of
  modern Hopfield retrieval: energy cells and contraction near well-separated
  patterns. It does not count fixed points near pattern polytopes.
- Schimmenti and Ciarchi, arXiv:2609.07757 (Sept 2026), bifurcation theory
  for MHN equilibria: stability and bifurcation criteria along branches for
  pattern ensembles. It does not prove uniqueness inside Beise's prisms.
- Ramsauer et al., arXiv:2008.02217: existence of stable fixed points near
  well-separated patterns and of metastable states; no uniqueness statement
  for unstable fixed points.
- Hess and Morris, arXiv:2506.05178 (zero-noise limit, Morse–Smale view of
  associative memory); Alcalde, Geshkovski and Ruiz-Balet, arXiv:2508.09628
  (hardmax attention); Koulischer et al., arXiv:2311.18434. None addresses this
  question.
- Searches of the Firecrawl paper index (citers of arXiv:2603.27804, which
  returned none; "number of fixed points modern Hopfield large β", "log-sum-exp
  energy zero temperature critical points distance function"). Exa was not
  reachable from this session.

## Related classical material

As β → ∞ the modern Hopfield energy ½|x|² − β⁻¹ log Σ exp(β⟨w_j, x⟩)
converges to ½(min_j |x − w_j|² − 1), and the critical points of the distance
function to a finite point set are classical (Grove; Lieutier; Edelsbrunner;
Reani and Bobrowski, Morse theory for the k-NN distance function). These
describe the limit object, not the finite-β fixed points, and say nothing about
how many fixed points sit near each critical point. Any use of them will be
credited.

## Verdict

Open as far as we found (confidence medium). No paper proves or refutes
uniqueness of the fixed point in Beise's prisms.
