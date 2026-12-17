"""Clinical centre. Three wings tied along the east, a two-storey south frontage and two sample rooms.
South wing references: university hospital notice of July 2021 and the university exterior study."""
col('45  东北大学医院  |  浑南校区卫生所')
replace('卫生所三层占位外墙',lambda o:o.name.startswith('卫生所及生命医学实验室 · 三道'))
region(353.644,430.209,395.117,467.847)
medW=Face(379.5,398.32)
medB=.645;medU=4.857;medT=9.031
medLab=brick('卫生所 · 深红细砖',(.214,.054,.029))
medCream=modular('卫生所 · 石材悬挑包边',(.396,.393,.364),(.054,.053,.049),.769,.761,.0037,0,.027,rough=.436,relief=.00076)
medGlaze=pane('卫生所 · 转角中空窗',(.871,.912,.939),.109,.059,1.052)
medTile=varnish(modular('卫生所 · 暖灰陶瓷地面',(.463,.417,.376),(.252,.23,.21),.797,.797,.0017,0,.05,False,rough=.244,relief=.00027),.147,.184)
medBlue=varnish(shade('卫生所 · 湖蓝色面料',(.019,.173,.191),.466,.037,.223,.0056,.00016),.116,.31)
medCaramel=varnish(shade('卫生所 · 浅奶咖色皮革',(.663,.521,.343),.519,0,.141,.0012,.00004),.154,.382)
medShade=modular('卫生所 · 半降浅蓝色卷帘',(.48,.624,.692),(.217,.264,.28),2.771,.063,.004,0,.033,rough=.416,relief=.0012)
medShadow=shade('卫生所 · 遮阳背衬',(.211,.282,.317),.792)
medWood=timber_finish('卫生所 · 浅枫木',(.527,.36,.194),(14.11,16.41,1.47),.332,.19)
def medSide(f,l,r,z,H,openings,w=.36,mat=medLab):
 trimmed_wall(f,l,r,z,H,[(a,b,c,d)for a,b,c,d,*_ in openings],mat,w)
 for a,b,c,d,n,show in openings:
  if show is None:continue
  bkStripWindow(f,(a+b)/2,.124,c,b-a,d-c,n,medGlaze,not show,.576 if d-c>2.11 else .367)
