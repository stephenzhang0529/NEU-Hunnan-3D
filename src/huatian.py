"""West building of the School of Computer Science. South entrance and the Huatian gallery.
Separate captions, display cases, artifacts, luminaires and room partitions are editable geometry."""
col('38  华天馆  |  南厅、发光树与环形展柜')
hallH=Face(166.288,232.76)
zH=.235;JH=hallH.off(0,10.773)
hBright=make('华天馆 · 柔白树灯',(.872,.94,1.),.304,emit=7.72)
hLine=make('华天馆 · 线性光源',(.965,.929,.857),.228,emit=4.867)
hEdge=varnish(shade('华天馆 · 珠白壳体',(.734,.751,.746),.251,.116,.112,.006,.000053))
hIvory=shade('华天馆 · 灰米色座垫',(.481,.412,.248),.546,.031,.18,.004,.00037)
hForest=shade('华天馆 · 树干侧面暖银',(.511,.517,.478),.369,.571,.107,.046)
hIron=shade('华天馆 · 矩形铝方通',(.023,.026,.03),.387,.485,.082,.221)
hRug=shade('华天馆 · 烟灰色细纹地材',(.206,.197,.194),.571,noise=.142,scale=.051,bump=.000137)
hWall=shade('华天馆 · 灰色织物软包',(.198,.209,.224),.748,noise=.666,scale=.008,bump=.000716)
hBase=shade('华天馆 · 浅灰毛面石',(.443,.441,.418),.644,noise=.268,scale=.019,bump=.000717)
hCopper=varnish(shade('华天馆 · 深棕烤漆',(.061,.015,.011),.343,.156,.176,.077),.223,.158)
hGold=plaque_alloy('华天馆 · 奖章铜饰',(.691,.396,.146),.306,.366,.121)
hSign=plaque_alloy('华天楼 · 深褐色烤漆字',(.125,.037,.023),.354,.311,.213,False,True)
hPorch=pane('华天楼 · 南门中空玻璃',(.731,.82,.867),.169,.034,1.138)
hSide=pane('华天楼 · 南面窗玻璃',(.552,.628,.658),.178,.054,1.103)
hGlass=pane('华天馆 · 超白弧面展柜',(.976,.997,.982),.004,.017,.847)
hTint=shade('华天馆 · 玻璃磨边',(.317,.528,.453),.178,.761)
hLinen=shade('华天馆 · 灰麻布托',(.193,.224,.242),.819,noise=.593,scale=.003,bump=.00053)
hPaper=shade('华天馆 · 旧稿纸',(.816,.679,.446),.677,noise=.215,scale=.062,bump=.00019)
hInk=shade('华天馆 · 蓝黑墨水',(.029,.067,.147),.481)
hLabel=shade('华天馆 · 玫瑰色说明卡',(.638,.341,.337),.387,.065,.154,.016)
hRed=varnish(shade('华天馆 · 陶红珐琅',(.539,.013,.006),.248,.205),.421)
hLobby=varnish(modular('华天楼 · 磨光浅色石板',(.441,.396,.323),(.114,.112,.106),.884,.884,.00162,0,.039,False,rough=.238,relief=.00079))
hFlat=varnish(shade('华天馆 · 墙面漫反射亚克力',(.889,.87,.81),.241))
hPoster=shade('华天馆 · 棕色展板',(.057,.021,.014),.451)
hCream=shade('华天馆 · 灯膜白',(.758,.737,.688),.531)
hBoard=shade('电子元件 · 棕色电木',(.347,.153,.059),.486,.131,.181,.019)
def orbit(f,r,a,off=0):return f.off(r*sin(a),-r*cos(a),a+off)
def arcbody(f,r1,r2,a,b,z,h,m,n=None,front=True):
 # Both curved faces share a continuously sampled edge and do not overlap the glazing.
 n=n or max(8,int(abs(a-b)*r2/.032))
 p=[];fs=[]
 for th in np.linspace(a,b,n+1):
  for r,H in ((r1,0),(r2,0),(r2,h),(r1,h)):p.append(f.at(r*sin(th),-r*cos(th),z+H))
 for j in range(n):
  k=4*j
  for i in range(4):
   l=(i+1)%4;fs.append((k+i,k+4+i,k+4+l,k+l))
 fs.extend([(0,1,2,3),(n*4+3,n*4+2,n*4+1,n*4)])
 B.add(p,fs,m)
