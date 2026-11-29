# Novelty check

Checked 2026-11-29 (Firecrawl web search, Firecrawl research paper index for
"proper sources die combinatorial threshold-linear networks" and citing work of
the CTLN papers, arXiv HTML of the newest CTLN papers). Exa was unreachable
from this session (proxy error), so it was not used.

## Exact statement

CTLN on a simple directed graph G with n nodes:
dx_i/dt = -x_i + [ sum_j W_ij x_j + theta ]_+, with W_ii = 0, W_ij = -1 + eps
if j -> i, W_ij = -1 - delta if j does not send to i, and legal parameters
delta > 0, theta > 0, 0 < eps < delta/(delta + 1). A proper source j has no
incoming edges and at least one outgoing edge. Conjecture: x_j(t) -> 0 as
t -> infinity for every initial condition in the nonnegative orthant.

## What is known

- Curto and Morrison 2023, "Graph rules for recurrent neural network
  dynamics" (Notices AMS; extended version arXiv:2301.12638), Section 7.1,
  Open Question 13: "In numerical experiments, we have observed that proper
  sources of CTLNs always seem to 'die' ... Can we prove this? Some progress on
  this question was made in [Lie22], but the general conjecture remains open."
- Fixed points only: a proper source is never in a fixed point support (Rule
  4(i); Curto, Geneson, Morrison 2019, Neural Computation 31(1); graphical
  domination, Curto, Geneson, Morrison 2024, Adv. Appl. Math.). This says
  nothing about trajectories that do not converge.
- [Lie22] = C. Lienkaemper, PhD thesis, Penn State 2022, "Combinatorial
  geometry of neural codes, neural data analysis, and neural networks". Its
  abstract says Chapter 10 proves that if G is a directed acyclic graph, all
  trajectories approach a fixed point. With Rule 4(i) this gives the conjecture
  for DAGs. Chapter 9 shows a set of chambers of the nullcline arrangement is
  attracting. The PDF could not be downloaded from this session (host refused),
  so any further special cases proved there are not ruled out; see below.
- Curto 2025 (arXiv:2510.05098): removing a dominated node keeps the fixed
  point set (a proper source with an out-neighbour is dominated). The paper
  says the matching dynamic statement is intuition only: "We do not have a
  precise formulation or proof of this observation."
- Geneson, arXiv:2511.05517 and arXiv:2607.21396: counterexamples to other
  CTLN conjectures (stable non-minimal fixed points; target-free cliques).
  Not about sources.
- Other 2025 to 2026 CTLN work found (Hawkes mean-field arXiv:2506.06234;
  low-rank gluing arXiv:2606.07336; Dale networks arXiv:2211.08618) is about
  fixed points or other models. No proof or counterexample for sources found.

## What we could not rule out

The full text of [Lie22] (only the abstract was read). If it proves more than
the DAG case, our credit line will be updated.

## Verdict

Open for general graphs (known for DAGs through [Lie22]). New work here counts
toward the goal: a proof for all graphs, a proof for a new class of graphs or
parameters, or a counterexample.
