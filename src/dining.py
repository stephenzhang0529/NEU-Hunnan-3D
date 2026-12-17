"""Students' first dining hall. Two floors looking onto a daylit narrow court."""
col('31  一食堂  |  用餐区、扶梯、中庭和售餐窗口')
burgundy=shade('食堂 · 酒红铝肋',(.261,.041,.022),.391,.278,.074,.034,.00018)
burgShadow=shade('食堂 · 深红柱背',(.137,.018,.011),.544,.113)
polish=varnish(modular('食堂 · 奶油白釉面',(.623,.608,.557),(.333,.326,.291),.816,.816,.0019,0,.024,False,rough=.188,relief=.0007),.227,.114)
ceramicGrey=varnish(modular('食堂 · 灰色抛光砖',(.324,.313,.307),(.181,.164,.151),.805,.805,.0022,0,.048,False,rough=.212,relief=.00081))
cherry=timber_finish('食堂 · 亮樱桃木',(.181,.052,.026),(1.291,23.024,29.837),.253,.412)
darkLeg=timber_finish('食堂 · 烟色椅脚',(.082,.046,.029),(14.14,16.7,.728),.37)
tanClay=shade('卡座 · 暖灰织物',(.261,.196,.183),.841,noise=.352,scale=.0084,bump=.00067)
modeGrey=shade('餐椅 · 灰紫布面',(.151,.135,.183),.823,noise=.386,scale=.0086,bump=.00067)
fernGrey=shade('餐椅 · 细麻灰',(.176,.181,.181),.788,noise=.356,scale=.0099,bump=.00041)
sewn=shade('餐椅 · 织带封边',(.151,.128,.157),.711)
carmine=varnish(shade('高椅 · 胭脂红皮革',(.413,.014,.023),.447,noise=.188,scale=.012,bump=.00069),.151,.336)
fplank=varnish(modular('食堂 · 赭黄色木纹砖',(.454,.239,.076),(.172,.09,.034),1.26,.147,.0019,.5,.196,False,rough=.353,relief=.0012),.173,.218)
lampGlow=make('食堂 · 中性白工矿灯',(.843,1.,.921),.348,emit=13.84)
marquee=make('餐窗 · 暖白背光',(.997,.861,.599),.436,emit=3.372)
cSign=make('餐窗 · 红色字',(.668,.003,.002),.482,emit=1.439)
rice=shade('餐盘 · 暖白瓷',(.851,.788,.68),.27)
pMatch=Face(0,0)
def table_body(f,mat):
 soft_rect(f,0,0,.009,.587,.525,.043,.038,.013,iron,3)
 soft_rect(f,0,0,.048,.132,.132,.635,.011,.0029,iron,3)
 f(0,0,.672,.563,.337,.046,iron)
 soft_rect(f,0,0,.707,1.348,.77,.049,.029,.007,mat,4)
 soft_rect(f,0,0,.755,1.346,.768,.003,.027,.001,mat,4)
 for k in [-1,1]:
  for t in [-1,1]:tube(*f.xy(k*.254,t*.221),.0,.027,.013,black,12)
def dinner_chair(f,mt,tall=False):
 z=.436 if not tall else .683
 for sx in (-1,1):
  for sy in (-1,1):
   dx=sx*.189;dy=sy*.188
   tapered(f,dx,dy,.004,.029,.032,z-.043,-sx*.021,-sy*.026,darkLeg,1.378)
   tube(*f.xy(dx,dy),0,.019,.012,black,10)
   f(sx*.169,0,z-.083,.028,.351,.056,darkLeg)
   f(0,sy*.166,z-.069,.369,.03,.047,darkLeg)
  if tall:
   f(0,sx*.174,z-.457,.353,.028,.039,darkLeg)
   f(sx*.178,0,z-.449,.027,.344,.041,darkLeg)
 soft_rect(f,0,0,z-.039,.462,.461,.086,.039,.021,mt,4)
 if not tall:
  soft_rect(f,0,.199,z+.004,.441,.065,.432,.026,.017,mt,5,dy=.071,dw=.03,dd=-.011)
  for t in (-1,1):f.pipe((t*.22,.2,z+.059),(t*.235,.271,z+.413),.0028,sewn,6)
 else:
  soft_rect(f,0,.188,z-.008,.416,.061,.341,.026,.018,mt,4,dy=.068,dw=.079)
