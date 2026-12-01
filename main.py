import json as j,os,urllib.request as w
E=os.environ["MAKEFUN_ENV_URL"]
N=[c+str(r+1)for r in range(8)for c in"acegbdfh"[r%2*4:r%2*4+4]]
S=[-1]*128
D=((1,-1),(1,1),(-1,-1),(-1,1))
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a,b=D[d];c=r+a;e=f+b
  if 0<=c<8 and 0<=e<8:S[q*4+d]=c*4+(e>>1)
T=[S[S[q]*4+(q&3)]if S[q]>=0 else-1 for q in range(128)]
M=b"'0,0(((')--*,//+.22/36627888((('"
K=b"(.1+.41+.4714:7117:4174.+14.+1.("
Z=175;W=1e5;B=14e6;u=0;n=0;l=0;Y={};I=[0]*2048;F=0xF0000000
def J(p,n,c,k,e,f,o,h,t,w,v):
 z=0
 for d in range(e,f+1):
  y=T[c*4+d]
  if y<0 or(o>>y)&1:continue
  m=S[c*4+d]
  if not(h>>m)&1:continue
  z=1;x=t|1<<m;u=y<<(5*n)
  if not k and(w>>y)&1:v.append((p|u|((n+1)<<65),x))
  else:J(p|u,n+1,y,k,e,f,o&~(1<<m),h&~(1<<m),x,w,v)
 if not z and t:v.append((p|(n<<65),t))
def G(b,w,k,s):
 z=(b,w)[s];h=(w,b)[s];o=b|w;c=(F,15)[s];v=[];x=z;e=(0,2)[s]
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;a=(k>>q)&1
  if a:J(q,1,q,1,0,3,o&~y,h,0,c,v)
  else:J(q,1,q,0,e,e+1,o&~y,h,0,c,v)
 if v:return v
 x=z
 while x:
  y=x&-x;q=y.bit_length()-1;x^=y;a=(k>>q)&1;d=0 if a else e;f=3 if a else e+1
  for t in range(d,f+1):
   g=S[q*4+t]
   if g>=0 and not(o>>g)&1:v.append((q|(g<<5)|(2<<65),0))
 return v
def C(b,w,k,s,m,x):
 f=m&31;t=(m>>(5*((m>>65)-1)))&31;p=1<<f;q=1<<t;o=(F,15)[s]
 if s==0:u=b^(p|q);v=w&~x
 else:v=w^(p|q);u=b&~x
 z=k&~x
 if(k>>f)&1:z^=p|q
 elif(o>>t)&1:z|=q
 return u,v,z
def V(b,w,k,s):
 a=z=c=y=0
 for m,v in((b,0),(w,1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;K_=(k>>q)&1
   if v:q=31-q
   if K_:
    if v:c+=Z;y+=K[q]-46
    else:a+=Z;z+=K[q]-46
   elif v:c+=100;y+=M[q]-40
   else:a+=100;z+=M[q]-40
 a-=c;z-=y;t=(b|w).bit_count();r=a+z+int(a*(24-t)/96)
 return r if s==0 else-r
def a(b,w,k,s,q,g,d,e,f,p):
 global n
 n+=1
 if l and n>=l:raise StopIteration
 if q>=40:return 0
 t=G(b,w,k,s)
 if not t:return-W+p
 if g>=400:return 0
 c=t[0][1]!=0
 if p>=128 or(d<=0 and not c):return V(b,w,k,s)
 o=(F,15)[s];Q=min(400-g,128)
 y=b|(w<<32)|(k<<64)|(s<<96)|(q<<97)|(Q<<104);E_=Y.get(y)
 if E_:
  A_,B_=E_[3],E_[4]
  if E_[0]>=d:
   z=E_[1]+(p if E_[1]<-W+128 else-p if E_[1]>W-128 else 0)
   if E_[2]==1 or(E_[2]==2 and z>=f)or(E_[2]==3 and z<=e):return z
 else:A_,B_=-1,0
 def O(z):
  m,c=z
  if m==A_ and c==B_:return 6<<30
  q_=m&31;t_=(m>>(5*((m>>65)-1)))&31;r_=not((k>>q_)&1)and((o>>t_)&1)
  if c:return(5<<30)+(c.bit_count()*4+(c&k).bit_count())*2+(1 if r_ else 0)
  if r_:return 4<<30
  return I[s*1024+(m&1023)]
 t.sort(key=O,reverse=True);A0=e;D_=-W-1;F_=t[0][0];G_=t[0][1]
 for m,c in t:
  A1,B1,E_=C(b,w,k,s,m,c)
  z=-a(A1,B1,E_,s^1,0 if c else q+1,g+1,d-1,-f,-e,p+1)
  if z>D_:D_=z;F_=m;G_=c
  if z>e:e=z
  if e>=f:
   if not c:I[s*1024+(m&1023)]+=d*d+1
   break
 z=D_+(p if D_>W-128 else-p if D_<-W+128 else 0)
 Y[y]=(d,z,3 if D_<=A0 else 2 if D_>=f else 1,F_,G_)
 return D_
def r(b,w,k,s,q,g,y):
 global n,l
 n=0;t=G(b,w,k,s)
 if not t:return None
 if len(t)==1:return t[0]
 o=t;F_=t[0];d=1
 while d<65:
  l=0 if d==1 else y;e=-W-1;v=[]
  try:
   for m,c in o:
    A1,B1,E_=C(b,w,k,s,m,c)
    z=-a(A1,B1,E_,s^1,0 if c else q+1,g+1,d-1,-W-1,-e,1);v.append((z,m,c))
    if z>e:e=z
  except StopIteration:break
  v.sort(key=lambda z:-z[0]);o=[(m,c)for z,m,c in v];F_=o[0]
  if v[0][0]>=W-128:break
  d+=1
 return F_
def P(a,b):
 q=w.Request(E+a,j.dumps(b).encode())
 with w.urlopen(q)as z:return j.load(z)
def h(g):
 global u
 z=g["position"].split();s=z[0];S_=z[1]!="b";q=int(z[2]);b=w=k=0
 for i,c in enumerate(s):
  if c in"bB":b|=1<<i
  elif c in"wW":w|=1<<i
  if c.isupper():k|=1<<i
 G_=g["plies"];t=(b|w).bit_count()
 y=8e4 if t<=8 else 5e4 if t<=12 else 4e4 if t<=16 else 3e4
 y=min(y,max(500,(B-u)//8));m=r(b,w,k,S_,q,G_,y);u+=n
 L_=g["legal_moves"]
 if m is None:return L_[0]
 z=m[0];t=z>>65;x="".join(N[(z>>(5*i))&31]for i in range(t))
 return x if x in L_ else L_[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:m=h(g)
  except:m=g["legal_moves"][0]
  for z in[m]+g["legal_moves"]:
   try:g=P("/move",{"game":g["game"],"move":z});break
   except:pass
  else:break
