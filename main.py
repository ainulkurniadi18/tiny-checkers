import json,os,sys,urllib.error,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL")
F="abcdefgh"
def S(s):return(int(s[1])-1)*4+F.index(s[0])//2
def T(i):y=i//4;return F[(i%4)*2+y%2]+str(y+1)
def P(p):
 b=['.']*32
 for i,c in enumerate(p.split()[0]):b[i]=c
 return b
def G(b,c):
 sgn=1 if c=='b' else -1;caps=[]
 def get_caps(b,i,path):
  p=b[i];y=i//4;x=(i%4)*2+y%2;found=0
  for dx,dy in[(-1,-1),(-1,1),(1,-1),(1,1)]:
   if not p.isupper()and((c=='b'and dy<0)or(c=='w'and dy>0)):continue
   nx,ny=x+dx,y+dy;jx,jy=x+2*dx,y+2*dy
   if 0<=jx<8 and 0<=jy<8:
    mi=ny*4+nx//2;ji=jy*4+jx//2
    if b[mi]!='.' and((1 if b[mi]in'bB'else-1)*sgn<0)and b[ji]=='.':
     nb=list(b);nb[mi]='.';nb[ji]=nb[i];nb[i]='.'
     if(c=='b'and jy==7)or(c=='w'and jy==0):
      if nb[ji].islower():nb[ji]=nb[ji].upper()
      caps.append(path+[ji]);found=1;continue
     if not get_caps(nb,ji,path+[ji]):caps.append(path+[ji])
     found=1
  return found
 for i in range(32):
  if b[i]!='.' and((1 if b[i]in'bB'else-1)*sgn>0):get_caps(b,i,[i])
 if caps:
  ml=max(len(p)for p in caps)
  return sorted(list(set("".join(T(i)for i in p)for p in caps if len(p)==ml)))
 moves=[]
 for i in range(32):
  if b[i]!='.' and((1 if b[i]in'bB'else-1)*sgn>0):
   p=b[i];y=i//4;x=(i%4)*2+y%2
   for dx,dy in[(-1,-1),(-1,1),(1,-1),(1,1)]:
    if not p.isupper()and((c=='b'and dy<0)or(c=='w'and dy>0)):continue
    nx,ny=x+dx,y+dy
    if 0<=nx<8 and 0<=ny<8:
     ni=ny*4+nx//2
     if b[ni]=='.':
      if(c=='b'and ny==7)or(c=='w'and ny==0):moves.append(T(i)+T(ni)+'=')
      else:moves.append(T(i)+T(ni))
 return sorted(moves)

PM=[y*10+abs(x-35)//5 for y in range(8)for x in range(8)if(x+y)%2]
PK=[(7-y)*10+abs(x-35)//5 for y in range(8)for x in range(8)if(x+y)%2]

def E(b,c):
 v=0;m_b=m_w=0
 for i,p in enumerate(b):
  if p=='.':continue
  y=i//4;x=(i%4)*2+y%2
  ii=i if p in'bB' else 31-i
  if p=='b':v+=100+PM[ii];m_b+=1
  elif p=='B':v+=300+PK[ii];m_b+=1
  elif p=='w':v-=100+PM[ii];m_w+=1
  elif p=='W':v-=300+PK[ii];m_w+=1
 # Mobility bonus
 if c=='b':v+=len(G(b,'b'))
 else:v-=len(G(b,'w'))
 return v if c=='b' else -v

TT={}
def Do(b,m):
 b=list(b);p=[S(m[i:i+2])for i in range(0,len(m.rstrip('=')),2)]
 v=b[p[0]];b[p[0]]='.'
 for i in range(len(p)-1):
  c,n=p[i],p[i+1]
  cy,cx=c//4,(c%4)*2+c//4%2
  ny,nx=n//4,(n%4)*2+n//4%2
  if abs(cx-nx)==2:
   mi=(cy+ny)//2*4+(cx+nx)//2
   b[mi]='.'
 b[p[-1]]=v
 if'='in m:b[p[-1]]=v.upper()
 return b

def Q(b,c,a,b_,d):
 if d<=0:return E(b,c)
 v=-1e9
 for m in G(b,c):
  if'+'not in m:continue
  nb=Do(b,m)
  v=max(v,-Q(nb,'w'if c=='b'else'b',-b_,-a,d-1))
  if v>=b_:return v
  a=max(a,v)
 return v

def N(b,c,a,b_,d):
 k="".join(b)+c
 if k in TT and TT[k][1]>=d:return TT[k][0]
 if d<=0:return Q(b,c,a,b_,6)
 v=-1e9;L=G(b,c)
 if not L:return -1e9
 for m in L:
  nb=Do(b,m)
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
  nb=Do(b,m)
  v=-N(nb,'w'if c=='b'else'b',-1e9,1e9,6)
  if v>bs:bs=v;bm=m
 return bm

def O(p,b):
 try:
  with urllib.request.urlopen(urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'content-type':'application/json'}))as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")

if __name__=="__main__":
 while True:
  g=O("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=O("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
