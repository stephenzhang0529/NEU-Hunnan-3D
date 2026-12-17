"""Student centre. Dimensions per municipal amendment. Construction details per 2023 photo set."""
replace('学生中心早期方块、立面和平台占位件',lambda o:o.name.startswith('学生中心 · 分级屋面'))
# The original rooftop box groups in the southern pair were placeholders.
scMech=view_mask('南区双楼 · 机电')
if scMech:report['replaced']['学生中心原屋顶机组占位']=filter_parts(scMech,lambda x,y,*args:x>0)
scLeft=-102.24;scRight=-2.25;scEast=-36.11;scNorth=-201.93;scSouth=-276.57
scDeckEnd=-255.86;scNZ=.224
scMasonry=modular('学生中心 · 紫褐陶砖',(.214,.062,.037),(.131,.081,.067),.245,.073,.0036,.5,.277,rough=.664)
scSun=modular('学生中心 · 暖面红陶',(.248,.076,.042),(.137,.092,.072),.244,.073,.0034,.5,.244,rough=.684)
scChar=shade('学生中心 · 深灰檐口',(.057,.068,.077),.351,.38,.128,.013,.00018)
scBlue=shade('学生中心 · 入口灰蓝铝型材',(.042,.063,.083),.34,.412,.182,.037)
scT=pane('学生中心 · 蓝灰中空玻璃',(.447,.598,.695),.076,.057,1.23)
scB=modular('学生中心 · 灰黑檐下铝板',(.133,.148,.157),(.035,.038,.049),.622,.652,.0028,0,.053,False,.432,.352)
scPale=modular('学生中心 · 淡暖地砖',(.468,.433,.392),(.193,.17,.147),.782,.779,.0029,0,.085,False,rough=.48,relief=.0011)
scLime=varnish(modular('学生中心 · 米色石材',(.506,.46,.389),(.151,.139,.123),.819,.819,.00155,0,.054,False,rough=.189,relief=.00049),.299,.162)
scWood=timber_finish('学生中心 · 棕橡木纹',(.263,.109,.043),(1.938,18.671,25.371))
scOak=timber_finish('学生中心 · 浅橡木',(.626,.414,.198),(1.943,16.994,22.551))
scGray=shade('学生中心 · 暖灰铝板',(.374,.363,.351),.463,.21,.075,.078)
scNeutral=shade('学生中心 · 深灰石柱',(.203,.198,.188),.503,.057,.132,.051,.00026)
scTint=shade('学生中心 · 釉面阴影',(.029,.051,.059),.189,.714,.119,.622)
scBlack=shade('学生中心 · 洞口内墙',(.018,.021,.028),.852)
scLit=make('学生中心 · 线性白灯',(.98,.916,.806),.373,emit=10.6)
scRed=shade('学生中心 · 中国红',(.471,.013,.019),.363,.036,.119,.066)
scWhite=shade('学生中心 · 乳白侧沿',(.767,.747,.723),.452,.082,.146,.054)
scZZ=7.588
scRoof=modular('学生中心 · 铺设防水保护层',(.356,.342,.329),(.169,.155,.149),1.494,2.873,.0075,0,.131,False,rough=.824)
scTherm=shade('学生中心 · 天窗氟碳型材',(.065,.07,.083),.289,.577,.179,.022)
scPortal=Face(-60.815,scNorth,pi)
report['student_structure']={'span_m':[105.24,74.64],'roofs_m':[7.6,15.75,19.75,27.0],'skylight':[4,4],'entry':list(scPortal.at(0,.243,scNZ))}
def scRack(f,l,r,z,h,n,mt=scSun,d=.812,skip=(),last=True):
 # A single uninterrupted rib is modelled at each jamb, with a recessed slim secondary return.
 for i in range(n+1 if last else n):
  u=l+i*(r-l)/n;w=.441 if i not in (0,n)else .487
  base=z if i not in skip else z+4.481
  f(u,-d*.48,base,w,d+.059,h+z-base-.086,mt)
  for side in [-1,1]:f(u+side*(w*.5-.066),-d*.42,base+.014,.173,d+.128,h+z-base-.111,mt)
  if i not in skip:f(u,-d*.487,z-.017,w+.043,d+.11,.212,bkSand)
  f(u,-d*.43,h+z-.138,w+.178,d+.218,.089,scChar)
 f((l+r)/2,-d*.405,h+z-.613,r-l+.471,d+.168,.499,mt)
 f((l+r)/2,-d*.408,h+z-.142,r-l+.632,d+.326,.142,scChar)