def arcglass(f,r,a,b,z,h):
 n=max(37,int((b-a)*r/.026))
 verts=[f.at(r*sin(t),-r*cos(t),z+j*h)for t in np.linspace(a,b,n+1)for j in [0,1]]
 B.add(verts,[(i,i+2,i+3,i+1)for i in range(0,2*n,2)],hGlass)
 for p in [a,b]:
  q=f.off(0,0,p)
  q.sheet(0,-r,z,.006,h,hTint)
def displayRing(f,z):
 # Alternating upholstered bays and display cabinets around the same column.
 lathe(f,0,0,z,[(1.183,.003),(1.183,.058),(1.473,.058),(1.483,.072),(1.483,.413),(1.47,.43),(.747,.43),(.746,.848)],hEdge,152)
 for k in [0,1]:
  a=k*pi;b1=radians(39.6)
  q=f.off(0,0,a)
  for side in [-1,1]:
   t1,t2=sorted([.001*side,side*b1])
   arcbody(q,.819,1.475,t1,t2,z+.431,.051,hIvory)
   arcbody(q,.752,.858,t1,t2,z+.48,.323,hIvory)
   arcbody(q,.753,.864,t1,t2,z+.793,.038,hIvory)
   arcbody(q,1.429,1.464,t1,t2,z+.471,.007,hForest)
  x0,x1=b1+.005,pi-b1-.005
  arcbody(q,.742,1.486,x0,x1,z+.411,.373,hEdge)
  arcbody(q,.763,1.444,x0+.011,x1-.011,z+.788,.028,hLinen)
  arcbody(q,.754,1.482,x0,x1,z+.783,.007,nickel)
  for v in [.775,1.485]:
   arcglass(q,v,x0,x1,z+.781,.48)
   for dz in (.785,1.246):arcbody(q,v-.004,v+.004,x0,x1,z+dz,.009,hTint)
  for t in [x0,x1]:
   side=q.off(0,0,t)
   side(.0,-1.135,z+.782,.009,.711,.474,hGlass)
   side(0,-1.135,z+1.253,.009,.708,.01,hTint)
  arcbody(q,.775,1.483,x0,x1,z+1.248,.009,hGlass)
  arcbody(q,.76,.773,x0,x1,z+1.211,.021,hLine)
  for j in [0,1,2]:
   t=x0+(j+.5)*(x1-x0)/3
   if j>0:q.off(0,0,x0+j*(x1-x0)/3)(0,-1.142,z+1.254,.004,.71,.004,hTint)
   fit_lamp('华天馆 · 展柜内灯',orbit(q,1.075,t),0,.0,z+1.204,2.896,.483,.258,(1.,.924,.792))
 flush('华天馆 · 双侧半环超白玻璃柜与象牙色坐凳')
displayRing(JH,zH)

def almond(f,z,w,L,tail,m):
 # Optical diffuser with tapered tip, gently indented at the stalk.
 pts=[]
 for i in range(44):
  a=i*tau/44
  x=w*.628*sin(a)*(1+.34*cos(a))
  y=L*.5*(1-cos(a))+.167*L*max(0,cos(a))**16
  pts.append((x,y))
 f.plate(pts,z,.048,m)
 g=[(x*1.044,y*1.04)for x,y in pts]
 f.plate(g,z+.05,.027,hEdge)
 f.plate([(-.037,L-.091),(-.024,L+.035),(.017,L+.134),(.029,L-.062)],z+.037,.049,hEdge)
