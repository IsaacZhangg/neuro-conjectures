"""Simulated-annealing search for realizations of a code by open convex
polygons in the plane, and an exact (rational) checker of the code of a
polygon arrangement."""
import numpy as np, random, math
from fractions import Fraction as Fr
from itertools import combinations

def hull(pts):
    pts=sorted(set(map(tuple,pts)))
    if len(pts)<3: return pts
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]   # counterclockwise

def halfplanes(poly):
    """poly ccw vertices -> list of (A,B,C) with interior A x + B y + C > 0"""
    hp=[]
    n=len(poly)
    for i in range(n):
        (x1,y1),(x2,y2)=poly[i],poly[(i+1)%n]
        A=-(y2-y1); B=(x2-x1); C=-(A*x1+B*y1)
        hp.append((A,B,C))
    return hp

def raster_code(polys, names, G=160, lo=-4.0, hi=14.0):
    xs=np.linspace(lo,hi,G); X,Y=np.meshgrid(xs,xs); X=X.ravel(); Y=Y.ravel()
    M=np.zeros((len(names),X.size),bool)
    for k,nm in enumerate(names):
        P=polys[nm]
        if len(P)<3: continue
        m=np.ones(X.size,bool)
        for A,B,C in halfplanes(P): m&=(A*X+B*Y+C)>0
        M[k]=m
    w=np.zeros(X.size,np.int64)
    for k in range(len(names)): w|=(M[k].astype(np.int64)<<k)
    vals,cnt=np.unique(w,return_counts=True)
    return dict(zip(vals.tolist(),cnt.tolist()))

def exact_code(polys):
    """polys: name -> ccw list of rational vertices. Exact code incl. low-dim atoms."""
    hps={nm:[tuple(Fr(v) for v in h) for h in halfplanes([(Fr(x),Fr(y)) for x,y in P])] for nm,P in polys.items()}
    lines=[]
    for H in hps.values():
        for h in H:
            if h not in lines: lines.append(h)
    verts=set()
    for (a1,b1,c1),(a2,b2,c2) in combinations(lines,2):
        det=a1*b2-a2*b1
        if det==0: continue
        x=(-c1*b2+c2*b1)/det; y=(-a1*c2+a2*c1)/det
        verts.add((x,y))
    xsv=sorted(set(v[0] for v in verts))
    if not xsv: xsv=[Fr(0)]
    slabx=[xsv[0]-1]+[(xsv[i]+xsv[i+1])/2 for i in range(len(xsv)-1)]+[xsv[-1]+1]
    pts=set(verts)
    for x in slabx+xsv:
        ys=set()
        for a,b,c in lines:
            if b!=0: ys.add(-(a*x+c)/b)
        ys=sorted(ys)
        if not ys: ys=[Fr(0)]
        cand=[ys[0]-1]+ys+[(ys[i]+ys[i+1])/2 for i in range(len(ys)-1)]+[ys[-1]+1]
        for y in cand: pts.add((x,y))
    for a,b,c in lines:   # vertical lines
        if b==0:
            x=-c/a
            ys=sorted(set(v[1] for v in verts if v[0]==x))
            cand=([ys[0]-1]+ys+[(ys[i]+ys[i+1])/2 for i in range(len(ys)-1)]+[ys[-1]+1]) if ys else [Fr(0)]
            for y in cand: pts.add((x,y))
    code=set()
    for (x,y) in pts:
        code.add(frozenset(nm for nm,H in hps.items() if all(a*x+b*y+c>0 for a,b,c in H)))
    return frozenset(code)

def search(target, iters=20000, nv=5, seed=0, G=120, T0=2.0, init=None, verbose=False):
    """target: code (frozenset of frozensets of single-char names)."""
    rng=random.Random(seed)
    names=sorted(set().union(*target))
    idx={n:i for i,n in enumerate(names)}
    tmask=set(sum(1<<idx[n] for n in c) for c in target)
    def rnd_poly():
        cx,cy=rng.uniform(1,9),rng.uniform(1,9); r=rng.uniform(1,4)
        return [(cx+r*math.cos(2*math.pi*k/nv+rng.random()),cy+r*math.sin(2*math.pi*k/nv+rng.random())) for k in range(nv)]
    pts={n:(init[n] if init else rnd_poly()) for n in names}
    def score(pts):
        polys={n:hull(p) for n,p in pts.items()}
        rc=raster_code(polys,names,G)
        got=set(rc)
        miss=len(tmask-got); extra=sum(rc[w] for w in got-tmask)
        small=sum(max(0,30-rc[w]) for w in got&tmask)
        sc=miss*1000+extra+small*0.5
        if sc==0:
            fc=float_code(polys,names)
            sc=10*len(fc-tmask)+1000*len(tmask-fc)
        return sc, miss, extra
    cur,_,_=score(pts); best=cur; bestpts={n:list(p) for n,p in pts.items()}
    for it in range(iters):
        T=T0*(1-it/iters)+1e-3
        n=rng.choice(names); i=rng.randrange(nv)
        old=pts[n][i]
        s=rng.choice([0.1,0.3,1.0,2.0])
        if rng.random()<0.1:
            dx,dy=rng.gauss(0,s),rng.gauss(0,s)
            old_all=list(pts[n]); pts[n]=[(x+dx,y+dy) for x,y in pts[n]]
            new,m,e=score(pts)
            if new<=cur or rng.random()<math.exp((cur-new)/T): cur=new
            else: pts[n]=old_all
        else:
            pts[n][i]=(old[0]+rng.gauss(0,s),old[1]+rng.gauss(0,s))
            new,m,e=score(pts)
            if new<=cur or rng.random()<math.exp((cur-new)/T): cur=new
            else: pts[n][i]=old
        if cur<best:
            best=cur; bestpts={k:list(p) for k,p in pts.items()}
            if verbose: print(it,best,flush=True)
        if best==0: break
    return best,bestpts

