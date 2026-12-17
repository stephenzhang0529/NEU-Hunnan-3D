"""Representative occupied rooms. Only the visible section is furnished. No occupancy data."""
col('26  公寓样段  |  一层门厅、上床下桌与洗衣间')
fabric=shade('会客室 · 麦灰织物',(.183,.183,.141),.861,noise=.415,scale=.017,bump=.0016)
piping=shade('会客室 · 车缝棱线',(.207,.182,.122),.713)
soft=shade('枫木色贴皮',(.448,.297,.163),.337,noise=.218,scale=.077,bump=.00032)
glassblack=shade('显示玻璃',(.016,.023,.025),.184,.21)
posts=[shade('公告纸 %d'%j,c)for j,c in enumerate(((.729,.747,.723),(.49,.624,.711),(.83,.643,.461),(.425,.614,.582)))]
blueInk=shade('藏蓝标牌',(.016,.052,.101),.312)
kiosk=make('便民终端 · 背光',(.393,.572,.91),.37,emit=3.89)
stove=shade('公寓树脂台面',(.613,.549,.377),.263,.071,.133,.069,.00032)
charcoal=shade('花盆黑釉',(.027,.022,.021),.22,.34,.13,.063)
def notice(f,u,v,z,w,h,k,label='公 告 栏'):
 f(u,v,z,w,.094,h,dkgran)
 f(u,v-.053,z+.033,w-.073,.028,h-.067,walnut)
 f(u,v-.072,z+h-.254,w-.079,.013,.206,blueInk)
 f.label(label,u,v-.091,z+h-.145,.137,white,.002,'公告栏 · 标题')
 for side in (-1,1):
  f(u+side*(w/2-.037),v-.055,z,.041,.11,h,satin)
  f(u,v-.057,z+(1+side)*.5*(h-.04),w,.114,.041,satin)
 for j in range(k):
  a=u-w*.5+.218+j*(w-.42)/max(1,k-1);b=z+h-.735+U(-.195,-.031)
  f(a,v-.081,b,.286,.012,.413,posts[j%4])
  f(a,v-.088,b+.342,.217,.006,.021,blueInk)
  for t in range(9):f(a-.013,v-.088,b+.064+t*.026,U(.139,.236),.004,.0058,iron)
  f(a,v-.097,b+.397,.017,.009,.014,metalRed)
 f.sheet(u,v-.106,z+.019,w-.078,h-.047,clear)
def radiator(f,u,v,z,w=1.48):
 for h in (.117,.641):
  f.pipe((u-w*.512,v,z+h),(u+w*.512,v,z+h),.031,pvc,14)
 for k in range(round(w/.071)):
  q=round(w/.071)
  f(u-w*.5+(k+.5)*w/q,v,z+.087,.051,.139,.579,pvc)
 for k in (-1,1):
  f(u+w*.355*k,v+.055,z+.026,.046,.158,.068,pvc)
  f.pipe((u+w*.446*k,v,z+.124),(u+w*.509*k,v,z+.124),.046,zinc,14)
def lounge_set(f,z):
 # Slightly tapered backs, split seat pads, narrow stitched piping and tubular frames.
 for sy in (-1,1):
  for sx in (-1,1):f(sx*1.013,sy*.318,z,.046,.046,.197,satin)
  f(0,.318*sy,z+.123,2.226,.046,.052,satin)
  f(1.082*sy,0,z+.143,.158,.835,.628,fabric)
 f(0,0,z+.16,2.026,.758,.183,fabric)
 f(0,.348,z+.301,2.121,.198,.557,fabric)
 for j in (-1,0,1):
  f(j*.671,-.059,z+.317,.657,.694,.163,fabric)
  f(j*.671,-.406,z+.451,.656,.011,.012,piping)
  f(j*.671,.279,z+.455,.665,.155,.428,fabric)
 f(0,.256,z+.871,2.132,.088,.019,piping)
def pot_model(f):
 tube(0,0,0,.211,.035,black,36)
 tube(0,0,.032,.202,.486,charcoal,36,.276)
 for k in range(10):
  r=.206+.00749*k;tube(0,0,.058+k*.048,r+.015,.021,charcoal,40)
 tube(0,0,.519,.279,.04,charcoal,40,.286)
 tube(0,0,.556,.255,.018,earth,36)
 for j in range(27):
  a=U(0,tau);r=.109+U(-.023,.121)
  mid=Vector((cos(a)*r,sin(a)*r,.71+U(.026,.34)))
  cyl((.51*mid.x,.51*mid.y,.544),mid,.005,leafMat[2],5)
  for k in range(9):
   ang=a+U(-1.9,1.9);r=U(.096,.259);wv=Vector((-sin(ang),cos(ang),0))*U(.019,.057)
   u=Vector((cos(ang)*r,sin(ang)*r,U(.012,.197)));b=mid+u*.485
   tip=mid+u;tip.z-=U(.016,.112)
   B.add([tuple(v)for v in (mid,b+wv,b+Vector((0,0,.019)),b-wv,tip)],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],pick(leafMat))
