"""Exact check of the two family theorems in PROOF.md (Theorems A and B).

Everything is exact: finite set combinatorics, GF(2) homology, and rational
arithmetic for the realizations. Standard library only. Exit 0 if every check
holds, 1 otherwise. Writes check-output.json.

    python check.py --quick   # monotone certificates at the extreme codes (about a minute)
    python check.py           # also brute force over all 4096 L26 codes and a
                              # random sample of L25 codes (several minutes)
"""
from __future__ import annotations

import json
import platform
import random
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

from fourmax import (E, absorption_segment_certificate, box_code_rel, chain_cut, code2, code3,
                     complex_of, cut_wheels, facets, is_mic, minimal_code, parse,
                     partial_wheels, radon_obstruction, show, show_code, sprockets, trunk,
                     wire_wheels)

HERE = Path(__file__).resolve().parent
QUICK = '--quick' in sys.argv
checks: dict[str, bool] = {}
info: dict[str, object] = {}


def ok(name, value):
    checks[name] = bool(value)
    print(('PASS ' if value else 'FAIL ') + name, flush=True)


def W(s):
    return frozenset(s)


def load(name):
    return json.loads((HERE / 'realizations' / name).read_text())


def polys(name):
    return {n: [(F(x), F(y)) for x, y in P] for n, P in load(name).items() if not n.startswith('_')}


def poly3(name):
    return {n: [(tuple(F(t) for t in a), F(b)) for a, b in v]
            for n, v in load(name).items() if not n.startswith('_')}


def tuple_str(w):
    return '(' + ', '.join(show(s) for s in w) + ')'


t0 = time.time()

# ------------------------------------------------------------------ families
C26 = parse('abde,abc,acd,bce,ab,ac,ad,bc,be,a,b')
C25 = parse('abcd,acef,abe,bdf,ab,ac,ae,bd,a,f')
D26, D25 = complex_of(C26), complex_of(C25)

for name, C, D in (('L26', C26, D26), ('L25', C25, D25)):
    M = facets(C)
    ok(f'{name}: C has exactly 4 maximal codewords', len(M) == 4)
    pairs = [frozenset.intersection(p, q) for p, q in combinations(M, 2)]
    info[f'{name} maximal codewords'] = [show(m) for m in M]
    info[f'{name} free faces'] = len(D - C)
    ok(f'{name}: C_min(Delta) is contained in C (no local obstruction in the family)',
       minimal_code(D) <= C)
info['L26 family size'] = 2 ** len(D26 - C26)
info['L25 family size'] = 2 ** len(D25 - C25)

# ------------------------------------------------------- convex witnesses
ok('L26: C u {c} is max-intersection-complete', is_mic(C26 | {W('c')}))
ok('L26: exact polygon realization of C u {abd}', code2(polys('real_L26a_abd.json')) == C26 | {W('abd')})
ok('L26: exact polygon realization of C u {abe}', code2(polys('real_L26a_abe.json')) == C26 | {W('abe')})
ok('L25: C u {b} is max-intersection-complete', is_mic(C25 | {W('b')}))
ok('L25: exact polygon realization of C u {ace}', code2(polys('real_L25_ace.json')) == C25 | {W('ace')})
ok('L25: exact polygon realization of C u {acf}', code2(polys('real_L25_acf.json')) == C25 | {W('acf')})
ok('L25: exact polyhedral realization of C u {abd} in R^3', code3(poly3('real_L25_abd_3d.json')) == C25 | {W('abd')})

# --------------------------------------------- L26: non-convex side, wheels
K26 = {W('c'), W('abd'), W('abe')}
Dmax26 = D26 - K26
ok('L26: the three witness faces are free faces', K26 <= D26 - C26)
cw = cut_wheels(Dmax26)
info['L26 Dmax cut wheels'] = [tuple_str(w) for w in cw]
ok('L26: Dmax = Delta minus {c, abd, abe} has a cut wheel', len(cw) > 0)

# wheels that are neither sprockets nor wire wheels
C2 = parse('1236,234,135,456,13,23,4,5,6')      # Ahmed et al. Example 3.21, RdP Example 4.7
CTL = parse('123,145,245,246,346,24,45,46,1,2,3')  # RdP Example 4.7 / Proposition 4.13
ok('control: the sprocket search finds a sprocket of C2', bool(sprockets(C2, first=True)))
ok('control: the wire-wheel search finds the wire wheel (1,2,3,4) of C_TL',
   (W('1'), W('2'), W('3'), W('4')) in wire_wheels(CTL))
X = C26 | {W('cd')}
info['L26 C u {cd} cut wheels'] = [tuple_str(w) for w in cut_wheels(X)]
ok('L26: C u {cd} has a cut wheel but no sprocket and no wire wheel',
   bool(cut_wheels(X)) and not sprockets(X, first=True) and not wire_wheels(X))

# --------------------------------------------- L25: non-convex side
K25 = {W('b'), W('abd'), W('ace'), W('acf')}
Dmax25 = D25 - K25
ok('L25: the four witness faces are free faces', K25 <= D25 - C25)
ok('L25: absorption-segment certificate at Dmax = Delta minus {b, abd, ace, acf} '
   '(rim b, ends e and f, bridge ac)',
   absorption_segment_certificate(Dmax25, W('b'), W('e'), W('f'), W('ac')))