def medExterior(f):
 # Front entry is set back from the white second-storey box. Open corner windows face south and west.
 z=medB;h=medU;t=medT
 for base,mt in ((z,medTile),(h,medTile),(t,roofSkin)):
  f(22.698,6.877,base-.264,45.382,13.774,.264,mt)
 f(22.691,6.855,.02,45.363,13.729,z-.278,dkgran)
 f(22.761,6.876,h-.417,45.301,13.712,.158,white)
 f(22.761,6.876,t-.433,45.293,13.721,.174,warmW)
 # West corner glazing and recessed entrance with blue-white medical sign, as shown in the photograph.
 medSide(f,0,6.61,z,h-.31,[(0,5.236,z+.868,z+2.945,5,False)])
 medSide(f,10.915,45.366,z,h-.31,[(14.148,20.257,z+.817,z+2.872,6,True),(20.772,27.272,z+.817,z+2.872,6,True),(27.791,35.638,z+.817,z+2.872,7,True),(37.624,42.576,z+.817,z+2.872,4,False)])
 for a,b in [(5.236,6.607),(10.916,14.142),(20.259,20.768),(27.274,27.788),(35.642,37.621),(42.579,45.348)]:
  physical_skin(f,a,b,z+.016,h-.39,-.006)
 for q in (6.598,10.926):
  f(q,1.039,z,.167,2.111,h-z-.32,medLab)
  f(q,.04,z,.289,.387,h-z-.329,medLab)
  f(q,-.091,z,.392,.433,.367,gran)
 f(8.772,1.896,z+2.953,4.333,.377,h-z-3.188,medLab)
 entry(f,8.764,1.93,z+.005,4.263,2.954,iron,bkTint,2.431)
 g=f.off(8.764,0)
 g(0,-.977,z-.386,5.471,2.068,.384,bkWarm)
 bkPortico(g.off(0,-1.983),z,5.32,1.433,4,.148)
 for q in (-1,1):
  lightpanel(g,1.019*q,.425,h-.491,.293,.278)
 plate_trim(f,11.637,-.059,z+2.029,.945,.631,brassSheet,brassTurn,.009,.025,.0,.0083)
 plate_neu(f,11.637,-.059,z+2.147,.326,inkBrown,.00114,'卫生所 · 门牌校名')
 plate_label(f,'浑南校区卫生所',11.637,-.059,z+1.94,.803,.093,inkBrown,.00191,'卫生所 · 门牌（示意）')
 # At entry, provide a handrail and a shallow return on the garden side of the steps.
 rampStart=-5.5;rampEnd=5.989
 def runTop(a):return .148+(z-.148)*(a-rampStart)/(rampEnd-rampStart)
 p=[(rampStart,.034),(rampEnd,.034),(rampEnd,z),(rampStart,.148)]
 shape(f,p,-.234,1.69,bkWarm)
 for y in (-.288,-1.874):
  for x in np.linspace(rampStart,rampEnd,12):
   tube(*f.xy(x,y),runTop(x)-.018,.023,.878,nickel,12)
  for v in [.378,.849]:f.pipe((rampStart,y,.148+v),(rampEnd,y,z+v),.026,nickel,16)
 # Continuous upper white surround on south side.
 U0=f.off(0,-.632)
 U0(18.19,.248,h-.459,38.148,.834,.392,medCream)
 U0(18.19,.246,h-.476,38.171,.899,.037,bkDrip)
 U0(18.174,.247,h-.069,38.111,.836,.713,medCream)
 U0(18.174,.233,h+3.174,38.145,.821,.833,medCream)
 U0(36.687,.26,h+.631,.918,.831,2.569,medCream)
 bkStripWindow(U0,17.793,.022,h+.64,36.85,2.539,32,medGlaze,False,.644)
 for j in range(33):
  u=-.624+36.836*j/32
  if j%4==0 or j in (3,17,21,29):
   U0(u,.331,h+.644,.293,.636,2.535,iron)
   U0(u,.014,h+.644,.271,.096,2.535,bkDrip)
  if u>16.29 and j!=32:bkShades(U0,u+.568,.122,h+.638,1.149,2.534,U(0.,1.))
 U0(18.179,.263,t-.241,38.184,1.028,.208,medLab)
 U0(18.179,.267,t-.057,38.197,1.095,.152,bkDrip)
 U0(18.234,.229,h-.446,38.154,1.219,.062,iron)
 medSide(f,37.204,45.388,h-.341,t,[(40.104,44.832,h+.982,h+3.016,4,False)])
 # The long upper box turns around the west end.
 west=f.off(0,0,-pi/2)
 medSide(west,-13.875,.007,z,h-.329,[(-4.827,.006,z+.867,z+2.945,4,False)])
 wg=west.off(.63,-.721)
 medSide(wg,-8.534,0.,h-.463,t-.162,[(-6.933,.0,h+.64,h+3.174,6,True)],.888,medCream)
 wg(-4.283,.361,t-.163,8.591,.975,.228,bkDrip)
 medSide(west,-13.827,-7.891,h-.349,t,[])
 for mh in [h-.266,t-.273]:
  f(1.847,3.663,mh,5.344,8.859,.233,medTile if mh<h else roofSkin)
  f(18.416,-.329,mh,36.924,1.277,.218,medTile if mh<h else roofSkin)
 for q in (-1,1):
  qf=f.off(45.37,0,pi/2) if q>0 else f.off(0,13.759,pi)
  a,b=(0,13.831) if q>0 else (-33.28,0)
  n=3 if q>0 else 6
  sw=(b-a)/n
  medSide(qf,a,b,z,t,[(a+sw*(j+.165),a+sw*(j+.82),hi+.955,hi+3.061,3,False)for hi in (z,h)for j in range(n)])
 for off in (-.04,13.875):bkParapet(f.off(0,off),0.,45.429,t,.287,.183,medLab)
 for q in (0.,45.338):bkParapet(f.off(q,0,pi*.5),.0,13.854,t,.288,.196,medLab)
 flush('卫生所 · 转角框窗、悬挑浅石面、后退门廊和扶手',.0019)
