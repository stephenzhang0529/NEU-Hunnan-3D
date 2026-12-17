# Courtyard, green fencing and natural banks. Independent seed preserves existing small-detail materials.
rngstate=R.getstate();R.seed(20261216)
col('06B  图书馆南广场  |  浅灰石材')
pgray=[make('荔枝面灰花岗石 · '+str(i),(.357*k,.374*k,.385*k),.67,noise=(.65,1.345),scale=.036,bump=.0023) for i,k in enumerate([.887,.932,.954,.978,1,1.035,1.067])]
joint=make('分格缝 · 灰',(.157,.166,.166),.89)
inlay=make('深灰镶边',(.245,.269,.287),.54,noise=(.63,1.31),scale=.042,bump=.0021)
ground(34,111.88,86.57,70.24,joint,.0705)
for j in range(117):
 y=77.08+j*.60
 for i in range(72):
  x=34+(i-35.5)*1.20
  if 128.95<y<143 and abs(x-34)>25.6:continue
  m=pick(pgray)
  if i in (9,62) or j in (1,114):m=inlay
  box(x,y,.071,1.194,.594,.0105+U(-.0005,.0005),m)
for j in range(1,14):ground(34,76.78+j*4.8,86.42,.015,joint,.084)
for side in [-1,1]:
 for j in range(8):
  x=34+side*(9.75+j*4.8)
  ground(x,111.75,.018,69.76,joint,.085)
 for x in [34+side*24.3,34+side*42.69]:
  for j in range(66):
   y=78+j
   box(x,y,.084,.167,.99,.004,zinc)
   for i in range(19):box(x,y-.467+i*.052,.088,.158,.013,.011,seatedge if 'seatedge' in globals() else cap)
 for q in range(2):
  for j in range(6):box(34+side*(26.8+q*.41),147.15+j*.53,.17+j*.135,.406,.55,.037,gran)
 for j in range(7):
  z=.145+j*.1425
  for i in range(35):box(34+(i-17)*1.53,146.873+j*.4785,z+.002,1.526,.016,.011,inlay)
flush('南广场 · 细缝石板、边带与排水篦')
col('07B  室外球场  |  绿塑勾花网')
greenpost=make('球场 · 墨绿喷塑钢管',(.012,.165,.078),.33,.34)
wire=make('球场 · 绿色包塑网丝',(.023,.221,.103),.43,.23)
hinge=make('球场 · 镀锌配件',(.331,.38,.355),.37,.68)
def fence(a,b,height,gatepos):
 v=Vector((b[0]-a[0],b[1]-a[1],0));L=v.length;v.normalize();along=atan2(v.y,v.x);f=frame(*a,along)
 def P(t,h,d=0):
  return (a[0]+v.x*t-v.y*d,a[1]+v.y*t+v.x*d,h+.095)
 n=round(L/3.02);step=L/n
 for j in range(n+1):
  x,y,z=P(j*step,0)
  tube(x,y,z,.096,.166,hinge,20);tube(x,y,z+.004,.054,height+.08,greenpost,18)
  tube(x,y,z+height+.08,.066,.067,greenpost,16,.05)
  for e in [.32,1.55,height-1.22,height-.1]:tube(x,y,z+e,.068,.038,hinge,12)
 for j in range(n):
  l=j*step;mid=l+step/2
  gate=j in gatepos
  bottom=2.64 if gate else .126;top=height-.061
  for h in [bottom,top,height-.97]:
   cyl(P(l,h),P(l+step,h),.036,greenpost,10)
  if gate:
   for sign in [-1,1]:
    f(mid+sign*step*.455,0,.14,.063,.078,2.59,greenpost)
    for k in range(3):f(mid+sign*step*.484,0,.39+k*.928,.13,.118,.113,hinge)
   f(mid,0,2.645,step,.177,.144,greenpost)
   for k in [-1,1]:tube(*P(mid+k*.943,.006),.063,.81,cap)
  else:
   cyl(P(l,1.29),P(l+step,1.29),.025,greenpost,8)
   if j%5==0:cyl(P(l,.16,-.033),P(l+step,height-.08,-.033),.023,greenpost,8)
  # Two sets of opposing wires, each clipped to the rectangular steel bay.
  for sign in [-1,1]:
   span=top-bottom;nx=ceil((step+span)/.113)
   for idx in range(1,nx):
    t=idx*(step+span)/nx-span
    u0=max(0,t);u1=min(step,t+span)
    if u1-u0<.001:continue
    z0=bottom+u0-t;z1=bottom+u1-t
    if sign<0:z0,z1=top+bottom-z0,top+bottom-z1
    cyl(P(l+u0,z0,sign*.004),P(l+u1,z1,sign*.004),.0046,wire,5)
