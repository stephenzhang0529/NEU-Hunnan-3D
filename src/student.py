"""Student Centre, second floor, service hall. Room 203, from the official room diagram and January opening photographs."""
col('35  学生中心  |  203 师生事务服务大厅')
hall=Face(-85.52,-201.93)
W203=49.41;w203=W203/14
H203=(15.75-.726)/3;z203=H203+.208
sxClay=timber_finish('学生中心 · 原木竖纹',(.566,.389,.151),(21.12,23.773,1.362),.391,.132)
paleAsh=timber_finish('学生中心 · 浅色白蜡木',(.579,.411,.156),(1.752,20.74,23.26),.317,.184)
vanilla=shade('学生中心 · 奶白石英石',(.843,.819,.767),.219,noise=.117,scale=.0036,bump=.000106)
yell=varnish(shade('高椅 · 亮黄色 ABS',(.896,.62,.005),.32),.286,.201)
lemon=shade('蜂巢 · 琥珀黄地胶',(.649,.357,.003),.41,noise=.111,scale=.038,bump=.000178)
resin=shade('蜂巢 · 珍珠白地胶',(.536,.562,.57),.311,noise=.145,scale=.021,bump=.000146)
mustard=shade('休息区 · 暖黄皮革',(.721,.403,.026),.606,noise=.213,scale=.006,bump=.00043)
grape=shade('休息区 · 烟紫色皮革',(.224,.196,.218),.637,noise=.249,scale=.007,bump=.00048)
chairGray=shade('高椅 · 铅灰漆',(.221,.225,.241),.389)
canopyCream=shade('蜂巢 · 乳白吸声吊顶',(.581,.578,.539),.684,noise=.128,scale=.018,bump=.00038)
edgeRust=shade('蜂巢 · 铁锈红包边',(.273,.035,.017),.398,.297)
ledHoney=make('蜂巢 · 白光线性灯',(.964,.971,1.),.261,emit=9.841)
navBg=make('导览屏 · 浅蓝',(.404,.584,.898),.301,emit=.636)
navBand=make('导览屏 · 靛蓝',(.028,.033,.247),.263,emit=.437)
navType=make('导览屏 · 高亮白',(.879,.893,.949),.218,emit=2.41)
navMag=make('叫号机 · 紫红',(.263,.013,.426),.267,emit=1.178)
def service_pot(f,u,v,z,sc=1.):
 o=pot(f,u,v,z,sc)
 for sl in o.material_slots:
  if sl.material==charcoal:sl.link='OBJECT';sl.material=opalm
 return o