def soup_tray(f,variant):
 c=white if variant else zinc
 soft_rect(f,0,0,0,.415,.289,.019,.031,.007,c)
 for i in range(3):
  x=-.115+i*.119
  lathe(f,x,.036,.018,[(.023,0),(.039,.006),(.057,.052),(.057,.058),(.054,.061),(.052,.057),(.031,.019)],opalm,22)
  tube(*f.xy(x,.036),.049,.046,.012,[posts[2],leafMat[1],rice][i],18)
 for t in (-1,1):f.pipe((-.14,-.092+t*.007,.038),(.115,-.085+t*.008,.036),.004,black)
 lathe(f,.145,-.063,.019,[(.032,0),(.035,.002),(.039,.096),(.033,.098),(.029,.005)],opalm,19)
tables=[prefab('食堂 · 铸铁桌脚与木面',table_body,m)for m in (cherry,teak)]
chairs=[prefab('食堂 · 包边布艺餐椅',dinner_chair,m)for m in (modeGrey,fernGrey,tanClay)]
highBack=prefab('中庭 · 皮面高脚椅',dinner_chair,carmine,True)
trays=[prefab('双筷与三盏餐盘',soup_tray,j)for j in [0,1]]
report['dining']={'tables':0,'chairs':0,'counters':0,'levels':[floor0,deck1,deck2]}
def table_set(f,z,variant=0,occupied=False):
 place('一食堂 · 靠窗桌',tables[variant%2],f,z)
 report['dining']['tables']+=1
 for sy in (-1,1):
  for sx in (-1,1):
   off=U(.531,.631)
   q=f.off(.263*sx+U(-.013,.012),sy*off,(0 if sy>0 else pi)+U(-.036,.036))
   place('一食堂 · 四人桌配椅',chairs[variant],q,z);report['dining']['chairs']+=1
 if occupied:
  place('餐桌 · 托盘',pick(trays),f.off(.277,.137,U(-.174,.289)),z+.758)
def pendant(f,u,v,z0,h=.59,r=.26,warm=False):
 z=z0-h
 tube(*f.xy(u,v),z+.061,.0068,h-.061,zinc,10)
 tube(*f.xy(u,v),z0-.026,.057,.034,black,20)
 lathe(f,u,v,z,[(r*.956,0),(r,.012),(r*.937,.046),(r*.42,.159),(r*.203,.167),(r*.173,.219)],roofBlack,32)
 tube(*f.xy(u,v),z-.004,.873*r,.012,marquee if warm else lampGlow,32)
def tray_ceiling(a,b,y,w,z,lit,interval=3.28):
 # A recessed black services strip, conduit bends, suspended pendants, rectangular return-air slots.
 f=Face((a+b)/2,y);L=b-a
 f(0,0,z-.031,L,w,.051,roofBlack)
 for i in (-1,1):
  f(0,i*(w-.055)*.5,z-.457,L,.081,.456,iron)
  f(0,i*(w-.052)*.5,z-.486,L,.128,.049,nickel)
  for j in range(3):
   v=i*(w*.5-.392-.163*j)
   f.pipe((-L/2,v,z-.141),(L/2,v,z-.141),.041+.017*j,iron,12)
  for t in (0,1):f(0,i*(.16+t*.308),z-.26,L,.238,.198,iron)
 for j in range(ceil(L/2.412)):
  x=-L/2+(j+.5)*L/ceil(L/2.412)
  f(x,0,z-.293,.051,w,.037,iron)
  for sy in (-1,1):tube(*f.xy(x,sy*(w/2-.37)),z-.265,.007,.286,zinc,8)
 n=max(1,round(L/interval))
 for j in range(n):
  x=-L/2+(j+.5)*L/n
  for t in (-1,1):
   v=t*w*.251
   pendant(f,x,v,z-.235,.451,.214 if z<8 else .285,j%11==6)
  if lit:area_light('用餐区 · 工矿灯反射',f.at(x,0,z-.751),257 if w>4 else 182,1.57,w*.634,(.92,.977,1.))
def column_red(x,y,z,h,w=.721,d=.67):
 f=Face(x,y)
 f(0,0,z,w,d,h,burgShadow)
 for j in range(4):
  u,v=(w,d)if j%2==0 else(d,w)
  g=f.off(0,0,j*pi/2)
  n=round(u/.097)
  for t in range(n):
   g((t+.5-n/2)*u/n,-v/2-.029,z+.133,u/n-.014,.068,h-.133,burgundy)
  g(0,-v/2-.031,z,u+.116,.071,.138,nickel)
  g(0,-v/2-.031,z+h-.159,u+.112,.071,.159,burgundy)
 f(0,-d/2-.082,z+2.379,.147,.064,.161,opalm)
 f(0,-d/2-.114,z+2.409,.094,.027,.081,apron)
