"""Generate direct C++ verifier from the SAME rules as the classifier.
Pass path to verify_small.cpp and one or more generated masks files.
"""
from classify import rule
from pathlib import Path
from collections import defaultdict
import subprocess, tempfile, sys

def generate(src):
    cases=[]
    for k in (2,3):
        groups=defaultdict(list)
        for i in range(4):
            for j in range(i,24):
                for d in range(i+3):
                    e=rule(i,j,j+d,k)
                    groups[e].append((i*24+j)*6+d)
        rows=[]
        for e,ids in groups.items():
            c=e.replace(' and ',' && ').replace(' or ',' || ').replace('True','true').replace('False','false')
            rows.append(''.join(f'case {i}:' for i in ids)+'return '+c+';')
        cases.append('switch(id){'+''.join(rows)+'default:assert(false);return false;}')
    f='''bool explicit_formula(A p,int k){auto [x,y,z]=p;int i=x/k,j=y/k,l=z/k,r=x%k,s=y%k,t=z%k,d=l-j;if(d>=i+3)return i%2==0&&j%2==0&&l%2==1;if(j>=16)j=16+(j-16)%8;int id=(i*24+j)*6+d;'''+ 'if(k==2){'+cases[0]+'}else{'+cases[1]+'}}\n'
    assert 'int main(' in src
    src=src.replace('int main(',f+'int main(',1)
    a='if(x<k){assert(b==formula(p));first++;}'
    b='if(x<k)assert(b==formula(p));complete++;'
    assert a in src and b in src
    return src.replace(a,a+'if(x<4*k)assert(b==explicit_formula(p,k));').replace(b,'assert(b==explicit_formula(p,k));'+b)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:
        p=Path(td);source=p/'verify.cpp';exe=p/'verify';source.write_text(generate(Path(sys.argv[1]).read_text()))
        subprocess.run(['g++','-O3','-std=c++17',str(source),'-o',str(exe)],check=True)
        for m in sys.argv[2:]:subprocess.run([str(exe),m],check=True)
