# Proofs

Notation. G ∼ G(n, p) with p = d/n and d = dₙ. N(v) is the neighbourhood
of v, deg v = |N(v)|, and e(v, U) = |N(v) ∩ U|. A configuration is
y ∈ {−1,+1}ⁿ; with yᵢ = ξᵢσᵢ the memory dynamics of CLAIM.md becomes
majority dynamics,

  yᵢ(t+1) = sgn hᵢ(t) if hᵢ(t) ≠ 0, yᵢ(t+1) = yᵢ(t) if hᵢ(t) = 0,
  hᵢ(t) = Σⱼ Aᵢⱼ yⱼ(t).

Bₜ = {i : yᵢ(t) = −1} is the minus set, Sₜ = Σᵢ yᵢ(t) and mₜ = Sₜ/n. In
the target y(0) is uniform and independent of G. "With high probability"
(w.h.p.) means with probability → 1 as n → ∞. Throughout d ≤ n. Lemmas 1
and 5 and the first part of Theorem C hold for every graph; Lemmas 2 to 4,
Theorem A and Corollary B assume d → ∞; Corollary D needs only d ≥ 2 and
d^{2t+1}/n → 0.

Ballₜ(i) is the ball of radius t around i in G. The even-time limit exists:
keeping the old value at a tie is the same as y(t+1) = sgn((A + ½I)y(t)),
where A + ½I is symmetric and (A + ½I)y never has a zero coordinate
because Ay is an integer vector. So by Goles–Olivos
(1980) and Poljak–Sůra (1983) every orbit has period 1 or 2. qₙ is the
fraction of +1 in the limit along even times.

## 1. A deterministic one-step inclusion

**Lemma 1.** For every graph, configuration and time,
B_{t+1} ⊆ {v : e(v, Bₜ) ≥ deg(v)/2}.

*Proof.* hᵥ(t) = (deg v − e(v, Bₜ)) − e(v, Bₜ) = deg v − 2e(v, Bₜ). If
v ∈ B_{t+1} then hᵥ(t) < 0, or hᵥ(t) = 0 (and v ∈ Bₜ). Either way
deg v − 2e(v, Bₜ) ≤ 0. ∎

The step map is monotone (y ≤ y′ coordinatewise implies step(y) ≤
step(y′)) and odd (step(−y) = −step(y)); both are immediate from the
formula. Lemma 1, monotonicity, oddness and the locality half of Lemma 5
are also checked in Lean (FORMALIZATION.md).

## 2. The endgame: a small bias is enough at every diverging degree

Let L = {v : deg v < d/2}.

**Lemma 2.** E|L| ≤ n e^{−d/9} for n ≥ 100, so |L| ≤ βn/2 w.h.p. for every
fixed β > 0 when d → ∞.

*Proof.* deg v ∼ Bin(n−1, p) with mean μ = d(n−1)/n. Then
d/2 = (1−δ)μ with δ = 1 − n/(2(n−1)) ≥ 0.494 for n ≥ 100, and the Chernoff
bound Pr[X ≤ (1−δ)μ] ≤ exp(−δ²μ/2) gives ≤ exp(−0.12 d) ≤ e^{−d/9}.
Markov's inequality gives Pr[|L| > βn/2] ≤ 2e^{−d/9}/β → 0. ∎

**Lemma 3 (trap).** Fix 0 < β ≤ 1/(8e²) and let
d₁(β) = 16(log(e/β) + ½ log(2e/β) + 1). If d ≥ d₁(β), then with probability
at least 1 − (2e/β)e^{−βn}, every U ⊆ V with |U| ≤ βn satisfies
|X(U)| < βn/2, where X(U) = {v ∉ L : e(v, U) ≥ d/4}.

*Proof.* X(U) only grows with U, so it suffices to treat |U| = b := ⌊βn⌋
and to rule out a set X of size exactly x := ⌈βn/2⌉ with e(v, U) ≥ d/4 for
all v ∈ X. Then Σ_{v∈X} e(v, U) ≥ xd/4. That sum counts each edge with one
end in X and the other in U at most twice, so the set E(X, U) of such edges
has |E(X, U)| ≥ k := ⌈xd/8⌉. The candidate pairs number at most xb, so
|E(X, U)| is stochastically dominated by Bin(xb, p) and

  Pr[|E(X,U)| ≥ k] ≤ C(xb, k) p^k ≤ (e·xb·p/k)^k ≤ (8eb/n)^k ≤ (8eβ)^{xd/8}.

There are at most C(n,b)C(n,x) ≤ (en/b)^b (en/x)^x pairs (U, X); since
s ↦ s log(en/s) increases on [0, n], log C(n,b) ≤ βn log(e/β) and
log C(n,x) ≤ (βn/2 + 1) log(2e/β). As 8eβ ≤ 1/e, log(1/(8eβ)) ≥ 1, and the
log of the union bound is at most

  βn [log(e/β) + ½ log(2e/β) − d/16] + log(2e/β) ≤ −βn + log(2e/β)

when d ≥ d₁(β). ∎

