# Uses the definitions of the separately verified archived slab support.
src=open('slab_verify.py').read().split('start=time.monotonic();n=0')[0]
exec(compile(src,'slab_verify.py','exec'))
num=0;first=0
for i in range(4):
 for j in range(i,J+Pd+2):
  for l in range(j,j+i+3):
   b=(i,j,l)
   if zero(b):continue
   S=region(tag(b));U=upper(b)
   assert S.eq(U), (b,str(S-U),str(U-S))
   num+=1
   if i==0:
    P=FULL if j%2==0 and l%2==1 and l>=j+3 else (Set.read('[k] -> { [r,s,t] : '+DOM+' and ((r=0 and t>=s) or (r>=1 and t>s)) }') if j%4==2 else SHAPE) if j%2==0 and l==j+1 else EMPTY
    assert S.eq(P),(b,str(S-P),str(P-S));first+=1
   if j>=J:assert S.eq(region(tag((i,j+4,l+4)))),b
print('first four slabs complete reps',num,'first formula reps',first,'period-4 tail verified',flush=True)
for i in range(4):
 found=False
 for j in range(J,J+4):
  for l in range(j,j+i+3):
   b=(i,j,l)
   if zero(b):continue
   S=region(tag(b));T=region(tag((i,j+2,l+2)));D=(S-T)|(T-S)
   for r,s,t in it.product(range(3),repeat=3):
    W=Set.read(f'[k] -> {{ [r,s,t] : k>=9 and r={r} and s={s} and t={t} }}')
    if W.subset(D):print('period 2 fails all k>=9',b,(r,s,t),flush=True);found=True;break
   if found:break
  if found:break
 assert found,i
cutoffs=['0','2*k+1','5*k','7*k-1']
for i,T in enumerate(cutoffs):
 last=[]
 for j in range(i,J+Pd+2):
  for l in range(j,j+i+3):
   b=(i,j,l)
   if zero(b):continue
   S=region(tag(b));U=region(tag((i,j+4,l+4)));diff=(S-U)|(U-S)
   cond=DOM+(' and r<=s' if i==j else '')+(' and s<=t' if j==l else '')
   diff=diff&Set.read('[k] -> { [r,s,t] : '+cond+' }')
   assert (diff&Set.read('[k] -> { [r,s,t] : '+f'{j}*k+s>={T}'+' }')).empty(),(i,b,diff)
   W=diff&Set.read('[k] -> { [r,s,t] : '+f'{j}*k+s={T}-1'+' }')
   if not W.empty():last.append((b,str(W)))
 print('cutoff',i,T,'last differences',last,flush=True)