def medRear():
 # North and middle wing, lower crossbar linking to the clinic.
 t=medT
 p=[(412.803,412.03),(424.869,412.03),(424.869,459.74),(382.37,459.74),(382.37,447.47),(412.261,447.47),(412.261,439.51),(379.441,439.51),(379.441,425.27),(412.803,425.27)]
 # A height break is legible along the two short bars in the aerial.
 for v0,hi0,v1,hi1 in [(412.033,medB,459.728,4.48)]:
  poly(p,.064,bkMaroon,hi1-.066)
  poly(p,hi1-.021,roofSkin,.096)
 for i,f,L in edgeframes(p):
  if not i:continue
  bkParapet(f,-L*.5,L*.5,4.542,.581,.204)
  p0=L/max(1,round(L/5.234))
  for k in range(round(L/p0)):
   x=(k+.5)*p0-L/2
   if i in (7,9) or (i==1 and k%4==0):continue
   bkStripWindow(f,x,-.087,1.43,p0*.66,2.066,3,bkGlass,False,.566)
  f(0,-.019,.086,L,.151,.447,dkgran)
 # Service housings on the stepped roof, positioned at visible offsets.
 for a,b,w,d,h in [(396.505,453.039,14.52,5.137,2.317),(418.246,433.02,9.825,10.049,1.692),(397.88,408.661,12.412,5.95,1.772)]:
  base=t if b<410 else 4.555
  box(a,b,base,w,d,h,bkPale);box(a,b,base+h,w+.24,d+.271,.108,zinc)
  for j in range(3):louver(Face(a,b-d*.5),2.304*(j-1),-.044,base+.366,1.855,.83,bkDrip)
 for a,b,ct in [(389.22,449.145,6),(393.11,431.985,5),(414.62,422.588,3),(412.11,404.237,2)]:
  for j in range(ct):bkHVAC(Face(a+3.471*j,b),t if b<408 else 4.555,.91)
 for j in range(5):bkVent(Face(391.273+j*2.193,435.166),4.554,.23)
 for y in (421.397,443.461):
  tilezone(379.443,412.661,y-2.363,y+2.354,.144,.12,bkWarm)
 flush('卫生所 · 三翼屋面、矮墙及独立机座',.002)
medExterior(medW)
medRear()

medSeam=shade('卫生所 · 压线皮革',(.327,.246,.148),.59,0,.163,.008,.000059)
medTrim=shade('卫生所 · 扶手包边',(.439,.364,.247),.58,0,.1,.004,.00006)
medIndigo=shade('卫生所 · 蓝色塑料',(.032,.048,.331),.366)
medLinen=shade('卫生所 · 透白棉布',(.788,.789,.79),.639,0,.194,.0017,.00018)
medScreen=shade('卫生所 · 深灰小屏',(.036,.083,.091),.258,.314)
medLight=shade('卫生所 · 窗台人造石',(.839,.841,.816),.29,.084,.078,.071,.00028)
def medArm(f,x):
 # A curled and tapered padded arm, upholstered across its top. The recess actually opens down into the arm.
 def row(y,z,w,d):
  return [f.at(x+a,y,z+b)for a,b in ringbox(w,d,min(.059,.437*w,.371*d),7)]
 rows=[row(y,z,w,d)for y,z,w,d in ((.396,.507,.114,.154),(.379,.512,.138,.198),(.334,.513,.18,.237),(.155,.502,.193,.258),(.022,.497,.195,.253),(-.084,.499,.193,.26),(-.211,.512,.193,.274),(-.329,.504,.188,.286),(-.422,.493,.172,.276),(-.459,.498,.158,.237),(-.482,.497,.134,.18),(-.506,.494,.085,.084))]
 loft(rows,medCaramel)
 soft_rect(f,x,-.002,.069,.174,.797,.358,.048,.021,medCaramel,7)
 soft_rect(f,x,.061,.029,.168,.756,.167,.043,.008,medCaramel,7)
 for k in (-1,1):
  pts=[(x+k*.068,v,h)for v,h in [(.332,.606),(.242,.618),(.137,.623),(.029,.611),(-.114,.621),(-.216,.637),(-.321,.637),(-.389,.617),(-.424,.593)]]
  path3(f,pts,.0014,medTrim,8)