def scVisor(f,u,W,z,d=2.866):
 f(u,-d/2+.112,z,W,d+.254,.446,scChar)
 f(u,-d*.518,z-.062,W-.034,d-.109,.069,scB)
 for i in range(ceil(W/1.112)):
  f(u-W/2+(i+.5)*W/ceil(W/1.112),-d+.002,z,W/ceil(W/1.112)-.006,.074,.479,scGray)
 for j in range(round(W/1.927)):
  x=u-W/2+(j+.5)*W/round(W/1.927)
  ceiling_disc(f,x,-1.477,z-.072,.117)
 f(u,-d,z+.484,W+.051,.124,.041,scChar)
def scWindow(f,u,v,z,w,h,ct=2,view=False,capmt=scChar):
 # Reveal depth measured inside an actual opening. Only blind rooms have a shadow box.
 bkStripWindow(f,u,v,z,w,h,ct,scT if not view else bkGlass,not view,min(.71,h*.23),scBlue,False)
 f(u,v-.116,z-.086,w+.179,.514,.087,capmt)
 f(u,v-.362,z-.049,w+.191,.053,.054,scBlue)
 for t in [-1,1]:
  f(u+t*(w+.055)/2,v-.093,z-.043,.066,.373,h+.064,scMasonry)
  if not view:f(u+.5*w*t,v+.449,z,.081,.754,h,scNeutral)
def scDoorway(f,u,w,z,h,trim,over=3.139):
 for i in (-1,1):
  c=u+(w+trim)*.25*i
  W=(w-trim)*.5
  if trim>.92:
   for k in [-1,1]:entry(f,c+k*.249*W,.231,z,W*.5,h,scBlue,bkGlass,2.583)
  else:entry(f,c,.231,z,W,h,scBlue,bkGlass,2.583)
  f(c,.144,z+h,W,.12,over,scChar)
  for j in range(3):f(c+(j-1)*W*.328,.071,z+h+.01,W*.328-.007,.034,over-.028,scBlue)
  for j in range(4):f(c+(j-1.5)*W*.2386,.168,z+1.12,W*.239,.009,.066,scBlue)
  f(c,.0,z-.036,W+.116,.68,.038,bkSand)
 f(u,-.303,z,trim,.931,h+over,scSun)
 physical_skin(f,u-trim*.5,u+trim*.5,z+.143,z+h+over,-.771)
 f(u,-.309,z,trim+.071,.984,.159,bkSand)
 f(u,-.783,z,trim+.023,.057,.111,scChar)
def scBayNorth(f,holes):
 scRack(f,.226,W203-.226,.096,15.659,14,skip=(6,7,8))
 for j in range(14):
  u=w203*(j+.5);W=w203*.693
  if j not in (6,7):
   holes.append((u-W/2,u+W/2,.473,4.301))
   scWindow(f,u,.14,.473,W,3.828,2,True)
  h0=2.919
  holes.append((u-.5*W,u+.5*W,11.129,11.129+h0))
  scWindow(f,u,.156,11.129,W,h0,2)
  for z0 in [4.51,9.759]:
   f(u,-.026,z0,w203,.143,.157,scMasonry)
 c=W203*.5;w=w203*2-.305
 holes.append((c-.5*w,c+.5*w,.224,4.461))
 scDoorway(f,c,w,scNZ,3.174,.964,1.074)
 for t in [-1,1]:
  f(c+t*(.5*w+.157),-.457,.087,.329,1.267,4.613,scSun)
 scVisor(f,c,w+.922,4.476,2.685)
 f(c,-1.979,.068,w+1.432,4.738,.151,scPale)
 f(c,-4.373,.046,w+1.496,.362,.121,scPale)
 for sx,sy,n in [(-.329,.902,'知'),(.334,.902,'行'),(-.329,.336,'社'),(.334,.336,'区')]:
  f.label(n,c+sx,-.883,scNZ+sy,.687,scWhite,.067,'学生中心 · 知行社区')
 # The northeast and northwest returns line up with the separate one-storey grid.
 f(0,-.157,.091,.327,1.267,15.596,scMasonry)
 f(W203,-.137,.089,.361,1.277,15.616,scMasonry)
