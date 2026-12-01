import json as j,os,urllib.request as u
R=[i//4 for i in range(32)]
F=[i%4*2+R[i]%2 for i in range(32)]
S=[-1]*128;P=[-1]*128
for s in range(32):
 for d in range(4):
  a=R[s]+(1 if d<2 else-1);b=F[s]+(-1 if d%2==0 else 1)
  S[s*4+d]=a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else-1
for s in range(128):
 P[s]=S[S[s]*4+s%4]if S[s]>=0 else-1
G=[-1,8,4,8,1,1,1,0,2,6,6,3,6,9,9,5,9,13,13,10,15,18,18,14,21,22,22,22,0,0,0,-1]
H=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
T={};PH={};L=[[0,0] for _ in range(64)]
N=0;NB=7000;V=0;O=0
ML=[[] for _ in range(64)];SL=[[] for _ in range(64)]
def k(s0,sq,g,a,z,o,t,n,c,M,ph):
 y=0
 for q in range(a,z+1):
  l=P[sq*4+q]
  if l<0 or(o>>l)&1:continue
  m=S[sq*4+q]
  if not(t>>m)&1:continue
  y=1;v=n|(1<<m)
  if not g and(c>>l)&1:
   x=s0|(l<<5)|1024|(v<<11);M.append(x)
   if ph is not None:PH[x]=tuple(ph+[l])
  else:
   if ph is not None:ph.append(l)
   k(s0,l,g,a,z,o&~(1<<m),t&~(1<<m),v,c,M,ph)
   if ph is not None:ph.pop()
 if not y and n:
  x=s0|(sq<<5)|(n<<11);M.append(x)
  if ph is not None:PH[x]=tuple(ph)
def f(B,W,K,s,pl):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;c=15<<28 if s==0 else 15;a=0 if s==0 else 2
 M=ML[pl];del M[:];E=SL[pl];del E[:]
 m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;g=(K>>q)&1
  k(q,q,g,0 if g else a,3 if g else a+1,o^b,t,0,c,M,[q]if pl==0 else None)
  for w in range(0 if g else a,4 if g else a+2):
   z=S[q*4+w]
   if z>=0 and not(o>>z)&1:
    x=q|(z<<5)|(1024 if not g and(c>>z)&1 else 0);E.append(x)
    if pl==0:PH[x]=(q,z)
 if M:return len(M)
 M.extend(E);return len(M)
def v(B,W,K,s,m):
 a=m&31;t=(m>>5)&31;r=(m>>10)&1;c=m>>11
 if s==0:B=B^(1<<a)|(1<<t);W&=~c
 else:W=W^(1<<a)|(1<<t);B&=~c
 K&=~c
 if(K>>a)&1:K^=(1<<a)|(1<<t)
 elif r:K|=1<<t
 return B,W,K,s^1
def E(B,W,K,s):
 m=p=n=0
 for X,Y in((B,1),(W,-1)):
  x=X
  while x:
   b=x&-x;q=b.bit_length()-1;x^=b;n+=1;d=q if Y>0 else 31-q
   if(K>>q)&1:m+=130*Y;p+=Y*H[d]
   else:m+=100*Y;p+=Y*G[d]
 z=m+p+m*(24-n)//96
 return z if s==0 else-z
def h(B,W,K,s,D,a,b,pl,q,y):
 global N,V
 N+=1
 if O and N>=O:V=1;return 0
 if q>=40:return 0
 n=f(B,W,K,s,pl)
 if n==0:return-100000+pl
 z=ML[pl][0]>>11
 if D<=0 and not z:return E(B,W,K,s)
 if D<0:D=0
 t=(B,W,K,s,q);w=T.get(t);Q=-1
 if w and w[0]>=D and abs(w[1])<90000 and(w[2]==1 or w[2]==2 and w[1]>=b or w[2]==3 and w[1]<=a):return w[1]
 if w:Q=w[3]
 M=ML[pl];o=[]
 for i in range(n):
  m=M[i];c=m>>11
  if m==Q:r=6e9
  elif c:r=5e9+c.bit_count()*4000+(1000 if(m>>10)&1 else 0)
  elif(m>>10)&1:r=4e9
  elif c==0 and m in L[pl]:r=3e9
  else:r=0
  o.append((-r,i))
 o.sort();a0=a;e=-100001;F=M[0]
 for _,i in o:
  m=M[i];c=m>>11;B2,W2,K2,S2=v(B,W,K,s,m)
  x=-h(B2,W2,K2,S2,D-1,-b,-a,pl+1,0 if c else q+1,y+1)
  if V:return 0
  if x>e:e=x;F=m
  if x>a:a=x
  if a>=b:
   if c==0 and not(m>>10)&1:
    L[pl][1]=L[pl][0];L[pl][0]=m
   break
 if abs(e)<90000:T[t]=(D,e,1 if e>a0 and e<b else 2 if e>=b else 3,F)
 return e
def r(B,W,K,s,q,y):
 global N,O,V
 M=ML[0];PH.clear()
 n=f(B,W,K,s,0)
 if n==1:return M[0],M[0]>>11,0
 o=list(range(n));A=M[0];S=0;N=0;U=(B|W).bit_count()
 for D in range(1,21 if U<=6 else 17 if U<=10 else 13):
  O=0 if D==1 else NB;V=0;a=-100001;w=[0]*n
  for j in o:
   m=M[j];B2,W2,K2,S2=v(B,W,K,s,m)
   x=-h(B2,W2,K2,S2,D-1,-100001,-a,1,0 if m>>11 else q+1,y+1)
   if V:break
   w[j]=x
   if x>a:a=x
  if V:break
  o.sort(key=lambda j:-w[j]);A=M[o[0]];S=w[o[0]]
  if S>99871:break
 return A,A>>11,S
def z(t):
 a=t.split();B=W=K=0
 for i,c in enumerate(a[0]):
  v="bBwW".find(c)
  if v>=0:
   if v<2:B|=1<<i
   else:W|=1<<i
   if v%2:K|=1<<i
 return B,W,K,int(a[1]=='w'),int(a[2])
def main():
 U2=os.environ["MAKEFUN_ENV_URL"]
 def P(p,b):
  with u.urlopen(U2+p,j.dumps(b).encode())as r:return j.load(r)
 g=P("/game",{})
 while g["status"]!="done":
  while g["status"]=="your_move":
   B,W,K,s,Y=z(g["position"]);m,c,S=r(B,W,K,s,Y,g.get("plies",0))
   if S<=-600:g=P("/resign",{"game":g["game"]});break
   v="".join("abcdefgh"[F[x]]+str(R[x]+1)for x in PH[m])
   g=P("/move",{"game":g["game"],"move":v})
  g=P("/game",{})
main()
