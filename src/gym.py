"""Indoor sports centre. Re-use the v6 folds, replacing solids and blanks with rooms, openings, daylight and a space frame."""
col('36  风雨操场  |  斜切采光顶与球类训练大厅')
poolBlue=shade('风雨操场 · 海军蓝吸音墙',(.011,.025,.068),.693,noise=.191,scale=.097,bump=.000664)
padBlue=shade('风雨操场 · 防撞护垫',(.006,.011,.031),.481,noise=.126,scale=.027,bump=.000253)
gymBlue=shade('风雨操场 · 群青座面',(.012,.058,.206),.357)
structBlue=shade('风雨操场 · 灰蓝钢结构',(.097,.126,.168),.377,.561,.186,.058,.000372)
frostSteel=shade('风雨操场 · 喷粉网架',(.32,.381,.416),.422,.391,.162,.089)
gymBallast=shade('风雨操场 · 隔音条',(.448,.459,.372),.631,noise=.173,scale=.085)
rubberRed=shade('风雨操场 · 赤色塑胶',(.361,.065,.036),.552,noise=.262,scale=.023,bump=.000416)
rubberGreen=shade('风雨操场 · 球场绿胶',(.059,.224,.049),.575,noise=.243,scale=.028,bump=.000346)
rubberBlue=shade('风雨操场 · 蓝色网球场地',(.014,.077,.171),.572,noise=.226,scale=.021,bump=.000482)
lightMarks=shade('训练地面 · 浅黄聚氨酯',(.897,.741,.356),.397,noise=.16,scale=.026)
courtMarks=shade('篮球漆线 · 冰白色',(.678,.803,.896),.314,noise=.129,scale=.016)
racketNet=shade('球网 · 深褐线',(.072,.03,.024),.753)
gymNylon=shade('球网 · 聚酰胺包边',(.792,.741,.597),.719,noise=.175,scale=.01)
gymGlass=pane('风雨操场 · 采光顶夹层玻璃',(.866,.921,.966),.023,.041,1.017)
ringRed=varnish(shade('篮圈 · 橙红烘漆',(.671,.035,.005),.281,.146))
gymBulb=make('风雨操场 · 高棚灯',(.996,.958,.921),.177,emit=37.653)
gymH=make('风雨操场 · 灯下反光',(.856,.87,.899),.361,emit=3.569)
sportFloor=.233
gymFoot=[(-332,436),(-307,435),(-271,489),(-252,488),(-249,435),(-120,435),(-121,508),(-279,523)]
mainPlane=[(-253.7,486.1,17.6),(-118.17,433.43,15.2),(-119.6,509.22,20.2)]
gymEye=[(-158.64,457.42),(-147.71,460.04),(-147.23,477.51),(-154.7,479.55),(-158.5,472.13)]
def mainHeight(x,y):
 a,b,c=map(Vector,mainPlane)
 n=(b-a).cross(c-a)
 return a.z-((x-a.x)*n.x+(y-a.y)*n.y)/n.z
def cutline(x,p):
 hits=[ay+(by-ay)*(x-ax)/(bx-ax)for (ax,ay,*_),(bx,by,*_)in zip(p,p[1:]+p[:1]) if ax!=bx and min(ax,bx)-.000001<=x<=max(ax,bx)+.000001]
 return min(hits),max(hits)