def lightTree(f,z):
 # Tapered radial ribs branch out into illuminated, individually outlined leaves.
 lathe(f,0,0,z,[(.631,.613),(.643,.821),(.625,.844),(.544,1.107),(.461,1.586),(.425,1.988),(.427,2.259),(.36,2.606),(.337,2.873),(.313,3.344)],hEdge,112)
 for j in range(12):
  a=tau*j/12+.13
  g=f.off(0,0,a)
  reach=1.483+.429*(j%3)+.15*cos(j*2.1)
  lift=2.956+.188*(j%2)
  rows=[]
  for i in range(33):
   t=i/32.
   x=.0;y=.644-.249*sin(t*pi)+reach*t**4
   h=z+.791+(lift-.791)*(1-(1-t)**1.837)
   w=.163-.13*t**1.81
   dy=(-.249*pi*cos(t*pi)+4*reach*t**3)
   dz=(lift-.791)*1.837*(1-t)**.837
   N=hypot(dy,dz)
   r=.104-.091*t**2.94
   rows.append([g.at(dx*w,y+py*r*dz/N,h-py*r*dy/N)for dx,py in [(-.5,1),(.5,1),(.5,-1),(-.5,-1)]])
  vv=[pt for row in rows for pt in row];ff=[(3,2,1,0),(128,129,130,131)]
  for i in range(32):
   for k in (0,1,2,3):
    x=i*4+k;y=i*4+(k+1)%4
    ff.append((x,y,y+4,x+4))
  B.add(vv,ff,hEdge)
  path3(g,[(0,y,z1)for y,z1 in [((.644-.249*sin(t*pi)+reach*t**4)+.081,z+.79+(lift-.791)*(1-(1-t)**1.837))for t in np.linspace(0,.738,28)]],.011,hBright)
  if j%2==1:
   g.pipe((0,.392,z+2.182),(0,.331,z+3.294),.052,hEdge,14)
  for k in range(2):
   dist0=(1.11 if k==0 else 2.26)+.324*sin(3.702*j+1.067*k)
   h=z+3.168+.083*k+.051*cos(j*2.345)
   base=g.off(0,dist0,.362*cos(j*3.97+k))
   w=.403+.072*sin(j)
   L=.611+.113*cos(j*1.84)
   almond(base,h,w,L,.193,hBright)
   tube(*base.xy(0,.323),h+.071,.013,3.71+z-h-.071,hIron,8)
   if k:
    path3(g,[(0,reach+.424,z+lift),(.03,reach+.36,z+lift+.055),(.067,reach+.299,z+lift+.137)],.019,hEdge)
    tube(*g.xy(.067,reach+.299),lift+z+.134,.009,3.717-lift-.134,hIron,8)
 for i in range(12):
  q=orbit(f,1.921+.21*sin(i*2.7),i*pi/6+.395,pi+U(-.462,.428))
  L=.574+.133*sin(i)
  almond(q,z+3.271,.351,L,.133,hBright)
  tube(*q.xy(0,.31),z+3.324,.012,.414,hIron)
 for i in range(8):
  q=f.off(0,0,tau*i/8)
  fit_lamp('华天馆 · 树冠漫射',q,0,-1.947,z+2.91,39,.834,.588,(.868,.945,1.))
 flush('华天馆 · 树形灯骨架、枝条、叶片与吊线')
lightTree(JH,zH)

def horizontalText(g,x,y,z,t,h,mat,dep=.00017):
 o=g.label(t,x,y,z,h,mat,dep,'华天馆 · 展品说明')
 o.rotation_euler=(0,0,g.a)
 return o
def itemLabel(g,x,y,z,body,w=.183):
 soft_rect(g,x,y,z,w,.058,.006,.011,.002,hLabel,5)
 horizontalText(g,x,y,z+.0065,body,min(.0097,(w-.018)/len(body)),hPoster)
