import os,json,urllib.request as U
from base64 import b85decode as bd
from lzma import decompress as lz
Z='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~}B5?p**NVFZ9b4@u_iIOf{1X)YhUMPY^+)|3Q$doN1MPq88vz(6FJVvsDTu4#>nt*$kGp6YNL^yUR_ni#BJBZN4En(iQoChUzxyMzdG13iZkk16Rf(-bVOEuM+gYn07p9ZE{}yUbrGd`ya%A984yg><66GDV?^$I=h&yP=LW10J3FF;F1i)dO7a_xh4ipQ1J5Fqpp>o2=n4!<fSrg{fK<;gwn&?Nkxf6PG-so1E0IhHbN-15tXqbHH6jAOtK&y{FRRi^GB<`RkN$CX&E_m<~j$dkk)W$3$h#@4i*4f=fflEmC`?$BP&vQH0Bi5h?d){E|0npJ7A$M4IW1dtQfvXzCdtSqSWgo;p<?UobmvLHhrGu}V;I+UYBs4)Yr#jaNaH+7(MsmUlG2yu<~8&4sY8JMtD<nM9L=&$1UTo$%D@Yxwzu-iL0%ao5|BkP<~r4rc0ZM8I(5imKi$?|XkH|DWLjxcxF-3R0tedpmR_hns3cKjG_+Y25Ig0v)yY6E}2{`Dj#3_3-}c;qWHzc|a%sicP|j05WGd&B%`l3iV7@n))8t;$8dmg#0irEMTAVUq!KZVO9?>y+ffw;WJvWG7pY*R;9G7hAVodrC<sn%S0*&(%YR<k6X>#)Kbstz10G{!<<GO+Xsr1iU<}ybzhS^hC(Cw_4r4RoQ59&G2v9;!MK`u{J=7Sn_y{-<S9PzXKxa*1@%ehC=$Cz{t?7$<APk^;E&~I)}NpQQHk!n1|1%WLC1Afc{?74j>H~=)((mTCvTz6M}nS1`3<x%+EQSs9Bc-t#s{PS_Bo*A*RWdL%yW%LU2ttrwb_(soMb<r#@VJ#H~Hsq4qRf*a7>QQnQ|-H4Yse+iKPq-;6|agm7DuNaQIOTc!uHeLk)d_g;WEtzpf)3ST3y^!)tNnUuuE^3Bix-#${NyH#Py()l{h-IQ{8r+vOdHk7a|W&f{(X00000SwPZr)tHGz00D{yo(cc}f(16CvBYQl0ssI200dcD'
D=lz(bd(Z))
C=[sum(D[f*10+i]*8<<(16*i) for i in range(10)) for f in range(128)]
I=sum((D[1280+i]*8+32256)<<(16*i) for i in range(10))
O=[int.from_bytes(D[1290+2*i:1292+2*i],'little',signed=1)*2 for i in range(10)]
F=int.bit_count
N=[];J=[]
for i in range(32):
 r=i//4;f=2*(i%4)+r%2;ns=[];js=[]
 for dr in-1,1:
  for df in-1,1:
   nr=r+dr;nf=f+df
   if 0<=nr<8>nf>=0:
    j=nr*4+(nf-(nr&1))//2;ns+=[j]
    br=r+2*dr;bf=f+2*df
    if 0<=br<8>bf>=0:js+=[(j,br*4+(bf-(br&1))//2,dr)]
 N+=[ns];J+=[js]
def E(v,w,k,s):
 if s:v,w=w,v
 a=I;n=0
 for q,z in enumerate((v&~k,v&k,w&~k,w&k)):
  while z:
   b=z&-z;a+=C[32*q+b.bit_length()-1];n+=1;z-=b
 t=0
 for i in range(10):
  x=max(0,min(255,(a>>(16*i)&65535)-32768-n*512));t+=O[i]*x*x
 return (t-469244)//520200+40*(F(v)-F(w))+15*(F(v&k)-F(w&k))
def R(i,o,e,k,s,p,c,g):
 r=[]
 for a,b,d in J[i]:
  if(g or d==1-2*s)and e>>a&1 and not(o|e)>>b&1:
   cp=c|1<<a
   if not g and b//4==(7 if s==0 else 0):r+=[(p+(b,),cp)]
   else:
    q=R(b,o,e^(1<<a),k,s,p+(b,),cp,g);r+=q or[(p+(b,),cp)]
 return r
def G(o,e,k,s):
 r=[]
 for i in range(32):
  if o>>i&1:r+=R(i,o^(1<<i),e,k,s,(i,),0,k>>i&1)
 if r:return r
 m=[]
 for i in range(32):
  if o>>i&1:
   for j in N[i]:
    if(k>>i&1 or j//4==i//4+1-2*s)and not(o|e)>>j&1:m+=[((i,j),0)]
 return m
def A(o,e,k,s,m):
 p,c=m;a=p[0];b=p[-1];q=1<<b;z=(o^(1<<a))|q;e&=~c;k=k&~(1<<a)&~c
 if k>>a&1 or b//4==(7 if s==0 else 0):k|=q
 return z,e,k
X=KeyError
NC=0
TT={}
def T(v,w,k,s,d,a,b,p):
 global NC;NC+=1
 if NC>LM:raise X
 q=(v,w,k,s);t=TT.get(q)
 o,e=(v,w)if s==0 else(w,v)
 M=G(o,e,k,s)
 if not M:return -999999+p
 c=len(M[0][0])>2or abs(M[0][0][1]//4-M[0][0][0]//4)==2
 if d<=0 and not c:return E(v,w,k,s)
 if c:M.sort(key=lambda m:-F(m[1]))
 if t:M.sort(key=lambda m:m!=t[2])
 be=-1e9;bm=None
 for m in M:
  x,y,z=A(o,e,k,s,m);nv,nw=(x,y)if s==0 else(y,x)
  u=-T(nv,nw,z,1-s,d-1 if d>0 else 0,-b,-a,p+1)
  if u>be:
   be=u;bm=m
   if u>a:a=u
   if a>=b:break
 TT[q]=be,d,bm;return be
def P(v,w,k,s):
 global NC;NC=0;o,e=(v,w)if s==0 else(w,v)
 M=G(o,e,k,s);bm=M[0]
 for d in range(1,64):
  M.sort(key=lambda m:m!=bm);be=a=-1e9;cm=M[0]
  try:
   for m in M:
    x,y,z=A(o,e,k,s,m);nv,nw=(x,y)if s==0 else(y,x)
    u=-T(nv,nw,z,1-s,d-1,-1e9,-a,1)
    if u>be:be=u;cm=m
    if u>a:a=u
  except X:break
  bm=cm
 return bm
def nm(m):return''.join(chr(97+2*(i%4)+(i//4%2))+str(i//4+1)for i in m[0])
def parse(p):
 v=w=k=0
 for i,c in enumerate(p[:32]):
  b=1<<i
  if c in'bB':v|=b
  if c in'wW':w|=b
  if c in'BW':k|=b
 return v,w,k,p[33]=='w'
B=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
def post(p,o):
 r=U.Request(B+p,json.dumps(o).encode(),{'Content-Type':'application/json'})
 return json.load(U.urlopen(r))
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  v,w,k,s=parse(g['position']);TT.clear();LM=40000;q=nm(P(v,w,k,s));L=g['legal_moves'];q=q if q in L else L[0]
  g=post('/move',{'game':g['game'],'move':q})