def dining_seats():
 z=floor0+.015
 for (a,b,y,w,rows,var) in [(-250.1,-186.24,-80.34,5.648,2,0),(-248.95,-213.55,-87.161,3.581,1,0),(-249.101,-202.105,-100.173,3.838,1,1)]:
  L=b-a
  n=int(L/2.067);du=L/n
  tilezone(a,b,y-w/2,y+w/2,z,.019,fplank)
  for i in range(n):
   for r in range(rows):
    x=a+(i+.5)*du;yy=y+(r-(rows-1)/2)*2.434
    if abs(x+222.51)<1.125 and abs(yy+79.622)<1.:continue
    table_set(Face(x,yy),z,var,(i*7+r*3)%19==15)
  tray_ceiling(a,b,y,w-.241,deck1-.316,True)
 # Structural panels have clear apertures for lighting and the moving stairs.
 for x1,x2,aa,bb in [(-252.45,-183.42,-77.653,-75.914),(-250.107,-186.192,-85.489,-83.012),(-252.14,-213.621,-90.617,-88.819),(-253.16,-249.102,-89.56,-79.21),(-249.23,-202.11,-104.294,-101.967),(-248.967,-202.211,-98.39,-97.426)]:
  # Omit the side of the dropped ceiling where the moving stair rises.
  if aa<-85.31 and bb>-86 and x2>-212:
   boxgrid(pMatch,x1,-211.058,aa,bb,4.021,.782,cUpper)
   boxgrid(pMatch,-197.512,x2,aa,bb,4.021,.782,cUpper)
   continue
  boxgrid(pMatch,x1,x2,aa,bb,4.021,.789,cUpper)
  for x in np.arange(x1+1.762,x2-.721,3.449):
   ceiling_disc(pMatch,x,(aa+bb)/2,4.016,.087)
   if bb-aa>1.3:airgrid(pMatch,x+.831,(aa+bb)*.5,4.017,.428,.312)
 for x in np.arange(-252.114,-182.49,7.611):
  for y in [-76.922,-90.41,-97.637]:
   if y<-89 and -253<x<-211:continue
   column_red(x,y,floor0,4.234)
 for x,y in [(-237.168,-83.995),(-217.409,-83.995),(-190.929,-83.995)]:
  f=Face(x,y,pi/2)
  f(0,0,3.28,1.308,.096,.77,black);f(0,-.061,3.326,1.237,.018,.689,reflect)
  f(0,.031,3.98,.049,.079,.489,iron)
 for x in np.arange(-248.51,-184,6.977):
  for y in (-77.18,-84.156):
   if y<-84 and -212<x<-196:continue
   area_light('就餐区 · 走道筒灯',(x,y,3.899),159,3.451,1.338,(1.,.975,.946))
 flush('一食堂 · 两侧餐区、黑色吊顶与管线',.0028)
dining_seats()

