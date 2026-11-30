# Proof

We prove Conjecture 1.6 of Parmelee, Londoño Álvarez, Curto and Morrison
(arXiv:2107.10244). Their Theorem 1.5 gives one direction. We prove the
other: in a directional cycle with a simply-embedded partition, every union of
local fixed point supports, one from each component, is a fixed point support
of the whole network (Theorem 1). The proof uses only two consequences of
directionality, so it proves a more general statement (Theorem 2).

## Setting and notation

G is a simple directed graph on [n]. The CTLN has W_ii = 0,
W_ij = -1 + ε if j → i and W_ij = -1 - δ otherwise, with θ > 0, δ > 0 and
0 < ε < δ/(1 + δ). We write

- h = 1 + δ,
- κ = ε + δ,
- m = h - κ = 1 - ε > 0.

For S ⊆ [n], W_S is the principal submatrix. We assume the nondegeneracy
condition of Curto, Geneson and Morrison 2019 (arXiv:1804.00794,
Definition 2.3), which the source also assumes: for every nonempty S, det(I - W_S) ≠ 0, and for
every k ∈ S the matrix obtained from I - W_S by replacing column k with θ1
has nonzero determinant. Under this condition:

- (FP) S ∈ FP(G) if and only if x_S = (I - W_S)^{-1} θ1 is positive and
  every k ∉ S has θ + Σ_{j∈S} W_kj x_j < 0.
- (ND) No coordinate of x_S is zero, by Cramer's rule. If k ∉ S, then
  θ + Σ_{j∈S} W_kj x_j ≠ 0: if it were 0, then x_S extended by x_k = 0 would
  solve the fixed point equations on S ∪ {k}, and that coordinate would be
  zero, contradicting the first point applied to S ∪ {k}.

Both facts are standard (Curto, Geneson and Morrison 2019, Section 2).

A partition {τ_1 | ... | τ_N} of [n] is simply embedded if, for every i and
every node j ∉ τ_i, either j → k for all k ∈ τ_i or j → k for no k ∈ τ_i. For
l ≠ i and j ∈ τ_l, write j ⇒ τ_i when j sends to all of τ_i.

## Lemma 1 (reduction to the components)

Let {τ_1 | ... | τ_N} be a simply-embedded partition of G (any N ≥ 2), and
σ_i ∈ FP(G|τ_i) for each i. Let z_i = (I - W_{σ_i})^{-1} 1 > 0, the local
fixed point at θ = 1, and s_i = Σ_j z_i(j). For l ≠ i, let f_il be the
fraction of the mass of z_l carried by nodes j ∈ σ_l with j ⇒ τ_i. Define the
N × N matrix A by

- A_ii = 1/s_i,
- A_il = h - κ f_il for l ≠ i.

Let σ = σ_1 ∪ ... ∪ σ_N. Then:

1. I - W_σ is invertible if and only if A is invertible.
2. σ ∈ FP(G) if and only if the solution u of Au = θ1 is positive. (By
   part 1 and nondegeneracy, A is invertible, so the solution is unique. The
   direction "u > 0 implies σ ∈ FP(G)", the only one Theorem 2 uses, holds
   for any solution u of Au = θ1.)

*Proof.* For k ∈ τ_i and j ∈ σ_l with l ≠ i, simple embedding gives
W_kj = -(h - κ·[j ⇒ τ_i]), which does not depend on k. Write g_il(j) for
this common value of -W_kj.

Take any x on σ and set, for each i,

  t_i = θ - Σ_{l≠i} Σ_{j∈σ_l} g_il(j) x_j.

The fixed point equations x = θ1 + W_σ x, restricted to the rows of σ_i, read
(I - W_{σ_i}) x_{σ_i} = t_i 1. So x_{σ_i} = t_i z_i. Put u_i = Σ_{j∈σ_i} x_j
= t_i s_i. Then

  Σ_{j∈σ_l} g_il(j) x_j = t_l Σ_j g_il(j) z_l(j) = t_l s_l (h - κ f_il) = A_il u_l.

