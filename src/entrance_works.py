"""Secondary elements that can be seen as footprints only. Do not add nameboards without evidence."""
col('60  校门与人行衔接  |  南门、东西门两侧与白塔一街')
porterGlass=pane('校门 · 透明钢化夹胶',(.838,.907,.951),.067,.077,1.018)
porterTint=shade('校门 · 原色深灰金属板',(.106,.129,.14),.361,.609,.115,.156)
def gateRoom(nm,x,y,w,d,h,orientation,m,p,roof=yardSlate):
 # The interior axes and door side are inferred. Leave the unverified sign strip unlettered.
 f=Face(x,y,orientation)
 f(0,0,.028,w+.252,d+.244,.155,dkgran)
 f(0,0,.178,w-.196,d-.202,.027,sidewalk)
 f(0,0,h-.265,w-.186,d-.18,.272,warmW)
 f(0,0,h+.006,w+.393,d+.394,.193,p)
 f(0,0,h+.193,w+.298,d+.286,.033,roof)
 for k in (-1,1):
  for t in (-1,1):
   u=k*(w-.321)/2;v=t*(d-.321)/2
   f(u,v,.177,.332,.332,h-.118,m)
   f(u,v,.196,.401,.394,.302,gran)
   f(u,v,h-.311,.39,.393,.164,gran)
  f(0,k*(d+.317)/2,h+.207,w+.371,.139,.116,p)
  f(k*(w+.317)/2,0,h+.207,.14,d+.417,.116,p)
 for j in range(4):
  L,dep=(w,d) if j%2==0 else(d,w)
  side=f.off(0,0,pi*.5*j).off(0,-dep*.5)
  s0=j==1
  width=L-.63
  if s0:
   left=-width/2
   side(left+.571,.134,.2,1.131,.056,2.268,p)
   side(left+.571,.071,.901,.917,.016,1.322,shadeInner)
   glazed(side,left+.573,.057,.923,.894,1.281,porterGlass,iron,1.,.377)
   side(left+1.011,-.023,.94,.021,.063,.348,satin)
   side(left+.571,.109,2.462,1.131,.218,h-2.472,m)
   for dx in (.06,1.122):side(left+dx,.093,.202,.061,.158,2.284,iron)
  span=width-(1.171 if s0 else 0)
  u=.586 if s0 else 0.
  if span>.186:
   side(u,.118,.184,span,.237,.817,m)
   side(u,.119,.178,span,.261,.176,dkgran)
   side(u,.094,.924,span+.09,.386,.079,cap)
   side(u,.118,h-.513,span,.237,.531,m)
   glazed(side,u,.119,1.003,span-.026,h-1.517,porterGlass,p,.93,.394)
   if j!=0 and span>1.18:
    for i in range(9):side(u,.239,h-.679-i*.063,span-.124,.039,.041,pvc)
  side(0,-.062,h-.162,L+.16,.219,.189,p)
  side(0,-.097,h-.191,L+.228,.298,.042,satin)
  for i in (-1,1):side(i*(L/2-.144),-.056,h-.345,.031,.061,.139,iron)
 # Interior desk, desk legs and one recessed light, muted reflections in the opening.
 f(0,-d/2+.504,.965,w-.653,.606,.061,timber)
 for k in (-1,1):f(k*(w/2-.525),-d/2+.528,.191,.093,.469,.78,pewter)
 lightpanel(f,0,0,h-.338,.864,.361)
 f(0,-d/2+.64,1.018,.356,.228,.028,iron)
 f(0,-d/2+.628,1.034,.062,.067,.173,iron)
 f(0,-d/2+.569,1.148,.581,.083,.367,iron)
 f(0,-d/2+.523,1.17,.358,.011,.047,zinc)
 for j in [-1,1]:
  f(j*(w*.5-.309),d*.5+.028,.189,.066,.089,h-.039,p)
 o=flush(nm,.0032);o['site_footprint']=json.dumps(rect(x,y,w,d,orientation))
 o['survey_basis']='可见独立小屋顶。立面、门窗和室内陈设为估计。'
