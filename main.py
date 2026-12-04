import json,os,sys,urllib.error,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL")
F="abcdefgh"
def P(p):
 r={}
 for i,c in enumerate(p.split()[0]):
  y=i//4;x=(i%4)*2+y%2
  r[F[x]+str(y+1)]=c
 return r
def B(b,s):return s in b and((b[s]in'bB')-(b[s]in'wW'))or 0
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
def K(s):
 x=F.index(s[0]);y=int(s[1])-1
 return[F[x+dx]+str(y+dy)for dx,dy in D if 0<=x+dx<8 and 0<=y+dy<8]
def J(b,s):
 p=b.get(s);r=[]
 if not p:return r
 d=1if p in'bB'else-1
 if p.isupper():d=0
 for dx,dy in D:
  nx,ny=F.index(s[0])+dx,int(s[1])-1+dy
  jx,jy=nx+dx,ny+dy
  if 0<=nx<8 and 0<=ny<8 and 0<=jx<8 and 0<=jy<8:
   m=F[nx]+str(ny+1);j=F[jx]+str(jy+1)
   if B(b,m)*B(b,s)<0 and B(b,j)==0:
    if d>=0 and dy==-1:continue
    if d<=0 and dy==1:continue
    r.append(j)
 return r
def G(b,c):
 C=[];M=[]
 for s,p in b.items():
  if B(b,s)*B(b,c)<=0:continue
  js=J(b,s)
  if js:
   def d(b,s):
    js=J(b,s);r=[]
    for j in js:
     nb={**b};del nb[F[(F.index(s[0])+F.index(j[0]))//2]+str((int(s[1])+int(j[1]))//2)]
     nb[j]=nb.pop(s)
     nj=J(nb,j)
     if nj:
      for k in d(nb,j):r.append(s+'+'+k)
     else:r.append(s+'+'+j)
    return r
   for j in js:
    nb={**b};del nb[F[(F.index(s[0])+F.index(j[0]))//2]+str((int(s[1])+int(j[1]))//2)]
    nj=J(nb,j)
    if nj:
     for k in d(nb,j):C.append(k)
    else:C.append(s+'+'+j)
  elif not C:
   for t in K(s):
    if B(b,t)==0:
     if(p in'bB'and t[1]=='8')or(p in'wW'and t[1]=='1'):M.append(s+'+'+t+'=')
     else:M.append(s+'+'+t)
 return C or M
M1=[y*8+(7-y)*2+(x//2)for y in range(8)for x in range(8)if(x+y)%2]
M2=[(7-y)*8+y*2+(x//2)for y in range(8)for x in range(8)if(x+y)%2]
PM=[y*10+abs(x-3.5)*2for y in range(8)for x in range(8)if(x+y)%2]
PK=[(7-y)*10+abs(x-3.5)*2for y in range(8)for x in range(8)if(x+y)%2]
def E(b,c):
 v=0
 for s,p in b.items():
  i=(F.index(s[0])+(int(s[1])-1)*4)//2
  if c=='w':i=31-i
  if p=='b':v+=100+PM[i]
  elif p=='B':v+=130+PK[i]
  elif p=='w':v-=100+PM[i]
  elif p=='W':v-=130+PK[i]
 return v
TT={}
def Q(b,c,a,b_,d):
 if d<=0:return E(b,c)
 v=-1e9
 for m in G(b,c):
  if'+'not in m:continue
  nb={**b};s,t=m.split('+',1)
  if'='in t:t=t[:-1];p=nb.pop(s).upper()
  else:p=nb.pop(s)
  for j in t.split('+'):
   del nb[F[(F.index(s[0])+F.index(j[0]))//2]+str((int(s[1])+int(j[1]))//2)];s=j
  nb[t]=p
  v=max(v,-Q(nb,'w'if c=='b'else'b',-b_,-a,d-1))
  if v>=b_:return v
  a=max(a,v)
 return v
def N(b,c,a,b_,d):
 k=''.join(sorted(b.items()))+c
 if k in TT and TT[k][1]>=d:return TT[k][0]
 if d<=0:return Q(b,c,a,b_,6)
 v=-1e9;L=G(b,c)
 if not L:return -1e9
 for m in L:
  nb={**b};s,t=m.split('+',1)
  if'='in t:t=t[:-1];p=nb.pop(s).upper()
  else:p=nb.pop(s)
  for j in t.split('+'):
   del nb[F[(F.index(s[0])+F.index(j[0]))//2]+str((int(s[1])+int(j[1]))//2)];s=j
  nb[t]=p
  v=max(v,-N(nb,'w'if c=='b'else'b',-b_,-a,d-1))
  if v>=b_:break
  a=max(a,v)
 TT[k]=(v,d)
 return v
def C(p,l):
 b=P(p);c='b'if p.split()[-2]=='b'else'w'
 if len(l)==1:return l[0]
 bm=None;bs=-1e9
 for m in l:
  nb={**b};s,t=m.split('+',1)
  if'='in t:t=t[:-1];p=nb.pop(s).upper()
  else:p=nb.pop(s)
  for j in t.split('+'):
   del nb[F[(F.index(s[0])+F.index(j[0]))//2]+str((int(s[1])+int(j[1]))//2)];s=j
  nb[t]=p
  v=-N(nb,'w'if c=='b'else'b',-1e9,1e9,6)
  if v>bs:bs=v;bm=m
 return bm
def O(p,b):
 try:
  with urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'}))as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
while True:
 g=O("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=O("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)