So t_i = θ - Σ_{l≠i} A_il u_l. Since t_i = u_i/s_i = A_ii u_i, the equations
become Au = θ1. Conversely, if Au = θ1, then x_{σ_i} = (u_i/s_i) z_i solves
the fixed point equations on σ. The maps x ↦ u and u ↦ x are linear and
inverse to each other on solution sets. The same holds with θ replaced by 0,
so the kernels of I - W_σ and A have the same dimension, which proves part 1.

For part 2, assume first that σ ∈ FP(G). Then x_σ > 0, so every t_i > 0 (as
z_i > 0), and so u > 0. Conversely, assume u > 0. Then t_i = u_i/s_i > 0 and
x_σ > 0. Every node k ∉ σ lies in some τ_i \ σ_i. Its input is

  θ + Σ_{j∈σ} W_kj x_j = t_i + Σ_{j∈σ_i} W_kj x_j = t_i (1 + Σ_{j∈σ_i} W_kj z_i(j)),

because the inputs from the other components are the same for every node of
τ_i. The bracket is negative because σ_i ∈ FP(G|τ_i), applying (FP) at θ = 1.
So the input is negative, and σ ∈ FP(G) by (FP). ∎

(Lemma 1 is close to Lemma 4 of arXiv:2606.07336, which treats low-rank
gluings by the same scaling of local fixed points. We include a proof to keep
the argument self-contained.)

## The cycle matrix

Now let {τ_1 | ... | τ_N}, N ≥ 3, be a simply-embedded partition with indices
mod N and no edges between τ_i and τ_l unless l = i ± 1. For each i let

- F_i ⊆ τ_i be the nodes that send to all of τ_{i+1},
- B_i ⊆ τ_i be the nodes that send to all of τ_{i-1}.

For local supports σ_i ∈ FP(G|τ_i), let φ_i and β_i be the fractions of the
mass of z_i on F_i and on B_i. Put

- r_i = 1/s_i,
- α_i = h - κ φ_i,
- γ_i = h - κ β_i.

Then m ≤ α_i ≤ h and m ≤ γ_i ≤ h. In Lemma 1 the only nonzero fractions are
f_{i+1,i} = φ_i and f_{i-1,i} = β_i. So A has, in column l,

- γ_l in row l - 1,
- r_l in row l,
- α_l in row l + 1,
- h in every other row.

(For N = 3 there are no other rows.)

## Lemma 2 (two inequalities from one adjacent pair)

Fix i and let H = G|τ_i ∪ τ_{i+1}. Take σ_i ∈ FP(G|τ_i) and
σ_{i+1} ∈ FP(G|τ_{i+1}).

1. If σ_i ∉ FP(H), then α_i < r_i.
2. If α_i < r_i and σ_i ∪ σ_{i+1} ∉ FP(H), then r_{i+1} < γ_{i+1}.

*Proof.* Part 1. On H, the fixed point on σ_i is θz_i. Nodes of τ_i \ σ_i
receive the same input as in G|τ_i, which is negative. So by (FP) some node
k ∈ τ_{i+1} has input at least 0. Every node of τ_{i+1} receives the same
input, θ(1 - Σ_{j∈σ_i} g(j) z_i(j)) = θ(1 - s_i α_i). By (ND) it is not 0.
So 1 - s_i α_i > 0, that is, α_i < r_i.

Part 2. In H the partition {τ_i | τ_{i+1}} is simply embedded. Lemma 1 with
N = 2 gives the matrix

  A₂ = [[r_i, γ_{i+1}], [α_i, r_{i+1}]].

By part 1 of Lemma 1 and nondegeneracy, D = r_i r_{i+1} - α_i γ_{i+1} ≠ 0.
The solution of A₂u = θ1 is

  u = θ (r_{i+1} - γ_{i+1}, r_i - α_i)/D.

Its coordinates are nonzero by (ND), since a zero u_l makes x vanish on σ_l.
By Lemma 1, σ_i ∪ σ_{i+1} ∉ FP(H) means u is not positive.

- If D > 0, then u_{i+1} > 0 because α_i < r_i. So u_i < 0, which gives
  r_{i+1} < γ_{i+1}.
