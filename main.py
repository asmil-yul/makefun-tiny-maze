import glob
f=glob.glob('/input/*')[0];a=open(f).read().split();p=1;h=open('/output/'+f[7:-2]+'out','w')
while a[p:]:
 r,w=map(int,a[p:p+2]);w+=1;g='#'*w+'#'.join(a[p+2:p+r+2])+'#'*w;p+=r+2;d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.index('E'),-1),file=h)
