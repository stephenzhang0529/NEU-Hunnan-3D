"""Zhi Xing reception on the first floor, and the second student dining hall under the deck.
Photographs show the long timber baffles, counters, blue booths and the lightwell. Room orientation is inferred.
"""
col('35.3  学生中心  |  二食堂与知行社区入口')
dsOak=timber_finish('二食堂 · 蜂蜜色白蜡木',(.656,.421,.196),(1.643,31.773,17.649),.357,.315)
dsNut=timber_finish('二食堂 · 樱桃木色格栅',(.234,.088,.032),(15.63,1.883,21.69),.362,.277)
dsFloor=varnish(modular('二食堂 · 淡橡木复合地板',(.52,.346,.196),(.141,.089,.043),1.373,.139,.00144,.332,.104,False,rough=.299,relief=.00071),.146,.197)
dsBlue=shade('二食堂 · 靛蓝卡座',(.129,.194,.256),.448,0,.188,.0028,.00031)
dsBlueSeam=shade('二食堂 · 缝线',(.064,.111,.156),.712,0,.367,.003)
dsPad=[shade('二食堂 · 休闲座 %d'%i,c,.57,0,.309,.0038,.00063)for i,c in enumerate([(.153,.116,.083),(.437,.392,.291),(.145,.183,.188),(.581,.487,.331)])]
dsWhite=varnish(shade('二食堂 · 白色圆桌',(.792,.774,.731),.244,.057,.071,.0013),.286,.186)
dsBlack=shade('二食堂 · 砂黑烤漆',(.019,.019,.017),.377,.397,.156,.018)
dsNeutral=shade('二食堂 · 柱面暖灰色',(.291,.288,.27),.53,.158,.081,.092,.00039)
dsHot=make('二食堂 · 发光灯箱',(.996,.925,.868),.32,emit=3.841)
dsCut=make('二食堂 · 菜牌红字',(.529,.016,.008),.386,emit=.409)
dsZ=.223
def dsRibs(f,a,b,l,r,z,spacing=.157):
 num=round((b-a)/spacing)
 f((a+b)*.5,(l+r)*.5,z+.098,b-a,r-l,.152,auShell)
 for i in range(num+1):f(a+i*(b-a)/num,(l+r)/2,z,.047,r-l,.141,dsNut)
 for j in range(ceil((r-l)/1.539)):
  f((a+b)/2,l+(j+.5)*(r-l)/ceil((r-l)/1.539),z+.086,b-a,.05,.041,iron)
def dsStrip(f,x,y,z,length=3.131,light=68.):
 f(x,y,z-.026,.097,length,.126,scWhite)
 f(x,y,z-.031,.074,length-.042,.009,scLit)
 if light:fit_lamp('二食堂 · 嵌入灯带',f,x,y,z-.077,light,.148,length-.118,(1.,.923,.843))
