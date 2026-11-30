import sys, json
from itertools import combinations
from codes import *

def nerve_faces(maxfaces):
    out=set()
    for f in maxfaces:
        for k in range(1,len(f)+1):
            for s in combinations(sorted(f),k): out.add(frozenset(s))
    return sorted(out,key=lambda s:(len(s),sorted(s)))

NERVES={'L25':[{1,2,3},{1,3,4},{2,4}], 'L26':[{1,2,3},{1,2,4},{1,3,4},{2,3,4}][:3]}
# L25: triangles 123,134 plus edge 24 ; L26: triangles 123,124,134 (234 missing) - all edges present
def run(name):
    mf=[frozenset(x) for x in NERVES[name]]
    N=nerve_faces(mf)
    tri=[f for f in N if len(f)==3]
    rest=[f for f in N if len(f)<3]
    res=[]
    for k in range(0,len(rest)+1):
        for extra in combinations(rest,k):
            T=list(tri)+list(extra)
            # nerve generated must equal N: every edge/vertex is covered by triangles here except 24 in L25
            gen=set()
            for t in T:
                for kk in range(1,len(t)+1):
                    for s in combinations(sorted(t),kk): gen.add(frozenset(s))
            if gen!=set(N): continue
            ok=True
            for i in range(1,5):
                for j in range(1,5):
                    if i!=j and not any(i in t and j not in t for t in T): ok=False
            if not ok: continue
            lab={t:''.join(map(str,sorted(t))) for t in T}
            F=[frozenset(lab[t] for t in T if i in t) for i in range(1,5)]
            Delta=complex_of(F)
            C=minimal_code(Delta)
            kc=0
            for i,j in combinations(range(4),2):
                I=F[i]&F[j]
                if any(I<=F[m] for m in range(4) if m not in (i,j)): kc+=1
            res.append((len(T),len(Delta),len(C),kc,[lab[t] for t in T]))
    return res
if __name__=="__main__":
  for name in NERVES:
      r=run(name)
      k1=[x for x in r if x[3]==1]
      print(name,len(r),'k=1:',len(k1))
      k1.sort(key=lambda x:(x[1]-x[2],x[0]))
      for x in k1[:8]: print('  ',x)
  