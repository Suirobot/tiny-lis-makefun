import os
from bisect import bisect_left as B
g=os.getenv
p=g('MAKEFUN_INPUT_DIR','/input')
q=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(p)[0]
a=iter(map(int,open(p+'/'+f).read().split()))
r=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);i=B(t,x);t[i:i+1]=[x]
 r.append(str(len(t)))
open(q+'/'+f[:-2]+'out','w').write('\n'.join(r))