def realMonitor():
 # A continuous glazed pentagon tied to the exterior perimeter. The ridge and raised seams stop at the kerb.
 main=view_mask('风雨操场 · 金属折面 00')
 pf=view_mask('风雨操场 · 东侧斜切采光带')
 def cutold(x,y,z,w,d,h):
  if w>209 and 4.38<h<4.42 and d>87:return False
  if abs(w-135.53)<.006 and abs(d-75.79)<.006 and abs(h-5)<.006:return False
  if -158.64<x<-147.23 and z>14 and w<.1 and d>49:return False
  return True
 cnt=filter_parts(main,cutold)
 assert cnt==2+ceil(-147.23/.64)-ceil(-158.64/.64),('monitor opening',cnt)
 report['replaced']['风雨操场底部实体与采光带下穿透的屋面']=cnt
 for j,m in enumerate(pf.data.materials):
  if '采光面' in m.name:pf.data.materials[j]=gymGlass
 xs=sorted(set(p[0]for p in mainPlane+gymEye))
 def strips(x,c):return cutline(x,c)
 def sheet(x1,x2,l,r):
  p=[(x1,l[0]),(x2,r[0]),(x2,r[1]),(x1,l[1])]
  p=list(dict.fromkeys([(x,round(y,6))for x,y in p]))
  if len(p)>=3:B.add([(x,y,mainHeight(x,y))for x,y in p],[tuple(range(len(p)))],findmat('立边咬合屋面 · 铝镁锰'))
 for a,b in zip(xs,xs[1:]):
  A,D=strips(a,mainPlane),strips(b,mainPlane)
  if -158.64<(a+b)/2<-147.23:
   F,G=strips(a,gymEye),strips(b,gymEye)
   sheet(a,b,(A[0],F[0]),(D[0],G[0]));sheet(a,b,(F[1],A[1]),(G[1],D[1]))
  else:sheet(a,b,A,D)
 for j in range(ceil(-158.64/.64),ceil(-147.23/.64)):
  x=j*.64
  a,b=strips(x,mainPlane);c,d=strips(x,gymEye)
  for lo,hi in ((a,c),(d,b)):
   cyl((x,lo,mainHeight(x,lo)+.018),(x,hi,mainHeight(x,hi)+.018),.035,cap,6)
 # Inner cross tees and white reveals just below the existing roof frame.
 for j in range(1,9):
  x=-158.62+j*1.293
  a,b=strips(x,gymEye)
  cyl((x,a,mainHeight(x,a)+1.118),(x,b,mainHeight(x,b)+1.118),.039,apron,9)
 for p,q in zip(gymEye,gymEye[1:]+gymEye[:1]):
  a=mainHeight(*p);b=mainHeight(*q)
  B.add([(*p,a-.197),(*q,b-.197),(*q,b+.82),(*p,a+.82)],[(0,1,2,3)],frostSteel)
 poly(gymFoot,.036,cement,sportFloor-.041)
 fit_lamp('风雨操场 · 天井漫射',pMatch,-152.551,467.821,15.882,4247,7.861,13.415,(.679,.827,1.))
 flush('风雨操场 · 五边形天窗实际开孔与翻边')
realMonitor()

def gymWall(f,width,n,doors):
 z=sportFloor
 f(0,.169,z,width+.113,.327,14.906,poolBlue)
 f(0,-.018,z,width,.057,.145,iron)
 f(0,-.092,5.21,width,.192,.193,structBlue)
 f(0,-.002,5.627,width,.013,.027,structBlue)
 for i in range(n+1):
  x=(i-n/2)*width/n
  f(x,-.221,z,.671,.51,14.882,poolBlue)
  f(x,-.329,z,.661,.349,2.422,padBlue)
  f(x,-.284,z+2.433,.67,.435,.049,structBlue)
  for sg in (-1,1):
   f(x+sg*.262,-.483,z+.036,.007,.034,2.336,structBlue)
 for i in range(n):
  x=(i+.5-n/2)*width/n
  d=width/n-1.445
  f(x,-.067,3.378,d,.278,.928,iron)
  for j in range(3):
   xx=x+(j-1)*d*.326
   roundel(f,xx,-.216,3.832,.23,apron,32,.037)
   roundel(f,xx,-.256,3.832,.202,apron,32,.044)
   roundel(f,xx,-.302,3.832,.176,black,32,.012)
   roundel(f,xx,-.316,3.832,.135,opalm,32,.032)
   roundel(f,xx,-.351,3.832,.11,iron,32,.026)
  if i in doors:
   security_door(f,x,-.084,z,1.942,2.548,iron,False)
   f(x,-.116,3.046,.449,.118,.167,exitgym)
   for j in (-1,1):
    f(x+1.167*j,-.13,1.439,.207,.107,.367,white)
    f(x+1.167*j,-.191,1.553,.153,.021,.137,ringRed)
  elif i%2==1:
   louver(f,x,0,z,1.826,1.172,structBlue,15)
   f(x,-.261,z,1.869,.284,.177,padBlue)
  if not i%3:
   o=fit_lamp('风雨操场 · 墙边筒灯',f,x,-1.162,10.66,216,.711,.566,(.709,.824,1.))
   o.rotation_euler=(Vector(f.at(x,0,7.714))-o.location).to_track_quat('-Z','Y').to_euler()
