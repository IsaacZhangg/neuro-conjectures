# Novelty check

Checked 2026-11-30, before any other work on this target. Exa was
unreachable from this session (proxy error), so the Firecrawl research paper
index (abstracts and full-text passages) and Firecrawl web search were used
instead. Searches: feedback alignment convergence proofs for deep or
overparameterized networks; feedback alignment in the neural tangent kernel
(NTK) or lazy regime; citing papers of Song, Xu and Lafferty 2021 and of
Girotti, Mitliagkas and Gidel 2021; random backpropagation weights and global
convergence, 2022 to 2026.

## Exact statement (target 10)

"Feedback alignment with fixed random feedback weights drives training loss
to zero for wide deep ReLU networks (three or more layers) under squared
loss, as backpropagation does in the same regime." The test in
docs/candidates.md asks for a proof under stated width conditions, or an
explicit counterexample or proof of failure in that regime.

## What is known

- Lillicrap, Cownden, Tweed and Akerman 2016 (Nature Communications):
  feedback alignment, with empirical results and an analysis of linear
  networks. No convergence proof for deep nonlinear networks.
- Song, Xu and Lafferty 2021 (arXiv:2106.06044, NeurIPS): proves convergence
  of feedback alignment (random backpropagation weights) to zero training
  loss for overparameterized two-layer networks, and studies alignment. Two
  layers only.
- Girotti, Mitliagkas and Gidel 2021 (arXiv:2110.10815): convergence for
  deep linear networks. Linear only.
- Boopathy and Fiete 2022 (arXiv:2106.08453, ICML): in the infinite-width
  NTK limit, their "Align" rules, which use the feedback Jacobian of the
  network at initialization, match gradient descent. That Jacobian is the
  true one at time 0 (built from the forward weights), not a fixed random
  matrix, and the result assumes activations with bounded first and second
  derivatives, so it excludes ReLU and does not cover feedback alignment. In
  their own experiments FA does not match gradient descent.
- Bordelon and Pehlevan 2022 (arXiv:2210.02157, "The influence of learning
  rule on representation dynamics in wide neural networks"): a non-rigorous
  dynamical mean field theory for FA and other rules in wide networks; in the
  lazy limit, they find FA does most task-relevant learning in the last
  layer. No finite-width convergence theorem.
- Robertson and Koyejo 2023 (arXiv:2306.01870): a conservation law for FA
  and sufficient conditions for convergence ("alignment dominance"). They
  state that they develop no finite-width results in the kernel regime.
- Refinetti, d'Ascoli, Ohana and Goldt 2021 (arXiv:2011.12428), Launay, Poli
  and Krzakala 2019, Chu and Bacho 2023 (arXiv:2306.02325) and later
  empirical work (2023 to 2026) on alignment and its failure modes: no
  convergence theorem for deep ReLU networks.

## What we could not rule out

Full PDFs were read only through the index's passages. A theorem in a part
of a paper the index did not return, or in a paper the index does not hold,
is not ruled out.

## Verdict

Open as a rigorous finite-width theorem for ReLU networks with three or more
layers. A proof of convergence under stated width conditions, or a proof of
failure, counts as new work. The non-rigorous lazy-limit picture of Bordelon
and Pehlevan is credited wherever it is used.