potData=prefab('门厅盆栽 · 独立叶片',pot_model)
def pot(f,u,v,z,sc=1.):
 return place('门厅绿植',potData,f.off(u,v,U(0,tau)),z,(sc,sc,sc))
def front_hall():
 f=Face(-165.39,-231.32,-pi/2)
 ceiling=4.039
 f(0,8.006,Z+.001,14.368,15.326,.029,ceramic)
 base=Z+.03
 f(0,8.03,ceiling,14.44,15.89,.112,warmW)
 for k in (-1,1):
  f(k*7.187,8.07,Z,.231,15.566,3.84,clay)
  f(k*7.049,8.057,Z,.076,15.758,.195,dkgran)
  f(k*6.811,7.948,ceiling-.096,.426,15.601,.101,warmW)
  f(k*3.502,15.139,Z,7.011,.328,.917,clay)
  radiator(f,k*3.553,14.87,base,2.046)
  f.pipe((.006,14.921,.475),(k*6.871,14.921,.475),.028,pvc,16)
  f.pipe((k*.082,14.921,.47),(k*.082,14.921,ceiling),.027,pvc,12)
  for j in range(2):
   t=3.5775*(j+.5)*k
   for side in (-1,1):
    f(t+side*1.361,15.152,Z,.852,.333,3.791,clay)
    f(t+side*.893,15.332,Z+.916,.149,.681,2.358,ashlar)
    f(t+side*.801,15.185,Z+.901,.064,.075,2.39,pvc)
   f(t,15.12,Z+3.25,2.02,.275,.692,clay)
   f(t,15.264,Z+.852,2.144,.736,.068,limestone)
   f(t,15.185,Z+.916,.053,.099,2.364,pvc)
   f(t,15.185,Z+2.761,1.645,.099,.051,pvc)
 for u in (-6.429,-1.36):
  f(u,7.593,Z,.786,.815,ceiling-Z,red)
  f(u,7.601,Z,.845,.862,.14,dkgran)
  physical_skin(f,u-.393,u+.393,Z+.147,ceiling,7.178)
 f(-3.895,7.522,base,5.101,.634,1.115,red)
 physical_skin(f,-6.014,-1.755,base,base+1.113,7.18)
 f(-3.891,7.519,base+1.097,5.07,.764,.101,stove)
 f(-3.89,7.108,base+1.098,5.041,.031,.101,bronze)
 f(-3.89,10.234,Z,6.389,.143,3.85,redCool)
 f(-3.806,10.093,base+.59,4.641,.21,2.689,walnut)
 for k in range(19):
  for j in range(18):
   t=-5.979+j*.24+(k%2)*.119
   q=f.off(t,9.929,(-1)**k*.423)
   q(0,0,base+.657+k*.134,.203,.169,.091,brickColors[(j*3+k)%6])
 f(-1.367,7.154,1.592,.612,.088,.279,bronze)
 f.label('值 班 室',-1.367,7.101,1.729,.123,white,.0027,'一层 · 值班室')
 f(-1.383,7.149,2.865,.196,.077,.194,white)
 f(-1.389,7.08,2.924,.087,.06,.067,black)
 # Display and reception counter.
 f(-4.617,8.054,base+.731,1.917,.609,.067,soft)
 f(-4.614,7.99,base+.789,.131,.094,.359,iron)
 f(-4.614,7.957,base+1.068,.615,.056,.377,glassblack)
 f(-4.614,7.918,base+1.259,.079,.024,.032,zinc)
 f(-2.318,7.387,base+1.199,.372,.257,.031,posts[0])
 f(-2.318,7.395,base+1.23,.021,.184,.016,blueInk)
 f(-.437,7.79,base,.982,.481,.086,black)
 f(-.437,7.79,base+.081,.893,.159,2.031,glassblack)
 f(-.437,7.703,base+.872,.831,.032,1.141,kiosk)
 f(-.437,7.68,base+1.841,.812,.012,.126,blueInk)
 f.label('学生公寓',-.437,7.663,base+1.91,.096,white,.002,'便民终端 · 校园服务')
 for ii in range(24):
  if ii in [7,15]:continue
  for q in range(R.randint(25,31)):
   if q and R.random()<.067:continue
   f(-.773+.022*q,7.68,base+1.013+ii*.033,.016,.005,.012,blueInk)
 f(-.435,7.682,base+.91,.674,.006,.038,blueInk)
 for k in range(3):notice(f.off(-7.021,2.039+k*1.635,pi/2),0,0,1.362,1.52,1.151,4)
 # Glazed lobby seating opposite the notice rail.
 g=Face(*f.xy(3.485,11.347),f.a)
 for sign0 in [-1,1]:
  lounge_set(g.off(sign0*1.691,0,-sign0*pi/2),base)
  for v in (-1.683,1.674):pot(g,sign0*1.648,v,base,.969)
  for i in (-1,1):g(sign0*.391,i*.826,base,.028,.028,.406,satin)
 g(0,0,base+.413,.896,1.816,.033,satin);g(0,0,base+.446,.909,1.832,.034,soft)
 for j in range(3):notice(f.off(7.01,8.358+1.942*j,-pi/2),0,0,1.273,1.865,1.086,5,'信息公示')
 notice(f,4.86,.651,1.32,3.28,1.239,7)
 for u,v in [(-6.157,12.532),(-6.133,5.883),(5.926,2.304)]:pot(f,u,v,base,1.092)
 flush('一号公寓 · 砖柜、花格屏、会客卡座与公告栏',.004)
 # Warm timber baffles, suspended grid and downlights.
 f(-3.509,7.026,ceiling-.119,6.971,4.82,.117,warmW)
 for i in range(28):
  f(-3.487,4.699+i*.171,ceiling-.291,6.91,.077,.177,soft)
 for u in (-5.39,-3.11,-1.25):
  for v in (5.826,8.39):f(u,v,ceiling-.281,.981,.046,.037,stripe)
 for j in range(5):
  for i in range(4):
   h=ceiling-.194-U(.015,.108)
   g((i-1.5)*.898,(j-2)*.835,h,.851,.781,.032,fixture if (i+j)%3==0 else warmW)
   slab_edges(g,(i-1.5)*.898,(j-2)*.835,h-.034,.863,.794,soft,ceiling-h+.018)
 for u in [-6.117,-3.754,-1.162,1.009,3.347,5.924]:
  for v in [1.749,4.027,6.416,9.072,12.211,14.681]:
   if (u<0 and 4.55<v<9.383) or (1.14<u<5.78 and 9.027<v<13.569):continue
   tube(*f.xy(u,v),ceiling-.017,.081,.018,satin,16)
   tube(*f.xy(u,v),ceiling-.02,.064,.006,stripe,16)
 for j,(u,v,pwr,w,d)in enumerate([(-3.514,6.314,296,3.58,1.693),(-3.18,2.72,132,2.93,1.391),(2.97,10.86,241,3.24,3.05),(3.12,4.034,192,3.662,2.53),(-3.327,12.318,161,2.81,2.58)]):
  o=area_light('一号公寓 · 大厅照明',f.at(u,v,ceiling-.362),pwr,w,d,(1.,.949,.868));o.rotation_euler.z=f.a
 flush('一号公寓 · 天花格栅与嵌入灯')
