"""Exact projection proof of a unique G=1 option, using first four slab theorem.
Requires Python 3, libisl.so.23. No numerical data or candidate fit.
"""
import sys,re
from pathlib import Path
from itertools import permutations
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'four_slabs'))
from classify import rule
from verify_symbolic import space, Set, Map, EMPTY, BASE, neighbors

b=(2,6,7)
source=space('k>=3 and '+BASE+' and 0<r and s=0 and t=r')
def region(q):
    assert q[0]<4
    f=rule(*q,3).replace('==','=').replace('True','true').replace('False','false')
    c=BASE+(' and r<=s' if q[0]==q[1] else '')+(' and s<=t' if q[1]==q[2] else '')
    ans=EMPTY
    # Take the union over tied permutations to recover the unsorted residue cube.
    for perm in permutations(range(3)):
        if tuple(q[i] for i in perm)!=q:continue
        txt=re.sub(r'\b[rst]\b',lambda m:'rst'[perm['rst'.index(m.group())]],'k>=3 and '+c+' and ('+f+')')
        ans=ans|space(txt)
    return ans.coalesce()
assert (source&region(b)).empty()
count=0;hit=0
for d,o,q in neighbors(b):
    R=region(q)
    if R.empty():continue
    us=['uvw'[o.index(i)] for i in range(3)]
    ds=[f'({d[i]}*k+{us[i]}-{"rst"[i]})' for i in range(3)]
    c=['k>=3',BASE,'0<r','s=0','t=r']+[f'-k<={a}<=k' for a in ds]+['+'.join(ds)+'<=-1','('+' or '.join(f'{ds[i]}={d[i]}*k' for i in range(3) if d[i])+')']
    rel=Map('[k] -> { [u,v,w] -> [r,s,t,u,v,w] : '+' and '.join(c)+' }').apply(R)
    if d==(1,0,-1):
        assert q==(3,6,6) and o==(0,1,2)
        want=Set('[k] -> { [r,s,t,u,v,w] : k>=3 and '+BASE+' and 0<r and s=0 and t=r and u=r-1 and v=0 and w=r }')
        assert rel.eq(want),(str(rel),str(want));hit+=1
    else:assert rel.empty(),(d,q,str(rel))
    count+=1
print('unique option identity, all k>=3, checked nonempty target regions',count,'expected',hit,'PASS')
assert hit==1