def scRecesses(f,n,L,h,levels,entry_index=None,aspect=.635):
 cuts=[]
 for i in range(n):
  c=(i+.5)*L/n;W=min(L/n*aspect,L/n-.78)
  for k in range(levels):
   z=h*k/levels+.876
   H=h/levels-1.676
   if k==0 and entry_index is not None and i in (entry_index,entry_index+1):continue
   cuts.append((c-W/2,c+W/2,z,z+H))
   scWindow(f,c,.184,z,W,H,2 if W>1.5 else 1)
 if entry_index is not None:
  c=(entry_index+1)*L/n;W=2*L/n-.491
  cuts.append((c-W/2,c+W/2,scNZ,4.232))
  scDoorway(f,c,W,scNZ,3.183,.71,.826)
  scVisor(f,c,W+.871,4.23)
  f(c,2.951,.181,W+1.731,.45,4.606,scBlack)
  for j in [-1,1]:f(c+j*(W/2+.319),1.498,scNZ,.681,3.852,4.222,scSun)
  f(c,.612,.062,W+.898,7.334,.164,scPale)
 trimmed_wall(f,0,L,.067,h-.153,cuts,scMasonry,.437)
 for j in range(1,levels):
  f(L/2,-.018,j*h/levels-.198,L,.089,.216,scSun)
def scCant(f,u,z,w,H,d,side=1):
 # Outward splayed panes with vertical and horizontal returned glass, triangular zinc flashings.
 a=u-side*w*.5;b=u+side*w*.5
 for z0 in (z-.074,z+H):
  f.plate([(a,.023),(b,-d),(b,.064)],z0,.078,scChar)
 L=hypot(d,w)
 g=f.off(u,-.5*d,-side*atan2(d,w))
 bkStripWindow(g,0,.012,z,L,H,1,scT,False,0.,scChar,False)
 q=f.off(b,-d*.5,side*pi*.5)
 bkStripWindow(q,0,.026,z,d,H,1,scT,False,0.,scChar,False)
 f(u,.394,z,w+.059,.139,H,scTint)
 f(u,.038,z-.013,w-.045,.094,.169,scGray)
 for t in (-1,1):f(u+t*w*.5,.186,z,.06,.48,H,scNeutral)
 for j in range(1,ceil(H/2.481)):
  g(0,.0,z+H*j/ceil(H/2.481),L,.116,.053,iron)
  q(0,.017,z+H*j/ceil(H/2.481),d,.113,.057,iron)