**Lemma 4 (entry).** Fix 0 < β ≤ 1/(8e²) and put
κ(β)² = (4.6/β)(1.7 + (β/2) log(2e/β)). If d → ∞ then w.h.p. the following
holds with δ := κ(β)/√d: every U with |U| ≤ (1/2 − δ)n satisfies
|X′(U)| < βn/2, where X′(U) = {v : e(v, U) ≥ deg(v)/2}.

*Proof.* For large n, δ ≤ 1/4 and δ ≥ 1/√n. X′(U) grows with U, so take
|U| = u := ⌊(1/2 − δ)n⌋ and rule out X with |X| = x := ⌈βn/2⌉ and
e(v, U) ≥ e(v, Uᶜ) for all v ∈ X. Put sᵤ = +1 on U and −1 off U. Then

  W := Σ_{v∈X} (e(v, U) − e(v, Uᶜ)) = Σ_{pairs {a,b}} c_{ab} A_{ab},
  c_{ab} = 1[b∈X] s_a + 1[a∈X] s_b ∈ {−2, …, 2},

and W ≥ 0 on the bad event. The A_{ab} are independent Bernoulli(p), and

  E W = p Σ_{v∈X} (Σ_a s_a − s_v) ≤ p x (2u − n + 1) ≤ −xd(2δ − 2/n).

At most xn pairs have c_{ab} ≠ 0, so Var W ≤ 4xnp = 4xd, and each summand
deviates from its mean by at most 2. W ≥ 0 forces the deviation W − EW to be
at least λ₀ := 2δxd(1 − 1/(δn)) ≤ −EW. Bernstein's inequality gives
Pr[W − EW ≥ λ] ≤ exp(−f(λ)) with f(λ) = λ²/(8xd + 4λ/3), and f increases in
λ, so

  Pr[W ≥ 0] ≤ exp(−f(λ₀)) ≤ exp(−δ²xd/2.3)

for large n. Indeed λ₀ ≤ 2δxd, so the denominator of f(λ₀) is at most
8xd + 8δxd/3 ≤ (26/3)xd for δ ≤ 1/4, giving
f(λ₀) ≥ 4δ²xd(1 − 1/(δn))²/(26/3) = δ²xd(1 − 1/(δn))²/2.167, and
(1 − 1/(δn))² ≥ 0.944 once δn ≥ √n is large. The union bound over at most 2ⁿ
sets U and C(n, x) ≤ exp((βn/2 + 1) log(2e/β)) sets X has log at most

  n log 2 + (βn/2 + 1) log(2e/β) − δ²βnd/4.6
   = n [log 2 + (β/2) log(2e/β) − 1.7 − (β/2) log(2e/β)] + log(2e/β)
   ≤ −n + log(2e/β) → −∞,

since δ²d = κ(β)² and log 2 < 0.7. ∎

The constants are valid but large. For β = 1/(8e²), d₁ ≈ 144, κ² ≈ 470,
and δ ≤ 1/4 needs d ≳ 7,500. Theorem A is an asymptotic statement and says
nothing quantitative at the degrees simulated in METHODS.md (d ≤ 20).

**Theorem A (endgame).** Let dₙ → ∞ and fix 0 < β ≤ 1/(8e²). W.h.p. the
graph G has the following property. For every initial configuration and
every time s, if |Sₛ| ≥ 2κ(β)n/√dₙ, then the minority sign of time s has
fewer than βn vertices at every time t ≥ s + 1. In particular the even-time
limit (which exists, see the notation) then satisfies min(qₙ, 1 − qₙ) < β.

*Proof.* Take the w.h.p. events of Lemmas 2 to 4 (Lemma 3 applies once
dₙ ≥ d₁(β)). By oddness assume Sₛ ≥ 2κn/√d, so |Bₛ| ≤ (1/2 − δ)n.
Lemma 1 gives B_{s+1} ⊆ L ∪ X′(Bₛ), so |B_{s+1}| < βn/2 + βn/2 = βn by
Lemmas 2 and 4. If |Bₜ| ≤ βn, Lemma 1 gives B_{t+1} ⊆ L ∪ X(Bₜ), because a
vertex outside L with e(v, Bₜ) ≥ deg(v)/2 has e(v, Bₜ) ≥ d/4; Lemmas 2 and 3
give |B_{t+1}| < βn. Induction on t. ∎

**Corollary B (reduction).** For dₙ → ∞ the conjecture holds for (dₙ) if
and only if, for every K > 0,

  Pr[ sup_{t ≥ 0} |mₜ| ≥ K/√dₙ ] → 1.

*Proof.* If the conjecture holds, then w.h.p. |m₂ₜ| ≥ 1 − 2ε for large t,
which exceeds K/√dₙ eventually. Conversely, given ε ∈ (0, 1/(8e²)], apply
Theorem A with β = ε and K = 2κ(ε); larger ε follow from smaller ones. ∎

So near-retrieval at every diverging degree comes down to one question:
does the magnetization ever reach order 1/√d? The next section shows that
it cannot do so quickly.

## 3. The magnetization stays tiny for half the typical distance

