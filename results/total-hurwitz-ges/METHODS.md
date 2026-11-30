# Methods

## Model

τẋ = −x + [Wx + d]₀ᵐ (Nozari and Cortés, dynamics (4)), with τ = 1 (any τ > 0
is a time rescaling), n = 3, and either m = ∞ (ReLU) or m = (1, 1, 1). The
weight matrix and input are in CLAIM.md.

## How the counterexample was found

1. Novelty audit first (NOVELTY.md, committed before any work): the
   sufficiency direction was open.
2. Random and differential-evolution searches over totally Hurwitz 3×3
   matrices for networks without a stable equilibrium found nothing; apparent
   hits were integration artifacts (checked with LSODA at rtol 1e-10).
3. Idea that worked: an equilibrium on one neuron's threshold, with the other
   neurons in their linear range, sees a two-mode continuous piecewise-linear
   system. Such systems can be unstable with both modes Hurwitz (Carmona,
   Freire, Ponce and Torres). We searched the Liénard canonical form of
   bimodal pairs for unstable ones, mapped each into network coordinates
   (the ON mode must be −I+W, the OFF mode must replace one row by −eᵢᵀ),
   kept those for which −I+W is totally Hurwitz, and then rounded to a
   matrix with simple rational entries (`grid.py`-style scan; the scratch
   search scripts are not part of this package).
4. The input d is chosen so that x* = (1/5, 1/2, 0) puts neurons 1 and 2 in
   the linear range and neuron 3 exactly on its threshold.

## Analysis plan (what check.py does)

1. `exact_checks.py`, rational arithmetic only: Routh–Hurwitz on all 7
   principal submatrices of −I+W; the 9 determinants of Assumption 1; all
   2³ (ReLU) and 3³ (caps) activation patterns solved exactly for
   equilibria; the local ball ‖x − x*‖∞ ≤ 1/20 from row ℓ¹ norms.
2. `cone_certificate.py`, Arb ball arithmetic (python-flint 0.9.0, 200 bits):
   the return map of the local switching system on the cross-section
   {u + s v : s ∈ [1/100, 1/50]}, split into 100 pieces; adaptive
   subdivision in time for the sign of w·e^{Mt}y via the φ₁ form; a window
   around each crossing with a derivative sign check; a projected mean-value
   enclosure of each crossing point. Pass if every piece maps into the
   cross-section with expansion above 13/10.
3. Full run only: `simulate.py` (scipy LSODA, rtol 1e-10): growth from a tiny
   cone-aligned perturbation and the long-run behaviour of 8 random starts,
   for caps and ReLU. Guide only.

Floating-point numbers are used only to choose the time windows and the
projection direction; every inequality the proof uses is checked in exact or
ball arithmetic, which bounds all rounding.

## Uncertainty

None in the proof: rational arithmetic is exact and Arb balls contain the true
values. The computer-assisted step relies on the correctness of Arb's matrix
exponential and of python-flint's bindings.

## Robustness checks

- The certificate has margins: images s′ ∈ [0.01319, 0.01332] lie well inside
  [0.01, 0.02], and λ ≥ 1.361 against the 1.3 needed. It also passes with the
  ON-phase window doubled (half-width 1/1000). With only 25 pieces it fails
  (the enclosures get too wide), so 100 pieces are used.
- The same instability was seen for other rational candidates found by the
  scan (for example W = [[0.95, −1.4, 2], [1.4, 0.95, −35], [−1, 0.3, −3]]),
  with growth seen in floating-point simulation of the local switching
  system, so it is not tied to one tuned matrix. Only the matrix in CLAIM.md
  is certified.

## Deviations from plan

The audit planned either a proof or a counterexample. The first planned
counterexample route, a homogeneous network with d = 0, is impossible for this
mechanism (the expanding cone winds around the switching direction, so
neurons 1 and 2 cannot stay active on it); a nonzero d removes the obstruction
by moving x* into the interior of the linear range for neurons 1 and 2.