def southernGateway():
 # Structure and flanking walls are shown in the official campus plot. Two distinct roof panels visible overhead.
 region(118.186,162.014,-553.518,-519.161)
 for k in (-1,1):
  x=140.284+8.434*k
  gateRoom('南门 · 值班室 '+('西' if k<0 else '东'),x,-523.652,4.275,3.42,3.224,-k*pi*.5,ashlar,porterTint,yardLight)
  # Wing walls are disconnected from the duty rooms, preserving the two pedestrian passages.
  u1=140.291+k*21.016;u2=140.291+k*14.028
  wall=Face((u1+u2)/2,-523.53)
  wall(0,0,.091,6.995,.641,.332,dkgran)
  wall(0,0,.422,6.96,.539,1.776,red)
  wall(0,0,2.139,7.048,.638,.163,limestone)
  wall(0,0,2.297,7.133,.749,.078,cap)
  for dx in (-3.323,0,3.323):
   wall(dx,0,.144,.642,.749,2.282,ashlar)
   wall(dx,0,2.386,.751,.849,.179,cap)
   wall(dx,0,2.55,.824,.904,.051,zinc)
  for off in [11.019,13.026]:
   g=Face(140.29+off*k,-523.538)
   g(0,0,.119,.187,.249,1.497,iron)
   g(0,0,1.6,.245,.268,.089,zinc)
   for ht in [.364,.858,1.243]:g(0,0,ht,.193,.263,.048,satin)
  for j in range(3):
   g=Face(140.291+k*(11.789+.173*j),-526.348)
   g(0,0,.114,.091,.612,.598,porterTint)
   g(0,0,.705,.137,.65,.174,zinc)
  g=Face(x-k*2.084,-523.524)
  g(0,0,.099,.369,.419,1.088,iron)
  for dx in (-.123,.123):g(dx,-.219,.178,.036,.019,.834,pvc)
  g(0,0,1.121,.413,.482,.097,satin)
  # Raised gate arm along the kerb. No access credentials, symbols, or inventing legible text.
  g(0,0,1.215,.094,.082,3.801,white)
  for j in range(6):g(0,0,1.396+.611*j,.103,.089,.233,metalRed)
  for j in range(4):
   y=-527.27+2.421*j
   tube(x-k*2.361,y,.103,.079,.735,porterTint,18)
   tube(x-k*2.361,y,.686,.081,.079,white,18)
   tube(x-k*2.361,y,.837,.081,.025,satin,18,.066)
  flush('南门 · 分段翼墙、门柱与独立人行口',.005)
 report['south_gate']={'rooms':2,'purpose':'南门值班室','basis':'总平面和屋顶轮廓，外观推定','centre':[140.284,-523.652]}
def roadReturns():
 # The new road returns and edge cuts are built as one surface in street_survey.
 for y,axis in [(165.43,463.605),(233.089,464.039)]:
  v=Face(axis,y,-.008)
  for i in range(23):
   v((i-11)*.934,0,.079,.489,5.755,.026,courtPole)
  for k in [-1,1]:
   v(k*5.74,k*3.997,.079,10.392,.384,.0298,courtPole)
   v(k*11.93,0,.044,2.145,6.586,.052,sidewalk)
 flush('白塔一街 · 南北两道人行横道与缘石收口')
 report['external_crossings']=[[463.605,165.43],[464.039,233.089]]
for pierY in (181.25,191.8,208.2,218.75):
 box(412.36,pierY,.017,2.986,2.986,.096,gran)
