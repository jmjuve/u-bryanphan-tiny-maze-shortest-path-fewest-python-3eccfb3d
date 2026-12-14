import os
n=os.listdir('/input')[0]
L=open('/input/'+n).read().split()
i=1;o=[]
for _ in[0]*int(L[0]):
 r,c=map(int,L[i:i+2]);i+=2;g=L[i:i+r];i+=r
 a=''.join(g);s=divmod(a.index('S'),c);e=divmod(a.index('E'),c)
 v={s};f=v;d=0
 while f and e not in v:
  d+=1;f={(x+u,y+w)for x,y in f for u,w in[(1,0),(-1,0),(0,1),(0,-1)]if r>x+u>=0<=y+w<c and g[x+u][y+w]!='#'}-v;v|=f
 o+=str(d)if e in v else'-1',
open('/output/'+n[:-2]+'out','w').write('\n'.join(o)+'\n')
