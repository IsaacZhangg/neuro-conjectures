# Novelty check

Checked 2026-11-30, before any proof work (Firecrawl web search, Firecrawl
research paper index including citing-paper search for arXiv:2203.12680, the
arXiv HTML of the source, and the 2025 PhD thesis of M. Dabagia on assembly
computation). Exa was unreachable from this session (proxy error), so it was
not used.

## Target

docs/candidates.md, target 17: does the continuous alpha-cap process of the
assembly calculus converge in dimension 2 or more, and is the limit always a
single ball?

## What is known

- Reid and Vempala, "The k-Cap Process on Geometric Random Graphs", COLT 2023
  (arXiv:2203.12680). Theorem 1.1 and Theorem 3.1: on [0,1], for an even,
  nonnegative, integrable, differentiable kernel g with g'(x) < 0 for x > 0,
  the only fixed points are single intervals and every start that is a
  countable union of intervals converges to a single interval. Section 4 (open
  problems), "The continuous model in higher dimension": "An interesting
  extension of our continuous model and analysis would be to consider the
  process in a higher dimensional vector space. Even in R^2 ... the behavior
  seems significantly more complicated than the case in R." For the discrete
  process they prove concentration in a small ball in any constant dimension.
- Citing work found in the index (Dabagia, Mitropolsky, Papadimitriou, Vempala
  2024, arXiv:2406.07715; Bangachev and Bresler 2024, arXiv:2408.00995) and the
  Dabagia 2025 thesis do not treat the continuous process in d >= 2.
- No paper was found that proves or disproves convergence of the continuous
  cap process in d >= 2.

## Nearby known results that this work will use or must credit

- A fixed point A of the cap process is a superlevel set of its own potential
  g * 1_A, so g * 1_A is constant on the boundary of A. For radial,
  non-increasing kernels this is the "constant nonlocal mean curvature"
  condition. Bucur and Fragala 2022 (arXiv:2202.03180) prove that such sets are
  finite unions of equal balls, and a single ball when h is positive, bounded
  and decreasing (for bounded open sets or bounded finite-perimeter sets).
  Earlier relatives: Reichel 2009 (balls via Riesz potentials), Ciraolo,
  Figalli, Maggi and Novaga 2018, Cygan and Grzywny 2024 (arXiv:2410.10199).
  So "every fixed point is a ball" is known in substance; any proof given here
  is a self-contained variant, not a new theorem, and will be credited as such.
- Monotone energies for winner-take-all and synchronous threshold dynamics
  with symmetric weights are classical (Goles-type Lyapunov functions for
  parallel Hopfield updates, which also allow only fixed points and 2-cycles).

## Verdict

Open. The dynamical question (do orbits of the continuous cap process in
d >= 2 converge, and to a single ball) has no published answer that I could
find. Work here aims at: monotonicity of an energy along orbits, absence of
cycles, convergence to a single ball for a stated kernel class and a stated
class of starts, local stability of balls, and what changes on a periodic
domain. Confidence that it is open: medium-high (the only direct statement of
the question is the source's open-problems section, and the paper's citers do
not address it).