front_hall()
bedsteel=shade('上床下桌 · 象牙白钢管',(.613,.588,.529),.344,.208,.19,.033,.00024)
sleeper=shade('下铺收纳 · 暖灰三聚氰胺板',(.546,.496,.414),.457,noise=.11,scale=.12,bump=.00023)
seatOak=shade('弧背椅 · 蜜色层板',(.52,.246,.042),.322,noise=.253,scale=.122)
mattress=shade('床垫 · 墨绿色绗缝边',(.035,.102,.084),.821,noise=.286,scale=.021,bump=.001)
coolW=shade('水房 · 白色烤漆',(.694,.701,.711),.241,.163)
ocean=shade('水房 · 仪表面板',(.042,.064,.086),.219,.329)
terrace=modular('卫生间 · 微光小方砖',(.356,.347,.321),(.066,.055,.043),.31,.31,.0032,0,.08,False,rough=.321)
tileD=modular('水房 · 珍珠白墙砖',(.638,.59,.505),(.304,.263,.225),.609,.317,.0026,0,.045,rough=.244)
def countour(f,points,r,m,n=10):
 for a,b in zip(points,points[1:]):
  if math.dist(a,b)>.0001:
   direction=(Vector(b)-Vector(a)).normalized();f.pipe(tuple(Vector(a)-direction*(r*.16)),tuple(Vector(b)+direction*(r*.16)),r,m,n)