def ribbonMedal(g,z,k):
 or1=hGold
 tip=20 if k==1 else 8
 g(0,.036,z,.044,.015,.006,hGold);g(0,.036,z+.006,.041,.012,.002,hRed)
 for j in range(7):g((j-3)*.0049,.036,z+.0077,.0023,.0047,.00066,or1)
 wire_ring(g,0,.026,z+.003,.0041,.001,hGold,19,6)
 p=[((.028 if j%2==0 else .021)*cos(pi*j/tip),(.028 if j%2==0 else .021)*sin(pi*j/tip))for j in range(2*tip)]
 g.plate(p,z+.001,.004,hGold)
 tube(*g.xy(0,0),z+.005,.018,.002,hRed if k else opalm,44)
 wire_ring(g,0,0,z+.0074,.018,.00089,hGold,44,7)
 if k==0:horizontalText(g,0,0,z+.0077,'奖',.018,hRed,.00022)
 else:
  g.plate([((.012 if j%2==0 else .006)*cos(pi/2+j*pi/5),(.012 if j%2==0 else .006)*sin(pi/2+j*pi/5))for j in range(10)],z+.007,.002,hGold)
  g(0,.048,z+.002,.04,.017,.004,hRed)
  for h in [.041,.053]:g(0,h,z+.005,.041,.003,.002,hGold)
def oldNotes(g,z):
 # Shallow page curvature and stacked leaves, no scan or invented handwriting transcript.
 g(0,0,z,.186,.239,.013,hCopper)
 for i in range(9):
  q=g.off(U(-.002,.003),U(-.001,.002),U(-.031,.031))
  q(0,0,z+.013+.0012*i,.181,.236,.0012,hPaper)
 zz=z+.024
 g(0,.006,zz,.181,.221,.001,hPaper)
 for k in range(18):
  v=.092-.011*k
  g(0,v,zz+.001,.174,.00029,.00016,apron)
  pos=-.071+U(.001,.027)
  for j in range(R.randint(7,15)):
   u=pos+.00754*j
   if u>.081:break
   for i in range(3):
    q=g.off(u+U(-.0022,.0022),v+U(.002,.0062),U(-1.37,1.37))
    q(0,0,zz+.00108,U(.002,.005),.00034,.00012,hInk)
 for j in range(13):g(-.087,.091-j*.015,zz-.003,.004,.004,.005,teak)
def honours():
 q=orbit(JH,1.159,-pi/2)
 z=zH+.817
 k=q.off(-.129)
 itemLabel(k,0,.189,z,'李华天获得的部分奖章')
 itemLabel(k,0,-.056,z,'上世纪50年代，李华天佩戴的校徽',.183)
 ribbonMedal(k.off(-.038,.067,.123),z,1)
 ribbonMedal(k.off(.043,.067,-.001),z,0)
 tube(*k.xy(-.048,-.122),z,.016,.007,hCopper,32)
 wire_ring(k,-.048,-.122,z+.007,.014,.001,hGold,36,6)
 k(.029,-.122,z,.06,.017,.005,hGold)
 k(.029,-.122,z+.005,.057,.015,.002,hRed)
 horizontalText(k,.029,-.122,z+.0073,'东北工学院',.0096,hGold)
 itemLabel(q,.119,.191,z,'李华天的备课教案')
 oldNotes(q.off(.117,-.005,.127),z)
 for t in (-1,1):
  g=orbit(JH,1.141,-pi/2+t*.489)
  for j in range(3):
   p=g.off((j-1)*.167,.009,U(-.141,.144))
   p(0,0,z,.144,.207,.021,walnut)
   p(0,0,z+.019,.143,.203,.009,hPaper)
   p(0,0,z+.028,.145,.209,.003,postsH[(j+t)%3])
   p(0,.029,z+.031,.089,.063,.001,hPaper)
   for u in range(4):p(0,.05-u*.013,z+.032,.057,.001,.00039,hInk)
  itemLabel(g,0,.166,z,'教案与工作笔记')
 flush('华天馆 · 奖章、老校徽和教案')