run('student_site')
col('35.1  学生中心  |  二层窗口与休息等候区')
def hall_exterior():
 x0=-102.24;y=-201.93;x1=x0+66.13;x2=x0+16.72;T=y-53.93
 plan0=[(x2,y-16.8),(x0+58,y-16.8),(x0+58,y-26),(x0+63.25,y-26),(x0+63.25,T),(x1,T),(x1,y),(x2,y)]
 perimeter_shell(plan0,.09,15.426,scMasonry,.391,(6,))
 floor=z203
 for k in range(3):poly([(b,c-.009 if c==y else c) for b,c in plan0],.194+k*H203-.167,cement,.168)
 cuts=[];f=hall.off(W203,0,pi)
 for j in range(14):
  c=w203*(j+.5);h=H203-1.82;w=w203*.567
  cuts.append((c-w/2,c+w/2,H203+.981,H203+.981+h))
  window_grille(f,c,.046,H203+.981,w,h,iron,clear,2,.656)
  for sg in [-1,1]:
   f(c+sg*(w+.197)/2,-.149,H203+.966,.218,.311,h+.047,red)
   f(c+sg*(w+.21)/2,.57,floor,.217,.457,H203-.241,opalm)
  f(c,-.157,H203+.871,w+.398,.411,.113,cap)
  f(c,.441,H203+.882,w+.126,.584,.102,vanilla)
  f(c,-.124,H203+.978+h,w+.419,.235,.151,red)
  f(c,.459,H203+.902+h,w+.258,.513,.174,opalm)
  for k in range(2):service_pot(f,c+(k-.5)*.796,.552,H203+.985,.445)
 scBayNorth(f,cuts)
 trimmed_wall(f,0,W203,.013,15.54,cuts,scMasonry,.371)
 trimmed_wall(f,.224,W203-.258,floor,floor+4.238,cuts,warmW,.203,.369)
 hall(W203*.5,-8.299,floor-.041,W203-.676,16.02,.039,resin)
 hall(W203*.5,-8.281,floor+4.131,W203-.69,15.98,.097,roofBlack)
 for t in [-1,1]:
  hall(W203/2+t*(W203/2-.463),-8.381,floor,.137,15.887,4.18,opalm)
 trimmed_wall(hall,0,W203,floor,floor+4.28,[(1.13,3.27,floor,floor+2.768),(42.262,44.402,floor,floor+2.768)],sxClay,.192,-15.108)
 for a,b in [(.027,1.13),(3.27,42.262),(44.402,49.373)]:strip(hall,a,b,-14.900,floor,.143,.123,iron)
 for u in [2.2,43.332]:
  entry(hall.off(u,-14.993,pi),0,.0,floor,2.152,2.768,iron,clear)
  hall(u,-15.687,floor-.047,3.18,1.21,.053,pStone)
  hall(u,-15.679,floor+2.834,3.18,1.327,.094,warmW)
  hall(u,-16.245,floor,3.19,.191,2.937,opalm)
  for k in [-1,1]:hall(u+k*1.579,-15.686,floor,.183,1.274,2.877,warmW)
  ceiling_light(hall,u,-15.583,floor+2.83,.737,.49)
  fit_lamp('203 · 门厅',hall,u,-15.580,floor+2.696,37,.861,.368)
  hall(u,-14.861,floor+2.891,.373,.069,.134,legexit)
  hall.off(u,-14.812,pi).label('安全出口',0,0,floor+2.96,.059,white,.001)
 hall(W203/2,-14.793,floor+3.847,W203,.481,.441,sxClay)
 for j in range(10):ceiling_disc(hall,2.285+j*4.937,-14.704,floor+3.821)
 flush('学生中心 · 西北翼楼板、二层窗台与墙面',.0022)
hall_exterior()

def ceiling_cell(f,r,em):
 if not em:
  f.plate([(r*cos(a*pi/3),r*sin(a*pi/3))for a in range(6)],.023,.068,edgeRust)
  f.plate([((r-.028)*cos(a*pi/3),(r-.028)*sin(a*pi/3))for a in range(6)],.017,.037,canopyCream)
 else:
  for j in range(6):
   a=pi*(j+.5)/3
   q=f.off(r*.812*cos(a),r*.812*sin(a),a+pi/2)
   q(0,0,-.168,r*.993,.129,.164,graphite)
   q(0,0,-.173,r*.967,.099,.018,ledHoney)
 for j in (0,2,4):tube(*f.xy(r*.804*cos(j*pi/3),r*.804*sin(j*pi/3)),.029 if not em else -.069,.006,.659 if not em else .736,iron,7)
hexCell=[prefab('六边形吊顶模块',ceiling_cell,.734,typ)for typ in (0,1)]
def canopy_and_floor():
 f=hall;z=z203
 for i in range(39):
  u=1.711+i*1.198
  for j in range(9):
   v=-2.349-(j+.5*(i%2))*1.383
   if i>34 and j>5:continue
   lit=((i*2+j)%5==0 and not(i%3==2 and j%3==1))
   place('203 · 六边形灯'if lit else '203 · 吸声体',hexCell[int(lit)],f.off(u,v),z+3.516+(.045 if (i+j)%3==2 else 0.))
   if lit and j%2==0:fit_lamp('203 · 蜂巢漫射',f,u,v,z+3.278,166,1.063,1.131,(.973,.967,1.))
 for t in (1,-1):
  f(W203/2,-8.217+6.351*t,z+3.72,W203-.897,.093,.114,iron)
  f(W203/2,-8.217+6.351*t,z+3.69,W203-.897,.047,.054,ledHoney)
 for i in range(9):
  x=2.6+i*5.366
  for t in [-1,1]:fit_lamp('203 · 线光反射',f,x,-8.124+t*6.286,z+3.217,121,3.35,1.011,(1.,.951,.881))
 # Honey-yellow floor guides, all individually cut as in the entrance photographs.
 for i in range(91):
  u=1.051+i*.521
  for j in range(24):
   v=-1.013-(j+(i&1)*.5)*.602
   if v<-15.371:continue
   a=(3<i<81 and 2<j<7)or(38<i<82 and abs(j-15+(i&1))<2)or(6<i<41 and 13<j<17)
   b=abs(i-(6+1.08*(22-j)))<1.731 and j>12
   c=abs(i-(73+1.06*(j-14)))<1.759 and j>7
   if a or b or c:
    f.plate([(u+.347*cos(k*pi/3),v+.347*sin(k*pi/3))for k in range(6)],z-.001,.004,lemon)
 flush('203 · 琥珀色六角拼地与深色顶棚灯带')