def dsDesk(f):
 # Furnished entry in the first-floor wing. Zhi Xing sign stands between the two glazed doors.
 z=scNZ
 f(0,8.21,z-.04,W203-.529,15.663,.041,scLime)
 f(0,8.238,4.772,W203-.362,16.171,.241,scNeutral)
 f(0,14.785,z,48.688,.246,4.626,scNeutral)
 f(-9.526,7.38,z,.208,14.721,4.593,scNeutral)
 f(9.616,7.42,z,.207,14.793,4.592,scNeutral)
 for sg in [-1,1]:
  q=f.off(sg*9.469,6.626,-sg*pi/2)
  q(0,.029,z,12.621,.09,.131,scChar)
  for j in range(7):q((j-3)*1.756,-.023,z+.139,.008,.018,4.31,scChar)
  q(0,-.039,z,1.822,.267,2.946,steelTurn)
  for k in [-1,1]:q(.387*k,-.183,z,.756,.038,2.482,steelSheet)
  q(0,-.223,z+1.176,1.518,.008,.077,scRed)
  q(0,-.179,z+2.646,.264,.044,.149,scChar)
  q(1.167,-.218,z+1.153,.158,.044,.36,steelTurn)
 dsRibs(f.off(0,7.627,pi*.5),-7.197,7.966,-9.437,9.407,4.56,.184)
 for j in range(8):
  v=1.217+1.779*j
  for i in [-1,0,1]:
   x=i*6.226+(.856 if j%2 else -.483)
   dsStrip(f.off(x,v,pi*.5),0,0,4.561,U(2.321,4.412),66 if (j+i)%2 else 88)
 # Security room, sliding window and a door, return of alternating brick pockets.
 q=f.off(0,12.611)
 for a,b in [(-9.451,-7.311),(-4.871,-3.921),(-2.658,1.11),(1.109,9.453)]:
  strip(q,a,b,.09,z,.211,4.569,dsNut if b<1.12 else scSun)
 q(-6.091,.072,z,2.44,.254,1.16,dsNut)
 q(-6.091,.078,z+2.591,2.44,.264,1.934,dsNut)
 glazed(q,-6.091,.022,z+1.162,2.44,1.425,clear,pvc,.839,0.)
 q(-3.289,.079,z+2.697,1.281,.235,1.886,dsNut)
 for k in [-1,1]:q(-3.289+k*.591,.007,z,.091,.291,2.841,pvc)
 q(-3.289,.039,z+2.673,1.293,.261,.108,pvc)
 q(-6.115,1.169,z+.894,2.49,.671,.06,scGray)
 q(-6.831,1.134,z+1.135,.681,.067,.398,dsBlack)
 q(-6.833,1.134,z+.931,.046,.077,.231,dsBlack)
 ceiling_light(q,-5.632,1.149,4.297,.638,.618)
 fit_lamp('知行社区 · 值班台',q,-5.632,1.149,4.172,98,.624,.604)
 q(5.197,-.101,z+.19,8.298,.194,3.898,scBlack)
 for i in range(37):
  x=1.23+.22*i
  q(x,-.242,z+.19,.107,.248,3.918,scMasonry)
 for j in range(13):q(5.214,-.249,z+.188+j*.31,8.251,.23,.127,scSun)
 g=f.off(.118,8.067)
 g(0,.0,z,1.661,1.541,4.388,scGray)
 g(0,-.782,z+.081,1.667,.035,4.26,scRed)
 g(0,-.783,z,1.681,.071,.116,iron)
 g.label('知行',.011,-.817,z+3.283,.594,scChar,.008,'知行社区 · 值班厅')
 g.label('知行社区',.117,-.813,z+2.332,.183,pvc,.005,'知行社区 · 值班厅')
 for j in range(7):g(.176,-.809,z+1.518+.09*j,.631-(j%3)*.058,.013,.011,scWhite)
 desk=f.off(-.738,5.536)
 desk(0,0,z+.746,2.749,.919,.059,scWood)
 for k in [-1,1]:
  desk(k*1.272,0,z,.084,.867,.75,scChar)
  desk(k*1.272,0,z,.122,.888,.051,scWood)
 desk(.731,0,z,.997,.827,.735,scChar)
 desk(-.361,.312,z+.313,1.651,.045,.404,scChar)
 desk(.672,.081,z+.808,.563,.208,.344,black)
 desk(.661,-.031,z+.819,.529,.021,.302,scTint)
 chair=desk.off(.357,.941,pi)
 soft_rect(chair,0,0,z+.428,.499,.488,.12,.042,.012,dsBlack)
 soft_rect(chair,0,-.196,z+.471,.497,.098,.707,.024,.017,dsBlack,dy=-.084)
 tube(chair.x,chair.y,z+.083,.053,.35,iron)
 for i in range(5):
  q=chair.off(0,0,i*2*pi/5)
  q.pipe((0,0,z+.117),(.355,0,z+.057),.025,iron,10)
  tube(*q.xy(.352,0),z,.043,.082,dsBlack,12)
 for i in range(4):
  x=-1.071+.179*i;h=.289+.061*(i%3)
  desk(x,.059,z+.811,.14,.198,h,navBg)
  desk(x,-.048,z+.818,.133,.021,h-.048,navBand)
 for t in [-1,1]:service_pot(f,8.615*t,12.034,z,1.103)
 flush('学生中心 · 首层格栅前厅和值班处',.0019)