exitgym=make('风雨操场 · 门灯',(.008,.531,.162),.276,emit=2.631)
gymWall(Face(-185.5,502),110,12,[1,6,10])
gymWall(Face(-185.5,443.5,pi),110,12,[0,4,9])
gymWall(Face(-130.5,472.75,-pi/2),58.5,7,[1,5])
gymWall(Face(-240.5,472.75,pi/2),58.5,7,[2,6])
flush('风雨操场 · 阻燃护垫、蓝色端墙及高位球形喷口',.007)
def fixtureGym(f):
 lathe(f,0,0,0,[(.207,.021),(.223,.069),(.211,.104),(.112,.213),(.069,.274),(.066,.409)],apron,24)
 lathe(f,0,0,0,[(.196,.009),(.219,.014),(.222,.029)],gymBulb,28)
 wire_ring(f,0,0,.056,.204,.014,iron,28)
 for i in range(5):tube(0,0,.241+i*.026,.087,.011,iron,16)
 tube(0,0,.406,.041,.12,iron,16)
 tube(0,0,.519,.013,1.855,iron,9)
bayLamp=prefab('风雨操场 · 工矿灯具',fixtureGym)
def stadiumFrame():
 # Double chord space frame spans the court without intermediate columns. Trusses bear on the wall caps.
 nx,ny=36,20
 def pt(i,j,d=0):return (-240.5+i*110/nx,443.5+j*58.5/ny,14.695-d)
 for i in range(nx+1):
  for j in range(ny+1):
   p=pt(i,j)
   tube(*p[:2],p[2]-.123,.114,.238,structBlue,9)
   if j<ny:cyl(p,pt(i,j+1),.071,structBlue,8)
   if i<nx:cyl(p,pt(i+1,j),.071,structBlue,8)
   if i<nx and j<ny:
    b=pt(i+.5,j+.5,2.097)
    tube(*b[:2],b[2]-.132,.14,.264,frostSteel,10)
    for k in (0,1):
     for g in (0,1):cyl(pt(i+k,j+g),b,.043,frostSteel,8)
    if i:cyl(b,pt(i-.5,j+.5,2.097),.064,frostSteel,8)
    if j:cyl(b,pt(i+.5,j-.5,2.097),.064,frostSteel,8)
   if (j in [0,ny] and i%3==0)or(i in [0,nx] and j%3==0):
    tube(*p[:2],11.27,.184,3.49,structBlue,14)
    box(*p[:2],12.314,.691,.654,.085,frostSteel)
 for k in range(12):
  x=-236.1+k*9.23
  for j in range(5):
   y=449.66+j*11.61
   place('风雨操场 · 高棚灯',bayLamp,Face(x,y),10.313)
   place('风雨操场 · 高棚灯',bayLamp,Face(x+.79,y),10.313)
   box(x+.392,y,12.53,2.071,.117,.098,iron)
   for sg in [-1,1]:
    xh=x+.392+sg*.877;u=round((xh+240.5)/110*nx-.5)+.5;v=round((y-443.5)/58.5*ny-.5)+.5
    cyl((xh,y,12.574),pt(u,v,2.097),.031,structBlue,8)
   fit_lamp('风雨操场 · 工矿灯散射',pMatch,x+.389,y,10.197,823,1.274,.352,(.945,.966,1.))
 for k in range(11):
  x=-236.1+k*9.23+4.734
  for j in range(10):
   y=446.733+j*5.756
   for i in range(3):box(x+(i-1)*.312,y,11.711,.273,5.63,.116,gymBallast)
   for sg in (-1,1):
    box(x,y+sg*2.181,11.837,1.171,.086,.108,frostSteel)
    yy=y+sg*2.181
    v=round((yy-443.5)*ny/58.5-.5)+.5
    cyl((x,yy,11.862),(x,443.5+v*58.5/ny,12.617),.013,iron,7)
 for j in (448.5,500.1):
  for k in range(3):
   cyl((-240,j+k*.18,13.847),(-131,j+k*.18,13.847),.059,structBlue,8)
 flush('风雨操场 · 双层正放四角锥网架、吸声板、线缆与灯架')