def palm_void():
 x0=-252.364;x1=-213.434
 y0=folds[1][0]+folds[1][1]/2-1.841;y1=folds[0][0]-folds[0][1]/2+1.841
 y=(y0+y1)/2;L=x1-x0;w=y1-y0
 # Warm light enters through the opening between the folds, bouncing from the cream walls.
 tilezone(x0-2,x1+2,y0-.317,y1+.316,floor0+.013,.014,ceramicGrey)
 for side in (-1,1):
  yy=y+side*(w*.5+.051)
  for j,zz in enumerate((deck1,deck2,deck3)):
   box((x0+x1)/2,yy,zz-.9,L,.283,.907,opalm)
   box((x0+x1)/2,yy-.124*side,zz-.791,L,.155,.065,dkgran)
   box((x0+x1)/2,yy+.347*side,zz-.741,L,.646,.473,cUpper)
   if j<2:
    railing(Face((x0+x1)/2,yy,0 if side>0 else pi),0,.043,zz,L,1.19)
    for xx in np.arange(-249.059,-213.99,5.611):
     box(xx,yy+.422*side,zz+3.498,3.763,.318,.057,white)
     box(xx,yy+.422*side,zz+3.495,3.645,.227,.031,stripe)
     area_light('上层画廊 · 反射灯',(xx,yy+2.084*side,zz+3.361),178,3.508,1.83,(1.,.939,.883))
   for k in range(9):box(x0+.762+k*4.504,yy-.143*side,zz-.821,.008,.022,.786,gran)
  for j in range(6):
   xx=x0+.107+j*(L-.214)*.2
   column_red(xx,yy,floor0,13.953,.674,.698)
   if j<5 and j%2==0:
    f=Face(xx,yy,0 if side>0 else pi)
    f(0,-.411,floor0+1.491,.227,.043,.321,white)
    for t in range(4):f(0,-.434,floor0+1.578+t*.041,.154,.011,.014,blueLine if 'portals' in globals() else zinc)
 for a in [x0,x1]:
  for h in [deck1,deck2]:
   box(a,y,h-.862,.293,w,.871,opalm)
   railing(Face(a,y,pi/2),0,0,h,w)
 for ix,x in enumerate([-246.17,-233.244,-220.811]):
  f=Face(x,y)
  z=floor0+.015
  f(0,0,z,1.978,1.978,1.009,cMat)
  slab_edges(f,0,0,z+.939,3.224,3.224,opalm,.16)
  for k in range(4):
   q=f.off(0,0,k*pi/2)
   q(0,-1.131,z+1.014,2.988,.983,.114,opalm)
   q(0,-.687,z+1.007,1.429,.092,.157,cap)
   q(0,-.317,z+1.041,.692,.604,.049,earth)
   for j in [-1,0,1]:
    place('中庭 · 红色高脚椅',highBack,q.off(j*.886,-1.881+U(-.047,.053),pi+U(-.08,.08)),z)
    report['dining']['chairs']+=1
  pot_palm(f,z+1.079,4.636 if ix==1 else 3.742,16)
  # The opening is parallel to the planted island rather than blocked by an extra slab.
  area_light('中庭 · 天井漫射',(x,y,13.971),1389,7.492,3.356,(.893,.955,1.))
 for x in np.arange(-250.081,-214,3.821):
  box(x,y,13.973,.195,w,.25,pvc)
 flush('一食堂 · 中庭花桌、散尾葵和三层栏板',.0021)
palm_void()
def escalators():
 # Twin steps, not a single sloping ramp. Comb plates and both landings terminate at finished floor.
 a,b=-211.064,-197.599;yc=-85.555;rise=deck1-floor0
 n=25;walk=8.983;l=(a+b-walk)/2;r=l+walk;du=walk/n;dz=rise/n
 for sy in (-1,1):
  f=Face(0,yc+.899*sy)
  # Lower landing, steps and return upper landing.
  for x1,x2,z in [(a,l,floor0),(r,b,deck1)]:
   plank(f,x1,x2,-.743,.743,z-.168,.179,nickel)
   for j in range(32):f((x1+x2)/2,(j-15.5)*.035,z+.012,x2-x1,.019,.004,zinc)
   for j in (-1,1):f((x1+x2)/2,j*.648,z+.011,x2-x1,.053,.012,amber if 'amber' in globals() else paintY)
  for i in range(n):
   x=l+(i+.5)*du;z=floor0+dz*(i+1)
   f(x,0,z-dz-.11,du,1.117,dz+.115,iron)
   f(x,0,z+.004,du-.003,1.104,.017,zinc)
   f(x-du/2+.021,0,z+.019,.032,1.091,.005,paintY)
   for j in range(33):
    f(x,(j-16)*.031,z+.017,du-.028,.013,.006,satin)
    f(x-du/2-.004,(j-16)*.031,z-dz+.03,.013,.013,dz-.023,zinc)
   for sg in [-1,1]:f(x,sg*.513,z+.019,du,.027,.008,paintY)
  shape(f,[(l-.091,floor0-.084),(r,deck1+.008),(b,deck1),(b,deck1-.629),(r+.097,deck1-.739),(l-.239,floor0-.876)],.588,1.176,iron)
  for side in (-1,1):
   v=side*.632
   path0=[(a+.569,floor0),(l-.119,floor0),(r+.098,deck1),(b-.527,deck1)]
   for (x0,z0),(x1,z1)in zip(path0,path0[1:]):
    shape(f,[(x0,z0-.399),(x1,z1-.399),(x1,z1+.269),(x0,z0+.269)],v+.106,.212,nickel)
    shape(f,[(x0,z0-.214),(x1,z1-.214),(x1,z1+.145),(x0,z0+.145)],v+.112,.224,zinc)
    B.add([f.at(x,v,z+dh)for x,z,dh in [(x0,z0,.241),(x1,z1,.241),(x1,z1,1.074),(x0,z0,1.074)]],[(0,1,2,3)],guardGlass)
    f.pipe((x0,v,z0+1.023),(x1,v,z1+1.023),.031,nickel,12)
    f.pipe((x0,v,z0+1.074),(x1,v,z1+1.074),.048,black,16)
    f.pipe((x0,v,z0+.258),(x1,v,z1+.258),.036,iron,14)
   for j in [0,-1]:
    x,z=path0[j];g=1 if j==-1 else -1
    q=[(x+g*.41*cos(q),v,z+.654+.42*sin(q))for q in np.linspace(pi/2,-pi/2,21)]
    path3(f,q,.046,black,12)
    B.add([f.at(*p)for p in q],[tuple(range(len(q)))],guardGlass)
    f(x,v,z+.009,.34,.193,.236,iron)
    f(x-.177*g,v-.1*side,z+.122,.061,.021,.033,marquee)
 for sy in (-1,1):
  yy=yc+sy*2.104
  railing(Face((a+b)/2,yy),0,0,deck1,b-a+.177,1.21)
  box((a+b)/2,yy,deck1-.511,b-a,.168,.52,pvc)
  box((a+b)/2,yy,deck1-.499,b-a,.201,.097,nickel)
 for xx in (-206.821,-201.53):
  area_light('扶梯 · 上层照明',(xx,yc,deck2-.799),384,3.17,2.641,(.986,.963,.917))
  area_light('扶梯 · 梯侧窗反射',(xx,yc-2.65,3.907),122,1.341,1.278,(1.,.955,.831))
 railing(Face(a,yc,pi/2),0,0,deck1,4.203,1.155)
 flush('一食堂 · 双联扶梯、玻璃扶带、梯级与梳齿板',.0021)