def scSouthWing():
 # High 5F wing along the southern road, with an extruded, angular glazed stair.
 S=scSouth;T=scDeckEnd;L=scRight-scLeft;D=T-S
 f=Face(scLeft,S)
 scRack(f,.234,L-.234,.092,26.908,32,skip=(4,5,6,26,27,28))
 cuts=[]
 for j in range(32):
  c=(j+.5)*L/32
  for k in range(5):
   if k==0 and j in (4,5,26,27):continue
   w=2.115;z=.801+5.213*k;h=3.71
   cuts.append((c-w/2,c+w/2,z,z+h))
   scWindow(f,c,.129,z,w,h,1 if j%7 else 2,False)
 for i in (5,27):
  c=i*L/32;w=2*L/32-.357
  cuts.append((c-w/2,c+w/2,scNZ,4.673))
  scDoorway(f,c,w,scNZ,3.382,.583,1.067)
  scVisor(f,c,w+.273,4.675,2.435)
  f(c,4.527,.198,w+.65,.292,4.917,scNeutral)
  f(c,.936,.071,w+.811,7.967,.153,scPale)
 trimmed_wall(f,0,L,.037,26.864,cuts,scMasonry,.481)
 g=Face(scRight,T,pi)
 scRecesses(g,32,L,26.779,5,None,.477)
 g(54.071,.023,6.393,6.215,.658,1.951,scSun)
 f=Face(scLeft,T,-pi*.5);cuts=[]
 for x,jobs in [(6.849,[(4.832,2.47),(10.118,2.463),(15.375,2.514),(20.869,2.687)]),(10.843,[(5.056,7.966),(13.911,2.439),(17.467,6.051)]),(13.103,[(1.625,7.376),(10.386,3.648),(15.091,8.546)])]:
  for z,h in jobs:
   w=1.447 if x<8. else 1.39
   scCant(f,x,z,w,h,.816,1);cuts.append((x-.5*w,x+.5*w,z,z+h))
 for u in [2.561,5.443]:
  w=1.22
  cuts.append((u-.61,u+.61,.909,3.58))
  scWindow(f,u,.227,.909,w,2.671,1)
 cuts.append((7.913,9.378,scNZ,3.244))
 entry(f,8.646,.272,scNZ,1.464,3.021,iron,smoke,2.314)
 scVisor(f,8.642,2.695,3.253,1.48)
 trimmed_wall(f,0,D,.028,26.971,cuts,scSun,.427)
 for a,b in [(0,7.913),(9.378,D)]:strip(f,a,b,.034,.025,.247,.347,bkSand)
 for k in range(1,5):f(D*.5,-.009,5.22*k,D,.024,.232,scMasonry)
 g=Face(scRight,S,pi*.5)
 scRecesses(g,6,D,26.968,5,2)
 for z in [.218,5.104,10.317,15.53,20.743,27.001]:
  bkSlab(scLeft+.054,scRight-.048,S+.053,T-.042,z-.192,.192,scRoof if z>25 else cement)
 # Survey shows an open parapet on the south, returns on the short walls and three service housings.
 for i in range(33):
  if not i%5:continue
  p=Face(scLeft+L*i/32,S+.308)
  p(0,0,26.979,.281,.413,.872,scSun)
 box((scLeft+scRight)/2,S+.311,27.812,L,.433,.11,scChar)
 for i in range(0,33,5):box(scLeft+L*i/32,S+.306,26.902,.309,.415,.914,scMasonry)
 for fr,W in [(Face(scRight,T,pi),L),(f,D),(g,D)]:
  bkParapet(fr,0,W,27.001,.377,.213,scMasonry)
 for x,y,w,d in [(-98.413,-271.923,6.291,4.712),(-48.147,-258.73,6.24,3.089),(-6.125,-272.073,6.214,4.197)]:
  box(x,y,26.996,w,d,1.843,scMasonry)
  box(x,y,28.836,w+.128,d+.15,.136,bkDrip)
  box(x,y,28.971,w-.237,d-.233,.028,scRoof)
  k=Face(x,y+d*.5,pi)
  louver(k,1.412,-.03,27.47,1.357,.786)
  security_door(k,-.641,-.039,27.058,1.357,1.735,scChar,False)
 for j in range(4):
  x=-26.813-j*3.016;y=-267.18
  tube(x,y,26.996,1.196,.118,bkSand,32)
  tube(x,y,27.112,1.108,2.505,scGray,48)
  for dz in [27.183,27.756,28.576,29.474]:tube(x,y,dz,1.123,.034,steelSheet,40)
  tube(x,y,29.549,1.136,.186,scGray,48,.152)
  tube(x,y,29.726,.192,.101,bkDrip,32)
  box(x,y-1.234,27.172,.273,.96,.193,scTherm)
  for k0 in [-1,1]:box(x+k0*.793,y-1.73,26.989,.176,.422,.224,gran)
 box(-31.344,-268.944,27.173,11.176,.288,.285,scTherm)
 flush('学生中心 · 长楼红砖深肋、楼梯挑窗与四座罐体')
