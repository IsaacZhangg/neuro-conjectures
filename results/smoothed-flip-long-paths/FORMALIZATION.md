# Formalization

Lean module: [lean/NeuroConjectures/SmoothedFlip.lean](../../lean/NeuroConjectures/SmoothedFlip.lean),
imported from `lean/NeuroConjectures.lean` and covered by the axiom audit.

| Lean theorem | Statement | PROOF.md |
| :-- | :-- | :-- |
| `energy_flip`, `flip_improving_iff` | For symmetric X with zero diagonal, flipping v changes E(σ) = ½∑ᵢ∑ⱼ Xᵢⱼσᵢσⱼ by −2σᵥhᵥ; a flip lowers E iff σᵥhᵥ > 0 | Notation paragraph |
| `alt_two_mul`, `alt_two_mul_add_one`, `split_sum`, `block_sum` | Alternating block sum is 2 for odd j, 0 for even j | Lemma B |
| `b_margin` | σ_b · ωs(S_j − 1) = ωs | Lemma C |
| `a_margin` | βf + ωε∑σ_b ≥ βf − ωb for ε = ±1, abs(σ_b) ≤ 1 | Lemma A |
| `step_improving` | clean margin > Λ and noise abs ≤ Λ give a strictly improving flip | Section 5 |

## Differences from the paper proof

- Not formalized: Lemma D (Hoeffding's inequality and the union bound), the
  choice of parameters and the final length count, and the assembly of the
  lemmas into the statement about K_n. The Lean file checks the
  deterministic algebra only.
- `b_margin` takes the clean field on a B vertex in the form ωs(S_j − 1),
  which is what Lemma C derives from the table of means; Lean does not derive
  this form from an explicit weight matrix.
- Blocks are indexed from 0 in Lean (block i carries sign (−1)^(i+1)), from 1
  in PROOF.md.

Verification mark: 🟡 (partially Lean-verified), because the probabilistic
step and the assembly are written proofs only.
