"""Cut wheels: partial wheels (s1,s2,s3,t) for which every chain of comparable
codewords containing t, from one containing s1|t to one containing s3|t, passes
through a codeword containing s2|t. Then W(iii) holds in every realization in
which U_t is convex (a segment inside U_t from U_{s1 t} to U_{s3 t} crosses atoms
whose codewords form such a chain), so the tuple is a wheel of every realization."""
from codes import *

def is_cut(D, s1, s2, s3, t):
    W=[c for c in D if t<=c]
    blk=s2|t
    src=[c for c in W if (s1|t)<=c]
    tgt=set(c for c in W if (s3|t)<=c)
    if any(blk<=c for c in src) or any(blk<=c for c in tgt): return True
    seen=set(src); st=list(src)
    while st:
        u=st.pop()
        if u in tgt: return False
        for v in W:
            if v in seen or blk<=v: continue
            if u<=v or v<=u:
                seen.add(v); st.append(v)
    return True

def cut_wheels(D, first=False):
    out=[]
    for w in partial_wheels(D):
        if is_cut(D,*w):
            out.append(w)
            if first: return out
    return out
