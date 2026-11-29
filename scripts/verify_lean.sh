#!/usr/bin/env bash
# Build the shared Lean project and audit the axioms of every project
# declaration. Run from anywhere; needs elan (see lean/README.md).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../lean"
lake --version
# Prebuilt Mathlib, so CI does not compile Mathlib from source.
lake exe cache get
lake build NeuroConjectures
# ProofAudit runs the axiom check while it compiles; a failure fails the build.
lake build ProofAudit