scSouthWing()
def scEastWing():
 # Reconstruct the staggered river-side openings seen from the footbridge.
 x=scRight;t=scNorth;b=t-49.25;L=t-b
 f=Face(x,b,pi/2)
 cuts=[]
 for i,u in enumerate([2.314,5.687,9.148,12.59,16.14,19.566,23.019,26.501,30.542,34.928,38.41,41.762,45.221]):
  for j in range(3):
   if i in (1,4,6,9)and j in (0,2):continue
   if i in (5,8,10) and j==1:continue
   a=u+(1 if i in (6,8)and j==1 else (-.561 if i%4==1 else 0.))
   z=6.63+j*4.094;w=2.638 if i in (0,3,7)else 1.24;h=2.131
   cuts.append((a-w*.5,a+w*.5,z,z+h))
   scWindow(f,a,.214,z,w,h,1 if w<1.33 else 2)
  w=2.117 if i in (3,4,6,8,9,10)else 1.284
  cuts.append((u-.5*w,u+.5*w,.652,4.745))
  scWindow(f,u,.193,.652,w,4.093,round(w/1.025))
 for j in range(3):
  for i in range(19):
   for r in range(12):
    f(46.832+r*.147,-.044,.033+5.816+j*4.022+i*.207,.102,.084,.126,scMasonry)
 trimmed_wall(f,0,L,.037,19.653,cuts,scMasonry,.548)
 for j in range(1,4):f(L*.5,-.013,1.638+j*4.089,L+.042,.036,.235,scSun)
 f(L*.5,-.044,.048,L,.159,.173,bkSand)
 g=Face(scRight,t,pi);W=scRight-scEast
 scRack(g,.244,W-.244,.09,19.666,12,skip=(5,6,7))
 scRecesses(g,12,W,19.556,4,5,.619)
 for j in (5,6):
  u=(j+.5)*W/12
  g(u,1.713,.243,2.037,.097,4.113,scTint)
 for sx in [0.,W]:g(sx,-.412,.196,.324,.952,19.44,scMasonry)
 # The gallery edge and an exposed brick strip above the lower courtyard roof.
 x=scEast
 h=Face(x,t,-pi/2)
 h(L*.5,.204,.021,L,.408,19.714,scMasonry)
 for j in range(14):
  u=2.19+j*3.335
  for k in range(5):
   h(u+.172*(k-2),-.003,16.543,.066,.013,.703,bkInfill)
 for k in range(7):
  u=18.21+k*4.772
  h(u,-.014,11.572,2.487,.081,2.578,scBlack)
  bkStripWindow(h,u,-.042,11.621,2.453,2.501,2,bkGlass,False,.539)
 q=Face(x,b)
 scRecesses(q,10,W,19.574,4,None,.49)
 for z in [.222,5.038,19.75]:
  bkSlab(x+.021,scRight-.042,b+.017,t-.049,z-.238,.238,scRoof if z>18 else cement)
 for g2,w in [(g,W),(f,L),(q,W),(h,L)]:
  bkParapet(g2,0,w,19.754,.378,.223,scMasonry)
 for u in [-28.051,-14.038]:
  for k in (0,1):
   bkVent(Face(u,-239.72+k*1.662),19.754,.229)
 for x0 in [scEast+.914,scRight-1.579]:
  box(x0,b-.196,.165,.689,.963,7.293,scSun)
 # Low, open link between the hall, stair and south block.
 box(-16.808,-253.52,7.074,38.772,4.684,.529,scRoof)
 box(.31,-265.322,7.083,5.247,22.641,.514,scRoof)
 for j in range(5):box(2.535,-254.388-5.351*j,.126,.589,.669,6.996,scSun)
 for j in range(8):
  box(-3.121-j*4.602,-255.282,.141,.514,.571,6.995,scSun)
 bkSlab(-36.48,2.985,-276.57,-251.176,.038,.168,scPale)
 flush('学生中心 · 河边错窗、浅廊、东北门厅')
scEastWing()