for a,b,h,gates in [
 ((-399.8,219.8),(-290.4,219.8),4.8,[10,25]),
 ((-290.4,219.8),(-290.4,388.5),4.8,[4,15,28,44,52]),
 ((-290.4,388.5),(-399.8,388.5),4.8,[11,25]),
 ((-399.8,388.5),(-399.8,219.8),4.8,[11,29,46]),
 ((-399.8,255.6),(-290.4,255.6),3.71,[9,18,27]),
 ((-399.8,363.3),(-290.4,363.3),3.25,[9,18,27])]:
 fence(a,b,h,gates);flush('室外球场围网 · 网丝、立柱与门洞')
for x in [-366.4,-325.31]:
 fence((x,219.8),(x,255.6),3.67,[5])
flush('网球分场隔网')
for k in [-1,1]:
 for y in [230,266,302,338,374]:
  x=-345+52*k
  tube(x,y,.12,.105,8.89,cap,20,.076)
  box(x-.39*k,y,8.66,1.3,.093,.118,zinc)
  for j in [-1,1]:
   box(x-.93*k,y+j*.355,8.51,.511,.65,.149,zinc);box(x-.93*k,y+j*.355,8.5,.49,.595,.041,light)
flush('场边灯具')
col('06C  中轴水系  |  生态驳岸')
def rounded(p,it=4):
 if p[0]==p[-1]:p=p[:-1]
 for _ in range(it):
  p=[(a[0]*(1-k)+b[0]*k,a[1]*(1-k)+b[1]*k) for a,b in zip(p,p[1:]+p[:1])for k in [.19,.81]]
 return p
def belt(a,b,m):
 n=len(a);B.add(a+b,[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)],m)
def shoreline(raw,n,offset):
 if area(raw)<0:raw=raw[::-1]
 p=rounded(raw,n)
 out=[]
 for i,(x,y) in enumerate(p):
  a,b=p[i-1],p[(i+1)%len(p)];l=max(.001,math.dist(a,b))
  nx=(b[1]-a[1])/l;ny=(a[0]-b[0])/l
  t=.26*sin(x*.67+y*.31)+.329*sin(y*.187-x*.26)+.108*cos(.93*x+1.07*y)
  out.append((x+nx*t,y+ny*t))
 out=rounded(out,1);N=len(out)
 def strip3(w,z):
  row=[]
  for i,(x,y) in enumerate(out):
   a,b=out[i-1],out[(i+1)%N];l=max(.001,math.dist(a,b))
   nx=(b[1]-a[1])/l;ny=(a[0]-b[0])/l
   t=w*(1+.092*sin(x*3+y*.6)+.18*sin(y*.44-x*.72))
   row.append((x+nx*t,y+ny*t,z+(0 if z<.06 else .037*(cos(.83*x+.71*y)+sin(x*.73-y*.25)))))
  return row
 poly(out,.058,water2)
 first=strip3(-.081,.044)
 for w,z,m in [(0,.074,mud),(.28,.146,mud),(.56,.171,shoreplant),(1.12,.136,edgegrass),(1.57,.011,lawn)]:
  sec=strip3(w,z);belt(first,sec,m);first=sec
 flush(offset+' · 曲面水岸与浅滩')
 # Varying groups of edged stone and rushes, no continuous concrete strip.
 for i in range(N):
  x,y=out[i];a,b=out[i-1],out[(i+1)%N];th=atan2(b[1]-a[1],b[0]-a[0])
  if offset=='中轴溪流' and min(abs(y-t)for t in [-95,-182,-245])<3.04:continue
  if R.random()<.48:
   rr=U(.121,.57);h=U(.093,.37);p=[(x+rr*U(.65,1.06)*cos(q*tau/8),y+rr*U(.61,1.04)*sin(q*tau/8))for q in range(8)]
   verts=[(x+(u-x)*s,y+(v-y)*s,z+U(-.035,.035))for s,z in [(.77,-.014),(1,.06+h*.24),(.78,.032+h*.75),(.42,.088+h)]for u,v in p]
   polys=[(j*8+k,j*8+(k+1)%8,j*8+(k+1)%8+8,j*8+k+8)for j in range(3)for k in range(8)]
   B.add(verts,polys+[tuple(range(24,32))],pick([gran,stone,mud,stone]))
  if sin(x*1.96+y*.72)+.45*cos(x+y*.42)>-.12:
   for j in range(23):
    t=U(.08,.84);u=x+sin(th)*t+U(-.346,.346);v=y-cos(th)*t+U(-.346,.346)
    H=U(.206,.87);ma=pick(rush)
    for k in range(4):
     a0=U(0,tau);dx=cos(a0)*H*U(.135,.51);dy=sin(a0)*H*U(.167,.54)
     r=U(.018,.041);e=cos(a0)*r;g=sin(a0)*r
     B.add([(u-g,v+e,.12),(u+g,v-e,.12),(u+.32*dx+g*.7,v+.32*dy-e*.7,.12+H*.685),(u+dx,v+dy,.12+H),(u+.32*dx-g*.7,v+.32*dy+e*.7,.12+H*.685)],[(0,1,2,4),(2,3,4)],ma)
    if R.random()<.049:
     tube(u,v,.112,.007,H+.24,rush[1],5);tube(u,v,.354+H,.023,.113,wood,7)
  if i%192==0:flush(offset+' · 卵石和水生植物')
 flush(offset+' · 岸边石、芦苇和香蒲')
 return out
