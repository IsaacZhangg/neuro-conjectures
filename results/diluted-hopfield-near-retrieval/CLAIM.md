# Claim

## Statement tested

(Wording as in [docs/candidates.md](../../docs/candidates.md), target 34.)
Fix ξ ∈ {−1,+1}ⁿ. Draw one graph G ∼ G(n, dₙ/n), hold its adjacency
matrix A fixed, and set Jᵢⱼ = Aᵢⱼξᵢξⱼ with Jᵢᵢ = 0. Start σ(0) uniformly on
{−1,+1}ⁿ independently of G. Update all spins by the sign of their local
field, retaining the old spin at a tie. Let qₙ be the fraction of vertices
with lim_{t→∞} ξᵢσᵢ(2t) = +1. For every 0 ≤ dₙ ≤ n with dₙ → ∞ and every
ε > 0, does Pr[min(qₙ, 1 − qₙ) ≤ ε] → 1?

**Statement proved here (partial).** The conjecture itself stays open.
PROOF.md proves, for every dₙ → ∞:

- Theorem A: w.h.p. over G, from any configuration with
  |magnetization| ≥ 2κ(β)/√dₙ, the minority stays below βn at every later
  time.
- Corollary B: the conjecture holds for (dₙ) if and only if, for every
  K > 0, Pr[sup_t |mₜ| ≥ K/√dₙ] → 1.
- Theorem C and Corollary D: E[Sₜ²] ≤ 2n d^{2t}, so the magnetization stays
  below K/√d for (1/2 − η) log n/log d steps w.h.p., and near-retrieval in
  that time has probability → 0.
- Proposition E: if consensus fails with probability at least c, at the
  same ε, for infinitely many fixed degrees as n → ∞, the conjecture fails.

METHODS.md gives numerical evidence that at fixed d consensus becomes rare
as n grows. That evidence is not a proof.

## Where it comes from

Benjamini, Chan, O'Donnell, Tamuz & Tan, Stoch. Proc. Appl. (2016),
arXiv:1405.2486, Conjecture 1.5, second bullet.
