import glob
L=[*open(f:=glob.glob('/input/*')[0])][1:]
o=open(f'/output/{f[7:-2]}out','w')
while L:
 R,C=map(int,L[0].split());s=''.join(L[1:1+R])+'#'*-~C;L=L[1+R:];f=s.find;v={f('S'):0};q=[*v]
 for p in q:
  for d in-1,1,~C,-~C:
   if(s[m:=p+d]>'#')>(m in v):v[m]=-~v[p];q+=m,
 print(v.get(f('E'),-1),file=o)