flush('东门 · 车行面绕过四个柱脚的嵌石')
def secondaryRooms():
 gateRoom('东门 · 北侧方顶',406.472,228.469,5.366,5.433,3.122,0.,yardWall,zinc,yardLight)
 gateRoom('东门 · 南侧方顶',407.27,170.281,5.19,5.353,3.136,pi,yardWall,zinc,yardLight)
 gateRoom('西门北 · 灰色小屋顶',-407.375,227.913,4.352,4.019,2.919,pi/2,yardWall,porterTint)
 yUnit('西门北 · 蓝色小屋顶',-407.442,232.821,4.012,3.763,2.737,.416,yardBlue,pi/2,z=.158)
 region(-410.997,-404.314,223.611,236.491)
southernGateway()
roadReturns()
secondaryRooms()
col('61  西北角  |  能源动力中心、风雨操场入口树池与坐凳')
def powerUnit():
 # Extracted from refs/dorm6.pdf: 1F 3.30 m / 4.20 m (highest point), relative to the finished apron.
 x=-371.881;y=409.239;datum=.158
 yUnit('能源动力中心 · 单层主体及浅灰折屋面',x,y,36.46,8.837,datum+3.3,.851,yardSlate,0.,'power',datum)
 report['power_centre']={'storey':1,'eaves_m':3.30,'highest_m':4.20,'at':[x,y,datum],'basis':'规划总平标注和卫星图，立面推定'}
 region(-392.569,-351.792,401.631,426.367)
 for j in range(4):
  for i in range(7):
   a=-387.99+i*5.216+U(-.54,.54)+(j%2)*1.25;b=417.666+5.221*j+U(-.577,.577)
   if b>425.17:continue
   plant(a,b,U(5.763,8.718),.021,.729,j%2)
 for j in range(3):
  x0=-385.672+13.849*j
  for xq in [x0-.813,x0+.813]:
   box(xq,404.096,.025,.197,.566,.519,porterTint)
   box(xq,404.096,.527,.219,.578,.052,zinc)
 flush('能源动力中心 · 室外防撞柱与护角',.005)
def gymBeds():
 # Preserve the two open lanes between the stone bollards. Use a shallow planted recess
 # with a low, wide surround and independent timber seat strips on the outer faces.
 spr=shade('风雨操场 · 树池铸铁排水缝',(.051,.058,.055),.399,.532,.223,.05)
 treeBorder=shade('风雨操场 · 浅灰清水预制条座',(.431,.404,.364),.676,0,.189,.221,.00161)
 for u,v,a,N in [(-283.212,452.018,-.573,3),(-258.946,444.822,.025,3)]:
  f=Face(u,v,a)
  width=3.352;length=5.736*N
  f(0,0,.032,width,length,.028,earth)
  for k in (-1,1):
   f(k*(width/2+.181),0,.023,.361,length+.734,.116,treeBorder)
   f(k*(width/2+.377),0,.025,.062,length+.751,.017,spr)
   f(0,k*(length/2+.181),.021,width,.363,.123,treeBorder)
  for j in range(N):
   t=5.736*(j+.5-N*.5)
   x,y=f.xy(U(-.124,.134),t)
   plant(x,y,U(5.696,7.363),.057,.779,0)
   for sg in (-1,1):
    for m in range(7):
     plant(*f.xy(sg*U(1.014,1.421),t+(m-3)*.701),U(.22,.452),.058,.749,3)
   for sg in (-1,1):
    pair=f.off(sg*.461,t+.04)
    pair.pipe((0,0,.067),(-sg*.346,0,1.47),.024,walnut,9)
   side=1 if a<0 else -1
   r=f.off(side*(width/2+.724),t,pi*.5)
   r(0,0,.028,4.238,.667,.291,dkgran)
   r(0,0,.311,4.577,.767,.107,treeBorder)
   for k in range(7):
    r(0,(k-3)*.105,.417,4.519,.099,.047,walnut)
   for sg in (-1,1):
    for k in range(7):tube(*r.xy(1.893*sg,(k-3)*.105),.464,.006,.002,zinc,8)
  flush('风雨操场 · 入口树池及复合条凳',.0042)
powerUnit()
gymBeds()