- If D < 0, then r_i r_{i+1} < α_i γ_{i+1} < r_i γ_{i+1}, using
  0 < α_i < r_i and γ_{i+1} > 0. So again r_{i+1} < γ_{i+1}. ∎

## Lemma 3 (cyclic matrices with ordered columns)

Let N ≥ 3, with indices mod N. Let p_l, q_l, w_l be reals with
0 ≤ p_l < q_l < w_l for every l. Let Bm be the N × N matrix whose column l
has

- p_l in row l - 1,
- q_l in row l,
- w_l in row l + 1,
- zeros elsewhere.

Then Bm is invertible and y = Bm^{-1} 1 is positive.

*Proof.* Put Y_l = w_l y_l, π_l = p_l/w_l and ρ_l = q_l/w_l, so
0 ≤ π_l < ρ_l < 1. Row j + 1 of Bm y = 1 reads

  (E_j)   Y_j + ρ_{j+1} Y_{j+1} + π_{j+2} Y_{j+2} = 1   (all j mod N).

Each equation involves three distinct indices because N ≥ 3. Choose
λ_j = (π_{j+1} + ρ_{j+1})/2. Then π_{j+1} < λ_j < ρ_{j+1}, and λ_j > 0. Let

  Q_j = {(a, b) ∈ ℝ² : a ≥ 0, b ≥ 0, a + λ_j b ≤ 1},

a closed triangle with vertices (0, 0), (1, 0) and (0, 1/λ_j). Define the
affine maps

  T_j(a, b) = (1 - ρ_{j+1} a - π_{j+2} b, a).

A sequence Y solves all (E_j) exactly when (Y_j, Y_{j+1}) = T_j(Y_{j+1}, Y_{j+2})
for all j.

*Claim: T_j maps Q_{j+1} into Q_j, with margin.* Let (a, b) ∈ Q_{j+1} and
(a', b') = T_j(a, b).

- The linear function ρ_{j+1} a + π_{j+2} b is at most its largest value on
  the vertices of Q_{j+1}, which is μ_j = max(ρ_{j+1}, π_{j+2}/λ_{j+1}) < 1.
  So a' ≥ 1 - μ_j > 0.
- b' = a ≥ 0.
- a' + λ_j b' = 1 - (ρ_{j+1} - λ_j) a - π_{j+2} b ≤ 1, with strict
  inequality when a > 0, because ρ_{j+1} - λ_j > 0.

Let Φ = T_1 ∘ T_2 ∘ ... ∘ T_N (indices mod N, so T_N acts first, on Q_1).
By the claim, Φ maps Q_1 into Q_1. Moreover Φ(Q_1) lies in the interior of
Q_1. The last map T_1 has an input (a, b) = T_2(·) with a > 0, by the first
point of the claim applied to T_2. So the output (a', b') of T_1 has a' > 0,
b' = a > 0 and a' + λ_1 b' < 1.

Fixed points of Φ correspond one to one to solutions Y of (E): from a fixed
point P = (Y_1, Y_2), apply T_N, T_{N-1}, ... in turn to define Y_N, ..., Y_3.
The fixed points form an affine subspace of ℝ².

- *Existence.* Φ is an affine map of the compact convex set Q_1 into
  itself. So it has a fixed point (Brouwer's theorem, or for an affine map,
  any limit point of the averages (1/n) Σ_{k<n} Φ^k(P_0)).
- *Uniqueness.* The fixed points of the affine map Φ form an affine
  subspace containing the fixed point P* ∈ Q_1 found above. Suppose it is not
  a single point. Then it contains a line L through P*, and L ∩ Q_1 is a segment whose endpoints lie on
  the boundary of Q_1. These endpoints are fixed, so they lie in
  Φ(Q_1) ⊆ int Q_1, a contradiction.

So (E) has exactly one solution, and Bm is invertible. The solution's pairs
(Y_j, Y_{j+1}) lie in T_j(Q_{j+1}), so Y_j ≥ 1 - μ_{j} > 0 for every j.
Hence y_l = Y_l/w_l > 0. ∎

## Theorem 2 (gluing around a cycle)

