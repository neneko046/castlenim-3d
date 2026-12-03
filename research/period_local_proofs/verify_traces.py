"""Verify local contradictions by direct move enumeration.
Usage: python verify_traces.py nested_masks.txt proofs.txt
Requires the separately checked positive mask certificate and its dominant seed.
"""
import sys
from pathlib import Path
from functools import lru_cache
from itertools import product
K=3
D=tuple(d for d in product(range(-K,K+1),repeat=3) if max(map(abs,d))==K and sum(d)<0)
def add(p,d):return tuple(a+b for a,b in zip(p,d))
def zero(p):return min(p)<0 or not any(a//K%2 for a in p)
def legal(p,q):return min(q)>=0 and max(abs(a-b) for a,b in zip(p,q))==K and sum(q)<sum(p)
lines=Path(sys.argv[1]).read_text().splitlines();I,J,P=map(int,lines[0].split());assert (I,J,P)==(20,60,96)
m={tuple(v[:3]):v[3] for v in (list(map(int,l.split())) for l in lines[1:])}
@lru_cache(None)
def R(p):
    if zero(p):return False
    x,y,z=sorted(p)
    # Every positive-set lookup is in the periodic tail. Thus all proofs lift by 288.
    assert x==p[0] and y>=J*K, p
    i,j,l=x//K,y//K,z//K;r,s,t=x%K,y%K,z%K
    if i%2==0 and j%2==0 and l%2==1 and (l>=i+j+3 or (l==i+j+1 and t>=max(r,s)+(min(r,s)>0))):return True
    h=(j-J)//P*P;j-=h;l-=h
    return bool(m.get((i,j,l),0)&(1<<(9*r+3*s+t)))
@lru_cache(None)
def E0(p):
    return zero(p) or any(R(add(p,d)) for d in D)
outside={d:tuple(e for e in D if max(map(abs,add(d,e)))!=K or sum(add(d,e))>=0) for d in D}
@lru_cache(None)
def E2(p):
    if E0(p):return True
    for d in D:
        q=add(p,d)
        if zero(q):continue
        if all(E0(add(q,e)) for e in outside[d]):return True
    return False

def verify(proof,shift):
    vals={};assumption=None;end=False
    def shiftp(a):return (a[0],a[1]+shift,a[2]+shift)
    def false(p):return vals[p]==0 if p in vals else E2(p)
    for line in proof:
        kind,*rest=line.split();r=list(map(int,rest));p=shiftp(r[:3]);assert not zero(p)
        if kind=='A':assert assumption is None and r[3]==1;assumption=p;v=1
        elif kind=='N':
            q=shiftp(r[3:]);assert legal(p,q) or legal(q,p);assert vals.get(q)==1;v=0
        elif kind=='D':
            q=shiftp(r[3:]);assert not zero(q);assert p==q or legal(q,p)
            assert all(false(w) for w in [q]+[add(q,d) for d in D] if w!=p),(p,q)
            v=1
        elif kind=='E':
            assert all(false(w) for w in [p]+[add(p,d) for d in D]),p
            end=True;break
        else:raise AssertionError(kind)
        assert p not in vals or vals[p]==v
        vals[p]=v
    assert end and assumption is not None
    print('excluded',assumption,'steps',len(proof),flush=True)

proofs=[b.strip().splitlines() for b in Path(sys.argv[2]).read_text().replace('BEGIN','').split('END') if b.strip()]
for sh in (-72,0,72,144):
    for proof in proofs:verify(proof,sh)
print('PASS',len(proofs)*4,'infinite arithmetic families; shift by 288 preserves every checked premise')
