from glob import*
n,=glob('/input/*');a=open(n);o=open(f'/output{n[6:-2]}out','w');next(a)
for h in a:
 r,c=map(int,h.split());w=c+1;g=[*a.read(r*w)+'#'*w];q=[(g.index('S'),0)];d=-1
 for p,k in q:
  for x in p-1,p+1,p-w,p+w:
   if g[x]>'#':d+=g[x]=='E'and k+2;g[x]='#';q+=(x,k+1),
 print(d,file=o)