escalators()

ivoryCounter=varnish(shade('售餐档口 · 浅米色玻化板',(.439,.354,.196),.313,noise=.09,scale=.13,bump=.00016),.27,.121)
copperPot=shade('餐台 · 竹蒸屉',(.51,.255,.089),.514,noise=.269,scale=.047,bump=.00031)
slateStone=varnish(shade('售餐窗 · 灰色人造石',(.094,.083,.069),.271,noise=.643,scale=.006,bump=.00047),.354,.186)
stew=varnish(shade('保温槽 · 暗金',(.228,.093,.01),.374,noise=.536,scale=.015),.228,.194)
backTile=modular('后厨 · 乳白瓷砖',(.563,.571,.558),(.29,.288,.266),.423,.21,.0032,0,.047,rough=.278,relief=.0012)
screenOrange=make('打餐台 · 橙红数字',(.896,.134,.041),.332,emit=2.332)
screenBlue=make('打餐台 · 蓝色灯格',(.212,.479,.682),.332,emit=1.762)
def cashbox(f):
 f(0,0,0,.19,.184,.02,iron)
 f(0,0,.017,.042,.036,.23,zinc)
 soft_rect(f,0,-.005,.123,.207,.062,.174,.014,.012,black)
 f(0,-.038,.169,.172,.009,.103,glassblack)
 for j in range(4):
  x=(j-1.5)*.032
  for k in [-1,1]:f(x+.011*k,-.046,.204,.0035,.003,.043,screenOrange)
  for t in (0,1):f(x,-.046,.204+t*.044,.021,.003,.0041,screenOrange)
 f(.029,-.047,.211,.003,.003,.0041,screenOrange)
 f(0,-.042,.148,.109,.017,.007,screenBlue)
 for j in range(4):f((j-1.5)*.034,.029,.219,.027,.012,.016,white)
def bamboo_boxes(f,ct):
 for i in range(ct):
  z=i*.096
  lathe(f,0,0,z,[(.19,0),(.201,.009),(.199,.088),(.193,.095),(.184,.095),(.182,.021)],copperPot,48)
  for t in (.019,.073):lathe(f,0,0,z+t,[(.2,0),(.202,.004),(.201,.011)],walnut,48,False)
  for j in range(7):
   a=j*tau/7
   f.pipe((.19*cos(a),.19*sin(a),z+.052),(.202*cos(a),.202*sin(a),z+.052),.004,zinc)
 z=ct*.096
 tube(f.x,f.y,z,.206,.016,copperPot,48)
 for x in np.arange(-.18,.181,.019):f(x,0,z+.016,.016,2*sqrt(.195**2-x**2),.007,timber)
 path3(f,[(-.058,0,z+.023),(-.048,0,z+.063),(.048,0,z+.063),(.058,0,z+.023)],.009,copperPot)
