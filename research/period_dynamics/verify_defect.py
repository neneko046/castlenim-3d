"""Direct-move three-valued proof; no model or external libraries required."""
from itertools import product
from functools import lru_cache
from pathlib import Path

K=3
P=(38,280,301)
Q=(41,277,300)
MOVES=tuple(d for d in product(range(-K,K+1),repeat=3)
            if max(map(abs,d))==K and sum(d)<0)

def load():
    leaves={}
    for line in Path(__file__).with_name("boundary_masks.txt").read_text().splitlines():
        if not line.strip():continue
        x,y,b0,b1=line.split()
        x,y=int(x),int(y)
        for v,b in enumerate((int(b0,16),int(b1,16))):
            for j in range(b.bit_length()):
                if b>>j&1:
                    p=(x,y,288+j)
                    assert p not in leaves
                    leaves[p]=v
    assert len(leaves)==258 and leaves[Q]==0
    return leaves

def verify(qvalue):
    fixed=load()|{Q:qvalue}
    minrank=sum(P)-22
    @lru_cache(None)
    def val(x,y,z):
        p=(x,y,z)
        if min(p)<0 or all(t//K%2==0 for t in p):return 0
        if p in fixed:return fixed[p]
        if not 36<=x<39 or sum(p)<minrank:return None
        unknown=False
        for a,b,c in MOVES:
            v=val(x+a,y+b,z+c)
            if v==1:return 0
            if v is None:unknown=True
        return None if unknown else 1
    result=val(*P)
    print("Q",qvalue,"P",result,"queries",val.cache_info())
    assert result==1-qvalue

if __name__=="__main__":
    for v in (0,1):verify(v)
