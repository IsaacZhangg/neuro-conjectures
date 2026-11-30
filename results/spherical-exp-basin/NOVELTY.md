# Novelty check: spherical exponential memory, eventual basin boundary

Checked 2026-11-30, before any proof work.

## The target

Lucibello & Mézard, "Exponential capacity of dense associative memories",
Phys. Rev. Lett. 132 (2024) 077301 (arXiv:2304.14964). §IV shows that a
pattern is recovered in one step from cosine above θ_c-boundary, and says:
"θ_c is thus a lower bound to the size of the attraction basin, that we
conjecture to be tight." Appendix C.3 gives the spherical-pattern boundary
cos θ_c = φ_{α,1}(λ). The precise random-start version is target 33 in
docs/candidates.md.

## What is known

- The one-step computation itself (Lucibello & Mézard, §IV, Appendix C), a
  random-energy-model large-deviation calculation at physics level.
- Ramsauer et al. (arXiv:2008.02217) and Hu, Wu & Liu (arXiv:2410.23126)
  prove retrieval and capacity under separation conditions (one-step and
  local fixed-point statements); they say nothing about starts below the
  one-step boundary.
- Clark, "Transient dynamics of associative memory models"
  (arXiv:2506.05303): dynamical mean-field theory for polynomial-capacity
  dense memories; leaves exponential capacity open.
- Mimura et al. (arXiv:2506.00851) and Sumikawa & Kabashima
  (arXiv:2604.03115): DMFT for polynomial (Krotov–Hopfield, p-body) models,
  non-rigorous; they observe basins larger than the equilibrium prediction.
- Ota & Taki (arXiv:2609.10976), Petrova et al. (arXiv:2604.07401),
  Sumedha & Singh (arXiv:2607.19195): thermodynamics and landscapes, not
  trajectories from a prescribed cosine.
- Villatoro (arXiv:2608.21304): energy cells below an escape level are
  contained in basins of the attention map; deterministic, no random
  patterns, no statement about the Lucibello–Mézard boundary.
- Gayrard (arXiv:2504.04879): mixed memories as fixed points; not basins.

## What I searched

- Exa was unavailable (proxy error); Firecrawl web search and the Firecrawl
  paper index were used instead.
- Papers citing arXiv:2304.14964 in the paper index (30 found, all titles
  and abstracts read).
- Searches: "Lucibello Mézard attraction basin conjecture tight", "rigorous
  basin of attraction modern Hopfield exponential capacity", "spurious state
  energy random start iterates fail to retrieve log-sum-exp", from 2024 on.

## Verdict

Open. No trajectory-level statement for either side of the boundary was
found. In particular nothing proves that starts below φ fail after
arbitrarily many steps. A proof of either side, or of the failure side in
part of the retrieval phase, would be new. The above-boundary side is close
to the one-step computation and would count as a rigorous version of it plus
an invariance argument, not as a new idea; the below-boundary side is the
real gap.

## Verdict after the work (2026-11-30)

New, partial. No proof of either side was found before the work. Theorem A
(u > φ) is a short rigorous version of the source's one-step computation
plus invariance of a ball around the pattern; Theorem B (u < φ on part of
the regime) and its ray approximation are new as far as we found.
