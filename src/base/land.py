col('11C  城市与林带  |  场景延伸')
# Perimeter city blocks beyond the study boundary, explicitly schematic
asphalt=make('支路 · 次灰',(.155,.15,.141),.79,noise=(.74,1.31),scale=3,bump=.027)
def cityroad(x,y,X,Y,w):
 segment((x,y),(X,Y),-.161,w,.056,asphalt)
 length=hypot(X-x,Y-y);a=atan2(Y-y,X-x)
 f=frame(x,y,a)
 for k in [-1,1]:f(length/2,k*w/2,-.121,length,2.86,.062,tile)
 for j in range(0,int(length),11):f(j,0,-.1,5,.19,.024,paint)
for x in [-1630,-1340,-1030,-763,-493,563,755,1030,1330,1543]:
 cityroad(x,-1770,x,1880,18)
 for k in [-1,1]:strip(x+12*k,-1337,x+12*k,1374,14.5,10.19,[0,0,1,2],1.2,1.04)
for y in [-1450,-1180,-948,-812,-586,627,793,1017,1253,1536]:
 cityroad(-1833,y,1776,y,21)
 for k in [-1,1]:strip(-1521,y+k*14,1571,y+k*14,14.9,10.2,[0,1],1.11,1)
for x in range(-1420,1451,106):
 for y in range(-1280,1290,123):
  if -756<x<757 and -841<y<798:continue
  if R.random()<.36:continue
  h=U(15,76);xx=x+U(-15,17);yy=y+U(-13,15)
  tower(xx,yy,U(31,61),U(19,31),h,abs(x)<1000 and abs(y)<980)
  ground(xx,yy,82,85,pick([lawn,edgegrass,pave,tile]),-.153)
for j in range(10):
 x=-683+j*139;y=883
 ground(x,y,125,143,edgegrass,-.158)
 tower(x,y,U(53,80),36,U(17,37),True)
for y in [-73,-152,-238,-322,-419]:
 for x in [-565,-671]:
  tower(x,y,69,36,U(14,21),True)
for j in range(-2,7):
 ground(-597,31+j*86,182,75,edgegrass,-.162)
 strip(-697,7+j*85,-501,7+j*85,9,11,[0,1],1,1)
for i in range(8):
 y=691
 ground(i*144-400,y,134,121,pave,-.17)
 strip(i*144-462,660,i*144-462,753,9,9.7,[1,0],.9,.83)
for i in range(3):
 for y in [554,607,766]:strip(-685,y+i*4.4,556,y+i*4.4,10,10.71,[0,1],1.57,1.02)
for x in [-508,-700,594,728]:
 for i in range(2):strip(x+i*6,-568,x+i*6,561,9.23,10,[0,1,2],1.3,.96)
river=[(514+12*sin(j*.44),j*32-725)for j in range(50)]
path(river,-.157,21,.085,water,1.74)
for side in [-1,1]:
 p=[(x+side*14,y) for x,y in river]
 path(p,-.141,6,.063,edgegrass,1.23)
 path([(x+side*6,y)for x,y in p],-.155,4,.05,pave,.84)
 for a,b in zip(p,p[1:]):strip(*a,*b,6.7,8.3,[0,1],1.23,.97)
for k in range(3280):
 x=U(-1557,1540);y=U(-1530,1511)
 if abs(x)>510 or abs(y)>592:tree(x,y,U(6.8,16),pick([1,0,2,1]),sl=1.02)
flush('校外示意 · 公园与街道')
col('11D  校内  |  绿篱、草叶、树阵与街具')
def bed(x,y,w,d,spacing=3.5,h=1.38):
 ground(x,y,w,d,edgegrass,.119)
 for k in [-1,1]:
  box(x,y+k*d*.5,.069,w,.16,.167,gran)
  box(x+k*w*.5,y,.069,.16,d,.167,gran)
 for j in range(ceil((w-1)/spacing)):
  for i in range(ceil((d-1)/spacing)):
   tree(x-w/2+spacing*(j+.54),y-d/2+spacing*(i+.53),h*U(.79,1.23),1,.12,1.18)