canopy_and_floor()
def stool203(f,mat):
 lathe(f,0,0,0,[(.214,0),(.217,.009),(.21,.021),(.176,.034),(.09,.048),(.062,.067),(.047,.097),(.044,.357),(.032,.371),(.032,.647),(.054,.692)],nickel,36)
 wire_ring(f,0,0,.254,.147,.01,nickel,42)
 for k in (-1,1):f.pipe((0,k*.029,.23),(0,k*.147,.254),.011,nickel)
 # One-piece curved seat and lumbar return, with real thickness around the perimeter.
 sections=[(-.198,.663,.3),(-.179,.674,.356),(-.143,.694,.392),(-.077,.701,.409),(.051,.691,.409),(.123,.691,.386),(.157,.709,.383),(.17,.75,.366),(.194,.824,.341),(.214,.931,.319),(.219,.964,.271)]
 rows=[]
 for v,z,w in sections:
  rows.append([f.at(u*w/2,v,z+.017*u*u)for u in np.linspace(-1,1,11)])
 front=[p for ring in rows for p in ring]
 back=[(x,y+.009*(z>.715),z-.011)for x,y,z in front];n=len(front)
 fs=[]
 for j in range(len(rows)-1):
  for k in range(10):
   x=j*11+k
   fs.extend([(x,x+1,x+12,x+11),(x+n,x+11+n,x+12+n,x+1+n)])
 for j in range(10):
  x=n-11+j
  fs.extend([(j,j+n,j+1+n,j+1),(x,x+1,x+1+n,x+n)])
 for j in range(len(rows)-1):
  x=11*j;y=x+10
  fs.extend([(x,x+11,x+11+n,x+n),(y,y+n,y+11+n,y+11)])
 B.add(front+back,fs,mat)
stoolmesh=[prefab('事务中心 · 可调节高椅',stool203,m)for m in (yell,chairGray)]
def staffseat(f):
 tube(f.x,f.y,.087,.037,.338,nickel,14)
 for j in range(5):
  q=f.off(0,0,pi*2*j/5)
  q.pipe((0,0,.14),(.256,0,.073),.024,apron)
  roundel(q,.254,.021,.044,.044,black,16,.051)
 soft_rect(f,0,0,.389,.495,.478,.073,.082,.024,chairGray)
 for k in [-1,1]:
  f(k*.179,.183,.264,.036,.058,.436,pvc)
  f(k*.269,.023,.447,.03,.051,.176,apron)
  f(k*.269,.018,.618,.061,.348,.039,white)
 soft_rect(f,0,.207,.52,.506,.058,.442,.027,.014,pvc,3,dy=.072)
 for j in range(18):f(0,.179+.0036*j,.614+j*.016,.421,.012,.006,apron)
staffData=prefab('事务中心 · 脚轮转椅',staffseat)
def station_pc(f):
 # Screen faces the staff member and a second, smaller tablet faces the visitor.
 soft_rect(f,0,0,.002,.278,.168,.017,.021,.004,iron)
 f(0,.038,.017,.077,.041,.211,iron)
 soft_rect(f,0,0,.167,.569,.047,.377,.014,.009,black)
 f(0,-.024,.198,.544,.006,.329,reflect)
 f(0,.031,.232,.284,.031,.181,iron)
 f(0,.054,.301,.073,.016,.056,apron)
 f(0,-.331,.0,.427,.132,.022,black)
 for j in range(5):
  for i in range(17):f((i-8)*.023,-.331+(j-2)*.023,.021,.021,.019,.006,graphite if 'graphite'in globals()else iron)
 soft_rect(f,.29,-.315,.002,.065,.114,.029,.028,.009,black)
 path3(f,[(.29,-.265,.018),(.273,-.176,.012),(.25,-.122,.012),(.17,.11,.012),(0,.14,.015),(0,.05,.167)],.0032,black)
 soft_rect(f,-.423,-.164,.003,.18,.209,.078,.021,.012,iron)
 f(-.423,-.164,.082,.169,.158,.01,navBg)
 for k in range(3):
  f(.496,-.04,.037+k*.091,.267,.319,.015,iron)
  f(.496,-.019,.053+k*.091,.228,.269,.041,pvc)
  f(.496,.088,.088+k*.091,.138,.051,.008,posts[k])
 for k in [-1,1]:f(.496+k*.138,-.021,.007,.016,.309,.282,iron)
