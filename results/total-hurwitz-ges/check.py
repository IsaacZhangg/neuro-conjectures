"""Entry point for the total-Hurwitz GES counterexample (target 37).

Checks, in order:
  1. Exact rational arithmetic (exact_checks.py): -I+W is totally Hurwitz
     (Routh-Hurwitz on all 7 principal submatrices), Assumption 1 holds, the
     equilibrium x* = (1/5, 1/2, 0) is the only one for the ReLU network and for
     caps m = (1,1,1), it sits on neuron 3's threshold, and the ball
     ||x - x*||_inf <= 1/20 keeps neurons 1 and 2 linear and neuron 3's input in (-1, 1).
  2. Ball arithmetic (cone_certificate.py, python-flint/Arb): the first-return
     map of the local switching system sends the cross-section
     {u + s v : s in [1/100, 1/50]} into itself and multiplies by lambda > 13/10.
  3. Full run only: floating-point simulations (simulate.py), a guide that is
     not used by the proof.

Exit 0 when checks 1 and 2 pass, 1 otherwise. A full run writes check-output.json.
"""
import argparse
import json
import platform
import sys
import time

import exact_checks
import cone_certificate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="skip the simulations (under a minute)")
    args = parser.parse_args()
    t0 = time.time()
    out = {"result": "total-hurwitz-ges", "quick": args.quick}
    exact = exact_checks.run()
    out["exact"] = exact
    print("exact checks passed:", exact["passed"])
    ok_cone, cone = cone_certificate.certify()
    out["cone_certificate"] = {"passed": ok_cone, "detail": cone}
    print("cone certificate passed:", ok_cone, cone)
    if not args.quick:
        import simulate
        out["simulations_guide_only"] = [simulate.summary(1.0), simulate.summary(None)]
        print("simulations done")
    out["passed"] = bool(exact["passed"] and ok_cone)
    import flint
    out["environment"] = {"python": platform.python_version(), "python_flint": flint.__version__,
                          "arb_precision_bits": 200}
    if not args.quick:
        import numpy, scipy
        out["environment"].update(numpy=numpy.__version__, scipy=scipy.__version__)
    out["seconds"] = round(time.time() - t0, 1)
    if not args.quick:  # only a full run replaces the recorded output
        with open("check-output.json", "w") as f:
            json.dump(out, f, indent=1)
    print("PASSED" if out["passed"] else "FAILED")
    return 0 if out["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