for k in [-1,1]:
 for x in [158,174,194,214,248,269,302,326]:
  bed(x,200+k*8.71,9,3.92,1.65,1.25)
  strip(x-3,200+k*9,x+3,200+k*9,5.9,6.84,[0,1],.4,.86)
 for x in [362,381,397]:
  bed(x,200+k*6,12,3.66,2,1.72)
 for x in [17,52]:
  bed(x+32*k,122,9,5.3,2.25,1.16) if (x,k) in [(17,-1),(52,1)] else None
for x,y,w,d in [(-159,36,49,6),(-107,25,65,9),(-96,80,30,4),(-204,91,6,63),(-160,149,28,6),(257,162,57,10),(292,120,11,44),(206,38,44,7),(191,237,31,6),(-40,199,6,94),(-143,222,62,6),(-185,252,29,7),(-112,321,11,27),(382,427,6,57),(125,-69,62,6),(213,-135,6,49),(-152,-112,6,49),(-289,-133,5,27),(-202,411,82,7),(160,365,68,8)]:
 bed(x,y,w,d,3.1,1.44)
 if w>d:strip(x-w/2,y,x+w/2,y,7,7.48,[0,0,1],.6,.79)
 else:strip(x,y-d/2,x,y+d/2,7,7.07,[0,0,1],.72,.81)
for x,y in [(-375,-232),(-373,-123),(-220,-230),(277,-129),(277,-246),(275,-354)]:
 for k in [-1,1]:
  strip(x-31,y+k*8,x+31,y+k*8,8.2,6.95,[0,1,2])
for y in [-295,-398,-467,-510]:
 strip(164,y,346,y,9,6,[0,1])
for x in [192,248,284,319]:strip(x,-478,x,-432,6.7,5.7,[0,1])
for x in [-289,-136,200,354]:
 strip(x,-272,x,-76,7.7,7.1,[0,1],1.28)
for x,y in [(-377,459),(-254,221),(377,312),(96,-198),(287,136),(-211,266),(-368,-38),(-107,4),(-26,63),(105,52),(-230,163),(-228,110),(-20,317),(76,309),(284,278)]:
 for j in range(17):
  ang=U(0,tau);r=U(5,17);tree(x+r*cos(ang),y+r*sin(ang),U(4.7,8.67),pick([0,1,2]),.076,.84)
for y in [70,95,119,144]:
 for k in [-1,1]:
  for j in range(3):tree(34+k*(49+U(-5,5)),y+U(-4,4),U(3.4,8),pick([2,1,0]),.1,.97)
for y in [352,413]:strip(-61,y,122,y,10,7.3,[1,0])
for x in [-266,-194,-118,108,196,334]:
 strip(x,393,x,412,7,5,[1,0])
for x,y in [(41,69),(62,70)]:tree(x,y,7.3,0,.08,.93)
for k in [-1,1]:
 strip(34+k*58,-8,34+k*58,80,5.8,6.5,[0,1],1.06,.81)
 strip(427,200+14.85*k,437,200+14.85*k,5.8,8.4,[0,1],.85)
 for j in range(36):tree(427+U(-1.26,1.29),200+k*U(5.74,7),U(.56,.92),3,.34)