stadiumFrame()

# Scaled game lines, independent from the repeating polyurethane grain in the asphalt or timber.
mapleGym=varnish(modular('风雨操场 · 长条运动枫木',(.572,.39,.222),(.203,.143,.089),1.477,.094,.00094,.372,.161,False,rough=.239,relief=.00047),.384,.133)
def grain_maple():
 t=mapleGym.node_tree
 n=next(k for k in t.nodes if k.bl_idname=='ShaderNodeNewGeometry');attr=n.outputs['Position']
 n0=node(t,'VectorMath',-1077,-636);n0.operation='MULTIPLY';n0.inputs[1].default_value=(1.34,34.22,19.152)
 noise=node(t,'TexNoise',-845,-567)
 noise.inputs['Scale'].default_value=2.776;noise.inputs['Detail'].default_value=4.078;noise.inputs['Distortion'].default_value=1.078
 l=t.links.new;l(attr,n0.inputs[0]);l(n0.outputs[0],noise.inputs[0])
 ramp=node(t,'ValToRGB',-551,-566)
 r=ramp.color_ramp;r.elements[0].position=.19;r.elements[0].color=(.469,.346,.271,1);r.elements[1].position=.767;r.elements[1].color=(1.233,1.239,1.28,1)
 u=r.elements.new(.419);u.color=(.824,.821,.78,1)
 l(noise.outputs[0],ramp.inputs[0])
 mix=node(t,'MixRGB',-273,371);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.723;tar=t.nodes['Principled BSDF'].inputs[0]
 l(tar.links[0].from_socket,mix.inputs[1]);l(ramp.outputs[0],mix.inputs[2]);l(mix.outputs[0],tar)
grain_maple()
courtBase=sportFloor+.015
def marks(f,x,y,w,d,m=courtMarks,z=None):f(x,y,courtBase if z is None else z,w,d,.00065,m)
def edgeRect(f,w,d,width=.05,m=courtMarks):
 for sg in (-1,1):
  marks(f,sg*w/2,0,width,d+width,m);marks(f,0,sg*d/2,w-width,width,m)
def markArc(f,u,v,r,a,b,w=.05,m=courtMarks):
 n=ceil((b-a)*max(r*6,13))
 pts=[f.at(u+rs*cos(j),v+rs*sin(j),courtBase+.00071)for j in np.linspace(a,b,n+1)for rs in (r-w/2,r+w/2)]
 B.add(pts,[(j,j+1,j+3,j+2)for j in range(0,n*2,2)],m)
