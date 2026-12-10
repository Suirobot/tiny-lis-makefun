import os
from bisect import bisect_left as B
g=os.getenv
I=g('MAKEFUN_INPUT_DIR','/input')
O=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
a=iter(map(int,open(I+'/'+f).read().split()))
r=[]
for _ in range(next(a)):
 t=[]
 for _ in range(next(a)):
  x=next(a);i=B(t,x)
  if i<len(t):t[i]=x
  else:t.append(x)
 r+=str(len(t)),
open(O+'/'+f[:-2]+'out','w').write('\n'.join(r))
