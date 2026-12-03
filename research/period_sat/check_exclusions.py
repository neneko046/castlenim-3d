"""Checks all previously certified tail exclusions E0 and E2 against a model.
Uses array predecessor tests, not SAT clauses.
"""
import numpy as np,itertools,sys
from verify_models import K,D,zero,seed,Model
P=288; X=60; Z=X+12; Y=2*P
mask='../period_logic/nested_masks.txt'
x,y,d=np.indices((X,P,Z)); y=y+Y;z=y+d
R=seed(x,y,z)
I,J,M=np.loadtxt(mask,max_rows=1,dtype=int);assert M*K==P
v=np.loadtxt(mask,skiprows=1,dtype=int);v=v[v[:,1]>=J]
for r,s,t in itertools.product(range(K),repeat=3):
    b=v[((v[:,3]>>(r*K*K+s*K+t))&1)>0,:3];a,h,c=(K*b+np.array([r,s,t])).T
    good=(a<X)&(c-h<Z);R[a[good],h[good]%P,(c-h)[good]]=True
# query a full period tail, independent of absolute y except parity
def get(arr,x,y,z,kind):
    x,y,z=np.broadcast_arrays(x,y,z);y,z=np.minimum(y,z),np.maximum(y,z);d=z-y
    core=(x>=0)&(x<X)&(d<Z);out=np.zeros(x.shape,dtype=bool) if kind==0 else np.ones(x.shape,dtype=bool)
    out[core]=arr[x[core],y[core]%P,d[core]]
    far=(x>=0)&~core
    if kind==0:out[far]=seed(x[far],y[far],z[far])
    else:
        # All requests outside array with x>=0 must be in the proved exterior.
        assert np.all(d[far]>=x[far]+12), (x[far][:5],d[far][:5])
        out[far]=~seed(x[far],y[far],z[far])
    return out
# Only E0 up to x=54 needed, compute all x<X (R outside X is seed only).
E0=zero(x,y,z)
for a,b,c in D:
    E0|=get(R,x+a,y+b,z+c,0)
# Exclusion test on all model positives not already certified R (R subset B1, and R disjoint E2).
# Check E0 also on certified R, to independently reject incompatibilities.
m=Model(sys.argv[1]);a,h,d=np.indices((m.X,P,m.X+12));h=h+Y;c=h+d
B=m.get(a,h,c);e0=get(E0,a,h,c,1)
print('model positives',B.sum(),'E0 conflicts',np.count_nonzero(B&e0),flush=True)
assert not np.any(B&e0)
core=B&~get(R,a,h,c,0);a,h,c=a[core],h[core],c[core]
print('test E2 of noncertified positives',len(a),flush=True)
E2=np.zeros(len(a),dtype=bool)
for i,(dx,dy,dz) in enumerate(D):
    aa,hh,cc=a+dx,h+dy,c+dz
    active=np.flatnonzero((aa>=0)&~zero(aa,hh,cc)&~E2)
    for ex,ey,ez in D:
        if max(abs(dx+ex),abs(dy+ey),abs(dz+ez))==K and dx+ex+dy+ey+dz+ez<0:continue
        if not len(active):break
        active=active[get(E0,aa[active]+ex,hh[active]+ey,cc[active]+ez,1)]
    E2[active]=True
print('E2 conflicts',int(E2.sum()),flush=True)
if E2.any():
    bad=np.column_stack([a[E2],h[E2],c[E2],np.zeros(E2.sum(),int)])
    np.savetxt('e2_conflicts.txt',bad,fmt='%d');print('first',bad[:5])