for j in range(6):tree(407+U(-6,1),200+U(-5.1,5.1),U(3.6,6.26),pick([0,1]),.1,.74)
# Actual individual grass blades and garden perennials in the foreground
leaf=[make('草叶 %d'%i,c,.73)for i,c in enumerate([(.075,.16,.026),(.135,.237,.038),(.184,.268,.062),(.233,.289,.061),(.081,.125,.015),(.31,.279,.073)])]
def turf(x,y,w,d,z,count,h):
 for j in range(count):
  a=x+U(-.5,.5)*w;b=y+U(-.5,.5)*d
  if count==36730 and not inside(a,b,point(1111705550)):continue
  for m in range(5):
   t=U(0,tau);r=U(.005,.096);l=h*U(.45,1.4);dx=r*cos(t);dy=r*sin(t)
   v=U(.003,.009)
   B.add([(a-v,b,z),(a+v,b,z),(a+v+dx*.4,b+dy*.4,z+l*.61),(a+dx,b+dy,z+l),(a-v+dx*.4,b+dy*.4,z+l*.61)],[(0,1,2,4),(2,3,4)],pick(leaf))
turf(428.48,200,.56,14.3,.335,3370,.17)
turf(54,63,32,12,.098,36730,.084)
for k in [-1,1]:
 for x in [158,174,194]:turf(x,200+k*8.7,8.87,3.75,.12,1358,.27)
flush('街景花床 · 草叶和花岗岩边石')
# Bike racks, chains and spoked wheels
bikecols=[yellow,red,zinc,cap,make('单车 · 青蓝',(.014,.28,.445),.36,.4)]
def cyl(p,q,r,m,n=7):
 d=(Vector(q)-Vector(p)).normalized();v=d.orthogonal().normalized();w=d.cross(v).normalized()
 pts=[tuple(Vector(t)+r*(cos(j*tau/n)*v+sin(j*tau/n)*w))for t in [p,q] for j in range(n)]
 B.add(pts,[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)],m)
def bike(x,y,a):
 cl=pick(bikecols)
 def pt(u,h,b=0):return (*localpt(x,y,a,u,b),h+.115)
 for u in [-.541,.541]:
  for j in range(32):
   def rimpt(t,r):return pt(u+r*cos(t),.332+r*sin(t))
   t=j*tau/32
   cyl(rimpt(t,.327),rimpt(t+tau/32,.327),.022,black)
   if j%2==0:cyl(pt(u,.332),rimpt(t,.307),.0031,cap,4)
 for p,q in [((-.541,.332),(-.195,.827)),((-.541,.332),(-.029,.33)),((-.19,.895),(-.029,.33)),((-.029,.33),(.338,.798)),((-.164,.775),(.338,.798)),((.541,.332),(.28,1.02))]:
  cyl(pt(*p),pt(*q),.023,cl)
 cyl(pt(.28,1.02,-.285),pt(.28,1.02,.285),.018,metal)
 cyl(pt(-.33,.894),pt(-.081,.894),.043,black)
for x,y in [(154,206),(146,194),(-142,36),(-112,32),(-19,126),(91,126),(249,-181),(225,-182),(-210,-163)]:
 for i in range(8):bike(x+.832*i,y+U(-.223,.223),U(1.07,1.46))
flush('自行车 · 停车点')
# Narrow movement joints in forecourt stone and individual fallen leaves
for i in range(9):
 x=434+2.19*i
 box(x,200,.064,.007,9.9,.004,tile)
for i in range(9):box(443,200+(i-4)*1.18,.065,19,.006,.004,tile)
for x,y,w,d,z in [(434,200,12,14,.105),(34,114,86,63,.116),(156,200,49,13,.128),(-118,36,58,9,.116)]:
 for j in range(112 if x==434 else 292):
  X,Y=x+U(-w/2,w/2),y+U(-d/2,d/2);u=U(0,tau);r=U(.038,.084)
  B.add([(*localpt(X,Y,u,a*r,b*r),z+t*r) for a,b,t in [(-1,0,0),(-.45,.42,.18),(.27,.53,.1),(1,0,.04),(.3,-.48,.23),(-.52,-.42,.06),(0,0,0)]],[(q,(q+1)%6,6) for q in range(6)],pick([wood,bronze,leaf[5],leaf[4]]))
flush('石板缝与落叶')
