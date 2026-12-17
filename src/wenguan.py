"""Two recessed entrances replace the first storey of the old opaque curtain-wall backing.
The courtyard, upper rainscreen and roof equipment are kept intact."""
col('49  文管学馆  |  A 座南口与 B 座主厅')
wgWall=shade('文管 · 氟碳深灰铝单板',(.146,.156,.167),.438,.272,.112,.124,.00024)
wgSoff=shade('文管 · 檐底铝板',(.246,.238,.226),.482,.236,.119,.519,.00023)
wgTile=modular('文管 · 入口台阶',(.43,.412,.382),(.09,.088,.081),1.13,.61,.0035,.0,.094,False,rough=.574,relief=.0011)
wgField=modular('文管 · 井字地砖',(.369,.351,.327),(.164,.141,.133),.798,.798,.0026,0,.064,False,rough=.31,relief=.00076)
wgPorch=modular('文管 · 横砌透水红砖',(.25,.083,.038),(.081,.046,.032),.276,.137,.004,.5,.222,False,rough=.746,relief=.0025)
wgGran=shade('文管 · 哑面花岗岩',(.492,.473,.439),.522,noise=.354,scale=.034,bump=.00096)
wgBronze=plaque_alloy('文管学馆 · 暖灰香槟拉丝',(.686,.611,.503),.323,.527,.058)
wgYellow=shade('文管 · 果皮箱黄盖',(.763,.483,.006),.339,.108)
wgGlass=pane('文管 · 门扇中空玻璃',(.866,.917,.944),.11,.051,1.11)
wgStripe=shade('文管 · 雾面蓝灰防撞带',(.064,.158,.167),.371,.118,.181,.073)
wgLintel=make('文管 · 筒灯芯',(.983,.896,.748),.383,emit=4.027)
wgWest=D['west']['edges'][0];wgEast=D['east']['edges'][0]
def wgFrame(a,b,index,n):
 x,y=a;dx=b[0]-x;dy=b[1]-y
 return Face(x+dx*index/n,y+dy*index/n,atan2(dy,dx))
wgA=wgFrame(wgEast[0],wgEast[1],4.5,26)
wgB=wgFrame(wgWest[1],wgWest[2],21,36)
wgRear=Face(-137.9162,77.0727,-pi/2)
report['wenguan']={}
def wgClear(name,f,r):
 ob=bpy.data.objects[name]
 def u(x,y):return (x-f.x)*f.c+(y-f.y)*f.t
 # Only shorten first-storey tall backing solids. Keep every brick and mullion above the sign.
 n=0
 for v in ob.data.vertices:
  x,y,z=v.co
  if abs(u(x,y))>r+.189 or z>.182:continue
  d=-(x-f.x)*f.t+(y-f.y)*f.c
  if (d>1.01 and .102<z<.166) or (f is wgRear and abs(z-.149)<.001 and abs(d)<.341):v.co.z=3.826;n+=1
 ob.data.update()
 def keep(x,y,z,w,d,h):
  if abs(u(x,y))>r+.011:return True
  if z-h*.5>3.693 or z+h*.5>4.63:return True
  return False
 k=filter_parts(ob,keep)
 report['wenguan'][name]=[n,k,round(f.x,4),round(f.y,4)]
wgClear('东院 · 南侧回折',wgA,5.677)
wgClear('西院 · 东面砖肋与转角',wgB,7.916)
wgClear('西院 · 内庭窗带 05',wgRear,7.227)
# Retire only the two shallow slab canopies at these exact apertures. The old south entrance remains.
report['replaced']['文管原小雨棚']=filter_parts('文管 · 下沉入口及外檐',lambda x,y,z,w,d,h:y<54)
# A direct path is needed through the south court planting band at the auxiliary entrance.
region(-163.61,-155.404,36.85,42.104)
region(-119.851,-110.575,71.991,84.95)
region(-102.15,-99.86,92.71,94.83)
report['replaced']['文管 A 座阶前树池']=filter_parts('文管 · 分色铺地、两院及树池',lambda x,y,z,w,d,h:not(abs(x+100.934)<1.04 and abs(y-93.748)<1.04 and max(w,d)<2.01))
report['replaced']['文管入口处原长凳']=filter_parts('文管 · 分色铺地、两院及树池',lambda x,y,z,w,d,h:not(-117.45<x<-110.927 and 73.353<y<84.351 and .256<z<1.012 and max(w,d)<3.3))
def wgPanels(f,l,r,base,top,rows=1,mt=wgWall,wd=1.17):
 n=max(1,round((r-l)/wd));step=(r-l)/n
 f(.5*(l+r),.133,base,r-l,.197,top-base,iron)
 for j in range(n):
  for k in range(rows):
   h=(top-base)/rows
   f(l+(j+.5)*step,.006,base+h*k+.004,step-.007,.063,h-.008,mt)
