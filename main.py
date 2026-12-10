import os
from bisect import bisect_left as b
f=os.listdir('/input')[0]
t=iter(map(int,open('/input/'+f).read().split()))
next(t)
o=open('/output/'+f[:-2]+'out','w')
for n in t:
 d=[]
 for _ in range(n):
  x=next(t);i=b(d,x);d[i:i+1]=[x]
 o.write(str(len(d))+'\n')