def bunk(f,z0):
 # U points along bed, V toward the wall. Work desk and wardrobe sit below the bed.
 for x in (-1.006,1.006):
  for v in (-.427,.427):
   tube(*f.xy(x,v),z0,.031,1.853,bedsteel,16)
   tube(*f.xy(x,v),z0,.038,.07,pewter,16)
  pts=[(x,-.427,z0+1.851)]
  for j in range(11):
   a=pi-j*pi/20;pts.append((x,-.313+.114*cos(a),z0+1.85+.114*sin(a)))
  for j in range(11):
   a=pi/2-j*pi/20;pts.append((x,.313+.114*cos(a),z0+1.85+.114*sin(a)))
  countour(f,pts,.031,bedsteel,14)
  f.pipe((x,-.427,z0+1.714),(x,.427,z0+1.714),.017,bedsteel)
  f.pipe((x,0,z0+1.673),(x,0,z0+1.957),.016,bedsteel)
 for v in (-.427,.427):
  f(0,v,z0+1.512,2.031,.061,.103,bedsteel)
  f.pipe((-.293,v,z0+1.591),(-.293,v,z0+1.977),.019,bedsteel)
  f.pipe((.371,v,z0+1.591),(.371,v,z0+1.977),.019,bedsteel)
  f.pipe((-1.006,v,z0+1.846),(-.894,v,z0+1.978),.026,bedsteel,14)
  f.pipe((-.898,v,z0+1.978),(.546,v,z0+1.978),.026,bedsteel,14)
  pts=[(.545+.141*sin(a),v,z0+1.837+.141*cos(a))for a in [i*pi/20 for i in range(11)]]
  countour(f,pts,.026,bedsteel,14)
  f.pipe((.686,v,z0+1.837),(.686,v,z0+1.598),.026,bedsteel,14)
 f(0,0,z0+1.543,1.997,.834,.076,soft)
 f(0,0,z0+1.614,1.957,.799,.057,mattress)
 f(-.737,.068,z0+.046,.478,.671,1.479,sleeper)
 f(-.737,-.286,z0+.058,.455,.034,1.444,pvc)
 f(-.572,-.312,z0+.855,.025,.025,.142,satin)
 f(.181,.391,z0+.114,1.356,.053,1.432,sleeper)
 f(.138,.072,z0+.732,1.296,.687,.057,sleeper)
 f(.128,-.276,z0+.727,1.327,.029,.066,soft)
 for t in (1.224,1.479):f(.197,.223,z0+t,1.381,.311,.028,sleeper)
 f(.454,.223,z0+1.247,.029,.31,.237,sleeper)
 for x in (-.431,.742):
  f(x,.06,z0+.064,.031,.653,.691,pvc)
 f(-.263,.09,z0+.054,.32,.592,.617,sleeper)
 for j in range(3):
  f(-.263,-.213,z0+.073+j*.196,.301,.034,.177,pvc)
  f(-.263,-.244,z0+.164+j*.196,.107,.018,.015,satin)
 for x in (.004,.183):
  f(x,.344,z0+.967,.131,.041,.116,white)
  for j in (-1,1):f(x+j*.022,.322,z0+1.019,.009,.009,.031,iron)
 # Sloping ladder with treads, guard arcs and anti-slip feet.
 for x in (.689,.987):
  f.pipe((x,-.625,z0+.028),(x,-.429,z0+1.556),.022,bedsteel,12)
  tube(*f.xy(x,-.626),z0,.027,.044,pewter)
  f.pipe((x,-.431,z0+1.551),(x,-.427,z0+1.866),.023,bedsteel,12)
 for j in range(5):
  f(.833,-.615+j*.038,z0+.208+j*.286,.323,.109,.029,bedsteel)
 # Desk chair
 x=.248;y=-.247
 for a in (-1,1):
  for b in (-1,1):
   f.pipe((x+a*.181,y+b*.168,z0+.023),(x+a*.143,y+b*.131,z0+.415),.016,bedsteel)
  f.pipe((x+a*.144,y-.137,z0+.402),(x+a*.144,y-.206,z0+.768),.015,bedsteel)
 f(x,y,z0+.41,.369,.38,.034,seatOak)
 f(x,y-.198,z0+.622,.395,.038,.176,seatOak)
