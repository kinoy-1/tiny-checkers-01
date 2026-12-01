import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("!")
F="abcdefgh"
N=[];M=[];SN=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);SN.append(F[f]+str(r+1));t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df;c,d=r+2*dr,f+2*df
  t.append(((a*4+(b>>1))if 0<=a<8 and 0<=b<8 else -1,(c*4+(d>>1))if 0<=c<8 and 0<=d<8 else -1))
 N.append(t)
for a in range(32):
 ra=a>>2;fa=(a&3)*2+(ra&1);M.append([(((ra+(c>>2))//2)*4+(((fa+((c&3)*2+((c>>2)&1)))//2)>>1))if abs(ra-(c>>2))==2 else a for c in range(32)])
def gen(b,sd):
 o=(1,2)if sd==0 else(3,4);e=(3,4)if sd==0 else(1,2);c=[];m=[]
 def jp(q,s,p,pa):
  f=0
  for d in D.get(p,(0,1,2,3)):
   t,l=N[s][d]
   if l>=0 and q[t]in e and q[l]==0:
    w=bytearray(q);w[t]=0;w[s]=0;cr=(p==1 and l>=28)or(p==3 and l<4)
    w[l]=2 if cr and p==1 else 4 if cr else p
    if cr:c.append(pa+(l,));f=1
    elif jp(bytes(w),l,w[l],pa+(l,)):f=1
    else:c.append(pa+(l,));f=1
  return f
 for s in range(32):
  p=b[s]
  if p in o and not jp(b,s,p,(s,)):
   for d in D.get(p,(0,1,2,3)):
    t=N[s][d][0]
    if t>=0 and b[t]==0:m.append((s,t))
 return c or m
D={1:(0,1),3:(2,3)}
def ap(b,m):
 q=bytearray(b);p=q[m[0]];q[m[0]]=0
 for a,c in zip(m,m[1:]):q[M[a][c]]=0
 e=m[-1];q[e]=2 if p==1 and e>=28 else 4 if p==3 and e<4 else p
 return bytes(q)
def ev(b,sd):
 s=0;n=0;kb=0;kw=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i>>2;f=(i&3)*2+(r&1);c=1 if 2<=f<=5 and 2<=r<=5 else 0
   if p==1:v=100+r*6+(8 if r==0 else 0)+(4 if 2<=f<=5 else 0)
   elif p==3:v=100+(7-r)*6+(8 if r==7 else 0)+(4 if 2<=f<=5 else 0)
   elif p==2:v=175+6*c;kb+=1
   else:v=175+6*c;kw+=1
   s+=v if p<3 else -v
 if n<=8:s+=(kb-kw)*65
 return s if sd==0 else -s
T={};ND=[0];BD=12000
class A(Exception):pass
def qs(b,sd,a,be,pl):
 ND[0]+=1
 if ND[0]>BD:raise A
 st=ev(b,sd)
 if st>=be:return be
 if st>a:a=st
 ms=gen(b,sd)
 if not ms:return pl-9999
 if abs((ms[0][1]>>2)-(ms[0][0]>>2))!=2:return a
 for m in ms:
  v=-qs(ap(b,m),1-sd,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:return a
 return a
def sr(b,sd,d,a,be,pl):
 ND[0]+=1
 if ND[0]>BD:raise A
 if d==0:return qs(b,sd,a,be,pl)
 k=(b,sd);z=T.get(k)
 if z and z[0]>=d:
  if z[1]==0:return z[2]
  if z[1]==1:a=max(a,z[2])
  elif z[1]==2:be=min(be,z[2])
  if a>=be:return z[2]
 ms=gen(b,sd)
 if not ms:return pl-9999
 if z and z[3] in ms:ms.remove(z[3]);ms.insert(0,z[3])
 def ok(m):
  v=0
  if abs((m[1]>>2)-(m[0]>>2))==2:
   q=b[M[m[0]][m[1]]];v=300 if q in(2,4) else 200
  p=b[m[0]]
  if(p==1 and m[-1]>=28)or(p==3 and m[-1]<4):v+=150
  return -v
 ms.sort(key=ok)
 al=a;best=-10**9;bm=ms[0]
 for m in ms:
  v=-sr(ap(b,m),1-sd,d-1,-be,-a,pl+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:break
 if len(T)>150000:T.clear()
 T[k]=(d,0 if al<best<be else 1 if best>=be else 2,best,bm)
 return best
def ch(b,sd,lg):
 ms=[]
 for s in lg:
  ms.append(tuple((int(s[i+1])-1)*4+((ord(s[i])-97)>>1)for i in range(0,len(s),2)))
 if len(ms)==1:return lg[0]
 bm=ms[0]
 for d in range(1,13):
  ND[0]=0
  try:
   sc=[]
   for m in ms:sc.append((-sr(ap(b,m),1-sd,d-1,-10**9,10**9,1),m))
   sc.sort(key=lambda x:-x[0]);bm=sc[0][1];ms=[m for _,m in sc]
  except A:break
 return "".join(SN[x] for x in bm)
def post(p,bo):
 q=R.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q)as r:return json.load(r)
 except Exception as e:return{"status":"err"}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="err":sys.exit("game: "+str(g.get("error")))
 while g.get("status")=="your_move":
  p=g["position"].split();b=bytes(".bBwW".index(c)for c in p[0]);sd=0 if p[1]=="b" else 1
  mv=ch(b,sd,g["legal_moves"]);lg=[mv]+[x for x in g["legal_moves"]if x!=mv]
  for mv in lg:
   h=post("/move",{"game":g["game"],"move":mv})
   if h.get("status")in("your_move","over"):break
  else:
   h=post("/resign",{"game":g["game"]})
  g=h
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done:",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
