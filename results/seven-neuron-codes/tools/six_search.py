"""6-neuron search: C on neurons 1..6 with C|{1..5} = N (non-open-convex
family member) and C carrying a distance-descent certificate, C locally good."""
import sys, itertools, random, time
sys.path.insert(0, '.'); sys.path.insert(0, 'tools')
from codes import *
import glue_search as g

def extensions(N, new=5):
    words = sorted(N)
    for choice in itertools.product((0, 1, 2), repeat=len(words)):
        C = set()
        for w, ch in zip(words, choice):
            if ch in (0, 2): C.add(w)
            if ch in (1, 2): C.add(w | (1 << new))
        C.add(0)
        yield frozenset(C)

def search(N, limit=None, seed=None):
    hits = []
    t = time.time(); n = 0
    gen = extensions(N)
    for C in gen:
        n += 1
        if limit and n > limit: break
        # cheap necessary condition: some codeword must contain neuron 6 (else no new info)
        if not any(c >> 5 for c in C): continue
        if not descent_certificates(C): continue
        obs, und = local_obstructions(C)
        if und: print('undecided', show_code(C, '123456'))
        if not obs and not und:
            hits.append(C)
    return n, hits, time.time() - t

if __name__ == '__main__':
    n, hits, dt = search(g.STAR, limit=int(sys.argv[1]) if len(sys.argv) > 1 else None)
    print(n, len(hits), round(dt, 1))
    for h in hits[:10]: print(show_code(h, '123456'))