dsDesk(scPortal)

def dsSofa(f):
 # Padded diamond back on the shared divider.
 soft_rect(f,0,.013,0,1.606,.507,.432,.046,.014,dsBlue,4)
 f(0,.023,.014,1.463,.48,.074,scChar)
 for k in [-1,1]:
  soft_rect(f,0,.306*k,.351,1.598,.536,.117,.037,.024,dsBlue,4)
  q=f.off(0,0,0 if k==-1 else pi)
  soft_rect(q,0,-.049,.426,1.601,.122,.716,.048,.035,dsBlue,4,dy=.033)
  for i in range(-3,4):
   x=i*.223
   for j in [-1,0,1]:
    y=.809+.219*j
    if abs(i+j)%2:continue
    roundel(q,x,-.113,y,.015,dsBlueSeam,14,.009)
    for s1 in [-1,1]:
     for s2 in [-1,1]:
      q.pipe((x,-.113,y),(x+s1*.112,-.119,y+s2*.108),.0022,dsBlueSeam,5)
  q(0,-.013,1.133,1.551,.085,.016,dsBlue)
def dsLounge(f,mt):
 # Curved tub shell is lofted along circular sections. A separate upholstered seat is inset.
 for q in [-1,1]:
  for t in [-1,1]:f.pipe((q*.234,t*.242,.0),(q*.171,t*.173,.44),.016,dsBlack,10)
 soft_rect(f,0,.0,.394,.546,.537,.098,.122,.025,mt,6)
 out=[]
 for j in range(33):
  u=j/32*pi*1.051-.0255*pi
  x=cos(u);y=sin(u);z=.69+.156*max(0,y)**.839
  row=[(.281,.38),(.307,.437),(.319,.55),(.336,z-.037),(.326,z-.009),(.299,z),(.273,z-.008),(.261,z-.032),(.238,.458),(.251,.41)]
  out.append([f.at(x*r,y*r+.027*(h-.39),h)for r,h in row])
 loft(out,mt)
def dsRound(f):
 lathe(f,0,0,.001,[(.235,.0),(.241,.008),(.236,.022),(.151,.039),(.052,.052),(.046,.063),(.045,.681),(.17,.694),(.201,.713)],dsBlack,32)
 lathe(f,0,0,.713,[(.426,0),(.449,.014),(.452,.033),(.447,.039),(.433,.041)],dsWhite,44)
def dsTable(f):
 f(0,.0,.0,.662,.593,.036,dsBlack)
 for q in [-1,1]:f(.452*q,0,.036,.092,.216,.656,dsBlack)
 f(0,0,.682,1.276,.663,.029,dsBlack)
 soft_rect(f,0,0,.705,1.631,.825,.051,.022,.011,dsOak,4)
 for i in (-1,1):f(0,i*.408,.731,1.566,.013,.016,scOak)
