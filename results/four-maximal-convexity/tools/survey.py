import sys, time
from itertools import combinations
from codes import *
from classify import obstructed, is_mic
def analyze(T):
    names={t:chr(97+i) for i,t in enumerate(T)}
    F=[frozenset(names[t] for t in T if str(i) in t) for i in range(1,5)]
    Delta=complex_of(F); C=minimal_code(Delta)
    free=sorted(Delta-C,key=lambda s:(len(s),sorted(s)))
    W=[];WM=[]
    for s in free:
        D=C|{s}
        if obstructed(D) is None:
            W.append(s); WM.append(is_mic(D))
    Dmax=frozenset(Delta-set(W))
    o=obstructed(Dmax)
    return names,F,C,Delta,W,WM,Dmax,o
if __name__=='__main__':
    for T in sys.argv[1:]:
        T=T.split(',')
        t=time.time()
        names,F,C,Delta,W,WM,Dmax,o=analyze(T)
        print(T,'|Δ|',len(Delta),'|C|',len(C),'free',len(Delta)-len(C),'W',[show(w)+('*' if m else '') for w,m in zip(W,WM)],'Dmax obstr',o,'pw',len(partial_wheels(Dmax)) if o!='LO' else '-',round(time.time()-t,1),flush=True)
