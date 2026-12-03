import os,json,urllib.request as U
bc=int.bit_count
AL=4294967295;EV=252645135;OD=~EV&AL;A=EV&~286331153;B=OD&~2290649224
MD=((0,1),(2,3));KD=(0,1,2,3)
def sh(x,d):return((x&A)<<3|(x&OD)<<4 if d==0 else(x&EV)<<4|(x&B)<<5 if d==1 else(x&A)>>5|(x&OD)>>4 if d==2 else(x&EV)>>4|(x&B)>>3)
NB=[[(sh(1<<i,d)&AL).bit_length()-1 for d in KD]for i in range(32)]
def it(x):
 while x:l=x&-x;x^=l;yield l.bit_length()-1
def hc(b,w,k,s):
 o=(b,w)[s];p=b^w^o
 for d in KD:
  if sh(sh((o&k)|(o&~k if d//2==s else 0),d)&p,d)&(AL^b^w):return 1
def gm(b,w,k,s,cp):
 z=[];A=z.append
 def df(bb,ww,kk,i,pt,c):
  kg=kk>>i&1;f=0
  for d in KD if kg else MD[s]:
   m=NB[i][d];l=NB[m][d]if m>=0 else-1
   if l<0 or not((ww,bb)[s]>>m&1)or(bb|ww)>>l&1:continue
   f=1;L=[bb,ww];L[s]=L[s]&~(1<<i)|1<<l;L[1-s]&=~(1<<m);nk=kk&~(1<<i|1<<m)
   if kg:nk|=1<<l
   elif l//4==7-7*s:nk|=1<<l;A((pt+(l,),L[0],L[1],nk,c|1<<m,1));continue
   df(L[0],L[1],nk,l,pt+(l,),c|1<<m)
  if not f and len(pt)>1:A((pt,bb,ww,kk,c,0))
 for i in it((b,w)[s]):
  if cp:df(b,w,k,i,(i,),0);continue
  kg=k>>i&1
  for d in KD if kg else MD[s]:
   l=NB[i][d]
   if l>=0 and(AL^b^w)>>l&1:
    L=[b,w];L[s]=L[s]&~(1<<i)|1<<l;pr=l//4==7-7*s and not kg;nk=k&~(1<<i)|(1<<l if kg or pr else 0);A(((i,l),L[0],L[1],nk,0,pr))
 return z
def ev(b,w,k,s):
 bm=b&~k;wm=w&~k;bk=b&k;wk=w&k;tt=bc(b|w);mt=100*(bc(bm)-bc(wm))+155*(bc(bk)-bc(wk));sc=mt+mt*(24-tt)//8
 for r in range(7):sc+=(0,2,5,9,14,22,34)[r]*(bc(bm&15<<4*r)-bc(wm&15<<4*(7-r)))
 for z,a,c in((0x81818181,-4,-12),(417792,14,18)):sc+=a*(bc(bm&z)-bc(wm&z))+c*(bc(bk&z)-bc(wk&z))
 e=AL^b^w;sc+=2*sum(bc(sh(bm,d)&e)-bc(sh(wm,d+2)&e)for d in(0,1))
 if tt<=8 and mt:
  ek=(bk,wk)[mt>0];sg=(1,-1)[mt<0];sc-=10*bc(ek&285212680)*sg
  if bk and wk:sc+=(7-min(abs(2*(i%4)+(i//4&1)-2*(j%4)-(j//4&1))+abs(i//4-j//4)for i in it(bk)for j in it(wk)))*8*sg
 return sc*(1,-1)[s]
TT={};HI=[0]*2048;K1=[0]*256;K2=[0]*256;BP=0
Ab=ValueError
def od(mv,tm,ply,s):return sorted(mv,key=lambda m:-(10**6 if(sg:=(m[0][0],m[0][-1],m[4]))==tm else 5e5+bc(m[4])*1e3 if m[4]else 5e4 if m[5]else 2e4 if sg==K1[ply]else 15e3 if sg==K2[ply]else HI[(s<<10)+sg[0]*32+sg[1]]))
def sr(b,w,k,s,nc,d,ply,al,be):
 global N,BP;N+=1
 if N>=BUD:raise Ab
 ky=(b,w,k,s)
 if nc>=40 or(ply and ky in PA):return(CT,-CT)[s!=RS]
 cp=hc(b,w,k,s)
 if d<=0 and not cp:return ev(b,w,k,s)
 mv=gm(b,w,k,s,cp)
 if not mv:return-99999+ply
 d+=len(mv)==1 and ply<24 and d>0
 t=d>0 and TT.get(ky)
 if t and t[0]>=d and be==al+1 and(t[1]==0 or(t[2]<=al if t[1]==1 else t[2]>=be)):return t[2]
 mv=od(mv,t[3]if t else 0,ply,s);PA.add(ky);bt=-10**5;a0=al
 for i,m in enumerate(mv):
  p,nb,nw,nk,cm,pr=m;sg=(p[0],p[-1],cm)
  S=lambda q,a,b:-sr(nb,nw,nk,1-s,0 if cm else nc+1,q,ply+1,a,b)
  if i==0:sc=S(d-1,-be,-al)
  else:
   r=d>=3 and i>=2 and not cp and be==al+1 and not pr;sc=S(d-1-r,-al-1,-al)
   if sc>al and(r or sc<be):sc=S(d-1,-be,-al)
  if sc>bt:bt=sc;bs=sg;BP=(BP,p)[ply==0]
  al=max(al,sc)
  if al>=be:
   if d>0 and not cp:
    if sg!=K1[ply]:K2[ply]=K1[ply];K1[ply]=sg
    h=(s<<10)+sg[0]*32+sg[1];HI[h]=min(8e3,HI[h]+d*d)
   break
 PA.discard(ky)
 if d>0:TT[ky]=(d,(bt<=a0)+2*(bt>=be),bt,bs)
 return bt
def pk(b,w,k,s,nc):
 global N,BUD,CT,RS,HI,PA
 RS=s;N=0;cp=hc(b,w,k,s);mv=gm(b,w,k,s,cp)
 if len(mv)==1:return mv[0][0]
 BUD=10000
 e0=ev(b,w,k,s);CT=(-30,-10,15)[(e0<35)+(e0<-34)]
 HI=[h//2 for h in HI];PA=set()
 if len(TT)>>18:TT.clear()
 for d in range(1,17):
  if d>1 and N>BUD*0.55:break
  try:sr(b,w,k,s,nc,d,0,-10**5,10**5)
  except Ab:break
  bt=BP
 return bt
def ps(p,o):return json.loads(U.urlopen(os.getenv("MAKEFUN_ENV_URL")+p,json.dumps(o).encode()).read())
def pa(z):
 a=z.split();f=lambda t:sum(1<<i for i in range(32)if a[0][i]in t);return f("bB"),f("wW"),f("BW"),a[1]=="w",int(a[2])
def mn():
 g=ps("/game",{})
 while g["status"]!="done":
  if g["status"]=="your_move":
   p=pk(*pa(g["position"]));mv="".join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1)for i in p)
   if mv not in(m:=g["legal_moves"]):mv=m[0]
   g=ps("/move",{"game":g["game"],"move":mv})
  else:g=ps("/game",{})
mn()