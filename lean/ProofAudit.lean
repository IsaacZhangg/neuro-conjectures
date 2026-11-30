import NeuroConjectures
import Lean.Util.CollectAxioms

/-!
# Axiom audit

Fails the build if any declaration in a `NeuroConjectures` module depends on
an axiom other than Lean's three standard ones (`propext`, `Classical.choice`,
`Quot.sound`). This rejects `sorry` (`sorryAx`), `native_decide`
(`Lean.ofReduceBool`) and any axiom declared in this project, transitively
through every dependency.
-/

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[``propext, ``Classical.choice, ``Quot.sound]
  let mut checked : Nat := 0
  let mut bad : Array String := #[]
  for (name, _) in env.constants.map₁.toList do
    let some idx := env.getModuleIdxFor? name | continue
    let some mod := env.header.moduleNames[idx.toNat]? | continue
    unless (`NeuroConjectures).isPrefixOf mod do continue
    if name.isInternal then continue
    let axioms ← Lean.collectAxioms name
    checked := checked + 1
    for ax in axioms do
      unless allowed.contains ax do
        bad := bad.push s!"{name} depends on {ax}"
  if bad.isEmpty then
    logInfo m!"Axiom audit passed: {checked} declaration(s) use only the standard axioms."
  else
    throwError m!"Axiom audit failed:\n{String.intercalate "\n" bad.toList}"