cash_data=prefab('餐台 · 显示终端',cashbox)
bamboo=[prefab('后厨 · 竹屉',bamboo_boxes,n)for n in (2,3,5,6)]
def trays_service(f):
 # Gastronom pans with rounded rims, dimpled lid and handle.
 soft_rect(f,0,0,0,.331,.527,.099,.033,.011,zinc)
 soft_rect(f,0,0,.092,.352,.542,.017,.033,.004,nickel)
 soft_rect(f,0,0,.109,.318,.507,.011,.024,.004,satin)
 path3(f,[(-.068,0,.114),(-.061,0,.143),(.061,0,.143),(.068,0,.114)],.009,nickel)
pan_data=prefab('餐台 · 不锈钢份数盆',trays_service)
def porcelain_stack(f):
 for i in range(9):
  z=i*.017
  lathe(f,0,0,z,[(.061,.001),(.073,.005),(.132,.034),(.129,.041),(.107,.033),(.068,.019)],rice,36)
chinaData=prefab('窗口 · 叠放陶瓷餐盘',porcelain_stack)
def serving_bay(f,size,name,j):
 z=floor0;w=size-.824
 f(0,5.408,z,size,.256,4.268,backTile)
 for sg in (-1,1):
  u=sg*size/2
  f(u,2.704,z,.162,5.39,4.165,backTile)
  f(u,.493,z,.779,1.147,3.598,cUpper)
  f(u,-.105,z+.014,.795,.098,1.065,apron)
 for x in (-1.8,0,1.8):
  q=f.off(x,3.47)
  q(0,0,z+.107,1.747,1.072,.717,satin)
  q(0,0,z+.813,1.766,1.079,.058,nickel)
  q(0,.522,z+.852,1.769,.056,.117,apron)
  for i in (-1,1):
   q(.423*i,-.534,z+.208,.827,.027,.536,zinc)
   q(.423*i,-.557,z+.661,.273,.034,.042,nickel)
   tube(*q.xy(.456*i,.05),z+.871,.292,.251,iron,26)
   tube(*q.xy(.456*i,.05),z+1.094,.299,.052,nickel,26)
  q(0,.122,z+2.45,1.777,1.42,.444,nickel)
  airgrid(q,0,.183,z+2.456,1.517,.995)
  q(0,.082,z+2.882,.601,.623,.718,apron)
 f(0,.262,z,size,.694,.972,ivoryCounter)
 f(0,-.086,z,.0+size,.051,.116,zinc)
 f(0,-.13,z+.104,size,.048,.045,marquee)
 f(0,-.103,z+.907,size,.078,.051,marquee)
 for k in range(1,7):f((k/7-.5)*size,-.092,z+.146,.006,.061,.748,gran)
 f(0,.155,z+.964,size,.948,.077,slateStone)
 f(0,-.312,z+.967,size,.028,.051,nickel)
 f(0,.18,z+2.402,size,.57,1.314,ivoryCounter)
 f(0,-.141,z+2.911,size,.055,.043,marquee)
 f(0,-.121,z+2.411,size,.089,.047,white)
 f(0,-.131,z+2.478,size,.014,.03,marquee)
 f(0,-.161,z+2.381,size,.079,.038,iron)
 for k in range(6):f((k/6-.5)*size,-.111,z+2.419,.007,.022,.933,gran)
 # Counter names are representative, not an up-to-date stall list.
 f.label('  '.join(name),0,-.179,z+2.693,.288,cSign,.011,'窗口 · 发光字')
 for sg in [-1,1]:
  roundel(f,sg*1.561,-.151,z+2.699,.166,screenBlue,28,.017)
  roundel(f,sg*1.561,-.169,z+2.699,.134,marquee,28,.019)
  f.label('%02d'%(j*2+(1 if sg<0 else 2)),sg*1.561,-.193,z+2.704,.161,blueInk,.002)
  u=sg*.25*w
  place('窗口 · 消费终端',cash_data,f.off(u,-.104),z+1.043)
  f(u,.912,z+.119,w/2-.141,.703,.766,apron)
  f(u,.912,z+.863,w/2-.082,.738,.068,nickel)
  f(u,.861,z+1.578,w/2-.082,.692,.035,nickel)
  for g in (-1,1):
   f(u+g*(w/4-.059),.591,z+.916,.042,.033,.838,satin)
   f(u+g*(w/4-.059),.571,z+1.746,.061,.059,.043,nickel)
  f(u,.855,z+1.552,w/2-.28,.057,.028,stripe)
  f.sheet(u,.572,z+1.192,w/2-.129,.393,opalGlass)
  for r in range(7):
   a=u+(r-3)*.393
   if (r+sg+j)%8==3 or j==1 and r in (0,1,4,5):place('窗口 · 竹制蒸屉',pick(bamboo),f.off(a,.912),z+.931,(.924,)*3)
   else:place('窗口 · 餐盘保温槽',pan_data,f.off(a,.924),z+.931)
  for a in [-.818,.814]:place('窗口 · 一摞白瓷盘',chinaData,f.off(u+a,.326),z+1.041)
  if j%2==0:place('窗口 · 竹制蒸屉',bamboo[j%4],f.off(u-.321,.246),z+1.041)
  # Blank chalkboard and service ticket, intentionally no invented price list.
  f(u,2.292,z+1.939,.741,.049,.443,iron)
  f(u,2.264,z+1.958,.702,.015,.407,blueInk)
  for i in range(5):f(u-.032,2.253,z+2.014+.053*i,.523,.008,.009,pvc)
 for t in range(5):f(-w/2+t*w/4,.137,z+1.04,.052,.064,1.366,nickel)
 f(0,.143,z+1.845,w,.053,.046,nickel)
 f.sheet(0,.145,z+1.873,w,.55,opalGlass)
 for xx in (-1.893,1.893):
  lightpanel(f,xx,1.761,z+2.996,1.632,.218)
  area_light('一食堂 · 后厨灯',f.at(xx,1.756,z+2.856),95,1.612,.769,(1.,.977,.897))
  area_light('一食堂 · 售餐檐下灯',f.at(xx,-.714,z+2.987),69,2.987,.394,(1.,.838,.637))
 report['dining']['counters']+=1