Dnoaef = Dmax25 - {W('aef')}
cw = cut_wheels(Dnoaef)
info['L25 Dmax minus aef cut wheels'] = [tuple_str(w) for w in cw]
ok('L25: Dmax minus {aef} has a cut wheel', len(cw) > 0)

# L25, codes containing aef: no partial wheel, tau-convex realizations
D1 = C25 | {W('aef')}
pw = partial_wheels(D1)
ok('L25: D1 = C u {aef} has no partial wheel', len(pw) == 0)
boxes = load('tau_D1_boxes.json')
tau_ok = {}
for tau in sorted(D25, key=lambda f: (len(f), sorted(f))):
    if not tau:
        continue
    L = frozenset(c - tau for c in D1 if tau <= c)
    if L == {E}:
        tau_ok[show(tau)] = 'facet'
        continue
    if show(tau) == 'a':
        P = polys('link_D1_a.json')
        tau_ok['a'] = code2(P) == L and is_mic(L)
        continue
    d, K, bx, _ = boxes[show(tau)]
    bx = {n: [tuple(t) for t in b] for n, b in bx.items()}
    tau_ok[show(tau)] = box_code_rel(bx, d, K) == L
info['L25 D1 link realizations'] = tau_ok
ok('L25: every link code of D1 has a convex relative realization',
   all(v is True or v == 'facet' for v in tau_ok.values()))
# reading (2): every singleton is a rim of a tuple with P(i) and P(ii) at Dmax
# (downward closed, so this holds for every non-convex code of the family)
Ddelta = [f for f in D25]
rims = set()
for s1 in Ddelta:
    for s2 in Ddelta:
        for s3 in Ddelta:
            u = s1 | s2 | s3
            if u not in D25:
                continue
            tu = trunk(Dmax25, u)
            if not (trunk(Dmax25, s1 | s2) == tu and trunk(Dmax25, s1 | s3) == tu
                    and trunk(Dmax25, s2 | s3) == tu):
                continue
            for t in Ddelta:
                if len(t) == 1 and (u | t) not in D25:
                    rims.add(t)
info['L25 Dmax singleton rims of P(i)+P(ii) tuples'] = sorted(show(t) for t in rims)
ok('L25: in Dmax every singleton is the rim of a tuple with P(i) and P(ii)',
   rims == {W(x) for x in 'abcdef'})

# L25, C u {abd}: no planar realization (Radon)
labels = [W('acef'), W('abe'), W('bdf'), W('abcd')]
Dabd = D25 - {W('b'), W('ace'), W('acf'), W('aef')}
ok('L25: Radon obstruction in R^2 for Delta minus {b, ace, acf, aef} (contains abd)',
   radon_obstruction(Dabd, labels))
ok('L25: the same Radon test does not obstruct once aef is added',
   not radon_obstruction(Dabd | {W('aef')}, labels))

# ------------------------------------------------------------- full mode
if not QUICK:
    rng = random.Random(20261130)
    free = sorted(D26 - C26, key=lambda f: (len(f), sorted(f)))
    bad = beyond = 0
    for mask in range(1 << len(free)):
        D = C26 | {free[i] for i in range(len(free)) if mask >> i & 1}
        convex_side = bool(K26 & D)
        if not convex_side:
            if not cut_wheels(D, first=True):
                bad += 1
            if not sprockets(D, first=True) and not wire_wheels(D):
                beyond += 1
    info['L26 brute force codes'] = 1 << len(free)
    info['L26 non-convex codes with no sprocket and no wire wheel'] = beyond
    ok('L26 brute force: every code avoiding c, abd, abe has a cut wheel', bad == 0)

    free = sorted(D25 - C25, key=lambda f: (len(f), sorted(f)))
    nonconv = [f for f in free if f not in K25]
    n, bad = 300, 0
    for _ in range(n):
        D = C25 | {f for f in nonconv if rng.random() < 0.5}
        cert = absorption_segment_certificate(D, W('b'), W('e'), W('f'), W('ac'))
        if W('aef') in D:
            good = cert and not partial_wheels(D)
        else:
            good = cert and bool(cut_wheels(D, first=True))
        bad += not good
    info['L25 random non-convex codes checked directly'] = n
    ok('L25 sample: certificates hold directly on random codes avoiding b, abd, ace, acf', bad == 0)

out = {
    'claim': 'Theorems A and B of PROOF.md: convexity classification of the L26 and L25 '
             'families of four-maximal codes, wheels on their non-convex members',
    'mode': 'quick' if QUICK else 'full',
    'info': info,
    'checks': checks,
    'all_pass': all(checks.values()),
    'python': platform.python_version(),
    'seconds': round(time.time() - t0, 1),
}
(HERE / 'check-output.json').write_text(json.dumps(out, indent=2) + '\n')
print('ALL PASS' if out['all_pass'] else 'SOME CHECK FAILED', f"({out['seconds']} s)")
sys.exit(0 if out['all_pass'] else 1)
