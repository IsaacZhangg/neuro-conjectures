"""Exact check that the realization in realization.py generates FiveFac127.

python check.py          full run: all 64 atoms decided exactly, plus sampling
python check.py --quick  witnesses, the containments of PROOF.md Step 1, and a
                         smaller random sample (well under a minute)

Exits 0 when every check passes, 1 otherwise, and writes check-output.json.
Only the Python standard library is used; all arithmetic is exact (Fraction).
"""
from __future__ import annotations

import json
import platform
import random
import sys
import time
from fractions import Fraction as F
from itertools import product

from realization import CODE, U, WITNESSES, atom_nonempty, codeword, feasible

SEED = 20261130


def name(sigma):
    return "".join(str(i) for i in sorted(sigma)) or "∅"


def strict(i):
    return [(a, b, True) for a, b in U[i]]


def outside_options(j):
    """x not in U_j: some row of U_j has a.x >= b, i.e. -a.x <= -b."""
    return [[(tuple(-c for c in a), -b, False)] for a, b in U[j]]


def empty_inter(sets):
    return not feasible([r for i in sets for r in strict(i)])


def contained(left, right):
    """Exact test that the intersection of U_i (i in left) lies in U_right."""
    base = [r for i in left for r in strict(i)]
    return all(not feasible(base + opt) for opt in outside_options(right))


def covered(left, rights):
    """Exact test that U_left lies in the union of U_j (j in rights)."""
    base = strict(left)
    for choice in product(*[outside_options(j) for j in rights]):
        if feasible(base + [r for opt in choice for r in opt]):
            return False
    return True


def main(quick: bool) -> int:
    t0 = time.time()
    out = {"quick": quick, "seed": SEED, "python": platform.python_version()}
    ok = True

    wit = {}
    for w, p in WITNESSES.items():
        got = codeword(p)
        wit[name(w)] = {"point": [str(c) for c in p], "codeword": name(got), "ok": got == frozenset(w)}
        ok &= got == frozenset(w)
    ok &= {frozenset(w) for w in WITNESSES} == CODE
    out["witnesses"] = wit

    lemmas = {
        "(a) U5 in U4": contained([5], 4),
        "(a) U6 in U4": contained([6], 4),
        "(b) U4 in U5 or U6": covered(4, [5, 6]),
        "(c) U2&U3 in U4": contained([2, 3], 4),
        "(c) U2&U3 in U6": contained([2, 3], 6),
        "(d) U2&U4 in U3": contained([2, 4], 3),
        "(e) U3&U4 in U2": contained([3, 4], 2),
        "(f) U2&U5 empty": empty_inter([2, 5]),
        "(g) U1&U6 empty": empty_inter([1, 6]),
    }
    out["containments"] = lemmas
    ok &= all(lemmas.values())

    # Step 2 of PROOF.md: every pattern allowed by the containments is in C.
    allowed = set()
    for bits in product([0, 1], repeat=6):
        s = {i + 1 for i in range(6) if bits[i]}
        if (5 in s or 6 in s) and 4 not in s:
            continue
        if 4 in s and not (5 in s or 6 in s):
            continue
        if {2, 3} <= s and not {4, 6} <= s:
            continue
        if {2, 4} <= s and 3 not in s:
            continue
        if {3, 4} <= s and 2 not in s:
            continue
        if {2, 5} <= s or {1, 6} <= s:
            continue
        allowed.add(frozenset(s))
    out["step2_allowed_patterns"] = sorted(name(s) for s in allowed)
    ok &= allowed <= CODE

    if not quick:
        atoms = {}
        for bits in product([0, 1], repeat=6):
            sigma = frozenset(i + 1 for i in range(6) if bits[i])
            atoms[name(sigma)] = atom_nonempty(sigma)
        gen = {s for s in (frozenset(int(c) for c in k if c != "∅") for k in atoms) if atoms[name(s)]}
        out["all_64_atoms_nonempty"] = sorted(k for k, v in atoms.items() if v)
        out["generated_code_equals_C"] = gen == CODE
        ok &= gen == CODE

    # Independent cross-check: exact membership at random rational points.
    rng = random.Random(SEED)
    n = 2000 if quick else 200000
    seen = set()
    bad = []
    for _ in range(n):
        p = tuple(F(rng.randint(-1200, 1200), 1000) for _ in range(3))
        w = codeword(p)
        seen.add(w)
        if w not in CODE:
            bad.append([str(c) for c in p])
    out["sampling"] = {"points": n, "box": "[-1.2, 1.2]^3, grid 1/1000",
                       "codewords_seen": sorted(name(s) for s in seen),
                       "points_outside_C": bad[:10]}
    ok &= not bad

    out["passed"] = bool(ok)
    out["runtime_s"] = round(time.time() - t0, 2)
    if not quick:  # quick mode never overwrites the recorded full run
        with open("check-output.json", "w") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("passed", "runtime_s")}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main("--quick" in sys.argv))
