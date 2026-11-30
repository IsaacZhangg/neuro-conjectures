# Proof

Neurons are 1 to 6, and 2346 stands for {2,3,4,6}. The code is

  C = {2346, 145, 456, 12, 13, 45, 46, 1, 2, 3, ∅}

(census record FiveFac127). For sets U_1,…,U_6 ⊆ ℝ^d, code(U) is the set of
σ ⊆ [6] such that some point x has {i : x ∈ U_i} = σ.

## Theorem 1. C is open convex, with a realization in ℝ³.

Write points of ℝ³ as (x, y, z) and put s = x + y + z. Every set below is a
finite intersection of open half-spaces, so it is open and convex.

| Set | Defining strict inequalities |
| :-- | :-- |
| U_1 | −5/8 < s < −3/8, x < 5/16, y < 5/16, z < 5/16 |
| U_2 | y > 0, z > 0, s < 1, x + 4y > 0, x + 4z > 0, 2y + 2z − x < 2 |
| U_3 | x > 0, z > 0, s < 1, y + 4x > 0, y + 4z > 0, 2x + 2z − y < 2 |
| U_4 | x > 0, y > 0, s < 1, z + 4x > 0, z + 4y > 0, 2x + 2y − z < 2 |
| U_5 | U_4 and z < −1/8 |
| U_6 | U_4 and z > −1/2 |

How it was found (not used in the proof). Let W = {x, y, z > 0, s < 1}, the
open corner simplex. U_2 is the interior of conv(W ∪ {(−1, 1/4, 1/4)}): the
added point lies beyond the facet x = 0 of W and inside its other three
facets, so U_2 is W with a pyramid glued on that facet. U_3 and U_4 do the same
on the facets y = 0 and z = 0, with apexes (1/4, −1, 1/4) and (1/4, 1/4, −1).
These three petals form a sunflower with center W. The three apexes span a
triangle in the plane s = −1/2, far from W, and U_1 is a thin slab around that
triangle, so U_1 touches each petal near its apex and misses W. U_5 and U_6
split U_4 into a far part and a near part that overlap.

### Step 1: eight containments

(a) U_5 ⊆ U_4 and U_6 ⊆ U_4. By definition.

(b) U_4 ⊆ U_5 ∪ U_6. Every real z has z < −1/8 or z > −1/2.

(c) U_2 ∩ U_3 ⊆ U_4 ∩ U_6. A point of U_2 ∩ U_3 has x, y, z > 0 and s < 1.
Then z + 4x > 0, z + 4y > 0, and 2x + 2y − z < 2x + 2y + 2z = 2s < 2, so the
point is in U_4. Since z > 0 > −1/2, it is in U_6.

(d) U_2 ∩ U_4 ⊆ U_3. A point of U_2 ∩ U_4 has x, y, z > 0 and s < 1, so
y + 4x > 0, y + 4z > 0 and 2x + 2z − y < 2s < 2.

(e) U_3 ∩ U_4 ⊆ U_2. The same argument with the roles of x and y exchanged:
x + 4y > 0, x + 4z > 0, 2y + 2z − x < 2s < 2.

(f) U_2 ∩ U_5 = ∅. U_2 needs z > 0 and U_5 needs z < −1/8.

(g) U_1 ∩ U_6 = ∅. Suppose a point lies in both. From U_6, z > −1/2,
z + 4x > 0 and z + 4y > 0; adding the last two gives z > −2(x + y). From U_1,
s < −3/8, so x + y < −3/8 − z < −3/8 + 1/2 = 1/8. Then
s = (x + y) + z > (x + y) − 2(x + y) = −(x + y) > −1/8, contradicting
s < −3/8.

### Step 2: every codeword of U lies in C

Take any point and let σ be its codeword.

- If 4 ∉ σ, then 5, 6 ∉ σ by (a), and {2, 3} ⊄ σ by (c). So σ ⊆ {1, 2, 3}
  without both 2 and 3: σ is one of ∅, 1, 2, 3, 12, 13. All are in C.
- If 4 ∈ σ and σ meets {2, 3}, then by (d) or (e) both 2 and 3 are in σ, and
  by (c) 6 ∈ σ. By (f), 5 ∉ σ; by (g), 1 ∉ σ. So σ = 2346 ∈ C.
- If 4 ∈ σ and σ misses {2, 3}, then σ ⊆ {1, 4, 5, 6} and by (b) σ contains 5
  or 6. If 6 ∈ σ then 1 ∉ σ by (g), so σ is 46 or 456. If 6 ∉ σ then 5 ∈ σ,
  and σ is 45 or 145. All four are in C.

So code(U) ⊆ C.

### Step 3: every word of C occurs

Each point below has exactly the stated codeword. Each check is a finite list
of strict rational inequalities; `check.py` and the Lean file verify them.

| Codeword | Point |
| :-- | :-- |
| 2346 | (1/4, 1/4, 1/4) |
| 145 | (31/128, 31/128, −15/16) |
| 456 | (1/8, 1/8, −1/4) |
| 12 | (−15/16, 31/128, 31/128) |
| 13 | (31/128, −15/16, 31/128) |
| 45 | (1/5, 1/5, −3/4) |
| 46 | (1/4, 1/4, −1/16) |
| 1 | (−1/6, −1/6, −1/6) |
| 2 | (−1/2, 1/4, 1/4) |
| 3 | (1/4, −1/2, 1/4) |
| ∅ | (5, 5, 5) |

For example (31/128, 31/128, −15/16) has s = −29/64 ∈ (−5/8, −3/8) and
x = y = 31/128 < 5/16, so it is in U_1. It is in U_4 because x, y > 0,
s < 1, z + 4x = 1/32 > 0 and 2x + 2y − z = 61/32 < 2; in U_5 because
z < −1/8; not in U_6 because z < −1/2; and not in U_2 or U_3 because both
need z > 0.

Hence code(U) = C, and C is open convex. ∎

Since a code with a wheel is not convex (the main theorem of Ruys de Perez,
Matusevich & Shiu 2023), this also shows that C has no wheel.

## Theorem 2. C has no open convex realization in ℝ¹ or ℝ².

This uses one published result.

**Sunflower lemma** (Jeffs, Adv. Appl. Math. 111 (2019) 101935,
arXiv:1810.03741, Corollary 2.1). Let V_1,…,V_n be convex open sets in ℝ^d
whose pairwise intersections all equal one nonempty set V (a sunflower with
center V), with n ≥ d + 1. If p_i ∈ V_i, then conv{p_1,…,p_n} meets V.

*Proof of Theorem 2.* Suppose U_1,…,U_6 ⊆ ℝ² are convex open with
code(U) = C. The only codeword of C containing two of 2, 3, 4 is 2346. So
U_2 ∩ U_3, U_2 ∩ U_4 and U_3 ∩ U_4 all equal the set of points with codeword
2346, which is U_2 ∩ U_3 ∩ U_4 and is nonempty. Thus U_2, U_3, U_4 form a
sunflower with three petals in ℝ², and 3 ≥ 2 + 1. Choose p_2, p_3, p_4 with
codewords 12, 13 and 145. Then p_i ∈ U_i, and all three lie in U_1. By the
lemma their triangle contains a point of U_2 ∩ U_3 ∩ U_4; by convexity that
point is also in U_1, so its codeword contains 1234. No word of C does. This
contradiction rules out ℝ². A realization in ℝ¹ would give one in ℝ² by
taking U_i × ℝ, which has the same code. ∎

So the minimal open embedding dimension of C is exactly 3. Theorem 2 is not
formalized in Lean; it rests on the cited lemma.
