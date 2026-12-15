import glob,os
p=glob.glob('/input/*')[0]
s=open(p).read().split('\n')
o=open(p.replace('input','output').replace('.in','.out'),'w')
j=1
for i in range(int(s[0])):
 R,C=map(int,s[j].split());j+=1;W=C+2;wall='#'*W
 g=wall+''.join('#'+r+'#'for r in s[j:j+R])+wall;j+=R
 d={g.index('S'):0};L=[*d]
 for u in L:
  for v in u+1,u-1,u+W,u-W:
   if g[v]>'#'and v not in d:d[v]=d[u]+1;L.append(v)
 o.write(str(d.get(g.index('E'),-1))+'\n')
