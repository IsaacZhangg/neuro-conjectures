# Novelty check

Checked 2026-11-30 (Firecrawl research paper index: full-text passages of
arXiv:2107.10244, arXiv:2410.11012 and arXiv:2606.07336; citation search for
papers citing arXiv:2107.10244; Firecrawl web search for "simply-embedded
directional cycle"). Exa was unreachable from this session (proxy error), so
it was not used.

## Exact statement (target 26)

Parmelee, Londoño Álvarez, Curto and Morrison, "Sequential attractors in
combinatorial threshold-linear networks", SIAM J. Appl. Dyn. Syst. 2022
(arXiv:2107.10244), Conjecture 1.6: let G be a directional cycle (Definition
2.9: each G|τ(i-1)∪τ(i) is directional with direction τ(i-1) → τ(i), in the
sense of Definition 2.3, and there are no edges between nonadjacent
components) whose components form a simply-embedded partition
{τ1 | ... | τN}. Then σ ∈ FP(G) if and only if σ ∩ τi ∈ FP(G|τi) for all i.
The forward direction is their Theorem 1.5. The open part is the converse:
every union of nonempty component supports, one per component, is a fixed
point support of G.

## What is known

- Theorem 1.5 (forward direction) and Proposition 1.7 (the converse when every
  component has a unique fixed point), in the source paper. The paper says
  the cyclic-union induction does not carry over ("induction cannot be used to
  prove the conjecture") and reports random tests of over 10,000 graphs with
  3 to 5 components of up to 4 nodes each, all consistent with the conjecture.
- Cyclic unions (Curto, Geneson, Morrison 2019, Theorem 13): the full
  characterization, which is the special case with all forward edges and no
  back edges.
- Londoño Álvarez, dissertation (arXiv:2410.11012): repeats the
  simply-embedded menu theorem and proves results for simple linear chains and
  strongly simply-embedded partitions. No proof or counterexample for
  simply-embedded directional cycles was found in the passages read.
- Londoño Álvarez 2026 (arXiv:2606.07336): low-rank gluings (which include
  simply-embedded partitions) give the forward menu; Lemma 4 there says a
  union of local supports, one per component, is global exactly when it is
  permitted. A full characterization is proved only for rank-1 gluings
  (strongly simply-embedded partitions) and generalized cyclic unions. A
  directional cycle with a strongly simply-embedded partition has no edges
  between components, so is not directional; the rank-1 result does not
  cover the conjecture.
- Londoño Álvarez, Morrison, Curto, Neural Computation 2026 (PMC13110848),
  journal version of the dissertation material: nothing indexed on this
  conjecture.
- Other citing work found (Geneson's CTLN counterexamples arXiv:2511.05517 and
  arXiv:2607.21396; Curto arXiv:2510.05098; Lienkaemper and Ocker
  arXiv:2506.06234) is about other questions.

## What we could not rule out

Full PDFs could not be downloaded from this session (arXiv refused the
proxy); passages were read through the paper index. A result in a part of the
dissertation that the index did not return is not ruled out.

## Verdict

Open. A proof of the converse, a proof for a new class of directional cycles,
or a counterexample counts as new work.
