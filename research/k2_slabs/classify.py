"""Exact k=2 partial truncated classifier; no DP at query time."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent
MASKS=tuple(tuple(int(v,16) for v in s.split()) for s in (ROOT/'masks.txt').read_text().splitlines())
PREFIX={int(row[0]):tuple(int(v,16) for v in row[1:]) for row in (s.split() for s in (ROOT/'prefix.txt').read_text().splitlines())}
THRESHOLDS=(0,5,10,17,16,18,24,26)

def seed(x,y,z):
    i,j,l=x//2,y//2,z//2;r,s,t=x%2,y%2,z%2
    return i%2==j%2==0 and l%2==1 and (l>=i+j+3 or (l==i+j+1 and t>=max(r,s)+(min(r,s)>0)))

def classify(x,y,z):
    """Return 0, 1, 2 (meaning >=2), or None outside proved region."""
    x,y,z=sorted((x,y,z))
    if x<0:raise ValueError('coordinates must be nonnegative')
    if not ((x//2|y//2|z//2)&1):return 0
    d=z-y
    if d>=x+8:return 1 if seed(x,y,z) else 2
    if x>=16:return None
    if y<THRESHOLDS[x//2]:return 1 if PREFIX[x][y-x]>>d&1 else 2
    Y=54+(y-54)%16
    return 1 if seed(x,Y,Y+d) or MASKS[x][(Y-50)%16]>>d&1 else 2