def serving():
 floorMat=varnish(modular('售餐厅 · 镜面灰米色砖',(.322,.305,.282),(.103,.094,.073),.801,.801,.0012,0,.042,False,rough=.124,relief=.00069),.629,.063)
 tilezone(-252.96,-196.581,-105.992,-102.141,floor0+.009,.015,floorMat)
 tilezone(-252.92,-196.711,-102.136,-101.935,floor0+.01,.019,dkgran)
 for j,name in enumerate(['面食','汤包','风味小吃','西式快餐','主食','砂锅','饮品']):
  x=-247.571+j*7.144
  serving_bay(Face(x,-106.122,pi),7.144,name,j)
  box(x,-104.032,3.996,7.144,4.397,.197,cUpper)
  for xx in [-2.463,0,2.463]:ceiling_disc(pMatch,x+xx,-104.39,3.987,.089)
  vent(pMatch,x-.94,-104.574,3.991,.536,.539)
  area_light('一食堂 · 取餐区顶灯',(x,-104.162,3.926),196,5.356,1.524,(1.,.925,.816))
  flush('一食堂 · %02d 档保温柜、取餐窗口、吊牌与后厨'%(j+1),.0024)
 for x in [-256.231,-199.053]:
  f=Face(x,-106.572,pi)
  f(0,.016,floor0,10.415,.221,4.269,cUpper)
  security_door(f,0,-.129,floor0,1.851,2.506,apron)
  f(0,-.139,3.045,.513,.112,.202,blueInk)
  f(0,-.202,3.08,.334,.018,.112,white)
 flush('一食堂 · 后勤通道门与墙面')
serving()