def basketMarks(f):
 edgeRect(f,15,28)
 marks(f,0,0,15,.05)
 markArc(f,0,0,1.8,0,tau)
 for t in (0,pi):
  q=f.off(0,0,t)
  marks(q,0,8.2,4.9,.05)
  for sg in (-1,1):
   marks(q,sg*2.45,11.1,.05,5.78)
   for sp in (1.77,2.62,3.019,3.93,4.797):
    marks(q,sg*2.51,14-sp,.148,.041)
   marks(q,sg*6.6,12.51,.05,2.98)
   marks(q,sg*7.56,5.721,.18,.045)
   marks(q,sg*1.267,12.602,.049,.33)
  markArc(q,0,8.2,1.8,pi,2*pi)
  for i in range(12):markArc(q,0,8.2,1.8,i*pi/12,(i+.606)*pi/12)
  markArc(q,0,12.422,1.267,pi,2*pi)
  ang=acos(6.6/6.75)
  markArc(q,0,12.425,6.75,pi+ang,2*pi-ang)
def fullCourt(f):
 marks(f,0,0,16.517,7.895,rubberGreen,sportFloor+.012)
 edgeRect(f,13.4,6.1,.04,lightMarks)
 for sg in (-1,1):
  marks(f,0,sg*2.59,13.4,.04,lightMarks)
  marks(f,sg*1.98,0,.04,6.099,lightMarks)
  marks(f,sg*5.94,0,.04,6.099,lightMarks)
  marks(f,sg*4.34,0,4.72,.04,lightMarks)
def ballRim(g):
 # Local +Y points toward the support. Board and rim positions in metres above the maple.
 blueBlack=padBlue
 soft_rect(g,0,.023,.0,1.298,2.891,.597,.103,.047,blueBlack)
 for k in [-1,1]:
  g(k*.494,.017,.003,.112,2.997,.124,apron)
  g.pipe((k*.373,1.102,.557),(k*.298,-1.262,2.423),.048,frostSteel)
 for j in range(9):
  x=(j-4)*.092
  g(x,1.473,.112,.039,.016,.241,iron)
 shape(g.off(0,-1.69,pi*.5),[(-.066,.033),(.946,.033),(.582,2.746),(-.072,2.746)],.478,.956,blueBlack)
 for k in (-1,1):
  g(k*.453,-1.727,.053,.027,.036,2.641,structBlue)
  g.pipe((k*.322,-1.178,1.979),(k*.274,-1.274,2.756),.065,apron)
 # Bent twin arms with clear rear braces and a padded front edge.
 for j in [-1,1]:
  p=g.off(j*.224,0,pi/2)
  shape(p,[(-1.516,2.553),(-1.027,2.539),(-3.659,3.787),(-3.938,3.833),(-3.938,3.57)],.063,.126,frostSteel)
  g.pipe((.631*j,-3.937,3.982),(.161*j,-1.568,2.634),.029,apron)
  g.pipe((.631*j,-3.967,3.044),(.211*j,-2.282,2.981),.031,apron)
  g(j*.507,-3.97,2.874,.041,.079,1.036,structBlue)
 g(0,-3.913,3.514,.694,.268,.251,apron)
 g(0,-3.956,3.473,1.491,.106,.056,frostSteel)
 g.sheet(0,-4,2.903,1.80,1.05,opalGlass)
 for j in (-1,1):
  g(j*.892,-4.,2.901,.041,.06,1.054,frostSteel)
  g(j*.295,-4.014,3.057,.048,.016,.448,white)
 for b in (2.905,3.945):g(0,-4,b,1.83,.065,.04,frostSteel)
 for b in (3.035,3.462):g(0,-4.019,b,.619,.015,.042,white)
 soft_rect(g,0,-4.011,2.861,1.859,.134,.077,.025,.015,padBlue)
 g(0,-4.038,2.968,.202,.079,.224,ringRed)
 g(0,-4.112,3.01,.174,.175,.045,ringRed)
 wire_ring(g,0,-4.375,3.05,.2325,.0095,ringRed,72,10)
 for ix in range(12):
  a=ix*tau/12
  for sg in (-1,1):
   verts=[]
   for j,y in enumerate([.226,.214,.192,.172,.149,.142,.14,.147]):
    t=a+sg*j*pi/12
    verts.append((cos(t)*y,-4.375+sin(t)*y,3.046-j*.059))
   path3(g,verts,.003,gymNylon,7)
  g.pipe((cos(a)*.226,-4.375+sin(a)*.226,3.03),(cos(a)*.231,-4.375+sin(a)*.231,3.05),.0048,ringRed)
 wire_ring(g,0,-4.375,2.633,.146,.00265,gymNylon,48,7)