def wgSteps(f,z,w,d,t=4,low=.216):
 for j in range(t):
  h=low+(j+1)*(z-low)/t
  y=-d-(t-1-j)*.347
  if j==t-1:f(0,(y+1.004)/2,.103,w,1.004-y,h-.104,wgTile)
  else:f(0,y+.169,.064,w,.349,h-.068,gran)
  n=max(4,round(w/1.182))
  for i in range(n):
   x=((i+.5)/n-.5)*w
   f(x,y+.168,h-.079,w/n-.004,.35,.081,wgGran)
   for k in range(4):f(x,y+.047+k*.012,h+.002,w/n-.031,.0031,.0019,dkgran)
 for sg in (-1,1):
  f(sg*(w/2+.613),-d*.502,.149,1.192,d+1.742,z-.162,wgGran)
  f(sg*(w/2+.613),-d*.502,z-.021,1.205,d+1.75,.025,wgTile)
def wgMetalSign(f,z,ct):
 # Flush anodised plaque with a narrow folded return, concealed standoffs and surface-printed lettering.
 w=2.219;h=.869
 plate_trim(f,0,-.105,z,w,h,wgBronze,steelTurn,-.025,.036,rad=.0061)
 plate_art(f,4,-.757,-.106,z,.00201,jText,.0019,'工商管理学院 · 校徽')
 plate_label(f,'工商管理学院',.283,-.107,z+.123,1.412,.201,jText,.0017,'工商管理学院 · 主牌')
 plate_label(f,'School of Business Administration',.281,-.107,z-.143,1.431,.085,jText,.0016,'工商管理学院 · 英文')
 if ct:
  for a in [-1,1]:
   for b in [-1,1]:plate_bolt(f,a*(w/2-.052),-.11,z+b*(h/2-.046),.013,steelTurn)
def wgDoors(f,w,z,h,short=False):
 n=4
 g=w/n
 f(0,0,z-.019,w+.088,.221,.049,wgGran)
 for m in (-1,1):f(m*(w/2+.005),.027,z,.107,.188,h,iron)
 for j in range(n):
  x=(j-1.5)*g
  f.sheet(x,.015,z+.102,g-.084,h-.178,clear if short else wgGlass)
  for sign in (-1,1):
   f(x+sign*(g/2-.026),-.002,z+.024,.051,.104,h-.024,iron)
   f(x+sign*(g/2-.056),-.029,z+.137,.012,.031,h-.227,black)
  f(x,-.002,z+.025,g-.046,.122,.126,iron)
  f(x,-.002,z+h-.093,g-.031,.136,.093,iron)
  f(x,-.043,z+1.006,g-.104,.011,.101,wgStripe)
  f(x,-.043,z+1.121,g-.104,.011,.019,wgStripe)
  ux=x+(g*.5-.142)*(1 if j%2==0 else -1)
  for sign in (-1,1):
   for h0 in (.719,1.551):f.pipe((ux,sign*.024,z+h0),(ux,sign*.115,z+h0),.014,steelTurn,13)
   tube(*f.xy(ux,sign*.117),z+.623,.017,.995,steelTurn,16)
  f(x+g*.27,.077,z+h-.139,.252,.072,.071,satin)