postsH=[shade('华天馆 · 封面 %d'%i,c)for i,c in enumerate([(.192,.24,.236),(.244,.116,.037),(.213,.08,.054)])]
honours()
def components():
 q=orbit(JH,1.162,pi/2)
 z=zH+.817
 # Box of components, integrated circuit, probe board, capacitors, transistors and packet sleeves.
 b=q.off(.072,-.047,-.025)
 b(0,0,z,.346,.203,.009,elm)
 b(0,0,z+.009,.338,.199,.029,hPaper)
 for k in (-1,1):
  b(k*.167,0,z,.01,.208,.075,elm)
  b(0,k*.1,z,.333,.009,.075,elm)
 zz=z+.038
 for i in range(21):
  for j in range(12):
   tube(*b.xy((i-10)*.0153,(j-5.5)*.0154),zz,.0026,.00046,walnut,9)
 for i in (4,5,6,7,8,9):
  for j in range(5):
   u=.0161*i+U(-.006,.006);v=(j-2)*.029+U(-.004,.004)
   r=U(.003,.009);h=U(.004,.018)
   tube(*b.xy(u,v),zz+.0004,r,h,nickel,16)
   wire_ring(b,u,v,zz+.0005+h,r,.00068,hGold,17,5)
   tube(*b.xy(u,v),zz+h,r*.321,.002,iron,12)
 for j in range(14):
  u=U(-.124,.039);v=U(-.076,-.043);r=U(.0021,.005)
  tube(*b.xy(u,v),zz,r,.014,apron,12);tube(*b.xy(u,v),zz+.014,r+.00043,.003,nickel,12)
 for j in range(2):
  b(-.093,.051+.024*j,zz+.009,.069,.017,.008,black)
  for k in (-1,1):
   for i in range(12):b(-.121+.0051*i,.051+.024*j+k*.009,zz,.00146,.003,.011,nickel)
  for i in range(8):b(-.117+.005*i,.054+.024*j,zz+.017,.002,.0038,.00041,zinc)
 b.pipe((-.009,.046,zz+.016),(.029,.046,zz+.016),.013,hRed,24)
 for k in [-1,1]:b.pipe((.011,.046,zz+.016),(.011+k*.036,.045,zz+.016),.0011,apron,7)
 for k in range(4):
  g=q.off(.217-k*.123,.096,.051*(-1)**k)
  g(0,0,z,.102,.065,.046,hPaper);g(0,-.033,z+.003,.096,.002,.04,hRed)
  g(0,0,z+.045,.095,.059,.001,hRed)
  wire_ring(g,0,0,z+.046,.022,.001,pvc,28,5)
  for j in [-1,1]:g(0,.023*j,z+.046,.091,.002,.00045,pvc)
 for i in range(3):
  g=orbit(JH,1.113,pi/2-.356-i*.201)
  g(0,.007,z,.178,.252,.011,hBoard)
  for j in range(4):
   u=(j-1.5)*.037
   g(u,.019,z+.016,.023,.089,.016,black)
   for k in range(11):
    for t in [-1,1]:g(u+t*.014,(k-5)*.007+.017,z+.01,.005,.0016,.011,nickel)
   g(u,-.06,z+.01,.009,.061,.002,hGold)
   for k in (-1,1):
    tube(*g.xy(u,.092*k),z+.011,.011,.031,nickel,16)
    wire_ring(g,u,.092*k,z+.037,.011,.001,hCopper,18,6)
    tube(*g.xy(u,.092*k),z+.043,.01,.001,apron,14)
  for j in range(24):g((j-11.5)*.0069,.125,z+.011,.0041,.016,.003,hGold)
 itemLabel(q,.048,.214,z,'电子元器件')
 g=orbit(JH,1.137,pi/2+.49)
 g(0,0,z,.379,.259,.084,walnut)
 g(0,0,z+.082,.368,.251,.006,apron)
 for i in (-1,1):
  tube(*g.xy(i*.092,.048),z+.088,.06,.016,iron,36)
  tube(*g.xy(i*.092,.048),z+.104,.051,.003,hPaper,32)
  for j in range(21):
   t=.237+j*(pi-.474)/20
   g.off(i*.092+.042*cos(t),.048+.042*sin(t),t)(0,0,z+.107,.009,.0012,.00048,black)
  g.pipe((i*.092,.048,z+.108),(i*.092-.024,.088,z+.108),.001,hRed)
  tube(*g.xy(i*.097,-.064),z+.088,.028,.043,iron,24)
  g(i*.097,-.055,z+.131,.002,.028,.001,opalm)
 flush('华天馆 · 电子元件、插脚、纸盒和指针仪表')
