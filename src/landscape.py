"""Footways and planting around the four folds, tied to the door and road coordinates.
The old eastern crosswalks stopped at a blank end wall. The doors are at the ends of the slots."""
col('43  生活服务中心  |  入口铺地、树池、后勤边庭与宿舍街')
replace('服务中心旧花池与错位铺装',lambda o:o.name=='生活中心 · 入口广场与后勤边庭')
region(-292.716,-134.19,-162.514,-60.632)
svcPave=modular('服务中心 · 小料灰麻石',(.313,.299,.276),(.108,.091,.07),.565,.282,.0032,.5,.114,False,rough=.712,relief=.0011)
svcWorn=modular('服务中心 · 阴角深灰砖',(.158,.145,.131),(.076,.063,.053),.482,.243,.0029,.5,.164,False,rough=.68,relief=.0017)
svcGrass=shade('服务中心 · 冷季草',(.129,.172,.044),.913,noise=.489,scale=1.612,bump=.0044)
svcRed=varnish(shade('户外设施 · 红色烤漆',(.323,.018,.009),.388,.214,.264,.053,.00041),.373,.142)
svcT=shade('树木支架 · 旧松木',(.173,.091,.034),.616,noise=.487,scale=.051,bump=.00057)
def stakedTree(x,y,z,h,sl=.627,typ=0):
 plant(x,y,h,z,sl,typ)
 f=Face(x,y,U(-pi/3,pi/3))
 for i in range(3):
  a=i*tau/3;u,v=cos(a),sin(a)
  f.pipe((u*.834,v*.834,z+.009),(u*.096,v*.096,z+1.421),.031,svcT,9)
  f.pipe((u*.273,v*.273,z+1.076),(.273*cos(a+tau/3),.273*sin(a+tau/3),z+1.076),.022,svcT,8)
 tube(x,y,z+.006,.092*h/7,.766,pvc,15,.086*h/7)
 for k in range(3):tube(x,y,z+1.3+.031*k,.128,.017,darkfoot,20)
def hydrant_neu(f,z):
 lathe(f,0,0,z,[(.147,.0),(.147,.037),(.092,.037),(.088,.079),(.08,.571),(.099,.589),(.136,.602),(.136,.628),(.113,.628),(.093,.678),(.043,.71),(.037,.711),(.037,.763)],svcRed,28)
 for j in [0,1,2]:
  g=f.off(0,0,j*tau/3)
  g.pipe((0,0,z+.473),(0,-.147,z+.473),.062,svcRed,21)
  g.pipe((0,-.136,z+.473),(0,-.163,z+.473),.077,svcRed,21)
  g.pipe((0,-.164,z+.473),(0,-.192,z+.473),.059,apron,14)
  g.pipe((0,-.193,z+.473),(0,-.231,z+.473),.028,svcRed,6)
  path3(g,[(.042,-.182,z+.458),(.053,-.157,z+.314),(.039,-.086,z+.28),(.02,-.044,z+.406)],.004,iron)
def svcBoard(g,z,title):
 for q in [-1,1]:
  g(q*1.083,0,z,.093,.131,2.164,satin)
  g(q*1.083,0,z,.233,.451,.097,gran)
 g(0,0,z+.597,2.443,.091,1.449,iron)
 g(0,-.061,z+.633,2.378,.037,1.377,white)
 g(0,-.093,z+1.73,2.377,.014,.278,pineGreen)
 g.label(title,0,-.104,z+1.871,.143,pvc,.002,'生活服务中心 · 公示牌')
 for j in range(6):
  u=(j-2.5)*.379
  g(u,-.093,z+1.537,.355,.009,.149,pick([pineGreen,aquaInfo]))
  for k in range(11):
   g(u,-.095,z+.741+k*.071,.306,.011,.009,iBlk)
  if j%2:g(u,-.094,z+.76,.323,.019,.321,aquaInfo)
 g(0,-.043,z+2.169,2.704,.475,.093,pineGreen)
 g.sheet(0,-.113,z+.634,2.381,1.369,clear)
