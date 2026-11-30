"""Search for 7-neuron locally good codes C with C|A non-open-convex and
C|B non-closed-convex, where the restrictions are known codes.
"""
import sys, itertools, json
sys.path.insert(0, '..')
sys.path.insert(0, '.')
from codes import *

N5 = '12345'
STAR = parse('2345,123,124,145,12,14,23,24,45,2,4', N5)
DSTAR = downclose(STAR)
FORBID = {parse(w, N5) - {0} for w in ['1', '234', '245']}
FORBID = {next(iter(x)) for x in FORBID}
OPT = sorted(set(DSTAR) - set(STAR) - FORBID)
assert len(OPT) == 9, len(OPT)

def nonopen_family():
    for k in range(len(OPT) + 1):
        for S in itertools.combinations(OPT, k):
            yield STAR | frozenset(S)

CLOSED_BAD = {
  'C6': parse('125,234,145,123,4,23,15,12', N5),
  'C10': parse('134,245,234,135,12,1,5,34,13,2,24', N5),
  'C15': parse('145,125,123,234,345,23,15,45,34,12', N5),
}

def fiber(N, M):
    """Largest code with restrictions N to A and M to B (A,B from masks)."""
    pass

def run(n_total=7, overlap=3):
    found = []
    A = (1 << 5) - 1  # neurons 0..4
    newB = [5 + i for i in range(5 - overlap)]
    stats = dict(pairs=0, matching=0, fiber_surj=0)
    fam = list(nonopen_family())
    for name, M in CLOSED_BAD.items():
        for S in itertools.combinations(range(5), overlap):
            # ways to map M's neurons: choose which M neurons go to S (ordered) and rest to new
            for img in itertools.permutations(range(5)):
                # img[j] = position of M-neuron j in the list S+newB
                targets = list(S) + newB
                perm = {j: targets[img[j]] for j in range(5)}
                if overlap < 5:
                    # canonical: new neurons ordered (avoid duplicates)
                    newpos = [img[j] for j in range(5) if img[j] >= overlap]
                    if newpos != sorted(newpos):
                        continue
                Mp = relabel(M, perm)
                Smask = sum(1 << s for s in S)
                Bmask = sum(1 << t for t in targets)
                MS = restrict(Mp, Smask)
                for N in fam:
                    stats['pairs'] += 1
                    if restrict(N, Smask) != MS:
                        continue
                    stats['matching'] += 1
                    F = frozenset(a | b for a in N for b in Mp if a & Smask == b & Smask)
                    obs, und = local_obstructions(F)
                    if not obs and not und:
                        found.append((name, S, perm, show_code(F, '1234567')))
                    elif und:
                        print('undecided', show_code(F, '1234567'))
    return stats, found

if __name__ == '__main__':
    st, fd = run()
    print(st, len(fd))
    for f in fd[:20]:
        print(f)
    json.dump(fd, open('/tmp/claude-0/-home-user/dbde88df-6186-5a72-9763-c554b8469372/scratchpad/glue3.json', 'w'))
