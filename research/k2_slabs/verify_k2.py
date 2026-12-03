"""Independent exact certificate for k=2. Standard library only."""
from itertools import product
from functools import lru_cache
from pathlib import Path
K=2; X=32; J=50; L=16; A=180
D=tuple(d for d in product(range(-K,K+1),repeat=3) if max(map(abs,d))==K and sum(d)<0)
def zero(p):return not any(a//K%2 for a in p)
def moves(p):
    for d in D:
        q=tuple(a+b for a,b in zip(p,d))
        if min(q)>=0:yield q
def oriented(p):
    i,j,l=(a//K for a in p);r,s,t=(a%K for a in p)
    return i%2==j%2==0 and l%2==1 and (l>=i+j+3 or (l==i+j+1 and t>=max(r,s)+(min(r,s)>0)))
def seed(p):return oriented(tuple(sorted(p)))
# Oriented seed supports itself: all possible local two-move neighborhoods
# reduce to these representatives (see proof in README).
checks=0
for i,j,h in product((0,2),(0,2),(1,3,5,7,9)):
    for r,s,t in product(range(K),repeat=3):
        p=(K*i+r,K*j+s,K*(i+j+h)+t)
        if not oriented(p):continue
        for q in moves(p):
            if not zero(q):assert any(oriented(w) for w in moves(q)),(p,q);checks+=1
print('seed option checks',checks,flush=True)
M=[tuple(int(a,16) for a in line.split()) for line in Path(__file__).with_name('masks.txt').read_text().splitlines()]
assert len(M)==X and all(len(row)==L for row in M)
assert all(0<=m<1<<(x+4*K) for x,row in enumerate(M) for m in row)
def cand(p):
    x,y,z=sorted(p);d=z-y
    return x<X and y>=J and d<x+4*K and bool(M[x][(y-J)%L]>>d&1)
def R(p):return seed(p) or cand(p)
# Compute the actual Boolean recurrence independently by direct move enumeration.
B={}
for n in range(A+1):
    for x in range(n//3+1):
        for y in range(x,(n-x)//2+1):
            p=(x,y,n-x-y)
            B[p]=not zero(p) and not any(B[tuple(sorted(q))] for q in moves(p))
# Every candidate at low rank must be an actual positive. This is an anchor,
# not an assumption of periodicity.
anchors=0
for p,b in B.items():
    if cand(p):assert b,p;anchors+=1
print('direct DP states',len(B),'candidate anchor checks',anchors,flush=True)
# Any candidate with y<J+2K lies within A. All other candidates have a
# two-move neighborhood with smaller coordinate fixed in its role, y>=J.
assert (X-1)+2*(J+2*K-1)+(X-1+4*K-1)<=A
assert J>X+2*K
assert L%(2*K)==0
@lru_cache(None)
def E(p):return any(R(q) for q in moves(p))
# Check an entire common period at y>=J+2K. Membership of R, zero and
# move geometry in the two-move neighborhood is translation invariant.
support=0
for x in range(X):
    for y in range(J+2*K,J+2*K+L):
        for d in range(x+4*K):
            p=(x,y,y+d)
            if not cand(p):continue
            assert not zero(p)
            for q in moves(p):
                if not zero(q):assert E(q),(p,q);support+=1
print('candidate support option checks',support,flush=True)
# All nonzero core points in the first eight slabs are classified by
# membership in R or a legal move to R. The exterior formula follows by
# subtracting k on coordinates where block parity differs from 001.
periods=[];num=0
for i in range(8):
    word={}
    for x in range(2*i,2*i+2):
        for y in range(J+2*K,J+2*K+L):
            for d in range(x+4*K):
                p=(x,y,y+d);b=R(p);z=zero(p)
                assert z or b or E(p),p
                assert not (b and (z or E(p))),p
                word[x,y%L,d]=int(b) if not z and b else 0 if z else 2
                num+=1
    period=min(P for P in range(1,L//K+1) if all(v==word[x,(y+P*K)%L,d] for (x,y,d),v in word.items()))
    assert period%2==0
    periods.append(period)
print('complete tail core representatives',num,'least eventual block periods',periods,flush=True)
assert periods==[2,4,4,8,8,8,8,8]
# Check short seam as well: y>=J but y<J+2K. For y<J the direct DP
# already covers the entire core of the requested slab.
seams=0
for x in range(16):
    for y in range(max(x,J),J+2*K):
        for d in range(x+4*K):
            p=(x,y,y+d)
            assert sum(p)<=A
            assert B[p]==R(p),p;seams+=1
assert 15+2*(J-1)+(15+4*K-1)<=A
print('seam checks',seams,'PASS',flush=True)
# Exact earliest uniform y thresholds for sorted slabs (only y>=x is queried).
thresholds=[]
for i,P in enumerate(periods):
    last=-1
    for x in range(2*i,2*i+2):
        for y in range(x,J+2*K):
            for d in range(x+4*K):
                p=(x,y,y+d);q=(x,y+P*K,y+d+P*K)
                assert sum(q)<=A
                if B[p]!=B[q] or zero(p)!=zero(q):last=max(last,y)
    thresholds.append(last+1)
print('least y thresholds',thresholds,flush=True)
assert thresholds==[0,5,10,17,16,18,24,26]
from classify import classify, PREFIX, THRESHOLDS
assert tuple(thresholds)==THRESHOLDS
for x in range(16):
    v=tuple(sum(1<<d for d in range(x+4*K) if B[x,y,y+d]) for y in range(x,thresholds[x//2]))
    assert PREFIX[x]==v
classified=0
for p,b in B.items():
    h=classify(*p)
    if h is not None:
        assert h==(0 if zero(p) else 1 if b else 2),p
        classified+=1
print('standalone classifier checks',classified,'PASS',flush=True)
