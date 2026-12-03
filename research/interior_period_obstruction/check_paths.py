from itertools import product
from math import comb

def check(k,P,N):
    assert k>=9 and P%2==0 and N>=max(10,P)
    T=(0,k*P,k*P)
    U=(k*P,k*P,0)
    add=lambda p,t:tuple(a+b for a,b in zip(p,t))
    swap=lambda p:(p[2],p[1],p[0])
    def valid(p):
        assert all(k*N<=a<k*(4*N+2) for a in p),p
        assert 2*max(p)<sum(p),p
    residues=[r for r in product(range(k),repeat=3) if r[1]+r[2]>k+r[0]]
    assert len(residues)==comb(k,3)
    seen=set();paths=0
    for j in range(N,2*N+1):
        if j%P:continue
        for l in range(N,2*N+1):
            if l%2:continue
            for r in residues:
                pts=[add((k*(j+l+1-m*P),k*j,k*(l+m*P)),r) for m in range(j//P+1)]
                for p in pts:valid(p)
                a,b,c=(x//k for x in pts[0]);assert a==b+c+1 and a%2==1 and b%2==c%2==0
                a,b,c=(x//k for x in pts[-1]);assert c==a+b-1 and a%2==1 and b%2==c%2==0
                paths+=1
                for p,q in zip(pts,pts[1:]):
                    mid=add(p,T);assert mid==add(q,U);valid(mid)
                    for u in (p,swap(q)):
                        valid(u);valid(add(u,T));assert u not in seen;seen.add(u)
    assert paths>=comb(k,3)*(N//P)*(N//2+1)
    print(k,P,N,'paths',paths,'distinct candidate edges',len(seen))
if __name__=='__main__':
    for k,P,N in [(9,2,10),(9,4,12),(11,6,12),(9,12,12)]:check(k,P,N)
