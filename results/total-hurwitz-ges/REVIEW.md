# Review

| Date | Reviewer | Person or AI agent | Scope | Outcome |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-30 | Claude (author) | AI agent | Self-check of PROOF.md, exact_checks.py and cone_certificate.py | No gap found by the author. Not an independent review. |
| 2026-11-30 | Claude (separate agent, not the author) | AI agent | Independent agent review: exact facts recomputed with its own code (characteristic polynomial, all equilibria for ReLU and caps); local reduction and Steps 4–5 checked by hand; certificate logic audited (Arb comparison semantics, φ₁ trick on boxes, mean-value enclosure, unique crossing); its own Arb certificate with different logic (200 pieces, no projection) passes with λ > 1.33; mutation tests; full-network simulations | Correct. No fatal or important issue. Four minor points, all fixed (below). |

## Points raised by the independent agent review, and what was done

1. "Recorded bounds λ ≥ 1.3613" was rounded the wrong way (certified bound
   1.361268), and s′ ≥ 0.013194 likewise. Fixed: 1.36126 and 0.013193.
2. The φ₁ block matrix was written with tI in the corner; with I the corner
   block is φ₁(M t), which is what the code uses. Fixed in PROOF.md.
3. "Every random start" overstated 8 simulated starts, and the caps are
   avoided only narrowly on the orbit (neuron 2's input peaks near 0.9994).
   Fixed in PROOF.md Remark 2 and the README.
4. The computer-assisted step relies on Arb; the reviewer's own certificate
   shares Arb but not the package's code. Noted in METHODS.md and README.md.

The reviewer also found numerically that the oscillation persists when d is
shifted slightly, so GES appears to fail on an open set of inputs. This is
recorded as numerical evidence in PROOF.md Remark 1 and is not claimed as
proved.

No review by a person yet, and no outside review.