pcmesh=prefab('工作站 · 显示器、键鼠、单据和读卡器',station_pc)

def placard203(f,k):
 # Labels based on the opening-month department list, with no names or contact data.
 labels=['公安处']*3+['学生工作处','研究生院','创新创业学院','学生指导服务中心','学生指导服务中心','辅导员工作室','服务驿站']+['教务处','科研院','计财处','国际处','人事处','安委会','校团委']+['潮汐窗口']
 label=labels[k-1]
 f(0,.057,2.946,.083,.088,1.261,iron)
 soft_rect(f,0,0,2.479,.973,.083,.619,.028,.008,black)
 f(0,-.045,2.519,.915,.018,.548,navBg)
 f(0,-.057,2.974,.92,.014,.103,navBand)
 f.label('东 北 大 学    师 生 事 务 服 务 中 心',0,-.069,3.026,.046,navType,.001)
 f.label('%02d'%k,-.327,-.061,2.874,.109,blueInk,.001)
 f.label(label,.091,-.063,2.874,.096,blueInk,.001)
 f(0,-.058,2.754,.838,.005,.009,white)
 f(0,-.062,2.586,.534,.006,.017,white)
 f(0,.079,2.655,.312,.091,.219,apron)
def transaction(f,w,n,start):
 L=w*n
 f(0,0,.004,L,.507,1.032,sxClay)
 f(0,-.249,.004,L,.031,.109,dkgran)
 f(0,-.273,.96,L,.069,.074,fixture)
 f(0,.004,1.028,L,.761,.118,vanilla)
 f(0,.708,.791,L,1.057,.059,vanilla)
 f(0,-.348,1.021,L,.05,.021,stripe)
 for y in range(ceil(L/.102)):f((y+.5)*.102-.5*L,-.267,.112,.002,.003,.841,oak)
 if start==1:
  f(0,2.587,.037,L+.187,.107,3.882,warmW)
  f(0,2.173,.001,L+.067,.628,.141,dkgran)
  for d in [-1,1]:f(L*.5*d,.922,.002,.108,2.853,3.659,sxClay)
  fit_lamp('203 · 柜台灯带',f,0,1.443,z203+3.27,135,L-.23,.281,(.978,.973,1.))
 for j in range(n):
  x=(j+.5-n/2)*w
  q=f.off(x,0)
  placard203(q.off(0,-.41),start+n-1-j)
  place('事务大厅 · 黄灰高椅',stoolmesh[j%2],q.off(.035,-.814,pi+U(-.148,.119)),z203+.004,(1.118,1.119,1.026))
  place('事务大厅 · 办公椅',staffData,q.off(0,1.623,U(-.102,.117)),z203+.005)
  if start!=1:place('事务大厅 · 接待终端',pcmesh,q.off(-.177,.814,pi),z203+.851)
  else:
   q(-.736,-.037,1.151,.26,.218,.057,reflect)
   q(.618,.016,1.152,.391,.269,.024,iron)
   for jj in range(3):
    q(.451+.162*jj,0,1.165,.016,.258,.231,graphite)
    q(.531+.162*jj,.061,1.173,.102,.14,.173,posts[jj])
   q(.618,.131,1.177,.399,.019,.238,graphite)
  f(x-w*.5,.706,.108,.046,.827,.692,sxClay)
  f(x+w*.5-.063,.074,1.129,.036,.171,.056,nickel)
  for sg in [-1,1]:f(x+sg*w*.492,-.256,.119,.007,.014,.838,timber)
  if start==1:
   f(x+w*.5,.216,.109,.099,.789,2.491,paleAsh)
   f(x+w*.5,.234,2.561,.096,.907,1.163,sxClay)
   b1,b2=((2.761,2.149) if j!=1 else (2.149,2.761))
   shape(q,[(-w*.49,b1),(w*.49,b2),(w*.49,3.701),(-w*.49,3.701)],.226,.086,sxClay)
   f(x,2.291,.086,w-.006,.482,1.479,paleAsh)
   f(x,2.321,1.561,w,.573,.038,vanilla)
   for j0 in range(4):
    xx=x+(.5+j0-2)*w/4
    f(xx,2.04,.134,w/4-.006,.032,1.261,sxClay)
    roundel(f,xx+(-1)**j0*(w/8-.046),2.021,1.259,.021,iron,15,.016)
   f(x,1.953,3.674,w-.21,.069,.04,ledHoney)