basketHoop=prefab('风雨操场 · 移动篮架、玻璃板、编织球网',ballRim)

def practiceNet(f,length,height,drop,depth,interval,tennis=False):
 # Geometric line net with centre sag, bound upper band, feet and wheels.
 count=ceil(length/interval);rows=ceil(depth/interval);m=racketNet if not tennis else iron
 def upper(x):return height-drop*(1.-(x*2/length)**2)
 def here(s):return (s-.5)*length
 def span(v0,v1):
  for j in range(20):
   x1=here(j/20);x2=here((j+1)/20)
   a,b=upper(x1),upper(x2)
   B.add([f.at(x,0,z+d)for x,z,d in [(x1,a,v0),(x2,b,v0),(x2,b,v1),(x1,a,v1)]],[(0,1,2,3)],gymNylon)
 span(-.046,0)
 for j in range(count+1):
  x=here(j/count);t=upper(x)
  f(x,0,t-depth,.0017,.0015,depth-.035,m)
 for j in range(2,rows+1):
  d=j*depth/rows
  for i in range(9):
   x1=here(i/9);x2=here((i+1)/9)
   f.pipe((x1,0,upper(x1)-d),(x2,0,upper(x2)-d),.00108,m,4)
 for k in [-1,1]:
  x=k*length*.5
  tube(*f.xy(x,0),0,.026,height+.012,gymBlue,12)
  tube(*f.xy(x,0),height,.031,.019,cap,12)
  if tennis:
   tube(*f.xy(x,0),0,.048,.965,structBlue,12)
  else:
   f(x+k*.259,0,.031,.654,.134,.047,gymBlue)
   f(x+k*.47,0,.081,.292,.134,.08,gymBlue)
   for t in (-1,1):
    roundel(f,x+k*.557,t*.086,.041,.04,black,14,.037)
   for t in (.811,1.483):tube(*f.xy(x,0),t,.034,.025,iron)
   f.pipe((x,0,.264),(x+k*.327,0,.079),.016,gymBlue)
 if tennis:f(0,0,0,.048,.015,height-drop,gymNylon)
tennisNet=prefab('室内网球网',practiceNet,12.79,1.07,.156,.915,.044,True)
shuttleNet=prefab('羽毛球网与配重',practiceNet,6.126,1.555,.027,.76,.02)
def waitingbench(g):
 for i in range(3):
  x=(i-1)*.544
  soft_rect(g,x,0,.441,.524,.414,.044,.063,.016,gymBlue)
  soft_rect(g,x,.179,.467,.527,.059,.378,.027,.009,gymBlue,5,dy=.111)
  for k in range(9):g(x-.187+.047*k,.172+k*.0001,.497,.017,.009,.051,padBlue)
  for k in (-1,1):
   g.pipe((x+.21*k,.14,.417),(x+.21*k,.316,.767),.012,nickel)
 for k in [-1,1]:
  x=.602*k
  for j in (-1,1):g.pipe((x,.047,.414),(x+.125*k,.222*j,.041),.017,nickel)
  g(x+k*.123,0,.011,.071,.574,.029,nickel)
 g(0,0,.367,1.514,.082,.077,apron)
