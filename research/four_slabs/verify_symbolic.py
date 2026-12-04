"""Exact all-k proof: requires Python and libisl.so.23 (Debian libisl23).
No archived ZIP, numerical DP, solver guesses or external Python libraries.
"""
import ctypes as C,itertools as it,base64,zlib,time
from functools import lru_cache
from pathlib import Path
from classify import rule
lib=C.CDLL('libisl.so.23');libc=C.CDLL(None)
P=C.c_void_p;I=C.c_int;S=C.c_char_p

def api(name,ret,*args):
    f=getattr(lib,'isl_'+name);f.restype=ret;f.argtypes=args;return f
ctx=api('ctx_alloc',P)();api('options_set_on_error',I,P,I)(ctx,1);libc.free.argtypes=[P]
class Set:
    def __init__(self,s):
        self.p=api('set_read_from_str',P,P,S)(ctx,s.encode()) if isinstance(s,str) else s
        if not self.p:raise RuntimeError('ISL invalid set')
    def __del__(self):
        if getattr(self,'p',None):api('set_free',P,P)(self.p)
    def copy(self):return api('set_copy',P,P)(self.p)
    def op(self,o,b):return Set(api('set_'+o,P,P,P)(self.copy(),b.copy()))
    def __or__(self,b):return self.op('union',b)
    def __and__(self,b):return self.op('intersect',b)
    def __sub__(self,b):return self.op('subtract',b)
    def coalesce(self):return Set(api('set_coalesce',P,P)(self.copy()))
    def empty(self):
        z=api('set_is_empty',I,P)(self.p);assert z>=0;return bool(z)
    def eq(self,b):
        z=api('set_is_equal',I,P,P)(self.p,b.p);assert z>=0;return bool(z)
    def __str__(self):
        p=api('set_to_str',P,P)(self.p);s=C.string_at(p).decode();libc.free(p);return s
class Map:
    def __init__(self,s):
        self.p=api('map_read_from_str',P,P,S)(ctx,s.encode());assert self.p,s
    def __del__(self):
        if getattr(self,'p',None):api('map_free',P,P)(self.p)
    def apply(self,S):return Set(api('set_apply',P,P,P)(S.copy(),api('map_copy',P,P)(self.p)))
EMPTY=Set('[k] -> { [r,s,t] : false }')
D=[d for d in it.product((-1,0,1),repeat=3) if any(d) and sum(d)<=1]
def space(c):return Set('[k] -> { [r,s,t] : '+c+' }')
def zero(b):return not (b[0]|b[1]|b[2])&1
@lru_cache(None)
def trans(d,order):
    u=['uvw'[order.index(i)] for i in range(3)]
    ds=[f'({d[i]}*k+{u[i]}-{"rst"[i]})' for i in range(3)]
    c=[f'-k<={z}<=k' for z in ds]+['+'.join(ds)+'<=-1']
    c+=['('+' or '.join(f'{ds[i]}={d[i]}*k' for i in range(3) if d[i])+')']
    return Map('[k] -> { [u,v,w] -> [r,s,t] : '+' and '.join(c)+' }')
def neighbors(b,sort=True):
    for d in D:
        q=tuple(b[i]+d[i] for i in range(3))
        if min(q)<0 or zero(q):continue
        order=tuple(sorted(range(3),key=q.__getitem__)) if sort else (0,1,2)
        yield d,order,tuple(q[i] for i in order)
def seedtag(b):
    i,j,l=b;d=l-i-j
    return 2 if not (i&1 or j&1 or not l&1) and d>=3 else 1 if not (i&1 or j&1 or not l&1) and d==1 else 0
BASE='0<=r<k and 0<=s<k and 0<=t<k'
SEED='((t>r and t>s) or (r=0 and t>=s) or (s=0 and t>=r))'
def verify_seed():
    full=space('k>=1 and '+BASE);shape=space('k>=1 and '+BASE+' and '+SEED)
    @lru_cache(None)
    def upper(b):
        s=EMPTY
        for d,o,q in neighbors(b,False):
            r=(EMPTY,shape,full)[seedtag(q)]
            if not r.empty():s=s|trans(d,o).apply(r)
        return (full-s).coalesce()
    n=0
    for i,j,h in it.product((0,2),(0,2),(1,3,5,7,9)):
        b=i,j,i+j+h;S=(EMPTY,shape,full)[seedtag(b)]
        for d,o,q in neighbors(b,False):assert (S&trans(d,o).apply(upper(q))).empty(),(b,q);n+=1
    print('oriented seed: all k>=1,',n,'representative two-move checks PASS',flush=True)

