import glob
f,=glob.glob('/input/*')
a=open(f).read().split('\n')
w=open(f.replace('in','out'),'w')
i=1
for _ in range(int(a[0])):
 r,c=map(int,a[i].split());i+=1;W=c+2;b='#'*W
 s=b+''.join('#'+x+'#'for x in a[i:i+r])+b;i+=r
 D={s.index('S'):0};q=[*D]
 for z in q:
  for p in z+1,z-1,z+W,z-W:
   if s[p]>'#'and p not in D:D[p]=D[z]+1;q+=[p]
 print(D.get(s.index('E'),-1),file=w)