def service_counter(f,w,n,start):
 # All local z values refer to the same finished floor in this part.
 global B
 prev=B;B=Batch()
 transaction(f,w,n,start)
 o=B.flush('203 · 第 %d 至 %d 号窗口'%(start,start+n-1),.0034)
 o.location.z=z203
 # Text objects are independent of the batched mesh.
 for ob in list(C.objects):
  if ob.type=='MESH' and ob.name.startswith('生活区 · 导视')and ob.location.z<3.58:ob.location.z+=z203
 B=prev
service_counter(hall.off(23.032,-3.793),2.439,15,4)
service_counter(hall.off(44.467,-6.844,-pi/2),2.101,3,1)

covers=[shade('书脊 · 事务中心 %d'%i,c,.57,noise=.126,scale=.013)for i,c in enumerate(((.588,.054,.033),(.159,.273,.547),(.481,.201,.073),(.644,.432,.214),(.41,.065,.031),(.096,.164,.311)))]
def booklet(f,u,v,z,w,h,m):
 f(u,v,z,w-.002,.141,h,opalm)
 f(u,v-.066,z,w,.023,h,m)
 for k in [-1,1]:
  f(u+k*(w-.003)*.5,v,z,.003,.153,h,m);f(u,v-.079,z+h*(.53+k*.302),w*.922,.007,.01,cap)
 for j in range(4):f(u,v-.079,z+.101+j*.016,.014,.007,.011,opalm)
def books203(f,u,v,z,l):
 size=U(.018,.036);mt=pick(covers);h=U(.198,.264)
 for j in range(int(l/size)):
  if j%6==5:
   h=U(.19,.278);mt=pick(covers)
  booklet(f,u+(j+.5)*size,v+U(-.006,.008),z,size-.0005,h,mt)
def waiting_library(f,z):
 # Two independent book boxes with open cells, small doors and staggered volumes of different widths.
 for i in range(2):
  q=f.off(0,(i-.5)*.311,i*pi)
  for k in range(5):q((k-2)*.447,0,z,.026,.33,1.251,paleAsh)
  for k in range(4):q(0,0,z+.409*k,1.813,.338,.03,paleAsh)
  for x in range(4):
   u=(x-1.5)*.447
   for k in range(3):
    base=z+k*.409+.03
    if (x+2*k+i)%5==0:
     q(u,-.168,base,.408,.029,.371,opalm)
     roundel(q,u-.139,-.184,base+.223,.013,nickel,15,.011)
    elif (x+2*k+i)%4==3:
     if k==2:pot(q,u,-.022,base,.319)
    else:books203(q,u-.201,-.065,base,.397)
def neu_shelf(g,z):
 # Furniture is made from shelf stock, not a free-standing font extrusion. The U uses two bent plywood faces.
 w=3.434
 g(0,0,z,w+.234,.552,.122,paleAsh)
 g(0,0,z+.114,w+.18,.524,.044,paleAsh)
 f=g.off(-1.126,0)
 zz=z+.158;h=1.165
 for k in (-1,1):f(.432*k,0,zz,.093,.349,h,paleAsh)
 shape(f,[(-.468,zz+h-.024),(-.382,zz+h),(.471,zz+.031),(.383,zz)],.177,.354,paleAsh)
 for k in (-1,1):
  f(k*.254,0,zz+.559,.37,.326,.058,paleAsh)
 f=g.off(.012,0)
 f(-.441,0,zz,.102,.349,h,paleAsh)
 for k in (0,1,2):f(0,0,zz+.535*k,.901 if k!=1 else .768,.366,.086,paleAsh)
 for j in range(2):f(-.04+j*.186,.118,zz+.095,.029,.072,.985,paleAsh)
 f=g.off(1.118,0)
 for k in (-1,1):f(k*.418,0,zz+.443,.09,.355,h-.438,paleAsh)
 for j in range(36):
  a,b=(pi+i*pi/36 for i in (j,j+1))
  shape(f,[(r*cos(t),zz+.456+r*sin(t))for t,r in [(a,.462),(b,.462),(b,.373),(a,.373)]],.183,.366,paleAsh)
 f(0,0,zz+.478,.813,.328,.054,paleAsh)
