# Methods

## Model or data

Boolean functions on {−1,+1}ⁿ computed by degree-two polynomial threshold
gates. No data.

## Exact counts

Tₙ is the number of regions of the central arrangement with normals
φ(x) = (1, xᵢ, xᵢxⱼ). check.py evaluates Zaslavsky's formula
r = Σ_S (−1)^{|S| − rank S} over all subsets S of the 2ⁿ normals, with ranks
taken mod p = 2⁶¹ − 1. Every minor of a ±1 matrix of size at most 11 is
below 2²¹ in absolute value (Hadamard), so mod-p ranks equal rational ranks
for n ≤ 4.

As an independent cross-check for n = 4, each of the 2¹⁶ sign patterns s
was tested for strict realizability by the linear program
sᵢ⟨c, φ(xᵢ)⟩ ≥ 1 (HiGHS through SciPy); 57,574 patterns are feasible, the
same as Zaslavsky's formula.

## Uncertainty

Exact counts for small n say nothing by themselves about the limit; they are
data for the analysis to come.
