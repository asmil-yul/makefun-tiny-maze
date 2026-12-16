import re,glob
f=glob.glob('/input/*')[0];h=open(f.replace('in','out'),'w')
for g in re.split(' \d+\n',open(f).read())[1:]:
    w=g.index('\n')+1;g+='#'*w;d={g.index('S'):0};q=[*d]
    for x in q:
        for y in x+1,x-1,x+w,x-w:
            if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
    print(d.get(g.index('E'),-1),file=h)
