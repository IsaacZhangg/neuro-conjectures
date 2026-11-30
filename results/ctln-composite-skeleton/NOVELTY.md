# Novelty check

Checked 2026-11-30 (Firecrawl web search and scrape, the arXiv API, Semantic
Scholar citation lists via Firecrawl's Alexandria providers, full text of the
papers below). Exa was unreachable from this session (proxy error), so it was
not used.

## Exact statement

Curto, Geneson & Morrison, "Fixed points of competitive threshold-linear
networks", Neural Computation 31(1) 2019, arXiv:1804.00794 (v2), Conjecture
5.8: "Let G be a composite graph whose skeleton Ĝ is a permitted motif. Then G
is a permitted motif if and only if every component G_i is permitted." The
forward direction is their Theorem 5.2 ("one bad apple spoils the bunch"). The
open part is the backward direction: permitted skeleton and permitted
components imply a permitted composite (target 92 of docs/candidates.md).

## What is known

- The source proves the backward direction for disjoint unions, clique unions
  and cyclic unions (Theorem 5.7, skeleton an independent set, a clique or a
  cycle) and for the two skeletons of its Lemma 5.18 (uniform in-degree 2).
  It gives no other evidence for the conjecture.
- The published version (Neural Computation, doi:10.1162/neco_a_01151) keeps
  the same wording (search snippets of the publisher page; the PDF is
  paywalled and was not read, so the published numbering is unconfirmed).
- Curto, Geneson & Morrison, "Stable fixed points of CTLNs" (arXiv:1909.02947,
  Adv. Appl. Math. 2024), Section 5, restates the forward direction only.
- Curto & Morrison, "Graph rules for recurrent neural network dynamics",
  extended version arXiv:2301.12638: the open-questions section does not list
  this conjecture.
- Parmelee, Londoño Álvarez, Curto & Morrison, arXiv:2107.10244 (SIADS 2022):
  simply-embedded partitions; Theorem 1.4 is forward only; Theorem 3.8 is an
  equivalence only for strongly simply-embedded partitions (each node projects
  to all or none of each other component), which excludes general skeletons.
  Their Conjecture 1.6 (directional cycles) is a different statement.
- Londoño Álvarez, PhD thesis (arXiv:2410.11012, 2024) and arXiv:2606.07336
  (2026): forward-only results for simply-embedded / low-rank gluing, and an
  equivalence for rank-1 gluing (again the strongly simply-embedded case).
  Neither mentions Conjecture 5.8.
- Egas Santander et al., arXiv:2102.11437 (nerve theorems), Parmelee et al.,
  arXiv:2109.03198 (core motifs), Geneson arXiv:2511.05517 and
  arXiv:2607.21396 (counterexamples to other CTLN conjectures), Curto
  arXiv:2510.05098, Lienkaemper & Ocker arXiv:2506.06234: nothing on this
  conjecture.
- About 50 citing papers of arXiv:1804.00794 (Semantic Scholar) checked by
  citing context: none mentions the conjecture, a counterexample or a proof.
- The reduction used here (Lemma 1 of PROOF.md: an N × N skeleton system with
  diagonal entries 1/s_i given by the components' total activity) is not stated
  in these papers. Its key ingredient, that a component's Cramer determinants
  all scale by one common factor inside a composite graph, is the source's
  simply-added lemma (Theorem 3.4 and Lemma 5.9), so the reduction is a short
  new step on known factorization results.

## What we could not rule out

The published Neural Computation PDF and lecture notes outside arXiv were not
read. Geneson has recently refuted other CTLN conjectures, so parallel work is
possible.

## Verdict

Open: no proof, counterexample or change of the backward direction found
through 30 November 2026. A counterexample or a proof for new classes of
skeletons counts toward the goal.
