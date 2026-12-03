import json,os,sys,urllib.request as u,urllib.error as e
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
N=[chr(97+(i%4)*2+(i//4)%2)+str(i//4+1) for i in range(32)]
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   S[q].append((a*4+b//2,dr));c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:J[q].append((a*4+b//2,c*4+d//2,dr))
JB=[[] for _ in range(32)];JW=[[] for _ in range(32)];SB=[[] for _ in range(32)];SW=[[] for _ in range(32)]
for q in range(32):
 for x in J[q]:
  (JB if x[2]>0 else JW)[q].append(x)
 for x in S[q]:
  (SB if x[1]>0 else SW)[q].append(x)
P=[0]*32;K=[0]*32;R=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;P[q]=r*5+max(0,3-abs(f-3.5));K[q]=max(0,4-abs(f-3.5))+max(0,4-abs(r-3.5));R[q]=(7-r)*4+f//2
B=[0]*32;Y={}
def G(b,sd):
 O=[]
 def D(s,p,c,pc,JT):
  f=0
  for m,l,dr in JT[s]:
   if b[m]*sd<0 and not b[l]:
    v=b[m];b[m]=0;b[s]=0
    if (pc==1 and l//4==7) or (pc==-1 and l//4==0):O.append((tuple(p+[l]),tuple(c+[m])))
    else:
     b[l]=pc;D(l,p+[l],c+[m],pc,JT);b[l]=0;f=1
    b[m]=v;b[s]=pc
  if not f and c:O.append((tuple(p),tuple(c)))
 for q,pc in enumerate(b):
  if pc*sd<=0:continue
  D(q,[q],[],pc,JB if pc==1 else JW if pc==-1 else J)
 if O:return O
 for q,pc in enumerate(b):
  if pc*sd<=0:continue
  ST=SB if pc==1 else SW if pc==-1 else S
  for d,dr in ST[q]:
   if not b[d]:O.append(((q,d),()))
 return O
def V(b,sd):
 s=0
 for q,pc in enumerate(b):
  if pc==1:s+=100+P[q]
  elif pc==2:s+=175+K[q]
  elif pc==-1:s-=100+P[R[q]]
  elif pc==-2:s-=175+K[R[q]]
 return s*sd
C=0;L=12000
class X(Exception):pass
def A(b,sd,d,a,be):
 global C;C+=1
 if C>L:raise X
 k=(tuple(b),sd);e=Y.get(k)
 if d and e and e[3]>=d and abs(e[1])<9000:
  g=e[2]
  if g==0 or g>0 and e[1]>=be or g<0 and e[1]<=a:return e[1]
 m=G(b,sd)
 if not m:return-10000-d
 if d==0:return V(b,sd)
 o=a;t=e[0] if e else 0
 if t:m.sort(key=lambda x:x==t,reverse=True)
 else:m.sort(key=lambda x:(len(x[1]),P[x[0][-1]] if sd>0 else P[R[x[0][-1]]]),reverse=True)
 z=0;w=0
 for p,c in m:
  n=b[:];pc=n[p[0]];n[p[0]]=0
  for x in c:n[x]=0
  z=p[-1]
  if pc==1 and z//4==7:pc=2
  if pc==-1 and z//4==0:pc=-2
  n[z]=pc;v=-A(n,-sd,d-1,-be,-a)
  if v>a:a=v;w=(p,c)
  if a>=be:break
 if len(Y)<200000:Y[k]=(w,a,1 if a>=be else -1 if a<=o else 0,d)
 return a
def H(b,sd,lg):
 global C
 if len(lg)<2:return lg[0]
 best=lg[0]
 for d in(2,4,6,8,10):
  C=0;bm=best;bs=-99999
  try:
   ms=G(b,sd);ms.sort(key=lambda x:''.join(N[y] for y in x[0])==best,reverse=True)
   for p,c in ms:
    n=b[:];pc=n[p[0]];n[p[0]]=0
    for x in c:n[x]=0
    z=p[-1]
    if pc==1 and z//4==7:pc=2
    if pc==-1 and z//4==0:pc=-2
    n[z]=pc;v=-A(n,-sd,d-1,-99999,-bs)
    if v>bs:bs=v;bm=''.join(N[x] for x in p)
   best=bm
  except X:break
 return best if best in lg else lg[0]
def T(p,y):
 q=u.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except e.HTTPError as z:sys.exit(p+": HTTP "+str(z.code))
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
while True:
 g=T("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split();B=[M[x] for x in t[0]];sd=1 if t[1]=='b' else -1
  g=T("/move",{"game":g["game"],"move":H(B,sd,g["legal_moves"])})
 print("game",g.get("game"),g.get("outcome"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
