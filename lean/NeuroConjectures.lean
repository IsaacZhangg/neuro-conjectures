/-
Root of the shared Lean 4 library for this repository.

Import every formalization module here, so that `lake build` and the
axiom audit in `ProofAudit.lean` cover it. A result's FORMALIZATION.md links
the modules it uses; see `lean/README.md`.
-/
import NeuroConjectures.Basic
import NeuroConjectures.FiveFac127
import NeuroConjectures.PCStrictSaddles
import NeuroConjectures.CTLNProperSources
import NeuroConjectures.CapEnergy
import NeuroConjectures.CTLNDirectionalCycles
import NeuroConjectures.QuadraticThreshold
import NeuroConjectures.SevenNeuronCodes
import NeuroConjectures.FeedbackAlignment
import NeuroConjectures.WillshawDecoder
import NeuroConjectures.SmoothedFlip
import NeuroConjectures.MajorityDynamics
import NeuroConjectures.SphericalExpEnergy
import NeuroConjectures.CTLNCompositeSkeleton
import NeuroConjectures.SymmetricTLNStable
import NeuroConjectures.DenseAMDynamics
