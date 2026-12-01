import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
DR=(1,1,-1,-1);DF=(-1,1,-1,1);S=[];J=[]
T=lambda a,b:a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+DR[d];b=f+DF[d];S.append(T(a,b))
  a+=DR[d];b+=DF[d];J.append(T(a,b))
C=(0xF0000000,0xF)
PM=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
PK=(-6,0,3,-3,-2,4,1,-5,-4,2,5,-1,0,6,3,-3,-3,3,6,0,-1,5,2,-4,-5,1,4,-2,-3,3,0,-6)
A=4294967295;z=1821285621
def N():
 global z;z=z*1664525+1013904223&A;return z
Z=[[N()for _ in range(32)]for _ in range(4)];ZS=N()
M=100000;W=[0]*262144
def g(b,w,k,s):
 t=w if s==0 else b;o=b|w;c=C[s];A=[];Q=[];m=b if s==0 else w
 while m:
  q=m.bit_length()-1;m^=1<<q;kg=(k>>q)&1;D=(0,1,2,3)if kg else((0,1)if s==0 else(2,3))
  n=len(A);j(q,q,kg,D,o^(1<<q),t,0,c,A,q,1)
  if len(A)==n:
   for d in D:
    t1=S[q*4+d]
    if t1>=0 and not(o>>t1)&1:
     x=q|(t1<<5);Q.append(x|(x<<44))
 return A if A else Q
def j(a,q,kg,D,o,t,n,c,R,p,pl):
 f=0
 for d in D:
  l=J[q*4+d]
  if l<0 or(o>>l)&1:continue
  i=S[q*4+d]
  if not(t>>i)&1:continue
  f=1;x=n|(1<<i);np=p|(l<<(5*pl))
  if not kg and(c>>l)&1:R.append(a|(l<<5)|(x<<10)|(np<<44))
  else:j(a,l,kg,D,o&~(1<<i),t&~(1<<i),x,c,R,np,pl+1)
 if not f and n:R.append(a|(q<<5)|(n<<10)|(p<<44))
class H:
 n=0
 def __init__(s,b,w,k,p,q):
  s.b=b;s.w=w;s.k=k;s.p=p;s.q=q;h=0
  for bb,ix in((b,0),(w,2)):
   mm=bb
   while mm:
    x=mm&-mm;v=x.bit_length()-1;mm^=x;h^=Z[ix+((k>>v)&1)][v]
  if p==1:h^=ZS
  s.H=h;s.R=[]
 def ev(s):
  m=0;o=0;c=(s.b|s.w).bit_count()
  for bb,sg,rv in((s.b,1,0),(s.w,-1,31)):
   mm=bb
   while mm:
    x=mm&-mm;v=x.bit_length()-1;mm^=x
    if(s.k>>v)&1:
     m+=sg*200;o+=sg*PK[v^rv]
    else:
     m+=sg*100;o+=sg*PM[v^rv]
  v=m+o+m*(24-c)//96;return v*(1,-1)[s.p]
 def mk(s,c):
  f=c&31;t=(c>>5)&31;n=(c>>10)&A
  s.R.append((s.b,s.w,s.k,s.p,s.q,s.H))
  u=s.p;v=u^1;wk=(s.k>>f)&1
  x=n
  while x:
   y=x&-x;z2=y.bit_length()-1;x^=y;s.H^=Z[v*2+((s.k>>z2)&1)][z2]
  s.H^=Z[u*2+wk][f];nk=wk or((C[u]>>t)&1);s.H^=Z[u*2+(1 if nk else 0)][t]
  a=[s.b,s.w];a[u]=(a[u]^(1<<f))|(1<<t);a[v]&=~n;s.b,s.w=a
  kk=s.k&~n
  if wk:kk^=(1<<f)|(1<<t)
  elif nk:kk|=(1<<t)
  s.k=kk;s.q=0 if n else s.q+1;s.p=v;s.H^=ZS
 def un(s):s.b,s.w,s.k,s.p,s.q,s.H=s.R.pop()
 def nx(s,d,a,be,y):
  s.n+=1
  if s.l and s.n>=s.l:
   s.a=1;return 0
  if s.q>=40:return 0
  h=s.H;i=h&262143;c=0
  e=W[i]
  if e and e[0]==h:
   c=e[1]
   if e[3]>=d:
    v=e[2]
    if e[4]==1 or(e[4]==2 and v>=be)or(e[4]==3 and v<=a):return v
  R=g(s.b,s.w,s.k,s.p)
  if not R:return-M+y
  cp=((R[0]>>10)&A)!=0
  if d<=0 and not cp:return s.ev()
  def K(x):
   n=(x>>10)&A
   if x==c:return 6<<30
   if n:return(5<<30)+n.bit_count()*8
   v=(x>>5)&31;return PM[v if s.p==0 else 31-v]
  R.sort(key=K,reverse=True)
  a0=a;be2=-M-1;bm=R[0]
  for x in R:
   s.mk(x);v=-s.nx(d-1,-be,-a,y+1);s.un()
   if s.a:return 0
   if v>be2:
    be2=v;bm=x
   if v>a:a=v
   if a>=be:break
  W[i]=(h,bm,be2,d,3 if be2<=a0 else 2 if be2>=be else 1)
  return be2
 def root(s,D,B):
  R=g(s.b,s.w,s.k,s.p)
  if not R:return None
  if len(R)==1:return R[0]
  O=R;be=R[0]
  for d in range(1,D+1):
   s.l=B*(d>1);s.a=0;a=-M-1;P=[]
   for x in O:
    s.mk(x);v=-s.nx(d-1,-M-1,-a,1);s.un()
    if s.a:break
    P.append((v,x))
    if v>a:a=v
   if s.a:break
   P.sort(key=lambda z:-z[0]);O=[x for _,x in P];be=O[0]
  return be
def P(p):
 a=p.split();b=w=k=0
 for i,ch in enumerate(a[0]):
  if ch=='.':continue
  if ch in'bB':b|=1<<i
  else:w|=1<<i
  if ch.isupper():k|=1<<i
 return b,w,k,0 if a[1]=='b' else 1,int(a[2])
def rc(c):
 p=c>>44;r=""
 while p:
  v=p&31;r+=chr(97+(v&3)*2+((v>>2)&1))+str((v>>2)+1);p>>=5
 return r
def po(p,b):
 q=u.Request(E+p,data=json.dumps(b).encode())
 with u.urlopen(q)as r:return json.load(r)
def ch(p,l):
 b,w,k,s,q=P(p);y=H(b,w,k,s,q);c=y.root(12,16000)
 if c is None:return l[0]
 return rc(c)if rc(c)in l else l[0]
while True:
 G=po("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":G=po("/move",{"game":G["game"],"move":ch(G["position"],G["legal_moves"])})
