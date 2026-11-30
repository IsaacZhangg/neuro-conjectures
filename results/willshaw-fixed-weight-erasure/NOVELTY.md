# Novelty check: fixed-activity Willshaw memory, one-step erasure threshold

Checked 2026-11-30, before any proof work.

## The target

Gripon, Heusel, Löwe & Vermet, "A comparative study of sparse associative
memories", J. Stat. Phys. 164 (2016) 105–129 (arXiv:1512.08892). Theorem 4.3
proves, for the Willshaw model with i.i.d. Bernoulli(c/N) coordinates,
c = log N, M = αN²/(log N)² and the winner-take-all decoder with threshold
h₍₁₎ (the maximum score), that one-step retrieval of a fixed message from a
copy with ρ log N of its ones erased succeeds with probability → 1 for
α < −log(1 − e^{−1/(1−ρ)}) and fails with probability → 1 above it.
Remark 4.4: "We can naturally expect the same results in the case where
exactly c neurons are active in each stored message, but properties of
independence are lacking to prove such results in this situation."
The fixed-weight version is target 32 in docs/candidates.md.

## What is known

- The Bernoulli-coordinate version: Theorem 4.3 of the source.
- Löwe & Vermet, "On associative neural networks for sparse patterns with
  huge capacities" (arXiv:2603.26217, v2 Sep 2026) study higher-order
  Willshaw and Amari models and say of the fixed-weight ensemble: "We do not
  consider this fixed-weight ensemble here." Their results are fixed-point
  stability only, with no erasures.
- Knoblauch (2024, arXiv:2412.18349) discusses constant-activity patterns in
  Bayesian auto-association numerically and heuristically; no threshold
  theorem of this kind.
- Heusel & Löwe (2017, arXiv:1711.08626, BEG model) and the other papers
  citing the source in the citation index do not treat the fixed-weight
  Willshaw erasure threshold.

## What I searched

- Exa web search was unavailable this session (proxy error); Firecrawl web
  search was used instead, with queries on fixed-weight / constant-weight /
  "exactly c" active neurons, Willshaw retrieval thresholds and erasures.
- Firecrawl paper index: full text of arXiv:1512.08892 and arXiv:2603.26217;
  papers citing arXiv:1512.08892 (12 found in the index); searches for
  sharp one-step retrieval thresholds with uniform random subsets.

## Verdict

Open as far as we found. No proof or disproof of the fixed-weight threshold,
for any ρ, turned up. Confidence: medium-high (the citing literature is small
and the 2026 follow-up by two of the authors explicitly leaves the ensemble
aside).