def benches203():
 f=hall;z=z203+.004
 for i,x in enumerate((7.834,14.639,21.541,28.267)):
  g=f.off(x,-9.128,pi/2 if i%2==0 else -pi/2)
  waiting_library(g,z)
  for k in [-1,1]:
   for j in [-1,0,1]:
    soft_rect(g,j*.797,k*.802,z,.79,.873,.434,.203,.028,mustard if(j+k+i)%3 else grape,5)
    g(j*.797,k*.802,z+.048,.794,.808,.033,iron)
  if i in (0,2):service_pot(g,.218,0,z+1.257,.861)
  g2=f.off(x+3.39,-9.045)
  for j in range(4):
   a=j*pi/2
   lathe(g2,.466*cos(a),.466*sin(a),z,[(.373,0),(.407,.033),(.416,.406),(.391,.439),(.376,.443)],mustard if j%2==0 else grape,32)
  if i==1:
   tube(*g2.xy(0,0),z,.349,.446,paleAsh,48)
   service_pot(g2,0,0,z+.446,.818)
 neu_shelf(f.off(35.824,-9.189,1.558),z)
 flush('203 · 组合书架、弧形字母层板与座凳',.002)
benches203()

amberRib=timber_finish('203 · 弧形木饰面竖肋',(.391,.139,.041),(26.132,27.985,1.281),.441,.171)
silverLetter=plaque_alloy('203 · 暖银色立体字',(.846,.826,.774),.29,.36,.124,False,True)
def service_entrance(f,z):
 # The welcome panel turns towards the queue machine, the words follow the radius.
 entrance=f.off(46.929,-11.927,-pi*.361)
 R0=5.137
 def arc_at(sx):
  t=sx/R0
  return entrance.off(R0*sin(t),R0*(cos(t)-1),-t)
 for j in range(84):
  x=(j-41.5)*.051
  g=arc_at(x)
  g(0,.126,z,.055,.193,4.113,walnut)
  g(0,.023,z+.133,.032,.067,3.792,sxClay)
  g(0,-.001,z+1.151,.04,.109,2.501,amberRib)
  g(0,-.055,z+1.145,.053,.028,2.512,amberRib)
  g(0,-.058,z+1.151,.028,.097,2.508,amberRib)
  g(0,.023,z,.055,.054,.139,dkgran)
 for i,x in enumerate('“一站式”师生事务服务中心'):
  h=arc_at((i-6)*.244)
  if i in [0,4]:
   for j in (-1,1):
    a=.026*j
    roundel(h,a,-.112,z+2.433,.018,silverLetter,18,.052)
    k=1 if i==0 else -1
    shape(h,[(a-k*.019,z+2.429),(a+k*.009,z+2.437),(a+k*.033,z+2.489),(a+k*.013,z+2.487)],-.112,.049,silverLetter)
  else:h.label(x,0,-.132,z+2.397,.231,silverLetter,.024,'203 · 大厅标志')
 crest(entrance,0,-.122,z+3.018,.286)
 for i in range(9):service_pot(arc_at((i-4)*.438),0,U(-.464,-.288),z,U(.512,.731))
 for x in (-1.197,.0,1.197):
  a=arc_at(x)
  tube(*a.xy(0,-.636),z+3.654,.039,.474,roofBlack)
  tube(*a.xy(0,-.636),z+3.593,.076,.168,black)
  tube(*a.xy(0,-.636),z+3.586,.061,.015,warmSpot)
  l=fit_lamp('203 · 弧墙洗墙',a,0,-.636,z+3.534,32,.238,.226,(1.,.738,.454))
  if l:l.rotation_euler=(Vector(a.at(0,-.091,z+2.258))-l.location).to_track_quat('-Z','Y').to_euler()
 q=f.off(41.904,-11.077,.257)
 soft_rect(q,0,0,z,.712,.542,.052,.048,.012,zinc)
 soft_rect(q,0,0,z+.048,.633,.464,.739,.037,.01,opalm)
 q(0,0,z+.781,.606,.463,.043,nickel)
 soft_rect(q,0,.067,z+.803,.631,.32,1.293,.093,.029,opalm)
 q(0,-.091,z+1.002,.535,.024,.953,black)
 q(0,-.107,z+1.037,.482,.015,.873,navBand)
 q(0,-.122,z+1.785,.467,.016,.119,navMag)
 q.label('师生事务服务中心',0,-.134,z+1.836,.049,navType,.001)
 for i in range(7):
  for k in (-1,1):
   x=k*.113;zr=z+1.13+i*.089
   q(x,-.122,zr,.192,.016,.071,navBg)
   q(x,-.134,zr+.029,.103,.006,.008,navType)
 q(0,-.093,z+.891,.179,.066,.058,graphite)
 q(0,-.13,z+.904,.148,.007,.011,black)
 q(-.166,-.18,z+.823,.123,.091,.008,reflect)
 roundel(q,0,-.097,z+2.021,.013,black,24,.008)
 for i in (-1,1):
  q(i*.317,0,z+.144,.012,.187,.416,iron)
  for j in range(13):q(i*.321,0,z+.167+j*.029,.012,.173,.021,opalm)
 flush('203 · 弧形迎宾墙、取号机和射灯',.002)
