import os,json,urllib.request as U
from base64 import b85decode as bd
from lzma import decompress as lz
Z='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~}B5>RkXJkOV8H>znLAH<kjviC)#9i5D6oF~WYmi14t8Bp?YHIb%AwZgiD^kmfKCHw4_hyh!-1;?3#Fc9EkVe`-^a4#1u~AL6ZZX8{IOSx5X>X_^gknuTv{neQLI1sd0Vp(rX025)nsGq7JY6^Vs0Vbi3(rNbpRhh;Rv^hSqaMP!2EWgC5&_3Zs1OWQFX4djWyS#MhWb~g&;L-~#Rs^W{j3NX!yieXZ55d72{^J@9IGSE>D^8DjTP5f6)8rYkO1hm)LId;h|rNGZ$C#@evE<FvR?^qb_{aa_k9oUl3J(XI@qQ@Q`+7RM=FIv-B$51*_kEu!K)j#YP(m+-~uefU}h?~oU7i1iofIyH3Kw6ONZ+<W9nwMR-U@1>o)Ji~#)DINF*#6MPX~w#bmhdv_)NuBwL?5ZdMzCBJKVyGpz!1F*>O~c3HUM>wpqF4WV8aOAFOFBGg_m^E<@t($jfqv_c)7^svT=?Y-9C>cm@2ZlP*vb&bE~c=AO00??m=|^Wp9qK45x_imJe>VD$32Y?-ogmH1n2Ev|_tx5E7KJ3+goCPLK_4y8;}Zdjiaf2Co$t-hRDxUqb?~#*+Y}&1^s7_y%RGDNmN@gli{i1<_dSbzB*f&eWyMwyT;Ovn+hoq-2Z6lKJmz*uCb)d<~FDBfU_M@ak~gOT=jWXQ5gwx^)5{F;@rI*Q1zjO$3V^4%2_@#Rr~dvBlNm`SSt#MVzo<3&mTA0jvLvsEruN;9~iB#5H!O9QxQgY`n~^pyAAY(fdZ=W<Dvv|54QBM2hCrMPs8)4Xan1+EZ~5_%&7b>ui>Lz?=fib~jk73w454g*^q+5+;X#d?sDNE&@E$k^P$FF=M`8pBfQl#<8$7H0t>tyQmqQG~*ey-y{n_SV;5Qaw7Y;gaP7m<s4$-U(2-eI3PV2e3guTTO6_rafMi}T&oP111x>AxNZVHwn-QO00000p&dD7qU;z200D*uo(cc}`Nj0qvBYQl0ssI200dcD'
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
 return (t-478611)//520200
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
  v,w,k,s=parse(g['position']);TT.clear();LM=40000;q=nm(P(v,w,k,s));L=g['legal_moves'];q=q if q in L else L[0]
  g=post('/move',{'game':g['game'],'move':q})
