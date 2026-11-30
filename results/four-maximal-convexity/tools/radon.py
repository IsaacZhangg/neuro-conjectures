"""Radon obstructions. Put one point x_i in each open set U_{s_i} (s_i a face).
For any n points in R^d with d <= n-2, some bipartition I|J has
conv(x_I) and conv(x_J) meeting at a point y. If every bipartition forces a
contradiction at y, the code has no convex realization in R^(n-2).

Rules at y, for a side S:  y in U_j for every j common to all s_i (i in S);
absorption (Prabhakar 2026, Lemma 4.1): if every s_i (i in S) contains alpha or
beta (faces), so y is in conv(U_alpha u U_beta), and y is in U_mu with
Tk(mu+alpha) = Tk(mu+beta) != {} then y is in U_(mu+alpha+beta).
We branch over the codeword w = c(y) (w contains the forced set) and close
under the rules with mu <= w; w is excluded if the closure leaves w."""
from itertools import combinations, product
from codes import *

def side_covers(labels, faces):
    """pairs (alpha,beta) of faces such that every label contains alpha or beta"""
    out=[]
    for al,be in combinations(faces,2):
        if all(al<=s or be<=s for s in labels): out.append((al,be))
    return out

def side_ok(D, T, w, labels, faces):
    common=frozenset.intersection(*labels)
    if not common<=w: return False
    ws=sorted(w)
    subs=[frozenset(m) for k in range(len(ws)+1) for m in combinations(ws,k)]
    for al,be in side_covers(labels,faces):
        for mu in subs:
            ta=T.tk(mu|al)
            if ta and ta==T.tk(mu|be) and not (al|be)<=w: return False
    return True

def partition_contradicts(D, T, I, J, faces):
    for w in D:
        if side_ok(D,T,w,I,faces) and side_ok(D,T,w,J,faces): return False, w
    return True, None

def radon_obstruction(D, labels, verbose=False):
    T=Trunks(D); faces=[f for f in complex_of(D) if f]
    n=len(labels); idx=range(n)
    for r in range(1,n//2+1):
        for I in combinations(idx,r):
            J=[i for i in idx if i not in I]
            if r==n-r and I[0]!=0: continue
            ok,w=partition_contradicts(D,T,[labels[i] for i in I],[labels[j] for j in J],faces)
            if not ok:
                if verbose: print('survives',[show(labels[i]) for i in I],[show(labels[j]) for j in J],show(w))
                return False
    return True
