import os
from bisect import*
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
v=list(map(int,open(I+'/'+f).read().split()))
i=1
o=[]
for _ in range(v[0]):
 n=v[i];i+=1;d=[]
 for x in v[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o.append(str(len(d)))
open(O+'/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')

# Bisect keeps the tail table minimal, so each new value costs only a logarithmic lookup.
# Keeping only the smallest possible tail for each length is what lets the scan stay linearithmic without ever revisiting earlier values.