def signature(p,k):
    a=0
    for x in p:a=(a*3+min(2,x))*3+min(2,k-1-x)
    for i,j in it.combinations(range(3),2):a=a*5+max(-2,min(2,p[i]-p[j]))+2
    return a

def verify_large(start=0,end=12,formula=True):
    dom='k>=9 and '+BASE;full=space(dom);shape=space(dom+' and '+SEED)
    I,J,L=map(int,(lines:=zlib.decompress(base64.b64decode(Path(__file__).with_name('support.b64').read_text())).decode().splitlines())[0].split())
    assert (I,J,L)==(12,20,24)
    masks={tuple(map(int,l.split()[:3])):int(l.split()[3],2) for l in lines[1:]}
    assert len(masks)==len(lines)-1
    assert all(0<=i<I and i<=j<J+L and j<=l<=i+j+2 and not zero((i,j,l)) for i,j,l in masks)
    rep={signature(p,9):p for p in it.product(range(9),repeat=3)};ids={a:i for i,a in enumerate(sorted(rep))};assert len(ids)==281
    cells={};cover=EMPTY
    for a,p in rep.items():
        c=[dom]
        for v,x in zip('rst',p):
            c.append(f'{v}={x}' if x<2 else f'{v}>=2')
            c.append(f'k-1-{v}={8-x}' if 8-x<2 else f'k-1-{v}>=2')
        for i,j in it.combinations(range(3),2):
            d=p[i]-p[j];v=f'{"rst"[i]}-{"rst"[j]}'
            c.append(f'{v}>=2' if d>=2 else f'{v}<=-2' if d<=-2 else f'{v}={d}')
        C=space(' and '.join(c));cells[ids[a]]=C;assert (cover&C).empty();cover=cover|C
    assert cover.eq(full)
    assert all(0<m<1<<len(cells) for m in masks.values())
    @lru_cache(None)
    def maskset(m):
        s=EMPTY
        while m:
            low=m&-m;s=s|cells[low.bit_length()-1];m-=low
        return s.coalesce()
    def fold(b):
        i,j,l=b
        if j>=J:h=(j-J)//L*L;j-=h;l-=h
        return i,j,l
    @lru_cache(None)
    def tag(b):return seedtag(b),masks.get(fold(b),0)
    @lru_cache(None)
    def region(t):
        a,m=t;return full if a==2 else (maskset(m)|shape).coalesce() if a==1 else maskset(m)
    @lru_cache(None)
    def pre(d,o,t):
        s=region(t);return EMPTY if s.empty() else trans(d,o).apply(s).coalesce()
    @lru_cache(None)
    def upper(b):
        s=EMPTY
        for d,o,q in neighbors(b):s=s|pre(d,o,tag(q))
        return (full-s).coalesce()
    # The residue cells commute with permutations. Check every tied-block mask.
    for b,m in masks.items():
        for i,j in ((0,1),(1,2)):
            if b[i]!=b[j]:continue
            for p in rep.values():
                q=list(p);q[i],q[j]=q[j],q[i]
                assert (m>>ids[signature(p,9)]&1)==(m>>ids[signature(q,9)]&1),(b,p)
    n=0
    for i in range(start,end):
        for j in range(i,J+L+2):
            for l in range(j,j+i+3):
                b=i,j,l;m=tag(b)[1]
                if not m:continue
                s=maskset(m)
                for d,o,q in neighbors(b):
                    u=upper(q)
                    if not u.empty():assert (s&trans(d,o).apply(u)).empty(),(b,q)
                n+=1
        print('support slab',i,'cumulative',n,flush=True)
    if formula:
        n=0
        for i in range(4):
            for j in range(i,J+L+2):
                for l in range(j,j+i+3):
                    b=i,j,l
                    if zero(b):continue
                    C=space(dom+(' and r<=s' if i==j else '')+(' and s<=t' if j==l else ''))
                    f=rule(i,j,l,9).replace('==','=').replace('True','true').replace('False','false')
                    expected=C&space(f);s=region(tag(b))&C;u=upper(b)&C
                    assert s.eq(expected) and u.eq(expected),(b,str(s-expected),str(expected-s),str(u-expected))
                    # Formula is uniform in the tail of the certificate.
                    if j>=J:assert rule(i,j,l,9)==rule(i,j+L,l+L,9)
                    n+=1
        print('first four formula identities, k>=9:',n,'PASS',flush=True)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int,default=12);p.add_argument('--seed-only',action='store_true');p.add_argument('--skip-formula',action='store_true');a=p.parse_args()
    verify_seed()
    if not a.seed_only:verify_large(a.start,a.end,not a.skip_formula)