**Lemma 5 (locality and oddness).** yᵢ(t) is an odd function of
y(0)|_{Ballₜ(i)}.

*Proof.* Induction on t: yᵢ(t+1) depends on yᵢ(t) and yⱼ(t) for j ∈ N(i),
and Ballₜ(j) ⊆ Ball_{t+1}(i) for those j. Oddness follows from the oddness of the
step map. ∎

**Theorem C.** For every graph G and t ≥ 0,
E[Sₜ² | G] ≤ Σᵢ |Ball_{2t}(i)|. Hence E[Sₜ²] ≤ n Σ_{k=0}^{2t} dᵏ ≤ 2n d^{2t}
for d ≥ 2.

*Proof.* Given G, the yᵢ(0) are independent fair signs. By Lemma 5 and the
symmetry y(0) ↦ −y(0), E[yᵢ(t) | G] = 0. If dist(i, j) > 2t (including
i, j in different components) then Ballₜ(i) and Ballₜ(j) are disjoint, so yᵢ(t) and yⱼ(t) are independent given G and
E[yᵢ(t)yⱼ(t) | G] = 0. The other pairs contribute at most 1 each, and the
number of ordered pairs (i, j) with dist(i, j) ≤ 2t is Σᵢ |Ball_{2t}(i)|.
Finally |Ballᵣ(v)| is at most the number of paths of length ≤ r from v, and there are
at most nᵏ candidate paths of length k, each present with probability pᵏ,
so E|Ballᵣ(v)| ≤ Σ_{k≤r} dᵏ. ∎

**Corollary D (no early near-retrieval).** Let dₙ ≥ 2, K > 0 and integers
tₙ ≥ 0 with dₙ^{2tₙ+1}/n → 0. Then

  Pr[ max_{s ≤ tₙ} |mₛ| ≥ K/√dₙ ] ≤ 4dₙ^{2tₙ+1}/(K²n) → 0.

Let Tₙ be the first time T ≥ 1 with y(T+1) = y(T−1). Unconditionally, for
every fixed ε < 1/2,

  Pr[ min(qₙ, 1−qₙ) ≤ ε and Tₙ ≤ tₙ ] → 0.

Hence, when dₙ → ∞, the conjecture implies Pr[Tₙ > tₙ] → 1 for every such
(tₙ), for example tₙ = ⌊(1/2 − η) log n / log dₙ⌋ with η > 0 fixed when
dₙ ≤ n^η.

*Proof.* Chebyshev and Theorem C give Pr[|mₛ| ≥ K/√d] ≤ 2d^{2s+1}/(K²n),
and Σ_{s≤t} d^{2s} ≤ 2d^{2t}. If Tₙ = T ≤ tₙ, the even-time limit is y(T−1)
or y(T), so qₙ = (1 + m)/2 with m ∈ {m_{T−1}, m_T}, and |m| < K/√d on the
complement of the event above. Take K = (1/2 − ε)√2; since dₙ ≥ 2,
K/√dₙ ≤ 1/2 − ε, and then (1 − |m|)/2 > 1/2 − K/√dₙ ≥ ε, which gives the
unconditional statement. For the example, d^{2tₙ+1} ≤ n^{1−2η}d ≤
n^{1−η} = o(n). ∎

For d = log n, near-retrieval therefore needs at least (1/2 − η)·
log n/log log n synchronous steps for each fixed η > 0, and so
(1/2 − o(1))·log n/log log n after a diagonal choice of η → 0. Theorem A and Corollary D isolate the
open part of the conjecture: amplifying the initial bias n^{−1/2} to
order d^{−1/2}, which takes at least half the typical graph distance.

## 4. A diagonal reformulation

Write Pₙ(d, ε) = Pr[min(qₙ, 1−qₙ) ≤ ε] on G(n, d/n).

**Proposition E.** If there are ε > 0, c > 0 and a sequence d₍ₖ₎ → ∞ with
liminf_{n→∞} Pₙ(d₍ₖ₎, ε) < 1 − c for every k, then the conjecture fails:
some dₙ → ∞ has Pₙ(dₙ, ε) < 1 − c for infinitely many n. Equivalently, the
conjecture implies lim_{d→∞} liminf_{n→∞} Pₙ(d, ε) = 1 for every ε > 0.

*Proof.* Choose n₁ < n₂ < … with P_{nₖ}(d₍ₖ₎, ε) < 1 − c (possible since the
liminf is below 1 − c) and nₖ ≥ d₍ₖ₎, and set dₙ = d₍ₖ₎ for
nₖ ≤ n < n_{k+1}. Then dₙ → ∞ and P_{nₖ}(d_{nₖ}, ε) < 1 − c for all k. ∎

So a fixed-degree statement would refute the conjecture: that for some
ε > 0 and c > 0, liminf_n Pₙ(d, ε) < 1 − c for infinitely many d, with the
same ε and c each time. The uniformity matters. Isolated vertices alone
keep min(qₙ, 1−qₙ) near e^{−d}/2, which tends to 0 with d and so gives no
uniform ε. METHODS.md and check.py give
numerical evidence for exactly that statement; it is not proved here.
