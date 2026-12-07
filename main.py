import json,os,sys
import urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL","")
D=((1,-1),(1,1),(-1,-1),(-1,1))
K=[0];L=9000;T={};Y=[[0,0] for _ in range(40)]
class B(Exception):pass
def N(i,a,b):
 r=i//4;c=i%4*2+r%2;r+=a;c+=b
 return r*4+(c-r%2)//2 if 0<=r<8 and 0<=c<8 else -1
NB=[[N(i,a,b) for a,b in D] for i in range(32)]
R=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
VAL=[]
for p in (-2,-1,0,1,2):
 q=[]
 for i in range(32):
  r=i//4;c=i%4*2+r%2
  if abs(p)==1:x=100+(r if p>0 else 7-r)*6+6-abs(2*c-7)+(8 if p>0 and r==0 or p<0 and r==7 else 0)
  elif abs(p)==2:x=300+(6-abs(2*c-7))*2
  else:x=0
  q.append(x)
 VAL.append(q)
def C(s,i):return i>27 if s>0 else i<4
def J(b,s,i,p,t,o):
 f=0
 for d in R[p+2]:
  j=NB[i][d]
  if j>=0 and b[j]*s<0:
   k=NB[j][d]
   if k>=0 and not b[k]:
    d2=b[:];d2[i]=0;d2[j]=0;d2[k]=p
    if C(s,k):o.append(t+[k])
    else:J(d2,s,k,p,t+[k],o)
    f=1
 if not f and len(t)>1:o.append(t)
def G(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,s,i,p,[i],o)
 if o:return o
 for i,p in enumerate(b):
  if p*s>0:
   for d in R[p+2]:
    j=NB[i][d]
    if j>=0 and not b[j]:o.append([i,j])
 return o
def A(b,s,t):
 d=b[:];p=d[t[0]];d[t[0]]=0
 for a,c in zip(t,t[1:]):
  if abs(c-a) in(7,9):
   e=c-a
   d[NB[a][(0 if e>0 else 2)+(1 if e in(9,-7) else 0)]]=0
 d[t[-1]]=2*s if C(s,t[-1]) else p
 return d
def V(b,s):
 v=0
 for i,p in enumerate(b):
  if p:
   x=VAL[p+2][i]
   v+=x if p*s>0 else -x
 return v
def Q(b,s,a,z,q):
 m=G(b,s)
 if not m:return -10000
 c=[x for x in m if abs(x[1]-x[0]) in(7,9)]
 if not c or q<=0:return V(b,s)+len(m)*3
 w=-10001
 for x in c:
  K[0]+=1
  if K[0]>L:raise B
  v=-Q(A(b,s,x),-s,-z,-a,q-1)
  if v>=z:return z
  if v>w:w=v
  if v>a:a=v
 return w
def S(b,s,d,a,z):
 if d<=0:return Q(b,s,a,z,16)
 t=(tuple(b),s);e=T.get(t)
 if e and e[0]>=d:
  f,v=e[1],e[2]
  if f==0:return v
  if f==1 and v>=z:return v
  if f==2 and v<=a:return v
 m=G(b,s)
 if not m:return -10000-d
 m.sort(key=lambda x:(x!=e[3] if e else 1,x!=Y[d][0] and x!=Y[d][1],0 if abs(x[1]-x[0]) in(7,9) else 1,-len(x)))
 A0=a;W=None
 for x in m:
  K[0]+=1
  if K[0]>L:raise B
  v=-S(A(b,s,x),-s,d-1,-z,-a)
  if v>=z:T[t]=[d,1,z,x];Y[d][1]=Y[d][0];Y[d][0]=x;return z
  if v>a:a=v;W=x
 T[t]=[d,0 if W and a>A0 else 2,a,W or m[0]]
 return a
def M(b,s):
 T.clear();Y[:]=[[0,0] for _ in range(40)]
 m=G(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 m.sort(key=lambda x:(0 if abs(x[1]-x[0]) in(7,9) else 1,-len(x)))
 r=m[0];d=2
 while d<40:
  try:
   K[0]=0;a=-10001;c=None
   for x in m:
    K[0]+=1
    if K[0]>L:raise B
    v=-S(A(b,s,x),-s,d-1,-10001,-a)
    if v>a:a=v;c=x
   if c:r=c
   m.remove(r);m.insert(0,r);d+=1
   if a>9000 or a<-9000:break
  except B:break
 return r
def F(t):return "".join("abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1) for i in t)
def choose_move(board,color):
 b=[0]*32
 for r in range(8):
  for c in range(8):
   ch=board[r][c]
   if ch!=" ":
    Rr=8-r
    if (Rr+c)%2==1:b[(Rr-1)*4+(c-(Rr-1)%2)//2]={"b":1,"B":2,"r":-1,"R":-2}[ch]
 m=M(b,1 if color=="b" else -1)
 return F(m) if m else None
def P(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 return json.load(u.urlopen(r))
def main():
 if not E:sys.exit("MAKEFUN_ENV_URL is not set")
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   p=g["position"].split()[0]
   b=[{".":0,"b":1,"B":2,"w":-1,"W":-2}[c] for c in p]
   m=M(b,1 if g["colour"]=="black" else -1)
   v=F(m) if m else g["legal_moves"][0]
   if v not in g["legal_moves"]:v=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":v})
  print("game",g["game"],g.get("outcome"),"by",g.get("reason"),file=sys.stderr)
 print("done:",g.get("wins"),"W",g.get("draws"),"D",g.get("losses"),"L",file=sys.stderr)
if __name__=="__main__":main()
