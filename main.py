import os,json,urllib.request as W
U=os.environ['MAKEFUN_ENV_URL']
C={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def P(p,d):
 q=W.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(W.urlopen(q))
def rf(s):
 r=s//4
 return r,(s%4)*2+(r&1)
def nm(s):
 r,f=rf(s)
 return chr(97+f)+str(r+1)
def ps(m):
 o=[]
 for i in range(0,len(m),2):
  r=int(m[i+1])-1
  f=ord(m[i])-97
  o.append(r*4+f//2)
 return o
def Y(b,p,g):
 n=b[:]
 for i in range(len(p)-1):
  s,t=p[i],p[i+1]
  r1,f1=rf(s)
  r2,f2=rf(t)
  if abs(r2-r1)==2:
   n[((r1+r2)//2)*4+((f1+f2)//2)//2]=0
  n[t]=n[s]
  n[s]=0
 r,f=rf(p[-1])
 if (g>0 and r==7) or (g<0 and r==0):
  n[p[-1]]=g*2
 return n
def J(b,s,g,p):
 r,f=rf(s)
 o=[]
 D=[(g,1),(g,-1)] if abs(b[s])==1 else [(1,1),(1,-1),(-1,1),(-1,-1)]
 for a,c in D:
  x,y=r+a,f+c
  X,Y=r+2*a,f+2*c
  if 0<=X<8 and 0<=Y<8:
   m=x*4+y//2
   t=X*4+Y//2
   if b[m]*g<0 and not b[t]:
    n=b[:]
    n[m]=0
    n[s]=0
    if (g>0 and X==7) or (g<0 and X==0):
     n[t]=g*2
     o.append((p+[t],n,len(p)))
    else:
     n[t]=b[s]
     w=J(n,t,g,p+[t])
     o+=w if w else [(p+[t],n,len(p))]
 return o
def Q(b,s,g):
 r,f=rf(s)
 o=[]
 D=[(g,1),(g,-1)] if abs(b[s])==1 else [(1,1),(1,-1),(-1,1),(-1,-1)]
 for a,c in D:
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:
   t=x*4+y//2
   if not b[t]:
    n=b[:]
    n[s]=0
    n[t]=g*2 if (g>0 and x==7) or (g<0 and x==0) else b[s]
    o.append(([s,t],n,0))
 return o
def G(b,g):
 c=[]
 for s in range(32):
  if b[s]*g>0:
   c+=J(b,s,g,[s])
 if c:
  return c
 m=[]
 for s in range(32):
  if b[s]*g>0:
   m+=Q(b,s,g)
 return m
def E(b,g):
 v=0
 n=0
 for s,p in enumerate(b):
  if p:
   n+=1
   r,f=rf(s)
   a=r if p>0 else 7-r
   v+=(100+3*a+4*(f in(2,3,4,5)) if abs(p)==1 else 178+2*(f in(2,3,4,5)))*(1 if p>0 else -1)
 return v*g*(132-n)//100
T={}
N=[0]
L=6000
class A(Exception):
 pass
def S(b,g,d,a,be,pl):
 N[0]+=1
 if N[0]>L:
  raise A
 o=a
 k=(tuple(b),g)
 z=T.get(k)
 if z and z[0]>=d:
  if z[2]==0:
   return z[1]
  if z[2]==1 and z[1]>=be:
   return z[1]
  if z[2]==2 and z[1]<=a:
   return z[1]
 ms=G(b,g)
 if not ms:
  return -9999+pl
 if d<=0:
  v=E(b,g)
  cs=[m for m in ms if m[2]]
  if not cs:
   return v
  for _,nb,_ in cs:
   v=max(v,-S(nb,-g,0,-be,-a,pl+1))
   a=max(a,v)
   if a>=be:
    break
  return v
 if z:
  ms.sort(key=lambda m:m[0]!=z[3])
 else:
  ms.sort(key=lambda m:-m[2])
 f=2
 bv=-99999
 bp=ms[0][0]
 for p,nb,cp in ms:
  v=-S(nb,-g,d-1,-be,-a,pl+1)
  if v>bv:
   bv=v
   bp=p
  if v>a:
   a=v
  if a>=be:
   f=1
   break
 else:
  f=0 if bv>o else 2
 T[k]=(d,bv,f,bp)
 if len(T)>60000:
  T.clear()
 return bv
def R(b,g,rm):
 sc={}
 best=rm[0][0]
 bs=0
 for d in range(1,11):
  try:
   N[0]=0
   rm.sort(key=lambda m:-sc.get(tuple(m[0]),0))
   lb=rm[0][0]
   a=-99999
   for p,nb,cp in rm:
    v=-S(nb,-g,d-1,-99999,99999,1)
    sc[tuple(p)]=v
    if v>a:
     a=v
     lb=p
   best=lb
   bs=a
  except A:
   break
 return best,bs
def main():
 while 1:
  g=P('/game',{})
  if g.get('status')=='done':
   break
  n=g['game']
  while g.get('status')=='your_move':
   p=g['position'].split()
   b=[C[c] for c in p[0]]
   g2=1 if p[1]=='b' else -1
   rm=[]
   for m in g['legal_moves']:
    pa=ps(m)
    rm.append((pa,Y(b,pa,g2),sum(1 for i in range(len(pa)-1) if abs(rf(pa[i+1])[0]-rf(pa[i])[0])==2)))
   if len(rm)==1:
    mv=rm[0][0]
    sc=0
   else:
    mv,sc=R(b,g2,rm)
   if sc<-700:
    g=P('/resign',{'game':n})
    break
   g=P('/move',{'game':n,'move':''.join(nm(s) for s in mv)})
if __name__=='__main__':
 main()
