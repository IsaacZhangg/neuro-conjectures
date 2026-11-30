"""Check for results/seven-neuron-codes (target 102). Standard library only.

  python check.py --quick   headline codes and certificates (a few seconds)
  python check.py           also reruns the gluing search (about a minute)

Exit code 0 when every check passes. Writes check-output.json.
"""
import json, sys, time, platform, itertools, collections
from codes import *

T0 = time.time()
QUICK = '--quick' in sys.argv
out = {'python': platform.python_version(), 'mode': 'quick' if QUICK else 'full'}
ok = True


def need(cond, msg):
    global ok
    out.setdefault('checks', []).append([msg, bool(cond)])
    if not cond:
        ok = False
        print('FAIL', msg)


N5, N7 = '12345', '1234567'

# Source codes, transcribed as printed.
# Lienkaemper-Shiu-Woodstock (2017) Thm 3.1, in Goldrup-Phillipson labels (their C4).
C4 = parse('2345,123,124,145,12,14,23,24,45,2,4', N5)
LSW = parse('2345,123,134,145,13,14,23,34,45,3,4', N5)
# Goldrup-Phillipson (2020) Thm 4.1: open convex, not closed convex.
C6 = parse('125,234,145,123,4,23,15,12', N5)
C10 = parse('134,245,234,135,12,1,5,34,13,2,24', N5)
C15 = parse('145,125,123,234,345,23,15,45,34,12', N5)

need(relabel(LSW, {0: 0, 1: 2, 2: 1, 3: 3, 4: 4}) == C4, 'LSW code equals C4 after swapping neurons 2,3')
for nm, M in [('C4', C4), ('C6', C6), ('C10', C10), ('C15', C15)]:
    need(locally_good(M), nm + ' is locally good')
for nm, M in [('C6', C6), ('C10', C10), ('C15', C15)]:
    need(len(descent_certificates(M)) > 0, nm + ' has a distance-descent certificate (not closed convex)')
need(not descent_certificates(C4), 'C4 (closed convex, Cruz et al.) has no descent certificate (sanity)')
EX22 = parse('123,124,135,236,12,13,14,23,24,1,2', '123456')
need(not descent_certificates(EX22), 'GJMS Example 2.2 (closed convex) has no descent certificate (sanity)')

# GJMS Theorem 3.11 (8 neurons), as a sanity check of the local-goodness test.
G311 = parse('2345,123,124,145,12,14,23,24,45,2,4,237,238,367,678,26,37,67,6,8', '12345678')
need(locally_good(G311), 'GJMS Thm 3.11 code is locally good')
need(relabel(restrict(G311, 0b11100110), {1: 0, 2: 2, 5: 1, 6: 3, 7: 4}) == C10,
     'GJMS Thm 3.11 restricted to 2,3,6,7,8 is C10 (their relabelling)')


def report_code(name, K, A, B, Mname, M, perm):
    """perm maps M's neurons (0..4) to K's neurons (B)."""
    r = {'code': show_code(K, N7), 'codewords': len(K),
         'facets': [show(f, N7) for f in facets(K)]}
    Amask = sum(1 << a for a in A)
    Bmask = sum(1 << b for b in B)
    need(restrict(K, Amask) == C4, name + ': restriction to neurons ' + show(Amask, N7) + ' is C4')
    need(restrict(K, Bmask) == relabel(M, perm), name + ': restriction to neurons ' + show(Bmask, N7) + ' is ' + Mname)
    D = downclose(K)
    miss = [s for s in sorted(facet_intersections(D)) if s not in K]
    links = {}
    for s in miss:
        L = link(D, s)
        steps = collapse_certificate(L)
        good = steps is not None and verify_collapse(L, steps)
        need(good, name + ': link of ' + show(s, N7) + ' is collapsible')
        links[show(s, N7)] = {'facets': [show(f, N7) for f in facets(L)],
                              'collapse': [[show(a, N7), show(b, N7)] for a, b in steps or []]}
    r['missing_facet_intersections'] = links
    need(locally_good(K), name + ' is locally good')
    certs = descent_certificates(K)
    need(len(certs) > 0, name + ': has its own distance-descent certificate')
    r['descent_certificate'] = [show(certs[0][0], N7), show(certs[0][1], N7), show(certs[0][2], N7)] + \
        [N7[x] for x in certs[0][3:]]
    return r


# Headline: C4 on neurons 1-5 glued to C6 on neurons 1,3,4,6,7.
K = parse('23456,1236,1237,1247,1457,123,127,147,236,24,45,2,4', N7)
out['headline'] = report_code('K', K, range(5), [0, 2, 3, 5, 6], 'C6', C6,
                              {0: 0, 1: 2, 2: 5, 3: 3, 4: 6})
# Second example with C10, the code GJMS used.
K10 = parse('23456,1237,1247,1457,2367,126,127,147,236,237,12,24,26,45,2,4,6', N7)
out['second'] = report_code('K10', K10, range(5), [0, 2, 3, 5, 6], 'C10', C10,
                            {0: 0, 1: 5, 2: 6, 3: 2, 4: 3})

if not QUICK:
    sys.path.insert(0, 'tools')
    import glue_search as g
    st, fd = g.run(overlap=3)
    exact = {}
    for nm, S, perm, cs in fd:
        C = parse(cs, N7)
        if restrict(C, 31) == C4:
            exact.setdefault(C, set()).add(nm)
    P = list(itertools.permutations(range(7)))
    def canon(C):
        return min(tuple(sorted(sum(1 << p[i] for i in bits(c)) for c in C)) for p in P)
    cl = {}
    for C, n in exact.items():
        cl.setdefault(canon(C), set()).update(n)
    out['search_overlap3'] = {'pairs': st['pairs'], 'matching_restrictions': st['matching'],
                              'locally_good_fiber_products': len(fd),
                              'distinct_codes': len({f[3] for f in fd}),
                              'exact_C4_codes': len(exact), 'exact_C4_iso_classes': len(cl),
                              'iso_classes_by_partner': dict(collections.Counter(','.join(sorted(n)) for n in cl.values()))}
    need(len(cl) > 0, 'gluing search finds counterexamples')
    st4, fd4 = g.run(overlap=4)
    out['search_overlap4'] = {'pairs': st4['pairs'], 'matching_restrictions': st4['matching'], 'hits': len(fd4)}

out['passed'] = ok
out['runtime_s'] = round(time.time() - T0, 1)
fn = 'check-output-quick.json' if QUICK else 'check-output.json'
json.dump(out, open(fn, 'w'), indent=1)
print('PASS' if ok else 'FAIL', out['runtime_s'], 's')
sys.exit(0 if ok else 1)
