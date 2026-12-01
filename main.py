# tiny-checkers engine (4KB): bitboards, negamax, TT, 16k nodes. rev.2
import os,json,urllib.request
M=(1<<64)-1
AF=0x0101010101010101
HF=0x8080808080808080
R8=0xFF00000000000000
DIRS=((9,HF),(7,AF),(-7,HF),(-9,AF))
TT=[None]*262144
Z=[];x=2654435761
for _ in range(257):
 x=(x*6364136223846793005+1)&M;Z.append(x)
N=0
class Ab(Exception):pass
def sh(b,d,m):
 return (b&~m)<<d if d>0 else (b&~m)>>-d
def j1(p,E,Y,bl,k):
 r=[]
 for d,m in DIRS if k else DIRS[:2] if bl else DIRS[2:]:
  q=sh(p,d,m)
  if q&E:
   l=sh(q,d,m)
   if l&Y:r.append((l,q))
 return r
def cap(p,om,ok,em,ek,pa,ta,out,bl,k):
 E=em|ek;Y=M^(om|ok|E)
 js=j1(p,E,Y,bl,k)
 if not js:
  if len(pa)>1:out.append((tuple(pa),ta,False))
  return
 for l,mid in js:
  e2=em&~mid;f2=ek&~mid
  if k:cap(l,om,(ok^p)|l,e2,f2,pa+[l],ta|mid,out,bl,True)
  elif (l&R8 if bl else l&255):out.append((tuple(pa+[l]),ta|mid,True))
  else:cap(l,(om^p)|l,ok,e2,f2,pa+[l],ta|mid,out,bl,False)
def gen(om,ok,em,ek,bl):
 E=em|ek;P=om|ok;Y=M^(P|E)
 cs=[]
 if any(sh(sh(P,d,m)&E,d,m)&Y for d,m in DIRS):
  p=P
  while p:
   q=p&-p;p^=q;cap(q,om,ok,em,ek,[q],0,cs,bl,bool(q&ok))
  if cs:return cs
 ms=[]
 for b,ds,cr in ((om,DIRS[:2] if bl else DIRS[2:],R8 if bl else 255),(ok,DIRS,0)):
  p=b
  while p:
   q=p&-p;p^=q
   for d,m in ds:
    l=sh(q,d,m)
    if l&Y:ms.append(((q,l),0,bool(l&cr)))
 return ms
def ev(om,ok,em,ek,bl):
 def sc(b,v,k,a):
  s=0
  while b:
   p=b&-b;b^=p;i=p.bit_length()-1;r=i>>3;f=i&7
   s+=v+((r if a else 7-r)*4 if not k else 0)+(3-abs(2*f-7)//2)*(2 if k else 1)
  return s
 return sc(om,100,0,bl)+sc(ok,200,1,bl)-sc(em,100,0,not bl)-sc(ek,200,1,bl)
def ap(mv,om,ok,em,ek,bl,h):
 pa,ta,pr=mv;s=pa[0];e=pa[-1];kg=bool(s&ok)
 if kg:nm,nk=om,(ok^s)|e;t0=1 if bl else 3;t1=t0
 elif pr:nm,nk=om^s,ok|e;t0=0 if bl else 2;t1=t0+1
 else:nm,nk=(om^s)|e,ok;t0=0 if bl else 2;t1=t0
 h^=Z[t0*64+s.bit_length()-1]^Z[t1*64+e.bit_length()-1]^Z[256]
 et=2 if bl else 0
 c=ta
 while c:
  p=c&-c;c^=p;h^=Z[(et+(0 if p&em else 1))*64+p.bit_length()-1]
 return em&~ta,ek&~ta,nm,nk,h
def sr(om,ok,em,ek,h,bl,d,a,b,nc):
 global N
 N+=1
 if N>8000:raise Ab
 if nc>=40:return 0
 i=h&262143;e=TT[i];tm=None
 if e and e[0]==h:
  tm=e[4]
  if e[1]>=d and (e[2]==0 or e[2]==1 and e[3]>=b or e[2]==2 and e[3]<=a):return e[3]
 ms=gen(om,ok,em,ek,bl)
 if not ms:return -100000-d
 a0=a
 if d<=0:
  s=ev(om,ok,em,ek,bl)
  if not ms[0][1]:return s
  if s>=b:return s
  if s>a:a=s
  bv=s
 else:bv=-1000000
 ms.sort(key=lambda m:(m!=tm,-m[1].bit_count(),-m[2]))
 bm=None
 for m in ms:
  v=-sr(*ap(m,om,ok,em,ek,bl,h),not bl,d-1,-b,-a,0 if m[1] else nc+1)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[i]=(h,d,2 if bv<=a0 else 1 if bv>=b else 0,bv,bm)
 return bv
def think(om,ok,em,ek,bl,h,nc):
 global N
 ms=gen(om,ok,em,ek,bl)
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:(-m[1].bit_count(),-m[2]))
 best=ms[0]
 for d in range(1,13):
  N=0
  try:
   a=-1000000;b=1000000;bv=-1000000;bd=best
   for m in ms:
    v=-sr(*ap(m,om,ok,em,ek,bl,h),not bl,d-1,-b,-a,0 if m[1] else nc+1)
    if v>bv:bv=v;bd=m
    if v>a:a=v
   best=bd
   ms.sort(key=lambda m:(m!=best,-m[1].bit_count(),-m[2]))
  except Ab:break
 return best
U=os.environ['MAKEFUN_ENV_URL']
def call(p,b):
 q=urllib.request.Request(U+p,json.dumps(b).encode(),{'Content-Type':'application/json'})
 return json.load(urllib.request.urlopen(q))
while True:
 g=call('/game',{})
 if g.get('status')=='done':break
 n=g['game']
 while g.get('status')=='your_move':
  pos,side,nc=g['position'].split()
  B=[0,0,0,0]
  for i,c in enumerate(pos):
   if c!='.':B['bBwW'.index(c)]|=1<<((i//4)*8+2*(i%4)+(i//4&1))
  bm,bk,wm,wk=B
  bl=side=='b'
  om,ok,em,ek=(bm,bk,wm,wk) if bl else (wm,wk,bm,bk)
  h=Z[256] if not bl else 0
  for b,t in ((bm,0),(bk,1),(wm,2),(wk,3)):
   while b:
    p=b&-b;b^=p;h^=Z[t*64+p.bit_length()-1]
  mv=think(om,ok,em,ek,bl,h,int(nc))
  ms=''.join(chr(97+((p.bit_length()-1)&7))+str(((p.bit_length()-1)>>3)+1) for p in mv[0])
  lm=g.get('legal_moves') or []
  if lm and ms not in lm:ms=lm[0]
  try:g=call('/move',{'game':n,'move':ms})
  except Exception:g=call('/game',{})