dsDiningModels={'sofa':prefab('二食堂 · 对坐',dsSofa),'table':prefab('二食堂 · 方桌',dsTable),'round':prefab('二食堂 · 圆桌',dsRound)}
dsSeating=[prefab('二食堂 · 软座',dsLounge,mt)for mt in dsPad]
scStats=report['second_dining']={'booth_backs':0,'round_tables':0,'lounge_chairs':0,'counters':0}
def dsBooths(z):
 # Long lines broken by two main cross-aisles and low shelves with green planting.
 for a in range(5):
  x=-90.892+3.135*a
  for i in range(5):
   y=-242.616+i*2.042
   q=Face(x,y)
   place('二食堂 · 双面蓝灰卡座',dsDiningModels['sofa'],q,z)
   scStats['booth_backs']+=1
   if i<4:
    place('二食堂 · 桌面及底座',dsDiningModels['table'],q.off(0,1.021),z)
    if (a+i)%3==1 and 'trays'in globals():place('二食堂 · 参考餐盘',trays[(i+a)%2],q.off(.431,1.083,.069),z+.756)
 for i in [0,1]:
  f=Face(-89.521+i*9.351,-232.702,pi);n=10
  f(0,0,z,n*.49,.414,.091,dsOak)
  for j in range(n+1):f(.49*(j-n/2),0,z+.08,.023,.411,.827,dsOak)
  for j in range(2):f(0,0,z+.474+j*.373,n*.49+.027,.446,.049,dsOak)
  f(0,.15,z+.078,n*.49,.091,.769,dsOak)
  for j in [-1,0,1]:
   u=j*1.947
   o=pot(f,u,0,z+.896,.413)
   for slot in o.material_slots:
    if slot.material==charcoal:slot.link='OBJECT';slot.material=scRed
 for x in [-94.993,-87.142,-77.117,-68.431]:
  for y in [-246.61,-230.833,-221.402]:
   box(x,y,z,.778,.782,4.966,dsNeutral)
   box(x,y,z,.786,.788,.123,iron)
   box(x,y-.398,z+1.554,.166,.026,.124,scWhite)
   box(x,y-.413,z+1.566,.137,.008,.019,scRed)
 flush('二食堂 · 卡座区浅木格与柱脚',.003)
dsBooths(dsZ)
def dsDaylight(z):
 g=Face(-52.922,-235.617)
 # Rooflight below 4x4 skylight. Open trapezoidal lightwell and raised flanges.
 D=5.512;Z0=4.289
 for i in range(4):
  q=g.off(0,0,i*pi/2)
  q(0,D+.032,Z0,2*D+.077,.134,.23,dsBlack)
  vs=[q.at(a,b,c)for a,b,c in [(-D,D,Z0+.192),(D,D,Z0+.192),(4.099,4.099,7.445),(-4.099,4.099,7.445)]]
  B.add(vs,[(0,1,2,3)],scWhite)
  q(0,4.117,7.372,8.308,.131,.67,scWhite)
  q(0,4.301,6.932,8.636,.297,.226,scWhite)
  for k in (-1,0,1):
   u=k*2.414
   q(u,5.254,4.777,.764,.248,.048,scGray)
   q(u,5.197,4.831,.498,.17,.049,scLit)
   for t in [-1,1]:q(u+.278*t,5.231,4.487,.035,.045,.296,dsNeutral)
  fit_lamp('二食堂 · 天窗反射',q,0,4.021,6.202,182,4.739,.927,(.902,.941,1.))
 for x in [-6.177,6.177]:
  for y in [-6.171,6.171]:
   g(x,y,z,.878,.867,5.711,dsNeutral)
   g(x,y,z,.9,.885,.118,auRail)
 # Loose seating under diffuse roof light.
 for i in range(6):
  for j in range(6):
   if (i,j) in [(0,0),(5,5),(5,0)]:continue
   x=(i-2.5)*3.123+U(-.129,.128);y=(j-2.5)*2.994+U(-.161,.161)
   q=g.off(x,y,U(-.182,.183))
   place('休闲区 · 白色小圆桌',dsDiningModels['round'],q,z)
   scStats['round_tables']+=1
   for k in [0,1,2,3]:
    if k==3 and (i+j)%3:continue
    a=q.off(0,0,pi/2*k+U(-.167,.146))
    place('休闲区 · 曲面包覆座椅',pick(dsSeating),a.off(0,U(.591,.808),U(-.131,.162)),z)
    scStats['lounge_chairs']+=1
   if (i+2*j)%5==1:
    lathe(q,.131,-.068,z+.754,[(.037,0),(.043,.006),(.044,.109),(.046,.116),(.039,.116),(.038,.016)],dsWhite,24)
    tube(*q.xy(.131,-.068),z+.837,.037,.006,scWood,20)
 flush('二食堂 · 敞口天井、白色漫射返檐和四角框架')
