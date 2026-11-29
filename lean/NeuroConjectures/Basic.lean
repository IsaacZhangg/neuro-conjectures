import Mathlib

/-!
# Toolchain check

This module states no result. It imports Mathlib so that CI checks that the
pinned toolchain and Mathlib revision build. Formalizations of results go in
their own modules under `NeuroConjectures/`, imported from
`NeuroConjectures.lean`.
-/

namespace NeuroConjectures

example : (2 : ℝ) + 2 = 4 := by norm_num

end NeuroConjectures
