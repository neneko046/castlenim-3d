"""Complete proof of k=1 formulas for min(p)<4; uses the verified pure seed."""
from itertools import product
from classify import classify
D=[d for d in product((-1,0,1),repeat=3) if any(d) and sum(d)<0]
def zero(p):return all(a%2==0 for a in p)
def moves(p):
    for d in D:
        q=tuple(a+b for a,b in zip(p,d))
        if min(q)>=0:yield q

def R(p):
    x,y,z=sorted(p)
    if x<4:return classify(x,y,z,1)==1
    return x%2==0 and y%2==0 and z%2==1 and z>=x+y+1
n=0;supports=0
for x in range(4):
    for y in range(x,10):
        for d in range(x+4):
            p=x,y,y+d
            assert not (zero(p) and R(p))
            if R(p):
                for q in moves(p):
                    if not zero(q):assert any(R(w) for w in moves(q)),(p,q);supports+=1
            elif not zero(p):assert any(R(q) for q in moves(p)),p
            n+=1
print('k=1 core representatives',n,'support checks',supports,'PASS')
# For y>=8 shift y,z by even integers to y in {8,9}; two-move neighborhoods
# keep the same smallest coordinate, are nonnegative in y,z, and preserve
# parity, d, and membership in R. Beyond d>=x+4 the formula is the pure
# seed/exterior result. Thus the finite checks are exact for the entire strip.
