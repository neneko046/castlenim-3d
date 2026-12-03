"""Independent direct-move verification of finite-width periodic completions.
No SAT solver or SAT clauses are used here.
"""
import sys, numpy as np, itertools
from pathlib import Path
K=3
D=np.array([v for v in itertools.product(range(-K,K+1),repeat=3) if max(map(abs,v))==K and sum(v)<0],dtype=int)
def zero(x,y,z):return ((x//K|y//K|z//K)&1)==0
def seed(x,y,z):
    i,j,l=x//K,y//K,z//K;r,s,t=x%K,y%K,z%K
    return (i%2==0)&(j%2==0)&(l%2==1)&((l>=i+j+3)|((l==i+j+1)&(t>=np.maximum(r,s)+(np.minimum(r,s)>0))))
class Model:
    def __init__(self,path):
        self.P,self.X=np.loadtxt(path,max_rows=1,dtype=int)*K
        self.a=np.zeros((self.X,self.P,self.X+12),dtype=bool)
        v=np.loadtxt(path,skiprows=1,dtype=int);self.a[tuple(v[:,:3].T)]=v[:,3]
        assert not np.any(zero(v[:,0],v[:,1],v[:,1]+v[:,2]))
    def get(self,x,y,z):
        x,y,z=np.broadcast_arrays(x,y,z);y,z=np.minimum(y,z),np.maximum(y,z);d=z-y
        inside=(x>=0)&(x<self.X);out=np.zeros(x.shape,dtype=bool)
        core=inside&(d<x+12);outer=inside&~core
        out[core]=self.a[x[core],y[core]%self.P,d[core]]
        out[outer]=seed(x[outer],y[outer],z[outer]);return out
    def verify(self):
        n=edges=0;bad=[];border=0
        for x in range(self.X):
            y,d=np.meshgrid(np.arange(self.P)+2*self.P,np.arange(x+22),indexing='ij');z=y+d
            b=self.get(x,y,z);nz=~zero(x,y,z);assert not np.any(b&~nz)
            anyq=np.zeros_like(b)
            for a,h,t in D:
                if not 0<=x+a<self.X:continue
                q=self.get(x+a,y+h,z+t);anyq|=q
                edges+=np.count_nonzero(b&q)
            if x<self.X-K:
                fail=nz&(b==anyq);n+=nz.sum()
                if np.any(fail):bad.append((x,int(fail.sum())))
            else:border+=nz.sum()
        print('period',self.P//K,'width',self.X//K,'checked recurrence reps',n,'boundary reps checked independence',border,'recurrence errors',bad,'conflicts',edges)
        assert not bad and edges==0
    def check_inputs(self,lower,mask):
        v=np.loadtxt(lower,dtype=int);assert np.all(self.get(*v[:,:3].T)==v[:,3]);print('lower data checks',len(v))
        I,J,M=np.loadtxt(mask,max_rows=1,dtype=int);v=np.loadtxt(mask,skiprows=1,dtype=int);v=v[(v[:,1]>=J)&(v[:,0]<self.X//K)]
        n=0
        for r,s,t in itertools.product(range(K),repeat=3):
            b=v[((v[:,3]>>(r*K*K+s*K+t))&1)>0,:3];x,y,z=(K*b+np.array([r,s,t])).T
            assert np.all(self.get(x,y,z));n+=len(x)
        print('certified tail positive checks',n)
if __name__=='__main__':
    m=Model(sys.argv[1]);m.verify();m.check_inputs('lower11.txt','../period_logic/nested_masks.txt')
    for y in (208,280,352,424):print('defect site', (38,y,y+21),'value',int(m.get(38,y,y+21)))
