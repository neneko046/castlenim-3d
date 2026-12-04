"""Exact truncated classifier for the first sorted slab, all positive k."""
def classify(x,y,z,k):
    if k<1 or min(x,y,z)<0:
        raise ValueError("k must be positive and coordinates nonnegative")
    x,y,z=sorted((x,y,z))
    i,r=divmod(x,k)
    j,s=divmod(y,k)
    l,t=divmod(z,k)
    if not ((i|j|l)&1):return 0
    if i!=0:return None
    if j%2 or l%2==0:return 2
    if l>=j+3:return 1
    if l!=j+1:return 2
    threshold=s+(r>0) if j%4==2 else max(r,s)+(min(r,s)>0)
    return 1 if t>=threshold else 2
