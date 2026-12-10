import os
from bisect import*
g=os.getenv
p=g('MAKEFUN_INPUT_DIR','/input')
q=g('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(p)
a=map(int,open(p+'/'+f).read().split())
r=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);i=bisect_left(t,x);t[i:i+1]=[x]
 r+=str(len(t)),
open(q+'/'+f[:-2]+'out','w').write('\n'.join(r))