def washer(f,z):
 f(0,0,z+.061,.592,.592,.716,coolW)
 f(0,0,z+.017,.555,.564,.057,dkgran)
 f(0,.014,z+.761,.603,.591,.129,coolW)
 f(0,-.011,z+.887,.508,.422,.031,ocean)
 f(0,-.043,z+.916,.424,.29,.008,glassblack)
 f(0,-.13,z+.923,.168,.03,.013,pewter)
 f(0,.246,z+.883,.544,.087,.076,ocean)
 f(-.105,.245,z+.958,.168,.058,.009,kiosk)
 for j in range(4):tube(*f.xy(.058+j*.048,.245),z+.951,.013,.016,white,10)
 f(0,.436,z+1.253,.119,.04,.17,white)
 f(0,.39,z+1.325,.059,.099,.047,iron)
 pts=[(0,.349,z+1.327),(.037,.324,z+1.083),(.101,.321,z+1.016),(.21,.278,z+.878)]
 countour(f,pts,.0078,iron)
 for i in (-1,1):
  f(i*.237,.439,z+.874,.065,.081,.159,white)
  f(i*.237,.398,z+.929,.051,.066,.041,satin)
  f.pipe((i*.237,.361,z+.971),(i*.152,.282,z+.855),.011,white)
 f(-.12,-.301,z+.619,.164,.008,.064,pvc)
 f(-.12,-.307,z+.649,.099,.003,.013,ocean)
 f(0,-.294,z+.691,.548,.01,.01,zinc)
 for i in (-1,1):f(i*.206,-.293,z+.116,.007,.006,.491,pvc)
def sample_rooms():
 z=Z+4.132
 for j in (0,1):
  xx=-178.27+(j-.5)*(48.8/14)
  f=Face(xx,-266.31)
  wt=tileD if j else warmW
  f(0,3.776,z,3.466,6.508,.039,ceramic if not j else terrace)
  f(0,3.784,z+3.446,3.473,6.541,.054,wt)
  for k in (-1,1):
   f(k*1.687,3.721,z,.101,6.757,3.45,wt)
   f(k*1.633,3.728,z+.023,.021,6.77,.113,dkgran)
   f(k*1.33,.827,z,.695,.117,3.471,wt)
  f(0,.822,z,2.036,.124,.912,wt)
  f(0,.814,z+2.897,2.074,.127,.561,wt)
  f(0,.847,z+.862,2.048,.276,.082,cap)
  f(0,.915,z+.917,.057,.054,2.018,pvc)
  f(0,.904,z+2.367,1.955,.056,.051,pvc)
  for k in (-1,1):
   f(.894*k,.896,z+.895,.041,.061,2.05,pvc)
  radiator(f,0,.982,z+.047,1.371)
  f(0,7.074,z,3.468,.105,3.552,wt)
  f(0,6.983,z+.035,1.051,.067,2.432,dkgran)
  f(0,6.923,z+.039,.973,.061,2.353,sleeper)
  f(-.36,6.869,z+1.075,.197,.038,.029,satin)
  if j==0:
   for k in (-1,1):
    for i in range(2):bunk(f.off(k*1.154,2.432+2.104*i,-k*pi/2),z+.041)
   for sig in (-1,1):
    for q in range(11):f(sig*(1.013+q*.046),1.003+.038*sin(q*1.61),z+.617,.063,.049,2.449,curtain[3])
   f(0,1.01,z+3.071,3.07,.151,.133,pvc)
  else:
   for k in (-1,1):
    for t in range(2):washer(f.off(k*1.166,2.13+t*1.112,-k*pi/2),z+.041)
    notice(f.off(k*1.579,2.676,-k*pi/2),0,0,z+1.714,1.366,.975,3,'温 馨 提 示')
    f(k*1.213,4.99,z+.041,.803,1.717,.833,ashlar)
    f(k*1.211,4.99,z+.872,.833,1.761,.064,satin)
    for r in (-1,1):
     f(k*1.15,4.993+r*.404,z+.933,.43,.611,.016,dkgran)
     f(k*1.14,4.993+r*.404,z+.946,.368,.561,.02,zinc)
     f.pipe((k*1.52,4.993+r*.404,z+.886),(k*1.52,4.993+r*.404,z+1.226),.024,satin)
     f.pipe((k*1.52,4.993+r*.404,z+1.226),(k*1.18,4.993+r*.404,z+1.226),.024,satin)
   f(0,3.693,z+.038,.32,.32,.013,iron)
   for t in range(11):f(0,3.553+t*.026,z+.051,.275,.013,.005,satin)
  for yy in (2.053,5.363):
   f(0,yy,z+3.382,.234,1.202,.065,pvc)
   f(0,yy,z+3.373,.177,1.155,.013,stripe)
   area_light('一号公寓 · 线性照明',f.at(0,yy,z+3.317),68,.318,1.192,(1.,.958,.885))
  flush('一号公寓 · '+('洗衣房样段'if j else'四人寝室样段'),.0031)
sample_rooms()
