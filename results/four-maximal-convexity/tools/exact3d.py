"""Exact code of a family of open polyhedra in R^3 (each a list of strict
inequalities a.x < b with rational a, b). Slab method: slice at every x
coordinate of a vertex of the plane arrangement and at midpoints between
consecutive ones; in each slice, slice again at every y coordinate of a vertex
of the line arrangement and at midpoints; on each line, evaluate at every
breakpoint and midpoint. Every face of the arrangement that carries a nonempty
codeword is bounded, so it is met by one of the evaluation points."""
from fractions import Fraction as F
from itertools import combinations

def solve3(P):
    (a1,b1),(a2,b2),(a3,b3)=P
    M=[list(a1)+[b1],list(a2)+[b2],list(a3)+[b3]]
    n=3
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]!=0),None)
        if piv is None: return None
        M[c],M[piv]=M[piv],M[c]
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]/M[c][c]
                M[r]=[M[r][k]-f*M[c][k] for k in range(n+1)]
    return tuple(M[i][n]/M[i][i] for i in range(n))

def mids(vals):
    v=sorted(set(vals))
    if not v: return [F(0)]
    out=[v[0]-1]
    for i,x in enumerate(v):
        out.append(x)
        if i+1<len(v): out.append((x+v[i+1])/2)
    out.append(v[-1]+1)
    return out

def code3(sets):
    names=list(sets)
    planes={}
    for n in names:
        for a,b in sets[n]:
            a=tuple(F(t) for t in a); b=F(b)
            planes[(a,b)]=1
    planes=list(planes)
    xs=[]
    for T in combinations(planes,3):
        p=solve3(T)
        if p is not None: xs.append(p[0])
    def member(pt):
        return frozenset(n for n in names if all(sum(F(ai)*xi for ai,xi in zip(a,pt))<F(b) for a,b in sets[n]))
    code=set()
    for x0 in mids(xs):
        # lines in (y,z): a1*x0 + a2 y + a3 z = b
        lines=[]
        for a,b in planes:
            c=b-a[0]*x0
            if a[1]!=0 or a[2]!=0: lines.append(((a[1],a[2]),c))
        ys=[]
        for (u,c),(v,d) in combinations(lines,2):
            det=u[0]*v[1]-u[1]*v[0]
            if det!=0: ys.append((c*v[1]-u[1]*d)/det)
        for y0 in mids(ys):
            zs=[(c-u[0]*y0)/u[1] for u,c in lines if u[1]!=0]
            for z0 in mids(zs):
                code.add(member((x0,y0,z0)))
    return frozenset(code)