def medCuff(f):
 lathe(f,0,-.262,0,[(.048,.558),(.052,.598),(.052,.643),(.057,.646),(.058,.651),(.056,.654),(.049,.654),(.048,.652),(.047,.643),(.045,.567)],black,50,False)
 tube(*f.xy(0,-.262),.561,.046,.006,piano,44)
 wire_ring(f,0,-.262,.652,.055,.0028,nickel,48,9)
def medSofa(f):
 for q in (-1,1):
  for t in (-1,1):tube(*f.xy(q*.311,t*.29),0,.037,.053,iron,13)
 soft_rect(f,0,-.011,.039,.666,.828,.314,.067,.029,medCaramel,7,dy=-.012)
 soft_rect(f,0,.129,.286,.553,.585,.156,.101,.056,medBlue,9)
 # Curved, split backrest. Use a series of cross sections rather than a cube with a flat face.
 rows=[]
 for zz,dy,wd,th in [(.319,.155,.404,.084),(.325,.146,.483,.124),(.363,.168,.531,.176),(.522,.219,.554,.214),(.718,.26,.552,.251),(.807,.282,.54,.237),(.834,.291,.509,.186),(.846,.302,.419,.125)]:
  rows.append([f.at(a,dy+b-a*a*.536,zz)for a,b in ringbox(wd,th,.072,9)])
 loft(rows,medBlue)
 soft_rect(f,0,.301,.827,.528,.241,.24,.078,.061,medBlue,12,dy=.046,dd=-.012)
 soft_rect(f,0,-.134,.299,.532,.635,.139,.072,.034,medBlue,7)
 for q in (-1,1):
  path3(f,[(q*xx,-.053+t*.048,.432+.005*sin(pi*t/4))for t,xx in enumerate([.249,.252,.252,.25,.25])],.00125,medBlue)
 # Thin chromed rail, blue collars and bent hooks visible above the backrest in the reference view.
 x=.357
 tube(*f.xy(x,.325),.279,.0101,.879,nickel,13)
 for hh in (.723,1.013):tube(*f.xy(x,.325),hh,.016,.066,medIndigo,19)
 for q in (-1,1):
  path3(f,[(x,.325,1.121),(x+q*.041,.325,1.129),(x+q*.063,.325,1.104),(x+q*.049,.325,1.073),(x+q*.03,.325,1.089)],.0035,nickel,9)
def medTable(f):
 # Local construction relative to the floor, placed as a linked assembly.
 for q in (-1,1):
  for k in (-1,1):
   soft_rect(f,.31*q,.792*k,.015,.061,.067,.659,.008,.004,medWood)
   f(.31*q,.792*k,.003,.074,.075,.026,bkDrip)
  f(.309*q,0,.202,.051,1.588,.084,medWood)
  f(0,.785*q,.138,.618,.063,.071,medWood)
 f(0,0,.551,.704,1.849,.069,medWood)
 soft_rect(f,0,0,.619,.732,1.876,.079,.028,.011,white)
 # Cloth falls over both ends. Variable drop at the edge and irregular waves run along the drape.
 vs=[];fs=[]
 for i in range(55):
  a=i/54;x=.761*(a-.5)
  for j in range(53):
   t=j/52;d=abs(t-.5)*2;sgn=1 if t>.5 else -1
   y0=min(.934,1.211*d)
   s0=max(0.,d-.776)/.224
   y=sgn*(y0+.058*s0**.48+.013*sin(23*a+.33*d)*s0+.006*sin(51*a+2*d)*s0)
   v=.704+.003*sin(a*15+t)*cos(y*27)+.002*sin(y*17)
   v-=.128*s0*(1.+.05*sin(a*17)+.097*cos(a*4))
   vs.append(f.at(x,y,v))
   if i and j:
    p=i*53+j;fs.append((p-54,p-1,p,p-53))
 B.add(vs,fs,medLinen)
 soft_rect(f,0,.668,.708,.406,.242,.056,.059,.023,roofBlack,8,dy=.006)