components()

def hBack(f,L,low=True):
 z=zH
 f(0,.104,z,L,.211,3.727,hWall)
 f(0,-.008,z+.055,L,.043,.075,hEdge)
 f(0,-.018,z+.136,L,.016,.013,hLine)
 for i in [.321,2.927]:f(0,-.013,z+i,L,.013,.019,hBright)
 f(0,-.054,z+3.287,L,.152,.05,hLine)
 f(0,-.416,z+3.393,L,1.087,.291,hEdge)
 f(0,-.971,z+3.397,L,.083,.197,hEdge)
 n=round(L/1.168)
 for j in range(n):
  x=(j+.5-n*.5)*L/n
  tube(*f.xy(x,-.771),z+3.377,.048,.021,apron,19)
  tube(*f.xy(x,-.771),z+3.371,.039,.009,hBright,23)
  if j%2==0:
   o=fit_lamp('华天馆 · 顶角洗墙',f,x,-.673,z+3.34,23,.446,.123,(1.,.923,.845))
   o.rotation_euler=(Vector(f.at(x,.0,z+1.511))-o.location).to_track_quat('-Z','Y').to_euler()
def visitorShell():
 z=zH;f=JH
 f(0,0,z-.054,21.432,10.345,.053,hRug)
 f(0,0,z+3.711,21.524,10.433,.143,roofBlack)
 # Walls stop short of each corner. Return the textile, recessed light strips and baseboard continuously on a radius.
 hBack(f.off(0,4.997),18.82)
 for k in (-1,1):hBack(f.off(k*10.49,0,-k*pi/2),7.834)
 hBack(f.off(-4.158,-4.997,pi),10.504)
 hBack(f.off(6.701,-4.997,pi),5.418)
 # Front opening 1.094 ... 3.992 remains free of structural and decorative walls.
 f(2.543,-5.093,z+2.912,2.921,.237,.928,hEdge)
 for k in (1.072,4.008):f(k,-5.121,z,.083,.366,2.941,hCopper)
 f(2.543,-5.119,z+2.906,3.055,.377,.085,hCopper)
 for i in [-1,1]:
  for j in [-1,1]:
   center=f.off(i*9.41,j*3.917)
   a=atan2(j,i)+pi/2-pi/4
   b=a+pi/2
   arcbody(center,1.08,1.224,a,b,z,3.704,hWall,40)
   for v in [.321,2.927]:arcbody(center,1.063,1.077,a,b,z+v,.019,hBright,40)
   arcbody(center,1.042,1.077,a,b,z+.051,.083,hEdge,40)
   arcbody(center,.037,1.112,a,b,z+3.391,.309,hEdge,40)
 # Transverse black ceiling baffles cast a distinct shadow over the white diffuser tree.
 for j in range(113):
  x=(j-56)*.17
  f(x,0,z+3.434,.061,8.159,.236,hIron)
 for k in (-1,1):
  f(0,3.216*k,z+3.624,19.052,.083,.09,iron)
 for i in range(8):
  x=-8.695+2.491*i
  for k in (-1,1):
   y=2.881*k
   fit_lamp('华天馆 · 顶棚漫射',f,x,y,z+3.381,69,1.86,.652,(.965,.966,1.))
 for y in (-3.896,3.896):
  fit_lamp('华天馆 · 线光',f,0,y,z+3.322,182,18.15,.2,(.973,.896,.804))
 flush('华天馆 · 灰色展墙、弧形阴角、筒灯及黑色方通')
