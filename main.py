import os
from bisect import*
f,=os.listdir('/input')
y=open('/output/'+f[:-2]+'out','w')
a=map(int,open('/input/'+f).read().split()[1:])
for n in a:
 d=[]
 for x in map(next,[a]*n):i=bisect_left(d,x);d[i:i+1]=x,
 y.write(f'{len(d)}\n')