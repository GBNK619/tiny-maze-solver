from os import*;del open
g=environ.get;i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in listdir(i)if x.endswith('.in')][0]
l=open(i+'/'+f).read().splitlines();p=1;a=[]
for _ in range(int(l[0])):
 r,c=map(int,l[p].split());p+=1;m=l[p:p+r];p+=r
 for y,t in enumerate(m):
  if'S'in t:s=t.index('S'),y
  if'E'in t:e=t.index('E'),y
 q=[s];d={s:0};v=-1
 for x,y in q:
  if(x,y)==e:v=d[x,y];break
  for u,w in(1,0),(-1,0),(0,1),(0,-1):
   n=x+u,y+w
   if c>n[0]>-1<n[1]<r and m[n[1]][n[0]]!='#'and n not in d:d[n]=d[x,y]+1;q+=n,
 a+=str(v),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(a))
