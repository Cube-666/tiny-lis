from bisect import*
from glob import*
f=glob('/input/*')[0]
d=map(int,open(f).read().split())
f=open('/output/'+f[7:-2]+'out','w')
for _ in[0]*next(d):
 t=[]
 for x in map(next,[d]*next(d)):
  i=bisect(t,x-1);t[i:i+1]=x,
 print(len(t),file=f)
