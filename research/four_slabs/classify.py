"""Exact H=min(G,2) for min(x,y,z)<4*k, every positive integer k.
Returns None for nonzero positions outside the certified region. No DP.
The same finite collection of formulas is used by the proof checkers.
"""
from functools import lru_cache

def rule(i,j,l,k):
    """Boolean G=1 expression for sorted block indices (sort residues in ties).
    Expressions are internal constants, not user-supplied strings.
    """
    d=l-j
    if k==1:
        if i==0:return 'True' if j%2==0 and l%2==1 else 'False'
        if i==1:return 'True' if j==l and j%2==0 else 'False'
        if i==2:return 'True' if (j%2==0 and l%2==1 and d>=3) or (j%2==1 and d==1) else 'False'
        if i==3:return 'True' if (j%2==1 and d==0) or (j%2==0 and d==2) else 'False'
        return 'False'
    if i==0:
        if j%2 or l%2==0:return 'False'
        if d>=3:return 'True'
        if d!=1:return 'False'
        if j%4==2:return '(r==0 and t>=s) or (r>0 and t>s)'
        return '(t>r and t>s) or (r==0 and t>=s) or (s==0 and t>=r)'
    if i==1:
        if d!=0:return 'False'
        if j%4==1:return 'r>0 and s>0 and t>0 and ((r==k-1 and s==k-1) or (r==k-1 and t==k-1) or (s==k-1 and t==k-1))'
        if j%4==3:return 'False'
        if j%4==0:return 't<r or (t==r and s==0)'
        return 's==0 and t==0 and r==0' if j==2 else 's==0 and t==0'
    if i==2:
        if k==2 and j>=5:
            if j%4==1 and d==0:return 'r==0 and s==1 and t==1'
            if j%4==2 and d==1:return 't==1 and r+s<=1'
            if j%4==2 and d==3:return 'True'
        if j%2 or l%2==0:return 'False'
        if d>=5:return 'True'
        if d==3:
            if j<=4:return 'True'
            if j%4==2:return 'r<k-1 or t>0 or s==0'
            return 't>0 or (r==0 and s==0)'
        if d!=1 or j%4!=2:return 'False'
        if j==2:return 't>s or (r==0 and t==s and t>0)'
        return '(t>=r+2 and (t>s or (r==0 and t==s))) or (t==r+1 and s==0)'
    if i==3:
        if k==2:
            if j%4==3:return 'r==1 and s==1 and t==1' if d==0 else 'False'
            if j%4==1:return 'False'
            if j==4:return 'r==0 and s==0 and t==0' if d==0 else 'r==0 and t==1' if d==1 else 'False'
            if j%4==2:return ('r==1 and s==0 and t==1' if j==6 else 'r==1 and s==0') if d==0 else 'False'
            if d==0:return 's==0 and t==0' if j>=16 and j%8==0 else 'r==0 and s==0 and t==0'
            if d==1:return 't==1 and (r==0 or s==0)'
            if d==2:return 't==0 and (r==1 or s==0)'
            return 'False'
        if d==0:
            if j==3:return 'r>0 and s==k-1 and t==k-1'
            if j==4:return 'r==0 and s==0 and t==0'
            if j%4==2:return '(t<=r and (r<k-1 or t==r)) or (t==r+1 and s==0)' if j==6 else 't<=r or (t==r+1 and s==0)'
            if j%4==0:return 's==0 and t==0'
        if d==1:
            if j==4:return '(r<s and s<t) or (r==0 and s==t and s>0) or (r==s and t==r+1)'
            if j%4==0:return 't>s or (r==0 and t==s and t>0)'
            if j%4==3 and j>=7:return 'r==k-1 and s>0 and t==0'
        if d==2:
            if j%4==2:return 'r==k-1 and s==0 and t==0'
            if j%4==0 and j>=8:return 't==0 and (r>0 or s==0)'
    return 'False'

@lru_cache(maxsize=None)
def _compile(expression):
    return compile(expression,'<Castle Nim residue rule>','eval')

def classify(x,y,z,k):
    if k<1 or min(x,y,z)<0:raise ValueError('k positive and coordinates nonnegative required')
    x,y,z=sorted((x,y,z));i,r=divmod(x,k);j,s=divmod(y,k);l,t=divmod(z,k)
    if (i|j|l)&1==0:return 0
    if i>=4:return None
    return 1 if eval(_compile(rule(i,j,l,k)),{'__builtins__':{}},{'r':r,'s':s,'t':t,'k':k}) else 2
