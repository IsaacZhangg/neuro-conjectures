"""Absorption rule (Prabhakar 2026, Lemma 8.1) and Lemma Z (Lemma 4.2) tests."""
from itertools import combinations, product
from codes import *

def linked_pairs(C, T, v):
    """pairs (alpha,beta), alpha!=beta, with some mu<=v and Tk(mu+alpha)=Tk(mu+beta)!=0"""
    neurons=sorted(set().union(*C))
    out=set()
    vs=sorted(v)
    for k in range(len(vs)+1):
        for mu in combinations(vs,k):
            mu=frozenset(mu)
            for al,be in combinations(neurons,2):
                ta=T.tk(mu|{al})
                if ta and ta==T.tk(mu|{be}):
                    out.add((al,be)); out.add((be,al))
    return out

def absorption_fail(C, maxlen=None, verbose=False):
    """Return a pair (u,w) of codewords with no admissible segment sequence, or None."""
    T=Trunks(C)
    words=sorted(C,key=lambda c:(len(c),sorted(c)))
    LP={v:linked_pairs(C,T,v) for v in words}
    comp={u:[w for w in words if w!=u and (u<=w or w<=u)] for u in words}
    def ok_add(seq,new):
        j=len(seq)
        # interval property: neuron in seq[i] and new must be in all between
        for i in range(j):
            common=seq[i]&new
            for m in range(i+1,j):
                if not common<=seq[m]: return False
        full=seq+[new]
        for m in range(j+1):
            vm=full[m]; lp=LP[vm]
            if not lp: continue
            for i in range(m+1):
                for al in full[i]:
                    for be in new:
                        if (al,be) in lp and not (al in vm and be in vm): return False
        return True
    for u,w in combinations(words,2):
        found=False
        stack=[[u]]
        seen=set()
        while stack and not found:
            seq=stack.pop()
            last=seq[-1]
            for nx in comp[last]:
                if nx in seq: continue
                if not ok_add(seq,nx): continue
                if nx==w:
                    found=True; break
                key=(tuple(seq),nx)
                stack.append(seq+[nx])
        if not found:
            # also allow direct [u] if u==w impossible; check single step handled
            return (u,w)
    return None

def explain(C, u, w, limit=20):
    """Enumerate sequences from u to w satisfying comparability and the interval
    property, and report the absorption violation of each."""
    T=Trunks(C)
    words=sorted(C,key=lambda c:(len(c),sorted(c)))
    LP={v:linked_pairs(C,T,v) for v in words}
    def interval_ok(seq):
        for i in range(len(seq)):
            for j in range(i+2,len(seq)):
                for m in range(i+1,j):
                    if not (seq[i]&seq[j])<=seq[m]: return False
        return True
    out=[]
    def dfs(seq):
        if len(out)>=limit: return
        if seq[-1]==w:
            viol=None
            for m in range(len(seq)):
                for i in range(m+1):
                    for j in range(m,len(seq)):
                        for al in seq[i]:
                            for be in seq[j]:
                                if (al,be) in LP[seq[m]] and not (al in seq[m] and be in seq[m]):
                                    viol=viol or (al,be,i,m,j)
            out.append(([show(x) for x in seq],viol)); return
        for nx in words:
            if nx in seq or not (nx<=seq[-1] or seq[-1]<=nx): continue
            if interval_ok(seq+[nx]): dfs(seq+[nx])
    dfs([u])
    return out

def mu_witness(C, v, al, be):
    T=Trunks(C)
    vs=sorted(v)
    for k in range(len(vs)+1):
        for mu in combinations(vs,k):
            mu=frozenset(mu)
            if T.tk(mu|{al}) and T.tk(mu|{al})==T.tk(mu|{be}): return mu