dsDaylight(dsZ)

def dsCounter(f,z,i):
 w=7.921
 f(0,2.81,z,w,.181+.0,4.156,dsNeutral)
 f(0,.053,z,w,.557,.942,dsNeutral)
 f(0,-.227,z+.039,w,.033,.117,iron)
 f(0,-.246,z+.849,w,.077,.031,dsHot)
 f(0,-.114,z+.939,w,.879,.077,steelSheet)
 f(0,.02,z+2.501,w,.829,1.071,dsNeutral)
 f(0,-.415,z+3.318,w,.091,.773,auRail)
 f(0,-.467,z+3.369,w-.129,.042,.662,dsHot)
 f(0,-.515,z+3.406,3.612,.057,.574,navBand)
 f.label(['休闲西餐','特色风味','水吧饮品','自选快餐'][i],0,-.556,z+3.694,.278,dsHot,.007,'二食堂 · 档口分类')
 for k in [-3,-2,-1,0,1,2,3]:
  u=k*1.067
  f(u,.334,z+1.726,.986,.77,.091,steelSheet)
  f(u,.821,z+1.117,.938,.039,.681,dsNeutral)
  f.sheet(u,-.092,z+1.175,.941,.626,clear)
  for j in (0,1):
   f(u,.353,z+1.085+j*.351,.926,.814,.061,steelTurn)
   for k1 in [-1,1]:
    lathe(f,u+.214*k1,.213,z+1.137+j*.35,[(.127,.005),(.176,.068),(.172,.087),(.158,.084),(.144,.037)],dsWhite,20)
    tube(*f.xy(u+.214*k1,.213),z+1.198+j*.35,.133,.009,pick([scWood,leafMat[1],dsOak]),20)
  f(u,1.947,z+.077,.995,.966,.816,steelSheet)
  f(u,2.241,z+2.309,1.077,1.031,.384,steelSheet)
  f(u,2.394,z+2.573,.601,.561,1.287,scGray)
  f(u,-.405,z+2.643,.972,.044,.493,dsHot)
  for r in range(4):
   f(u-.24,-.43,z+2.703+r*.082,.293,.013,.016,scChar)
   f(u+.076,-.43,z+2.703+r*.082,.162,.013,.013,dsCut)
  if k in [-3,3]:f(u,-.405,z+1.036,.269,.266,.169,scBlue)
  if abs(k)>1:
   for j in range(3):
    xx=u+.291*(j-1)
    roundel(f,xx,-.496,z+3.694,.127,scWood,19,.023)
    roundel(f,xx,-.517,z+3.694,.108,scOak,19,.022)
    for m in range(8):
     a=U(0,2*pi);rad=U(0,.082)
     roundel(f,xx+cos(a)*rad,-.538,z+3.694+sin(a)*rad,U(.011,.033),pick([scRed,leafMat[1],scWhite,dsNut]),10,.005)
 for j in range(8):
  f(-3.742+j*1.069,-.084,z+1.012,.047,.049,1.517,scGray)
 for t in [1.822,2.517]:f(0,-.084,z+t,w,.083,.078,steelTurn)
 f.sheet(0,-.073,z+1.881,w-.085,.632,clear)
 for k in [-1,1]:
  f(k*3.879,.956,z,.236,3.776,4.126,dsNeutral)
  fit_lamp('二食堂 · 餐柜灯',f,k*1.963,-.407,z+2.469,46,3.172,.426,(.963,.989,1))
  fit_lamp('二食堂 · 后场',f,k*1.826,1.681,z+3.69,94,1.722,.742,(1.,.916,.802))
 flush('二食堂 · 灯箱、取餐台及窗口 %d'%(i+1),.0018)
 scStats['counters']+=1