def medStainlessTable(f,z):
 for k in (-1,1):
  for j in (-1,1):
   x=.322*k;y=.221*j
   tube(*f.xy(x,y),z+.064,.013,.873,nickel,11)
   roundel(f,x,y,z+.047,.042,black,18,.028)
   f(x,y,z+.044,.043,.051,.052,nickel)
  for q in (.67,.756,.869):
   f.pipe((.322*k,-.217,z+q),(.322*k,.217,z+q),.009,nickel,9)
   f.pipe((-.325,.219*k,z+q),(.322,.219*k,z+q),.009,nickel,9)
 for q in (.176,.661,.781):
  f(0,0,z+q,.659,.457,.017,nickel)
  f(0,0,z+q+.017,.612,.412,.014,iron)
 soft_rect(f,0,-.008,z+.82,.39,.27,.083,.047,.014,medLight)
 f(-.045,.027,z+.901,.182,.086,.008,medScreen)
 for i in range(5):f(.023-.033*i,-.071,z+.905,.021,.022,.005,iron)
def medSampleRooms(f):
 # Furnished sample is set against two south windows, the adjacent openings stay clear to give the hall depth.
 for k,(a,b,depth)in enumerate([(13.752,27.563,7.428),(-.006,16.379,7.131)]):
  z=medU if k else medB
  ceiling=8.616 if k else medU-.414
  xx=(a+b)/2;span=b-a
  for q in (-1,1):
   x=xx+q*span/2
   if not (q<0 and k):
    f(x,depth*.5-.178,z,.19,depth+(.268 if k else 0),ceiling-z,warmW)
    f(x-.11*q,depth*.5,z,.047,depth,.101,bkDrip)
  f(xx,depth,z,span,.233,ceiling-z,warmW)
  f(xx,depth-.132,z,span,.047,.106,dkgran)
  bkDoor(f,b-1.45,depth-.164,z,1.134,2.31)
  for i in range(4):
   x=a+span*(i+.5)/4
   for v in (2.251,5.58):
    ceiling_light(f,x,v,ceiling)
    fit_lamp('卫生所 · 灯盘',f,x,v,ceiling-.067,41,.521,.521,(1.,.981,.961))
  if k:
   bkRail(f,7.979,-.104,z,15.908,1.13,nickel,nickel)
   bkRail(f.off(-.128,3.446,pi/2),0,0,z,7.054,1.13,nickel,nickel)
   for j in (3,8,12):
    f(j*1.151-.632,-.087,z,.53,.555,ceiling-z,warmW)
   for j in range(15):
    u=(j+.5)*36.836/32-.624
    y0=U(.613,1.371)
    if j==9:y0=.287
    t=3.168-y0
    f(u,-.424,z+t,1.132,.026,y0,medShade)
    f(u,-.424,z+t-.019,1.136,.042,.027,apron)
    f(u,-.421,z+3.19,1.141,.154,.123,opalm)
   table=prefab("卫生所 · 家具与床单",medTable)
   for j in range(8):
    x=1.224+j*1.821
    place("卫生所 · 家具与床单",table,f.off(x,1.326,pi),z)
    a0=x-.912
    soft_rect(f,a0,.631,z,.584,.524,.798,.087,.032,bkSoffit)
    soft_rect(f,a0,.631,z+.767,.589,.538,.195,.077,.062,medShadow)
    soft_rect(f,a0,.607,z+.948,.467,.396,.045,.073,.012,white)
   medStainlessTable(f.off(8.152,2.804,-.18),z)
  else:
   for a0,b0 in ((14.148,20.257),(20.772,27.272)):
    f((a0+b0)/2,.264,z+.791,b0-a0+.061,.493,.061,medLight)
    f((a0+b0)/2,.389,z+.003,b0-a0,.072,.792,warmW)
   f(20.507,.445,z,.516,.361,ceiling-z,warmW)
   # Render-facing walls retain full window recesses.
   for x,c in ((14.063,.213),(27.376,.205)):
    f(x,.34,z,c,.281,ceiling-z,warmW)
   f(20.66,.37,z+2.871,13.563,.119,ceiling-z-2.871,warmW)
   soft_rect(f,20.662,.436,z+.245,12.99,.175,.353,.022,.011,pvc)
   for i in range(144):f(14.22+i*.09,.542,z+.269,.028,.094,.285,pvc)
 bkSoftNormals(flush('卫生所 · 窗下墙、栏杆、半降卷帘和浅色床单'),[medLight,medShadow,white,medWood])
 bkSoftNormals(table,[medLinen,white,roofBlack,medWood])
 arm=bkSleeveCut(prefab('卫生所 · 连排扶手',medArm,0.),0,-.262,.052,.544,.816,black)
 bkSoftNormals(arm,[medCaramel],61)
 rim=prefab('卫生所 · 杯托内衬',medCuff)
 chair=prefab('卫生所 · 青色休息椅',medSofa)
 bkSoftNormals(chair,[medCaramel,medBlue],57)
 for r in range(2):
  for q in (-1,1):
   for j in range(7):
    x=20.551+q*(.865+.719*j)
    g=f.off(x,1.349+2.159*r,pi)
    place('卫生所 · 共用扶手',arm,g,medB)
    place('卫生所 · 内衬与金属包口',rim,g,medB)
    if j<6:place('卫生所 · 分段软座',chair,g.off(-.3595*q,0),medB)
 report['clinic']={'visible_wings':3,'clinic_levels':2,'south_plane':398.32,'south_roof':medT,'exam_beds':8,'chairs':24,'source':'https://hospital.neu.edu.cn/2021/0713/c8266a201251/page.htm','approximation':'按外立面窗型匹配两个室内样段，房间位置及设备数量未核'}