def walkway_and_mezzanine():
 # Finish the connected landings and long view down both dining strips.
 for iz,z in enumerate((floor0,deck1,deck2)):
  top=(deck1,deck2,deck3)[iz];under=top-.667
  if iz>0:
   left=-258.008;right=-183.969
   tilezone(left,right,-88.89,-76.465,z+.012,.019,polish) if iz==2 else None
   for p in range(10):
    x=left+(p+.5)*(right-left)/10
    if x<-212.238 or iz==2:
     for yy in (-79.038,-82.46):
      for q in (-1.873,0,1.873):table_set(Face(x+q,yy),z+.012 if iz==2 else z,1+iz%2)
    column_red(x,-76.918,z,top-z-.21)
    if x>-211:column_red(x,-88.761,z,top-z-.21)
    if p%2==1:
     pot(pMatch,x+.824,-77.241,z,.95)
   boxgrid(pMatch,left,right,-90.563,-83.619,under,.791,cUpper)
   tray_ceiling(left,right,-80.234,6.762,top-.314,True,4.785)
   for xx in np.arange(left+1.1,right-.8,3.685):
    for y0 in (-85.176,-88.084):
     ceiling_disc(pMatch,xx,y0,under-.003,.106)
    if round(xx)%2==0:vent(pMatch,xx+.628,-87.97,under-.002,.573,.573)
    area_light('餐厅 · 楼层走廊',(xx,-85.936,under-.092),148,2.22,2.296,(1.,.973,.93))
   # Enamel tiles against the street face, windows line up with the red wall outside.
   y,d,ps=folds[0];start=ps[0][0]+3.794;end=ps[-1][0]-4.813
   n=max(1,round((end-start)/7.64));w=(end-start)/n
   for j in range(n):
    x=start+(j+.5)*w
    if x<left-.61:continue
    f=Face(x,-76.163)
    f(0,0,z,w,.309,top-z-.102,warmW)
    f(0,-.166,z,w,.043,.141,dkgran)
    if j%5!=2:
     f(0,-.18,z+.722,2.382,.098,2.819,behind[1])
     f(0,-.225,z+.751,2.291,.061,2.749,skyGlass)
     glazed(f,0,-.282,z+.727,2.289,2.78,smoke,iron,.773,.534)
     f(0,-.331,z+.642,2.541,.442,.084,opalm)
     if j%3:pot(f,.734,-.432,z+.73,.537)
     g=area_light('高窗 · 漫射光',f.at(0,-.391,z+2.018),111,2.193,2.51,(.833,.907,1.))
     g.rotation_euler.x=-pi/2
   for yy in (-101.344,-111.79):
    f=Face(-229.883,yy)
    for i in range(17):
     u=(i-8)*3.114
     f(u,0,z,3.114,.289,3.892,warmW)
     f(u,-.161,z,.0+3.114,.053,.113,dkgran)
     if i%4==1:security_door(f,u,-.192,z,1.358,2.413,apron)
     elif i%4==3:
      f(u,-.17,z+1.191,2.189,.123,1.146,dkgran)
      f(u,-.25,z+1.219,2.062,.035,1.092,blueInk)
      for a in range(6):f(u,-.287,z+1.478+a*.085,1.467,.027,.028,cap)
     f(u,1.707,under,3.115,3.659,.125,cUpper)
     ceiling_disc(f,u,1.152,under-.003)
     area_light('餐厅 · 对面廊道',f.at(u,1.216,under-.117),94,1.861,1.275,(.936,.984,1.))
  for xx,sgn in [(-253.21,1),(-195.21,-1)]:
   y=-92.412
   f=Face(xx,y,sgn*pi/2)
   g0=0 if sgn>0 else 4.541
   f(g0,0,z,25.334-2*g0,.187,top-z-.193,cUpper)
   f(g0,-.096,z,25.331-2*g0,.052,.131,dkgran)
   for u in (-7.822,1.239,8.052):
    if sgn<0 and u<0:continue
    f(u,-.114,z,3.296,.127,3.753,behind[3])
    entry(f,u,-.216,z,3.092,3.177,pewter,skyGlass)
    f(u,-.363,z+3.21,.5,.1,.214,blueInk)
    f(u,-.427,z+3.26,.297,.023,.067,white)
    for k in (-1,1):pot(f,u+2.145*k,-.549,z,1.132)
   for u in ((-3.132,4.989) if sgn>0 else (4.989,)):notice(f,u,-.13,z+1.011,2.223,1.335,5,'公 告 栏')
   for u in (-9.623,-4.5,0,5.475,9.234):
    if sgn<0 and u<0:continue
    area_light('后场 · 回廊照明',f.at(u,-1.153,under-.189),209,2.554,1.238,(1.,.939,.872))
  flush('一食堂 · %d 层走廊、收口和上层用餐区'%(iz+1))
walkway_and_mezzanine()
