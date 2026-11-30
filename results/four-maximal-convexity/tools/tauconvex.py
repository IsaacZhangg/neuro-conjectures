"""For each nonempty face tau of Delta(D), find convex open boxes V_j (j not in tau)
inside X=(0,K)^d whose code relative to X is the link code {c - tau : c in Tk(tau)}.
This gives the realization of Prabhakar (2026, Remark in Sec. 6) in which every
U_phi with phi >= tau is convex."""
import sys, json
from codes import *
from boxes import find_box_realization

def link_code(D, tau):
    return frozenset(c - tau for c in D if tau <= c)

def box_code_rel(boxes, d, K):
    from itertools import product
    reps=[]
    for k in range(K):
        reps.append(2*k+1)          # open cell (k,k+1) doubled
        if k: reps.append(2*k)
    code=set()
    for cell in product(reps, repeat=d):
        code.add(frozenset(i for i,b in boxes.items() if all(2*b[t][0]<cell[t]<2*b[t][1] for t in range(d))))
    return frozenset(code)

def run(D, tries=((1,4),(2,4),(2,6),(3,4),(2,8))):
    Delta=complex_of(D); out={}
    for tau in sorted(Delta,key=lambda f:(len(f),sorted(f))):
        if not tau: continue
        L=link_code(D,tau)
        if L=={frozenset()}:
            out[show(tau)]=('trivial',None); continue
        neurons=set().union(*L)
        res=None
        for d,K in tries:
            Lp=L
            b=find_box_realization(L,d,K,require_empty=True)
            if b:
                ok=box_code_rel(b,d,K)==L
                res=(d,K,b,ok); break
        out[show(tau)]=res
        print(show(tau), show_code(L), res and res[:2], res and res[3], flush=True)
    return out
if __name__=='__main__':
    D=parse(sys.argv[1])
    r=run(D)
    json.dump({k:(v if v is None or v[0]=='trivial' else [v[0],v[1],{n:list(map(list,bb)) for n,bb in v[2].items()},v[3]]) for k,v in r.items()},open(sys.argv[2],'w'))
