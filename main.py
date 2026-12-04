import os,json,urllib.request as U
from base64 import b85decode as bd
from lzma import decompress as lz
Z='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~}B5?OgyM55xo;tMn@XdNWlCO~Q+%-OI5fi@S8C1|>OrOKNMMT)5<L<>%eoaU3`-AiG<eXG{hDy^uMp#n^70#*y7AXI{XWpt6zn#iXfTwtFN9UPmptA&SB=HtZR<1e<_{laLsI>EA65mb4ZQO)Hg#ijs(P;~HU+0XD{Gk9h2gxSh>-KM^Pesex>!0P`8YR_&$pDPP#olQ;uO`G@4wznsGPTcmF$Qutp*AINc6C3-{yYQ2?xy7t?&rV1nnI^LraY{f`1aU~Iv`Hl4CKF29m|4qG$f^mi(vdtFX2|=4ugAN~&J+m{!B3Pq61#8wq!Z&X|JaBiW{KXdGQBwzY30*z#KRMY`)^{2BlOPc^Rtt#^5XqK~2x<N^|AY<qm_iGCiq#QBv+o>nY6|?_rMWRx1m^6H?=hK8n~Zp?+|OR>kvlL9b)N(ybc^BeP>Z<qQB5(-kq?5`$zkLRhiE>#k<g=M6KpMSFIE2LpRK{E*PS(mNMs2@OUOwdr-RP+=CO$Mr2XClKyya5(+=!z`aE5V2z%K_1?Blk?Q{X{uj|6{cU~zscSs)yr{5jUyPSUW@2jB8(py9v7*sl59d8vyn@Wk|5&0nmn4RpGteE#|J9YtPrH*g30oJY!F<#q1!e5cI=ZC*!YVah=ZbPmxN1y1^mr7fXPr&Y?$Fve?OM(kLQ1*y|CbXNNTzU&A(f)s-SWMnwz)=yHay)fRd+o6b%oy55x&d`!t<*<yXk<NZ*>%de()IZ@`Wa}D<kG|O-GZZ>TmRHc(Z|ZZVnlfqd1XEB+xL^{V7YAjxg1@6!h(hjVA|m)0)OAN=#;wsi3uny1}Iwn{Z`Q;Jid&F;Al$N&`QE@0yDSa`L0N69gwC!JN+g2fgwNy#eBi%>89t=<hZH!K=8Log-19rh<#G%A|dlWpns?uEI>nul_H#CYd$i-6xH6oQl~+YEiqdLDc~FIxXb_m00000PouEFafO|o00D^xo(cc}EO(+MvBYQl0ssI200dcD'
D=lz(bd(Z))
C=[sum(D[f*10+i]*8<<(16*i) for i in range(10)) for f in range(128)]
I=sum((D[1280+i]*8+32256)<<(16*i) for i in range(10))
O=[int.from_bytes(D[1290+2*i:1292+2*i],'little',signed=1)*2 for i in range(10)]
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
 return (t-103822)//520200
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
 if t and t[1]>=d:return t[0]
 o,e=(v,w)if s==0 else(w,v)
 M=G(o,e,k,s)
 if not M:return -999999+p
 c=len(M[0][0])>2or abs(M[0][0][1]//4-M[0][0][0]//4)==2
 if d<=0 and not c:return E(v,w,k,s)
 if c:M.sort(key=lambda m:-m[1].bit_count())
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
  M.sort(key=lambda m:m!=bm);be=-1e9;a=-1e9;cm=M[0]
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
  v,w,k,s=parse(g['position']);TT.clear();LM=max(5000,g['clock_left_ms']//18);q=nm(P(v,w,k,s));L=g['legal_moves'];q=q if q in L else L[0]
  g=post('/move',{'game':g['game'],'move':q})
