from itertools import combinations
from codes import *

def max_int_faces(C):
    F=facets_of(C); out=set()
    for k in range(1,len(F)+1):
        for S in combinations(F,k):
            I=frozenset.intersection(*S)
            if I: out.add(I)
    return out
def is_mic(C): return max_int_faces(C)<=set(C)

def obstructed(D):
    if has_local_obstruction(D): return 'LO'
    if sprockets(D,first=True): return 'sprocket'
    if split_cover_certificates(D,first=True): return 'splitcover'
    from absorb import absorption_fail
    if absorption_fail(D): return 'absorption'
    return None

def code_from_types(T):
    F=[frozenset(t for t in T if str(i) in t) for i in range(1,5)]
    Delta=complex_of(F)
    return F,Delta,minimal_code(Delta)

if __name__=='__main__':
    import sys
    T=sys.argv[1].split(',')
    # rename neurons to letters
    names={t:chr(97+i) for i,t in enumerate(T)}
    F=[frozenset(names[t] for t in T if str(i) in t) for i in range(1,5)]
    Delta=complex_of(F); C=minimal_code(Delta)
    print('types',names); print('facets',[show(f) for f in F])
    print('C',show_code(C),'|Delta|',len(Delta))
    print('MIC faces',sorted(show(x) for x in max_int_faces(C)))
    print('C obstruction',obstructed(C), sprockets(C,first=True))
    free=sorted(Delta-C,key=lambda s:(len(s),sorted(s)))
    W=[]
    for s in free:
        D=C|{s}
        o=obstructed(D)
        print(show(s), o, 'MIC' if is_mic(D) else '')
        if o is None: W.append(s)
    Dmax=Delta-set(W)
    print('witness cands',[show(w) for w in W])
    print('Dmax',show_code(Dmax),'obstr',obstructed(Dmax), 'pw',len(partial_wheels(Dmax)))