medSampleRooms(medW)

def medGarden(f):
 # Southwest walk, small west garden and grass strips at the two courts.
 poly([f.xy(u,v)for u,v in [(-5.4215,-3.238),(42.82,-3.238),(43.84,-2.69),(44.799,-1.982),(46.3475,-.576),(46.3475,-.014),(-5.4215,-.014)]],.014,bkWarm,.134)
 f(-7.652,8.753,.018,4.677,23.033,.129,bkWarm)
 # The short lane breaks this pavement at 425.11–430.19. Give it a return on each side.
 for y1,y2 in [(406.182,417.131),(417.132,424.682),(430.563,439.037),(439.038,449.989),(449.99,460.94)]:
  box(367.873,(y1+y2)/2,.016,16.862,y2-y1,.121,sidewalk)
 for x,y,w,d in [(404.871,396.853,21.653,1.668),(365.9,405.566,8.473,4.538),(376.453,405.461,4.252,11.281),(372.363,421.092,9.165,5.935),(370.125,444.827,13.658,25.336)]:
  g=Face(x,y)
  bed(g,0,0,w,d,.267,green,.137,bkSand)
  if d>3.:
   for j in range(max(1,round(d/4.473))):plant(x+U(-1.124,1.125),y+d*((j+.5)/max(1,round(d/4.473))-.5),U(3.311,6.46),.271,.617,pick([0,1,2]))
  for i in range(round(w/.672)):plant(x-w/2+.514+i*.634,y-.362*d,U(.44,.829),.273,.918,3)
 for u in (20.772,33.56):
  bench(f.off(u,-2.416),.149)
 for y in (404.885,423.116,445.939,457.09):
  a=Face(359.778,y)
  tube(a.x,a.y,.138,.106,3.549,iron,16,.061);a(0,0,3.673,.532,.271,.084,bkDrip)
  a(0,0,3.652,.493,.232,.038,fixture)
 flush('卫生所 · 门前花岗岩板和矮边种植区',.003)
medGarden(medW)