mud=make('水岸 · 潮湿岩土',(.141,.128,.097),.56,noise=(.36,1.49),scale=.16,bump=.056)
water2=make('河道 · 细波',(.018,.068,.062),.112,.486,noise=(.51,1.38),scale=.67,bump=.047)
shoreplant=make('岸带 · 苔草',(.068,.095,.023),.86,noise=(.11,2),scale=.134,bump=.053)
rush=[make('湿生草本 %d'%i,c,.79) for i,c in enumerate([(.139,.227,.036),(.245,.296,.061),(.084,.157,.032),(.39,.319,.09)])]
raw=[(23,-56),(20,-66),(22,-77),(27,-86),(29,-96),(27,-106),(24,-119),(21.5,-134),(22.8,-144),(26.3,-155),(27.4,-164),(26,-177),(22.9,-190),(22.3,-198),(24.4,-209),(26.8,-221),(25,-232),(21.6,-246),(20,-258),(19,-264),(23,-271),(31,-270),(40,-268),(43,-264),(42,-254),(37,-242),(36,-233),(38.2,-223),(42,-209),(42,-194),(41,-182),(39,-173),(40.2,-162),(38.5,-150),(36.7,-136),(38,-127),(37,-114),(36,-99),(38.2,-93),(34,-85),(32,-79),(33,-70),(37,-62),(34,-57),(30,-55)]
# Centreline meanders within the mapped walkways, keeping the bridge pier positions.
raw=[(x+2.65*sin((y+96)*.089)*sin((y+182)*.031)+1.04*sin((y+74)*.21),y)for x,y in raw]
riverwater=shoreline(raw,4,'中轴溪流')
pondwater=shoreline(point(1111690281),3,'南侧湿地')
print('BANK VERTICES',len(riverwater),len(pondwater),flush=True)
# New trees occupy the planting strips, outside the two footpaths.
for y0,y1 in [(-60,-86),(-112,-162),(-200,-234),(-252,-267)]:
 for s0 in [-1,1]:
  for j in range(ceil((y0-y1)/5.4)):
   y=y0-j*5.4;x=U(15.2,20.9) if s0<0 else U(44.6,50.5)
   tree(x,y,U(4.5,7.25),pick([0,0,1,2]),.046,.74)
for k in range(145):
 x0,y0=pick(riverwater)
 if min(abs(y0-y1)for y1 in [-95,-182,-245])>3.92:tree(x0+(1 if x0>32 else -1)*U(1.51,2.37),y0,U(.33,1.11),pick([1,3]),.118,1.12)
R.setstate(rngstate)