def scRoofDeck():
 ll=scLeft;rr=scEast;S=scDeckEnd;N=scNorth;L=N-S
 L0=-38.99;W=rr-ll
 # Permit outline. The deck wraps around 203 and meets the rear of the north wing.
 deckPlan=[(ll,S),(L0,S),(L0,-227.93),(-44.24,-227.93),(-44.24,-218.73),(-85.52,-218.73),(-85.52,N),(ll,N)]
 capPlan=[(-85.52,-218.73),(-44.24,-218.73),(-44.24,-227.93),(-38.99,-227.93),(-38.99,S),(rr,S),(rr,N),(-85.52,N)]
 poly(capPlan,15.522,scRoof,.229)
 for idx,g,W0 in edgeframes(capPlan):
  if idx==6:continue
  if idx in (0,2,7):
   for k in (0,1,2):
    z=1.076+H203*k;n=round(W0/3.629)
    for i in range(n):
     u=(i-.5*(n-1))*W0/n
     g(u,-.023,z,1.657,.078,3.108,scBlack)
     bkStripWindow(g,u,-.062,z+.016,1.62,3.051,2,scT,False,.77)
  bkParapet(g,-W0*.5,W0*.5,15.751,.352,.194,scMasonry)
 for x0 in [-82.05,-50.902]:
  bkVent(Face(x0,-214.553),15.754,.177)
 bx=-52.922;by=-235.617
 # Preserve a single aperture centred below the four by four rooflight.
 for l,r,b,t in [(ll,L0,S,by-4.151),(ll,bx-4.154,by-4.151,by+4.151),(bx+4.154,L0,by-4.151,by+4.151),(ll,L0,by+4.151,-227.93),(ll,-44.24,-227.93,-218.73),(ll,-85.52,-218.73,N)]:
  bkSlab(l,r,b,t,7.163,scZZ-7.163,scPale)
 f=Face(bx,by);h=scZZ
 slab_edges(f,0,0,h-.029,8.677,8.675,bkSand,.341)
 slab_edges(f,0,0,h+.301,8.714,8.714,scTherm,.132)
 for i in range(-2,3):
  for g in [f,f.off(0,0,pi/2)]:
   g(2.113*i,0,h+.387,.112,8.641,.159,scTherm)
   g(2.113*i,0,h+.543,.082,8.619,.022,steelTurn)
   for k in range(8):g(2.113*i,.991*(k-3.5),h+.567,.033,.027,.011,scTherm)
 for i in [-1.5,-.5,.5,1.5]:
  for k in [-1.5,-.5,.5,1.5]:
   q=f.off(2.113*i,2.113*k);B.add([q.at(x0,y0,h+.529)for x0,y0 in rect(0,0,2.107,2.107)],[(0,1,2,3)],clear)
 for i,g,W0 in edgeframes(rect(bx,by,8.33,8.33)):
  g(0,.022,7.144,W0,.096,.885,scWhite)
  g(0,-.054,7.991,W0,.157,.1,scTherm)
 # Brick plinth and the freestanding grey rooftop frame. Narrow west windows and tall north recesses.
 w=16.72;g=Face(-85.52,N,pi);q=Face(ll,N,-pi/2)
 cuts=[]
 for i in range(6):
  u=w*(i+.5)/6
  if i<2:
   louver(g,u,-.127,.682,1.518,5.301,scChar,48)
  else:
   cuts.append((u-.717,u+.717,.661,5.681))
   scWindow(g,u,.196,.661,1.434,5.02,1,True)
 scRack(g,.199,w-.199,.083,7.47,6)
 trimmed_wall(g,0,w,.028,7.313,cuts,scMasonry,.418)
 cuts=[]
 for i in range(18):
  a=L*(i+.5)/18;w0=1.068
  if i in (3,14):
   cuts.append((a-.817,a+.817,.193,3.171))
   entry(q,a,.274,.208,1.636,2.97,scBlue,smoke,2.518)
   scVisor(q,a,2.223,3.226,1.24)
  elif i%6==2:
   louver(q,a,-.019,1.175,1.327,3.013,scChar,27)
  else:
   cuts.append((a-w0*.5,a+w0*.5,.971,5.426))
   scWindow(q,a,.179,.971,w0,4.455,1,True)
 trimmed_wall(q,0,L,.03,7.312,cuts,scSun,.416)
 q(L*.5,.036,.026,L,.221,.277,bkSand)
 for front,span,n,s0 in [(g,16.72,5,0.),(q,L,15,4.69)]:
  for d0 in [.159,4.456]:
   for zz,th in [(h,.24),(h+1.206,.303),(h+2.737,.431)]:
    front(span/2,d0,zz,span+.083,.307,th,scChar)
   for i in range(n+1):
    u=.166+(span-.332)*i/n
    front(u,d0,h,.294,.313,3.106,scChar)
   front(span/2,d0,h+3.147,span+.157,.344,.062,bkDrip)
  for j in range(n*3):
   a=(j+.5)*span/(n*3)
   if a<s0:continue
   front(a,2.336,h+2.872,.171,4.34,.261,scChar)
  for i in [1,2]:
   front(span/2,.12,h+i*.415,span,.033,.022,scTherm)
 # Clipped lawns follow the three diagonals on the planner's bird's-eye view.
 for ring in [[(-94.69,-217.799),(-86.782,-225.831),(-85.78,-250.713),(-94.618,-250.71)],[(-84.387,-220.939),(-77.354,-220.939),(-70.749,-239.402),(-85.335,-224.825)],[(-85.431,-226.879),(-76.101,-236.646),(-85.214,-248.547)],[(-84.45,-250.616),(-75.613,-237.278),(-69.231,-250.576)],[(-74.401,-236.903),(-66.419,-229.052),(-66.366,-246.832)]]:
  poly(ring,h-.017,green,.166)
  path(ring+[ring[0]],h,.119,.171,bkSand,.061)
 for j in range(3):
  v=-227.419-8.091*j
  bench(Face(-61.873,v,pi/2),h,3.418)
  for k in [-1,1]:
   x=-61.768;y=v+k*2.825
   lathe(Face(x,y),0,0,h,[(.683,0),(.852,.301),(.886,.614),(.761,.721),(.433,.741)],scWhite,32)
   tube(x,y,h+.739,.423,.041,earth,24)
   plant(x,y,U(.852,1.142),h+.78,.79,3)
 for u in [-50.756,-75.229]:
  g=Face(u,-255.639,pi)
  g(0,.0,h,4.017,.073,3.132,scBlack)
  entry(g,0,-.049,h,3.917,3.046,scBlue,bkGlass)
  bkPortico(g,h+.075,4.06,.361,1,h)
 flush('学生中心 · 楼顶开放平台、交错草地和 4×4 天窗')
 report['student_structure']['rooflight']=[bx,by,h]