def wgRep(f,z):
 # Wall under the eaves and joint between wrapped soffit panels.
 f(0,-.249,3.762,12.125,5.952,.139,iron)
 for k in range(10):
  for j in range(6):f((k-4.5)*1.21,-2.742+j*.987,3.748,1.205,.981,.027,wgSoff)
 for q in [-1,1]:
  f(q*6.043,-.233,3.727,.083,5.942,.347,wgWall)
  f(q*5.963,-.237,.138,.266,5.766,3.639,wgWall)
 f(0,-3.171,3.754,12.131,.169,.294,wgWall)
 f(0,-3.266,4.025,12.142,.042,.044,steelTurn)
 f(0,-3.202,4.071,12.247,.131,.046,gran)
 for k in range(6):
  x=(k-2.5)*1.765
  tube(*f.xy(x,-1.437),3.731,.088,.026,iron,28)
  tube(*f.xy(x,-1.437),3.729,.062,.013,wgLintel,24)
 for t in [-1,1]:
  fit_lamp('文管 · 门廊筒灯',f,t*2.723,-1.671,3.613,74,1.874,1.091,(1.,.892,.761))
def wgTrash(f,z):
 soft_rect(f,0,0,z,.351,.334,.505,.039,.013,iron)
 soft_rect(f,.0,.011,z+.486,.373,.372,.028,.051,.013,wgYellow)
 f(0,-.164,z+.037,.134,.048,.034,wgYellow)
 f.label('其他垃圾',0,-.168,z+.251,.037,pvc,.0007,'文管 · 分类箱')
 for k in [-1,1]:f(k*.11,.171,z+.491,.031,.029,.03,black)
def wgLobbyA(f):
 z=.734;w=3.362
 f(0,-4.84,.089,14.692,6.129,.128,wgPorch)
 wgSteps(f,z,7.051,2.357,4)
 wgRep(f,z)
 g=f.off(0,.816)
 for q in (-1,1):
  a,b=sorted((q*1.723,q*5.878))
  wgPanels(g,a,b,z,3.746,2,wd=1.111)
  h=g.off(q*2.731,0,-q*pi/2)
  wgPanels(h,*sorted((q*.007,q*3.834)),z,3.746,1,wd=.983)
  h(0,.173,z,.364,.28,3.725-z,wgWall)
  g(q*2.731,-2.476,.111,.138,2.735,z-.111,dkgran)
  g(q*4.225,-1.92,.102,3.167,3.864,z-.102,wgTile)
  g(q*4.225,-1.92,z-.055,3.173,3.864,.057,wgGran)
 wgPanels(g,-1.721,1.721,3.032,3.778,1,wd=.883)
 wgDoors(g,w,z,2.308)
 plate_art(g,4,-1.598,-.087,3.399,.00225,steelSheet,.061,'马克思主义学院 · 校徽')
 for j,t in enumerate('马克思主义学院'):
  plate_label(g,t,-.957+j*.427,-.099,3.386,.302,.314,steelSheet,.055,'马克思主义学院 · 不锈钢字')
 # A shallow continuous wall washer set just behind the canopy lip.
 g(0,-1.112,3.717,4.184,.118,.038,wgWall)
 g(0,-1.119,3.706,4.073,.082,.021,wgLintel)
 la=fit_lamp('文管 · 门楣洗墙灯',g,0,-1.115,3.666,67,3.927,.133,(1.,.97,.907))
 la.rotation_euler=(Vector(g.at(0,0,3.18))-la.location).to_track_quat('-Z','Y').to_euler()
 h=g.off(2.739,-1.355,-pi*.5)
 plate_trim(h,0,-.057,2.692,.673,.448,brassSheet,brassTurn,.022,.026,lip=.008)
 wgTrash(g.off(2.367,-.453),z)
 f(0,4.623,z-.135,10.25,8.052,.138,wgField)
 f(0,4.842,3.577,10.25,7.644,.136,warmW)
 for q in [-1,1]:f(q*5.017,4.644,z,.242,8.433,2.966,warmW)
 h=f.off(0,8.266)
 wgDoors(h,3.433,z,2.511,True)
 for q in (-1,1):wgPanels(h,*sorted((q*1.734,q*5.812)),z,3.656,1,warmW)
 h(0,.073,z+2.517,3.567,.121,.488,warmW)
 for j in range(3):
  u=(j-1)*2.721
  fit_lamp('文管 · A座门厅',f,u,3.418,3.431,91,1.092,1.406,(1.,.977,.927))
  for k in range(3):ceiling_disc(f,u,1.904+k*2.343,3.575,.077)
 flush('文管学馆 · A座门厅、面板和玻璃门',.00147)