service_entrance(hall,z203+.005)
def reprographics(f,z):
 # Public self-service wall, copier, kiosk and paper bins.
 for i in range(3):
  q=f.off(i*1.76,0)
  w=.803
  q(0,0,z,w,.616,.082,iron)
  soft_rect(q,0,0,z+.076,w,.626,1.835,.051,.014,apron)
  q(0,-.307,z+.126,w-.08,.053,.646,cap)
  q(0,-.363,z+.563,.389,.113,.123,iron)
  q(0,-.421,z+.579,.332,.015,.086,black)
  q(0,-.388,z+.817,w-.081,.461,.124,nickel)
  q(0,-.34,z+1.001,w-.1,.069,.654,black)
  q(0,-.379,z+1.074,w-.176,.013,.53,navBand)
  q(0,-.39,z+1.391,.452,.005,.066,navBg)
  q(0,-.4,z+1.217,.232,.007,.049,navMag)
  q.label('自助服务',0,-.349,z+1.76,.102,white,.001)
  q(0,-.526,z+.938,.223,.141,.019,reflect)
 for j in range(2):
  q=f.off(-6.4+j*2.977,0)
  for x in (-.241,.241):
   for y in (-.251,.251):roundel(q,x,y,z+.059,.051,iron,18,.041)
  q(0,0,z+.087,.733,.684,.713,pvc)
  for i in range(3):
   q(0,-.341,z+.122+.184*i,.701,.024,.174,white)
   q(0,-.368,z+.223+.184*i,.24,.058,.036,apron)
  q(0,-.351,z+.691,.557,.046,.134,graphite)
  q(0,0,z+.792,.79,.716,.117,white)
  q(0,0,z+.909,.733,.648,.056,iron)
  q(.032,.031,z+.964,.676,.578,.14,opalm)
  q(.159,.041,z+1.101,.337,.315,.046,white)
  q(-.171,-.418,z+.93,.273,.094,.188,graphite)
  q(-.171,-.469,z+.951,.241,.012,.151,navBg)
 for j in range(7):
  q=f.off(7.379+j*2.173,-.236)
  q(0,0,z+.761,2.169,.914,.069,paleAsh)
  for k in [-1,1]:q(k*1.047,0,z,.071,.798,.769,sxClay)
  place('203 · 自助工作台',pcmesh,q,z+.836)
  place('203 · 自助转椅',staffData,q.off(0,-.89,pi+U(-.143,.121)),z)
 flush('203 · 打印、自助查询及服务工作台',.003)
reprographics(hall.off(27.739,-14.089,pi),z203+.005)
report['hall203']={'floor_level':z203,'desk_windows':18,'web':'https://xsc.neu.edu.cn/2026/0116/c11862a414872/page.htm','placement':'北翼二层，按功能图和照片恢复相对关系，室内方位和尺寸估计'}