def rationalize(pts, den=100):
    out={}
    for n,p in pts.items():
        q=[(Fr(x).limit_denominator(den),Fr(y).limit_denominator(den)) for x,y in p]
        out[n]=hull(q)
    return out

def verify(target, pts, dens=(4,10,20,50,100,1000)):
    for den in dens:
        polys=rationalize(pts,den)
        if any(len(P)<3 for P in polys.values()): continue
        if exact_code(polys)==target: return polys
    return None

def float_code(polys, names):
    """Slab-method code of an open polygon arrangement, in floats (all cells
    including lower-dimensional ones). Returns dict mask->1."""
    H=[]; owner=[]
    for k,n in enumerate(names):
        for h in halfplanes(polys[n]): H.append(h); owner.append(k)
    L=np.array(H,float)
    A,B,Cc=L[:,0],L[:,1],L[:,2]
    i,j=np.triu_indices(len(L),1)
    det=A[i]*B[j]-A[j]*B[i]
    ok=np.abs(det)>1e-12
    i,j,det=i[ok],j[ok],det[ok]
    vx=(-Cc[i]*B[j]+Cc[j]*B[i])/det; vy=(-A[i]*Cc[j]+A[j]*Cc[i])/det
    xs=np.unique(np.round(vx,9))
    sx=np.concatenate([[xs[0]-1],(xs[1:]+xs[:-1])/2,[xs[-1]+1],xs])
    nb=np.abs(B)>1e-12
    Ys=(-(A[nb][None,:]*sx[:,None]+Cc[nb][None,:])/B[nb][None,:])
    Ys.sort(axis=1)
    mids=(Ys[:,1:]+Ys[:,:-1])/2
    Y=np.concatenate([Ys,mids,Ys[:,:1]-1,Ys[:,-1:]+1],axis=1)
    X=np.repeat(sx[:,None],Y.shape[1],axis=1)
    X=np.concatenate([X.ravel(),vx]); Y=np.concatenate([Y.ravel(),vy])
    w=np.zeros(X.size,np.int64)
    for k,n in enumerate(names):
        m=np.ones(X.size,bool)
        for a,b,c in halfplanes(polys[n]):
            m&=(a*X+b*Y+c)>1e-9
        w|=m.astype(np.int64)<<k
    return set(np.unique(w).tolist())

def search_hull(target, iters=20000, seed=0, G=120, T0=2.0, per=1, verbose=False):
    """Parametrize U_i = int conv{points of codewords containing i}."""
    rng=random.Random(seed)
    names=sorted(set().union(*target))
    idx={n:i for i,n in enumerate(names)}
    tmask=set(sum(1<<idx[n] for n in c) for c in target)
    words=[c for c in target if c]
    P=[(w,(rng.uniform(0,10),rng.uniform(0,10))) for w in words for _ in range(per)]
    def polys_of(P):
        return {n:hull([p for w,p in P if n in w]) for n in names}
    def score(P):
        polys=polys_of(P)
        if any(len(v)<3 for v in polys.values()): return 1e9
        rc=raster_code(polys,names,G)
        got=set(rc)
        miss=len(tmask-got); extra=sum(rc[w] for w in got-tmask)
        small=sum(max(0,30-rc[w]) for w in got&tmask)
        sc=miss*1000+extra+small*0.5
        if miss==0 and extra==0:
            fc=float_code(polys,names)
            sc=10*len(fc-tmask)+1000*len(tmask-fc)+small*0.001
            if sc<0.5 and verify(target,polys,dens=(1000,)) is not None: sc=0
        return sc
    cur=score(P); best=cur; bestP=list(P)
    for it in range(iters):
        T=T0*(1-it/iters)+1e-3
        k=rng.randrange(len(P)); w,old=P[k]
        s=rng.choice([0.1,0.3,1.0,2.5])
        P[k]=(w,(old[0]+rng.gauss(0,s),old[1]+rng.gauss(0,s)))
        new=score(P)
        if new<=cur or rng.random()<math.exp((cur-new)/T): cur=new
        else: P[k]=(w,old)
        if cur<best:
            best=cur; bestP=list(P)
            if verbose: print(it,best,flush=True)
        if best==0: break
    if 0<best<5:   # polish: greedy small moves from the best point set
        P=list(bestP); cur=best
        for it in range(iters):
            k=rng.randrange(len(P)); w,old=P[k]
            s=rng.choice([0.02,0.05,0.1,0.3])
            P[k]=(w,(old[0]+rng.gauss(0,s),old[1]+rng.gauss(0,s)))
            new=score(P)
            if new<=cur: cur=new
            else: P[k]=(w,old)
            if cur<best: best=cur; bestP=list(P)
            if best==0: break
    return best, polys_of(bestP)
