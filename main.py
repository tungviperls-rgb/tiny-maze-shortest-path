import glob
L=open(f:=glob.glob('/input/*')[0]).read().split()[1:]
o=open(f'/output/{f[7:-2]}out','w')
while L:
 R,C=map(int,L[:2]);s='#'.join(L[2:2+R])+'#'*-~C;L=L[2+R:];v={s.index('S'):0};q=[*v]
 for p in q:
  for m in p-1,p+1,p+~C,p-~C:
   if s[m]>'#'and m not in v:v[m]=-~v[p];q+=m,
 print(v.get(s.index('E'),-1),file=o)
