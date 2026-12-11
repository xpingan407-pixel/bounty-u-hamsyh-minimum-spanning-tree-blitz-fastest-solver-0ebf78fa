import os
f=os.listdir('/input')[0];a=list(map(int,open('/input/'+f).read().split()))
n=a[0];m=a[1];E=sorted(zip(a[4:m*3+2:3],a[2:m*3+2:3],a[3:m*3+2:3]));p=list(range(n));c=0;k=1
for w,u,v in E:
 r=u
 while p[r]!=r:p[r]=p[p[r]];r=p[r]
 g=v
 while p[g]!=g:p[g]=p[p[g]];g=p[g]
 if r!=g:p[r]=g;c+=w;k+=1
open('/output/'+f[:-2]+'out','w').write(str(c if k==n else -1))