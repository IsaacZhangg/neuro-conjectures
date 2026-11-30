# Methods

## Model or data

CTLNs on small directed graphs. No data.

## Reduction

In a simply-embedded directional cycle every node of τi sends edges to all
of τ(i+1) or to none of it (its forward flag), and to all of τ(i-1) or to
none of it (its back flag), and to no other component. Let z_i be the fixed
point of G|τi on σi at θ = 1, s_i its total activity, and e(i, i-1) and
e(i, i+1) the mass of z_(i-1) on its forward senders and of z_(i+1) on its
back senders. On each σi the global fixed point, if any, is c_i z_i, and the
union σ is in FP(G) if and only if the solution of (I - Γ)c = θ1 is positive,
where Γ_ii = 0, Γ_il = -(1 + δ)s_l + (ε + δ)e(i, l) for adjacent l and
Γ_il = -(1 + δ)s_l otherwise. (The outside conditions inside each component
follow from the local ones, and the outside conditions for nodes of other
components follow from simple embedding.) The same scaling appears in Lemma 4
of arXiv:2606.07336.

check.py tests this reduction against brute-force enumeration of FP(G) on
random directional cycles.

## Search

Random simply-embedded cycles with 3 to 5 components of 1 to 4 nodes, random
internal edges and random forward and back flags. Each adjacent pair is tested
for directionality (Definition 2.3, every subset checked). Degenerate cases
(a singular principal matrix, or a fixed point coordinate or outside input
within 1e-10 of zero) are skipped. Cycles in which every component has a
unique fixed point are skipped, since Proposition 1.7 of the source covers
them. Parameters: (ε, δ) = (0.25, 0.5), (0.01, 0.02), (0.32, 0.5),
(0.001, 10), (0.6, 2), (0.09, 0.1), (0.1, 0.5), (0.74, 3), with θ = 1 (θ
scales out). The main sweep ran 400,000 random draws per setting; check.py
reruns a smaller version.

## Uncertainty

A numerical search can find a counterexample but cannot prove the
conjecture. Small or near-degenerate cases may be missed by the tolerance.