Let G be a CTLN graph with legal nondegenerate parameters. Let
{τ_1 | ... | τ_N}, N ≥ 3, be a simply-embedded partition with no edges
between τ_i and τ_l unless l = i ± 1 (mod N). Let σ_i ∈ FP(G|τ_i) for each i.
Suppose that for every i,

  (H_i)  σ_i ∉ FP(G|τ_i ∪ τ_{i+1})  and  σ_i ∪ σ_{i+1} ∉ FP(G|τ_i ∪ τ_{i+1}).

Then σ_1 ∪ ... ∪ σ_N ∈ FP(G).

*Proof.* By Lemma 2 applied to every adjacent pair (each component is the
first member of one pair and the second member of another),

  α_l < r_l < γ_l  for every l.

Let A be the cycle matrix and write A = h 11ᵀ - Bm with p_l = h - γ_l,
q_l = h - r_l and w_l = h - α_l. Column l of Bm has p_l, q_l and w_l in rows
l - 1, l and l + 1, and zeros elsewhere, because those entries of A equal h.
Also 0 ≤ p_l < q_l < w_l ≤ h - m = κ < h.

By Lemma 3, Bm is invertible and y = Bm^{-1} 1 > 0. Every row of Bm y = 1
has three distinct terms with coefficients at most κ, so
1 ≤ κ (y_{i-1} + y_i + y_{i+1}) ≤ κ Σ y. Hence h Σ y > 1. Put

  u = θ y / (h Σ y - 1) > 0.

Then

  Au = h (Σ u) 1 - Bm u = θ (h Σ y - 1)·1 / (h Σ y - 1) = θ1.

By Lemma 1, σ ∈ FP(G). ∎

## Theorem 1 (Conjecture 1.6)

Let G be a directional cycle (Definition 2.9 of arXiv:2107.10244) whose
components form a simply-embedded partition {τ_1 | ... | τ_N}, with
nondegenerate legal parameters. Then σ ∈ FP(G) if and only if
σ ∩ τ_i ∈ FP(G|τ_i) for every i.

*Proof.* The forward direction is Theorem 1.5 of the source. For the
converse, take σ_i ∈ FP(G|τ_i) and σ = ∪ σ_i. By Definition 2.9 there are no
edges between nonadjacent components. We may take N ≥ 3. For N = 1 the claim
is empty (σ ∩ τ_1 = σ and G|τ_1 = G). For N = 2, G = G|τ_1 ∪ τ_2 would be
directional both from τ_1 to τ_2 and from τ_2 to τ_1, so every nonempty
support, which meets τ_1 or τ_2, would fail to be in FP(G). But FP(G) is
nonempty for nondegenerate parameters, since |FP(G)| is odd (Curto, Geneson
and Morrison 2019, Theorem 2.6). So N = 2 cannot occur. Each
G|τ_i ∪ τ_{i+1} is directional with direction τ_i → τ_{i+1}. So every subset
S ⊆ τ_i ∪ τ_{i+1} meeting τ_i contains a node j ∈ S ∩ τ_i that is graphically
dominated with respect to S (Definition 2.3 of the source). By the graphical
domination theorem (Curto, Geneson and Morrison 2019, restated in Section 2 of
the source), a support containing a node that is dominated with respect to it
is not a fixed point support, so S ∉ FP(G|τ_i ∪ τ_{i+1}). Both σ_i
and σ_i ∪ σ_{i+1} meet τ_i, so (H_i) holds. Theorem 2 gives σ ∈ FP(G). ∎

## Remarks

1. Only (H_i) is used, not the full strength of directionality. Theorem 2
   applies, for example, when the adjacent pairs are not directional but
   their fixed points still all lie in the second component.
2. The quantitative form: the glued fixed point has component masses
   u_i = θ y_i/(h Σ y - 1), with y from Lemma 3.
3. The hypothesis of no edges between nonadjacent components is used in
   Lemma 3, but nothing here shows that it is needed for the result. With
   such edges, Bm gains entries away from the three diagonals.
4. Proposition 1.7 of the source (every component with a unique fixed point)
   is the special case where each FP(G|τ_i) has one element.