visitorShell()
def vestibuleH(f,z):
 f(0,2.887,z-.039,31.789,5.795,.038,hLobby)
 f(0,2.925,z+3.589,31.871,5.925,.071,hEdge)
 for i in range(-12,13):
  for y in [1.679,4.514]:
   x=i*1.214;ceiling_disc(f,x,y,z+3.567,.065)
   if i%2==0:fit_lamp('华天馆 · 前厅',f,x,y,z+3.49,53,.536,.332,(1.,.941,.87))
 # Entry inscription on the left of the actual exhibition opening.
 f(-1.691,5.432,z,5.292,.195,3.61,hBase)
 f(-1.696,5.52,z,5.57,.11,3.639,hCopper)
 for j in range(5):f(-4.162+1.021*j,5.334,z,.003,.006,3.593,cement)
 for k in [-1,1]:
  f(-1.695+k*2.672,5.348,z,.019,.047,3.58,hLine)
  f(-1.691+k*2.723,5.36,z,.074,.247,3.59,hBase)
 f(-1.691,5.294,z,5.328,.152,.119,dkgran)
 # Slanted return with a recessed ribbon of light.
 g=f.off(-4.41,5.413,.337);g(-.623,.017,z,1.264,.142,3.622,hBase)
 f(-10.734,5.254,z,10.279,.241,3.624,hBase)
 f(10.03,5.54,z,11.988,.176,3.598,hBase)
 for u in (-3.004,-1.69,-.428):
  o=fit_lamp('华天馆 · 铭文斜光',f,u,4.812,z+3.422,34,.322,.27,(1.,.886,.764))
  o.rotation_euler=(Vector(f.at(u,5.343,z+2.058))-o.location).to_track_quat('-Z','Y').to_euler()
 for sg in [-1,1]:
  security_door(f.off(sg*14.971,2.763,-sg*pi/2),0,0,z,1.936,2.731,iron)
  f(sg*15.123,2.771,z,.183,5.971,3.617,hBase)
  f(sg*15.131,10.731,z,.215,10.292,3.991,hBase)
 f(0,16.143,z,31.147,.275,4.017,hBase)
 f(0,8.222,z+3.931,31.142,16.277,.151,hIron)
 for x in [-8.143,8.446]:
  f(x,.821,z,6.913,.432,.972,ashlar)
  glazed(f,x,.712,z+.973,6.929,2.662,hSide,iron,1.054,.658)
 for x in [-3.981,3.981,-11.76,11.76]:f(x,.613,z,1.193,1.224,3.821,hBase)
 entry(f,0,1.034,z,6.801,3.628,iron,hPorch,2.628)
 f(0,.242,z,6.803,1.435,.013,dkgran)
 flush('华天楼 · 四层部分南入口及华天馆前室',.003)
vestibuleH(hallH,zH)
run('lettering')
wordsRelief(hallH,-1.691,5.303,zH+2.051,.904,'馆',hSign)
run('exhibition')
report['huatian']={'zone':'信息学馆西侧四层楼南入口，室内按实拍选取代表性片段','porch':list(hallH.at(0,1.034,zH)),'tree':list(JH.at(0,0,zH)),'source':'https://neunews.neu.edu.cn/dwxcb/szzt/lhtjng.htm','cases':2,'subjects':['器件盒、分立元件','校徽、奖章及教案'],'illustrative':'展板使用自行绘制的几何插图，无原始档案照片和手稿。'}