scRoofDeck()
def scForecourt():
 region(-106.,5.8,-277.24,-185.087)
 region(-3.,19.62,-228.,-185.07)
 # The two façades open onto the same paved forecourt. Plant locations and bike quantities are indicative.
 x0=scLeft-1.408
 bkSlab(x0,.32,-201.942,-194.922,.057,.102,scPale)
 for u,n in [(-77.071,9),(-43.611,8),(-27.841,6),(-9.249,6)]:
  p=Face(u,-199.027,pi)
  rack(p,n,.16,.771)
  rowbikes(p,n,.166,.771,.78)
 for x0 in [-100.127,-97.71,-90.417,-47.382,-30.424,-10.333]:
  f=Face(x0,-200.101)
  f(0,0,.157,1.541,.948,.156,bkSand)
  f(0,0,.307,1.476,.901,.028,earth)
  plant(x0,-200.101,U(.775,1.056),.331,.997,3)
 for i in (0,1):
  g=Face(-86.693-1.464*i,-200.073,pi)
  g(0,.07,.155,1.415,.892,.162,bkSand)
  g(0,.0,.317,1.273,.824,1.421,scWhite)
  louver(g,0,-.423,.51,1.15,.901,scGray,24)
  g(0,.0,1.738,1.334,.878,.039,scGray)
 for x in (-99.377,-89.523,-77.215,-69.315,-51.927,-45.012,-30.912,-8.608):
  f=Face(x,-198.021)
  grate(f,0,0,.16,.174,1.164)
 flush('学生中心 · 入口广场与落地格栅')
scForecourt()