def dsMean(f,z):
 # Dining in the low wing, without occupying the upper floors or the service centre next door.
 bx,by,_=report['student_structure']['rooflight'];r=5.52
 bkSlab(-102.079,-39.246,-255.802,-228.006,z-.079,.078,scLime)
 bkSlab(-102.079,-44.436,-228.006,-218.763,z-.074,.073,scLime)
 bkSlab(-64.398,-41.474,-245.276,-225.917,z-.046,.046,dsFloor)
 bkSlab(-95.664,-72.208,-245.273,-232.476,z-.045,.045,dsFloor)
 for l,r1,b,t in [(-101.956,-64.702,-249.947,-218.809),(-64.702,bx-r,-249.947,-218.809),(bx+r,-39.218,-249.947,-227.936),(bx-r,bx+r,by+r,-218.824),(bx-r,bx+r,-249.947,by-r)]:
  dsRibs(f,l,r1,b,t,4.289,.176)
 for l,r1,b,t in [(-101.779,-85.76,-218.819,-202.442),(-102.034,-39.08,-255.783,-249.975)]:
  bkSlab(l,r1,b,t,4.262,.172,scWhite)
 for j in range(12):
  x=-98.788+j*5.127
  for k in range(8):
   y=-247.126+k*3.756
   if abs(y-by)<7.397 and abs(x-bx)<5.715 or (y>-229.872 and x>-44.821):continue
   dsStrip(f,x,y,4.286,2.796,61 if j%2==0 else 48)
 for i in range(4):
  dsCounter(Face(-92.285+7.92*i,-249.612,pi),z,i)
 f(-69.611,-253.178,z,62.544,.103,4.172,dsNeutral)
 f(-52.967,-249.918,z,24.627,.463,4.142,dsNeutral)
 for i in range(9):
  g=Face(-64.04+i*2.75,-249.596,pi)
  g(0,.083,z+.572,2.7,.158,2.619,scBlack)
  glazed(g,0,-.078,z+.6,2.653,2.561,scT,scChar,1.31,.786)
  g(0,-.119,z+.563,2.844,.413,.051,scWhite)
 for x in [-97.762,-91.765,-72.551,-65.002,-44.133]:
  f(x,-251.067,z,.693,5.605,4.158,dsNeutral)
 # Short support piers and low hollow furniture visible in the reverse view.
 for x in [-93.348,-90.498,-87.695,-84.906,-82.057,-79.257,-76.436,-73.527,-70.8,-67.947,-65.06]:
  for y in [-222.843,-226.318,-229.239]:
   g=Face(x,y)
   place('二食堂 · 后排方桌',dsDiningModels['table'],g,z)
   for sg in [-1,1]:
    for k in [-1,1]:
     a=g.off(k*.338,sg*U(.648,.787),U(-.037,.047)+(pi if sg<0 else 0))
     place('二食堂 · 包布单椅',pick(dsSeating),a,z,(.849,.849,.968))
 for i in range(5):
  x=-96.84+i*7.852
  for j in range(3):ceiling_disc(f,x,-221.761-j*2.693,4.283,.112)
 for k in range(9):
  u=-41.272-6.732*k
  if u < -85.19:continue
  g=Face(u,-219.056)
  g(0,.019,z,6.736,.198,4.369,scNeutral)
  if k in [2,4,5]:security_door(g,0,-.148,z,1.642,2.834,scGray)
  g(0,-.091,z,6.744,.077,.129,iron)
 # Counter to the east of the skylight and warming rack at the service end.
 f(-40.309,-237.834,z,.329,19.452,4.267,dsNeutral)
 g=Face(-40.701,-236.861,-pi/2)
 for k in [-1,0,1]:
  g(k*4.857,0,z,4.535,.826,.944,dsNeutral)
  g(k*4.857,-.069,z+.947,4.573,1.11,.063,scWhite)
  g(k*4.857,-.329,z+2.588,4.629,.435,.669,dsHot)
  for x in range(6):g(k*4.857+(x-2.5)*.647,-.551,z+2.674,.486,.021,.41,scGray)
 flush('二食堂 · 长木格栅、顶灯和取餐区')
dsMean(Face(0,0),dsZ)
