"""Audit shared premises against the archived, separately verified R/E0/E2 sets."""
from functools import lru_cache
from pathlib import Path
import sys
from verify_defect import MOVES as D,Q,load
def add(p,d):return tuple(a+b for a,b in zip(p,d))
def zero(p):return all(a//3%2==0 for a in p)
def seed(p):
    x,y,z=sorted(p);i,j,l=x//3,y//3,z//3;r,s,t=x%3,y%3,z%3
    return i%2==0 and j%2==0 and l%2==1 and (l>=i+j+3 or (l==i+j+1 and t>=max(r,s)+(min(r,s)>0)))
lines=Path(sys.argv[1]).read_text().splitlines();I,J,P=map(int,lines[0].split());m={tuple(v[:3]):v[3] for v in (list(map(int,l.split())) for l in lines[1:])}
assert (I,J,P)==(20,60,96)
@lru_cache(None)
def R(p):
    if min(p)<0:return False
    p=tuple(sorted(p));i,j,l=(a//3 for a in p);r,s,t=(a%3 for a in p)
    if seed(p):return True
    if j>=J:h=(j-J)//P*P;j-=h;l-=h
    return bool(m.get((i,j,l),0)&(1<<(9*r+3*s+t)))
@lru_cache(None)
def E0(p):
    if min(p)<0 or zero(p):return True
    x,y,z=sorted(p)
    if z>=x+y+12:return not seed(p)
    return any(R(add(p,d)) for d in D)
outside={d:tuple(e for e in D if max(map(abs,add(d,e)))!=3 or sum(add(d,e))>=0) for d in D}
@lru_cache(None)
def E2(p):
    if E0(p):return True
    for d in D:
        q=add(p,d)
        if min(q)<0 or zero(q):continue
        if all(E0(add(q,e)) for e in outside[d]):return True
    return False
counts=[0,0,0,0]
for (x,y,z),b in sorted(load().items()):
    if (x,y,z)==Q:continue
    ps=[(x,y+h,z+h) for h in (-72,0,72,144)]
    if b and all(R(p) for p in ps):counts[0]+=1
    elif not b and all(E0(p) for p in ps):counts[1]+=1
    elif not b and all(E2(p) for p in ps):counts[2]+=1
    else:counts[3]+=1;print(x,y,z,b)
print("R E0 E2-only unknown:",counts)
assert counts==[0,207,11,39]
