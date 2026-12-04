"""Two-scale limiting classifier from the proved first-four-slab formulas."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four_slabs'))
from classify import classify

def stable_scale(a,b):
    a=tuple(F(x) for x in a); b=tuple(b)
    if len(a)!=3 or len(b)!=3 or any(not isinstance(x,int) for x in b):
        raise ValueError('three rational coordinates and three integer offsets required')
    if any((x,y)<(0,0) for x,y in zip(a,b)):
        raise ValueError('lexicographically nonnegative positions required')
    D=lcm(*(x.denominator for x in a)); M=max(map(abs,b))
    return a,b,D*(2*M+3)

def lattice(a,b,k):
    p=tuple(k*x+y for x,y in zip(a,b))
    assert all(x.denominator==1 and x>=0 for x in p)
    return tuple(int(x) for x in p)

def limit(a,b=(0,0,0)):
    a,b,k=stable_scale(a,b)
    return classify(*lattice(a,b,k),k)

def legal(a,b,c,d):
    """Chebyshev distance (1,0), strict decrease in lexicographic rank."""
    a=tuple(map(F,a));c=tuple(map(F,c))
    if any((x,y)<(0,0) for x,y in zip(c,d)):return False
    delta=tuple((v-u,t-s) for u,v,s,t in zip(a,c,b,d))
    lengths=tuple(max((x,y),(-x,-y)) for x,y in delta)
    return max(lengths)==(1,0) and (sum(x for x,y in delta),sum(y for x,y in delta))<(0,0)

if __name__=='__main__':
    from itertools import product
    n=0
    for a in product((F(0),F(1,3),F(2),F(5,2),F(7)),repeat=3):
        for b in product((-2,0,3),repeat=3):
            if any((x,y)<(0,0) for x,y in zip(a,b)):continue
            A,B,k=stable_scale(a,b)
            h=limit(A,B)
            assert all(classify(*lattice(A,B,k*m),k*m)==h for m in (2,3,5))
            n+=1
    a=(F(5,2),F(6),F(15,2));b=(0,0,0)
    c=(F(7,2),F(6),F(13,2));d=(-1,0,0)
    assert limit(a,b)==2 and limit(c,d)==1 and limit(c)==1
    assert legal(a,b,c,d) and not legal(a,b,c,(0,0,0))
    print('stable scale smoke tests',n,'PASS')
    print('unique witness example: rank equal at leading order, offset loss 1 PASS')
