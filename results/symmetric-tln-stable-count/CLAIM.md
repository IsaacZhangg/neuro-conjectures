# Claim (target 39)

Setting (docs/candidates.md, target 39; Curto & Morrison, arXiv:1512.00897,
after Corollary 1.2): for n ≥ 1 take ẋ = −x + [Wx + 1]₊ on ℝⁿ₊ with
W = Wᵀ and Wᵢᵢ = 0. Let A(W) be the set of supports {i : xᵢ* > 0} of its
asymptotically stable equilibria. Determine M(n) = max_W |A(W)|.

Known: M(n) ≤ C(n, ⌊n/2⌋) (antichain), and Curto & Morrison note that this
bound "is not necessarily tight".

## What is proved here (PROOF.md)

The full question (M(n) for every n) stays open. Proved:

1. M(4) = 4 and M(5) = 6.
2. For every n ≥ 2, M(n) ≤ L(n) < 2ⁿ⁺²/(n + 1), where L(n) is an explicit
   linear-program value. L(n) < C(n, ⌊n/2⌋) for n = 4 and all n ≥ 6, and
   L(n)/C(n, ⌊n/2⌋) = O(n^{−1/2}). So the Sperner bound is never attained for
   n ≥ 6 (nor for n = 4, 5).
3. 9 ≤ M(6) ≤ 11 and 14 ≤ M(7) ≤ 21.
4. Two exclusion rules: no window U holds three stable supports of size
   |U| − 1 (known for ESSs, proved here in TLN form), and if {a, b} and
   {a, c} are stable then W_bc ≤ −1 and no stable support contains {b, c}
   (new as far as we found).