aquaInfo=shade('服务中心 · 公示栏浅绿',(.053,.342,.216),.411)
iBlk=shade('服务中心 · 公告蓝墨',(.034,.103,.135),.483)
def service_landscape():
 # Paving terminates before the bicycle bays at the north edge of the dormitory street.
 y0=-158.731;y1=-60.735;x0=-292.27;x1=-134.96
 poly([(x0,y0),(x1,y0),(x1,y1),(-290.348,y1),(-290.961,-61.178),(-291.639,-61.862),(x0,-62.741)],.048,svcPave,.111)
 for u in (-259.611,-178.506):
  tilezone(u-2.711,u+2.711,-71.779,-60.779,.164,.02,tread)
  for q in [-1,1]:tilezone(u+q*2.73-.141,u+q*2.73+.141,-71.779,-60.745,.165,.024,svcWorn)
  g=Face(u,-66.892,pi/2)
  grate(g,0,0,.165,.179,4.912)
  for q in [-1,1]:
   curbpost(g,4.96,1.775*q,.164,.898)
   curbpost(g,4.96,.71*q,.164,.898)
  for k in [-1,1]:
   # Bicycle pockets only along the curb, keeping the entrance clear.
   pos=u+8.831*k
   if u>-181 and k==1:continue
   f=Face(pos,-69.189,pi)
   rack(f,10,.159,.812);rowbikes(f,10,.163,.812,.913)
 for l,r in [(-289.13,-263.51),(-255.82,-225.97),(-223.43,-182.67)]:
  f=Face((l+r)*.5,-64.451)
  bed(f,0,0,r-l,5.288,.188,svcGrass,.392,iGran)
  n=max(3,round((r-l)/6.716))
  for j in range(n):
   x=l+(r-l)*(j+.5)/n
   if j%3!=2:stakedTree(x+U(-.271,.272),-64.722,.191,U(3.433,5.48),.623,1 if j%2 else 0)
   for p in range(5):plant(x-1.833+p*.886,-62.992+U(-.241,.244),U(.379,.633),.191,.899,3)
  lamp(f.off((r-l)/2-1.163,-1.336),.19,3.896)
  bin2(f.off((r-l)/2-1.471,-3.314),.159)
 for x in (-234.91,-212.466,-203.152):
  bench(Face(x,-68.021),.159,2.184)
 # Northeast lawn in the image, flanked by the east approach and the north walk.
 f=Face(-155.461,-71.841)
 bed(f,0,0,36.661,18.366,.186,svcGrass,.432,gran)
 for j in range(6):
  stakedTree(-171.733+U(-.247,.321)+2.029*j,-79.186+U(-.221,.272),.188,U(3.079,4.785),.553,j%2)
 for i in [-1,1]:
  for j in range(37):
   x=-172.632+.91*j
   if i>0 and j%4==0:continue
   plant(x,-71.848+i*8.718,U(.162,.315),.189,.937,3)
 for y in [-63.849,-75.165]:
  stakedTree(-137.946,y,.191,4.376,.614,1)
 for j in range(2):
  g=Face(-162.132+j*2.686,-81.66,pi-.047)
  svcBoard(g,.159,['文明就餐','校园生活'][j])
 for k in (0,1):
  g=Face(-172.563+k*8.471,-93.537)
  rack(g,7,.16,.819);rowbikes(g,7,.166,.819,.897)
 hydrant_neu(Face(-138.633,-81.677,pi/2),.159)
 hydrant_neu(Face(-176.011,-70.167),.159)
 # End-wall holes sit above a clear drip strip. The walking surfaces join the slots between the four sheds.
 for j,y in enumerate([-94.019,-115.683,-137.151]):
  a,b=[(-176.16,x1),(-153.47,x1),(-162.081,x1)][j]
  tilezone(a,b,y-1.206,y+1.206,.167,.031,tread)
  for q in [-1,1]:
   tilezone(a,b,y+q*1.261-.096,y+q*1.261+.096,.163,.017,svcWorn)
   curbpost(Face(-136.48,y),0,q*1.689,.159,.944)
  grate(Face(-141.33,y),0,0,.166,.227,2.17)
 for j,(l,r)in enumerate([(-110.819,-97.993),(-132.639,-119.927),(-156.071,-142.216)]):
  cy=(r+l)/2
  f=Face(-138.611,cy,pi/2)
  bed(f,0,0,r-l,3.292,.191,green,.29,gran)
  for k in [-1,1]:
   stakedTree(*f.xy(k*3.716,.023),.194,U(4.414,6.112),.612,(k+1)//2)
   for i in range(5):plant(*f.xy(k*3.661-1.776+i*.911,-.98),U(.428,.741),.198,.849,3)
  lamp(f,.195,4.034)
  if j<2:bin2(f.off(2.071,2.08,pi),.159)
  for k in (0,1):
   bench(f.off(-3.37+6.847*k,2.638,pi),.159)
  for t1 in (-1,1):curbpost(f,t1*5.718,3.743,.16,.832)
 for j in (0,1,2,3):
  y,d,pts=folds[j];x=pts[-1][0]
  f=Face(x+.453,y,pi/2)
  grate(f.off(.0,0,pi/2),0,0,.162,.176,d-1.217)
  if j not in (0,3):
   f(0,-.395,.136,d-.334,.577,.038,svcWorn)
   for i in range(7):curbpost(f,(i-3)*2.418,-1.024,.166,.691)
 # South edges of the kitchen, pedestrian entry aprons and cycle bays are staggered.
 for u in [-240.931,-211.552,-178.188]:
  tilezone(u-2.627,u+2.627,-162.524,y0-.01,.152,.114,tread)
  grate(Face(u,-159.481,pi/2),0,0,.153,.177,4.798)
  for q in [-1,1]:curbpost(Face(u+2.258*q,-161.994),0,0,.154,.765)
 # Narrow service court on the west: granite edging, protected vents and yard posts.
 for i in range(4):
  x=-271.646-3.313*i
  box(x,-105.137,.151,.223,13.049,.067,gran)
  box(x,-105.137,.212,.096,13.058,.046,zinc)
  for y in (-97.164,-113.009):curbpost(Face(x,y),0,0,.162,.743)
 for y in [-102.013,-109.133]:
  bin2(Face(-285.591,y,-pi/2),.159)
 hydrant_neu(Face(-286.018,-110.446),.159)
 for y in [-68.714,-94.066,-116.691,-140.66,-156.391]:
  lamp(Face(-290.624,y),.16,4.316)
 flush('生活服务中心 · 按入口退线的步道、绿地、非机动车停放与树池')
iGran=gran
service_landscape()