wgLobbyA(wgA)

def wgBEntrance(f,z):
 f(.2,-5.126,.105,15.943,5.998,.131,wgPorch)
 # Pale stone strips turn through the red frontage as visible in the outdoor graduation portrait.
 for x in [-4.881,4.875]:
  for j in (-1,1):f(x+j*.047,-5.14,.236,.073,5.933,.012,gran)
 g=f.off(-1.759,.897)
 wgRep(f,z)
 wgSteps(f,z,9.413,2.354,4,.235)
 f(0,-5.623,.168,7.81,4.132,.074,wgGran)
 # Wrap a graphite-coloured wall panel around the left jamb. The plaque and door are separate elements.
 h=f.off(0,.654)
 wgPanels(h,-5.965,-.716,z,3.762,2)
 wgPanels(h,3.561,5.96,z,3.77,2)
 for sg in (-1,1):
  for i in range(2):
   u=(6.494+i*.968)*sg
   h(u,.44,.128,1.031,.203,3.781,wgWall)
   glazed(h,u,.136,.163,.988,3.641,smoke,iron,.645,1.299)
 wgDoors(h.off(1.42,0),4.241,z,2.466)
 glazed(h,1.42,.011,z+2.461,4.236,3.781-z-2.461,wgGlass,iron,1.081,.126)
 wgMetalSign(h.off(-3.439,0),z+1.774,False)
 # Small ceiling-mounted housing above the wall panel.
 b=f.off(-2.984,-.584)
 tube(b.x,b.y,3.571,.102,.169,white,19)
 tube(b.x,b.y,3.488,.081,.115,white,18,.102)
 tube(b.x,b.y,3.432,.069,.063,black,21,.08)
 f(.003,.326,.104,11.699,1.057,z-.106,wgTile)
 f(1.388,-.893,z+.003,4.471,1.458,.016,zinc)
 for j in range(87):f(1.386,-1.586+j*.016,z+.019,4.464,.007,.0031,black)
 flush('文管学馆 · B座入口门廊与银灰院牌',.0012)