benchCourt=prefab('风雨操场 · 蓝色候场椅',waitingbench)
gXs=[-192.39,-174.97,-157.55,-140.13]
def courtSurf():
 z=sportFloor
 box(-185.5,472.75,z-.004,109.99,58.5,.0159,rubberRed)
 box(-166.259,465.271,z+.01199,69.881,37.646,.00299,mapleGym)
 for x in gXs:
  f=Face(x,465.271)
  basketMarks(f)
  for a in (0,pi):
   q=f.off(0,0,a)
   place('训练馆 · 篮架',basketHoop,q.off(0,16.8),courtBase)
   for t in [-1,1]:
    for j in [0,1]:place('训练馆 · 看球椅',benchCourt,q.off(t*(3.653+j*2.23),16.616),courtBase)
 for x in [-230.41,-211.833]:
  f=Face(x,465.395)
  marks(f,0,0,17.869,36.611,rubberBlue,sportFloor+.012)
  edgeRect(f,10.97,23.77)
  for k in (-1,1):
   marks(f,0,k*6.4,8.23,.05)
   marks(f,k*4.115,0,.05,23.77)
   marks(f,0,k*11.829,.057,.114)
  marks(f,0,0,.05,12.8)
  place('训练馆 · 网球球网',tennisNet,f,courtBase)
 for x in (-230.41,-211.833,*gXs):
  for y in [488.263,497.069]:
   f=Face(x,y);fullCourt(f)
   place('训练馆 · 羽球网',shuttleNet,f.off(0,0,pi/2),sportFloor+.013)
 flush('风雨操场 · 枫木运动地板、红色缓冲区与场地边线')
 report['gym']={'basketball_bays':4,'badminton_bays':12,'tennis_bays':2,'source':'https://hnxqgwh.neu.edu.cn/2928/list.htm','scope':'相邻关系参考实拍，数量与完整平面是估算，仅作场景模拟','skylight':gymEye}
courtSurf()
meshCurtain=make('训练厅 · 半透明纱网',(.793,.771,.648),.671)
def meshTint(m):
 t=m.node_tree;l=t.links.new
 tr=node(t,'BsdfTransparent',-356,-206);tr.inputs[0].default_value=(.96,.945,.92,1)
 mix=node(t,'MixShader',161,48);mix.inputs[0].default_value=.597
 l(t.nodes['Principled BSDF'].outputs[0],mix.inputs[1]);l(tr.outputs[0],mix.inputs[2]);l(mix.outputs[0],t.nodes['Material Output'].inputs[0])
meshTint(meshCurtain)
def divider(f,length,h,z):
 num=round(length/.151);n=14;pts=[]
 def get(i,j):
  t=i/num;x=(t-.5)*length;g=j/n
  c=sin(pi*round(length/4.188)*t)**2
  ripple=.036*sin(57*t+.21*j)+.023*cos(4.331*i)
  return (x,ripple+.142*sin(15.71*g)*g,z-(h+.188*c+.053*sin(4*t))*g)
 for i in range(num+1):
  for j in range(n+1):pts.append(f.at(*get(i,j)))
 B.add(pts,[(a,a+n+1,a+n+2,a+1)for i in range(num)for j in range(n)for a in [i*(n+1)+j]],meshCurtain)
 f(0,0,z,length,.048,.044,apron)
 path3(f,[get(i,n)for i in range(num+1)],.023,gymNylon,7)
 for j in range(round(length/3.86)+1):
  x=round(j*num/round(length/3.86));xx=(x/num-.5)*length
  path3(f,[get(x,i)for i in range(n+1)],.012,gymNylon)
  x,y=f.xy(xx,0)
  u=round((x+240.5)*36/110-.5)+.5;v=round((y-443.5)*20/58.5-.5)+.5
  cyl((x,y,z),(-240.5+u*110/36,443.5+v*58.5/20,12.606),.013,apron,7)
divider(Face(-185.427,483.818),107,1.264,9.443)
for x in [-201.474,-183.678,-166.263,-148.843]:
 divider(Face(x,465.19,pi/2),37.899,1.112,9.756)
flush('风雨操场 · 收起的分隔帘、下包边与垂悬吊索')
