import json, sys, itertools, collections
sys.path.insert(0, '.')
from codes import *
src = sys.argv[1]
fd = json.load(open(src))
STAR = parse('2345,123,124,145,12,14,23,24,45,2,4', '12345')
codes = {}
for name, S, perm, cs in fd:
    C = parse(cs, '1234567')
    codes.setdefault(C, set()).add(name)
print('distinct labelled codes', len(codes))
PERMS = list(itertools.permutations(range(7)))
def inv(C):
    deg = sorted(sorted(popcount(c) for c in C if c >> i & 1) for i in range(7))
    return (len(C), tuple(sorted(popcount(c) for c in C)), tuple(map(tuple, deg)))
groups = collections.defaultdict(list)
for C in codes: groups[inv(C)].append(C)
def canon(C):
    best = None
    for p in PERMS:
        t = tuple(sorted(sum(1 << p[i] for i in bits(c)) for c in C))
        if best is None or t < best: best = t
    return best
classes = {}
for k, L in groups.items():
    for C in L:
        classes.setdefault(canon(C), set()).update(codes[C])
print('isomorphism classes', len(classes))
sizes = collections.Counter(len(c) for c in classes)
print('by size', sorted(sizes.items()))
json.dump([[list(c), sorted(n)] for c, n in classes.items()], open(sys.argv[2], 'w'))