def wgBhall(f,z):
 # The window reveals open to the existing courtyard. A real brick pier carries the cut metal wordmark.
 b=Face(-137.914,77.083,pi/2)
 h=3.852
 b(.05,-8.054,z-.204,14.691,15.842,.206,wgField)
 b(.026,-8.11,h,14.974,16.852,.198,cement)
 for sg in (-1,1):
  u=7.148*sg
  b(u,-8.025,z,.288,16.166,h-z,warmW)
  b(u-sg*.156,-8.032,z,.041,16.12,.124,dkgran)
  for v in (-2.341,-12.135):
   b(u-sg*.142,v,z,.354,.585,h-z,wgGran)
  g=b.off(u-sg*.149,-7.58,-sg*pi/2)
  for j in [-1,0,1]:
   p=g.off(j*1.884,0)
   p(0,-.013,z+.977,1.538,.046,1.166,steelSheet)
   p(0,-.043,z+1.003,1.474,.028,1.106,wgWall)
   for i in range(4):
    p((i-1.5)*.323,-.061,z+1.189,.271,.013,.842,pvc)
    for k in range(9):p((i-1.5)*.323,-.069,z+1.27+k*.069,.207,.006,.007,inkBlue)
 # Unobstructed window on either side. Keep a deep enough reveal to pick up natural light from the court.
 b(0,.029,.079,6.775,.521,h-.079,joint)
 b(0,.308,.086,6.803,.078,z-.076,dkgran)
 physical_skin(b.off(0,.296,pi),-3.391,3.391,z,h+.003,-.006)
 physical_skin(b,-3.391,3.391,z,h+.007,-.262)
 for sg in [-1,1]:
  x=sg*5.296
  b(x,.166,.162,3.882,.37,z+.147,gran)
  b(x,.057,z+.269,3.871,.64,.077,wgGran)
  glazed(b,x,.193,z+.304,3.845,h-z-.289,clear,zinc,1.281,.714)
  b(x,.172,h-.019,3.841,.521,.194,wgGran)
  for u in [-1,0,1]:
   b(x+u*1.212,.0,z+.43,.036,.073,.137,zinc)
  # Low radiators below the windows.
  b(x,-.197,z+.054,3.029,.257,.267,iron)
  for i in range(57):b(x+(i-28)*.051,-.301,z+.077,.039,.116,.229,pvc)
  for j in [-1,1]:b(x+j*1.388,-.226,z,.142,.197,.084,dkgran)
 ring=b.off(0,-.275)
 roundel(ring,-1.274,.004,z+2.498,.476,wgBronze,120,.027)
 roundel(ring,-1.274,-.021,z+2.498,.434,steelTurn,120,.009)
 plate_art(ring,4,-1.274,-.031,z+2.497,.00339,wgBronze,.037,'B座大厅 · 校徽')
 plate_neu(ring,.599,.002,z+2.629,1.76,wgBronze,.035,'B座大厅 · 手书')
 plate_label(ring,'NORTHEASTERN UNIVERSITY',.629,.003,z+2.18,2.298,.112,wgBronze,.027,'B座大厅 · 校名',plateSerif)
 for j,t in enumerate('工商管理学院'):
  x=(j-2.5)*.815
  plate_label(ring,t,x,.002,z+1.642,.579,.561,wgBronze,.043,'B座大厅 · 立体字')
 plate_label(ring,'School of Business Administration',0,.003,z+1.093,4.507,.206,steelSheet,.028,'B座大厅 · 院名',plateSerif)
 # Ceiling panels, low-glare spots, edge slots and return air.
 for j in range(15):
  for k in range(17):
   x=(j-7)*.941;y=-.273-k*.948
   b(x,y,h-.092,.936,.942,.089,white if (j+k)%4==0 else warmW)
 for i in range(5):
  u=(i-2)*2.916
  for k in range(6):
   v=-1.497-2.587*k
   ceiling_disc(b,u,v,h-.091,.094)
   if k in (0,2,4):
    fit_lamp('文管 · 大厅灯列',b,u,v,3.609,71 if k>0 else 76,1.327,1.062,(1.,.956,.894))
  if i in (1,3):
   for y in (-3.612,-8.831,-13.163):airgrid(b,u,y,h-.094,.743,.313)
 for i in (-1,1):
  pl=b.off(i*6.005,-1.157)
  tube(pl.x,pl.y,z,.289,.514,wgGran,56,.413)
  tube(pl.x,pl.y,z+.474,.426,.051,wgGran,56,.437)
  tube(pl.x,pl.y,z+.525,.384,.006,dkgran,56)
  pot_palm(pl,z+.526,1.847,12,.249)
  for j in (0,1):
   g=b.off(i*5.893,-5.743-j*2.551,-i*pi/2)
   g(0,0,z+.127,2.151,.707,.322,wgSoff)
   for q in [-1,1]:
    soft_rect(g,q*.521,-.021,z+.408,1.016,.717,.123,.079,.049,dkgran)
    for k in [-1,1]:g(q*.828,k*.266,z,.073,.073,.177,iron)
   soft_rect(g,0,.291,z+.447,2.108,.152,.534,.061,.048,wgWall,6,dy=.059)
  bench(b.off(i*5.991,-11.872,-i*pi/2),z,2.151)
 flush('工商管理学院 · 红砖题名墙、采光窗和中厅地砖',.00141)
wgBEntrance(wgB,.728)
wgBhall(wgB,.728)
report['wenguan']['portals']={'A':[wgA.x,wgA.y,.734],'B':[wgB.x,wgB.y,.728],'B_court':[-137.914,77.083,.728]}
report['wenguan']['assumption']='门牌和题名墙来自校方毕业照，朝向、入口选择、厅深及附属家具为按墙体尺寸推定'
