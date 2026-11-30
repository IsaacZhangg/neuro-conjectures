import sys, itertools, multiprocessing as mp, json
sys.path.insert(0, '.'); sys.path.insert(0, 'tools')
from codes import *
import glue_search as g
import six_search as s6

WORDS = None
def work(chunk):
    N = g.STAR
    words = sorted(N)
    hits = []
    for first in chunk:
        for rest in itertools.product((0, 1, 2), repeat=len(words) - 3):
            choice = first + rest
            C = {0}
            for w, ch in zip(words, choice):
                if ch in (0, 2): C.add(w)
                if ch in (1, 2): C.add(w | 32)
            C = frozenset(C)
            if not any(c >> 5 for c in C): continue
            if not descent_certificates(C): continue
            obs, und = local_obstructions(C)
            if und or not obs:
                hits.append((show_code(C, '123456'), bool(und)))
    return hits

if __name__ == '__main__':
    firsts = list(itertools.product((0, 1, 2), repeat=3))
    with mp.Pool(4) as p:
        res = p.map(work, [[f] for f in firsts])
    hits = [h for r in res for h in r]
    print(len(hits))
    json.dump(hits, open(sys.argv[1], 'w'))
    for h in hits[:20]: print(h)
