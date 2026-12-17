"""Representative installation inside the northern low pavilions.
Exhibition displays, task lights and the moulded test desk are built as separate layers.
Graphics are illustrative. No photos or screenshots are mapped to the screens."""
col('47.1  未来先进计算实验室  |  展陈与折线顶棚')
nxTile=varnish(modular('实验室 · 象牙釉面地板',(.601,.581,.503),(.239,.217,.163),.817,.817,.0028,0,.038,False,rough=.174,relief=.00036),.197,.138)
nxW=varnish(shade('实验室 · 高光白烤漆',(.648,.671,.691),.267,.052,.074,.078,.000021),.337,.171)
nxSkirt=shade('实验室 · 冷灰防撞板',(.183,.201,.23),.274,.566,.087,.148,.00021)
nxPlaster=shade('实验室 · 白色展墙',(.692,.696,.683),.715,noise=.079,scale=.087,bump=.00017)
nxInk=shade('图文 · 丝印深蓝',(.01,.057,.162),.395)
nxInk2=shade('图文 · 石墨',(.036,.049,.063),.511)
nxPanel=make('屏幕 · 未来先进计算',(.003,.029,.125),.267,.136,emit=1.512)
nxNeon=make('屏幕 · 蓝图',(.01,.215,.993),.464,emit=2.753)
nxCyan=make('展台 · 藏光灯条',(.153,.526,1.),.184,emit=9.611)
nxText=make('屏幕 · 浅色',(.733,.869,1.),.382,emit=1.541)
nxYellow=make('屏幕 · 图文',(.825,.492,.079),.476,emit=.986)
nxWhite=make('实验室 · 面光灯',(.842,.928,1.),.334,emit=3.13)
nxDark=shade('设备 · 哑黑聚合物',(.012,.019,.026),.479,.1,.107,.005,.000043)
nxGreen=shade('计算节点 · 覆铜板',(.01,.073,.051),.356,.265,.081,.012,.000053)
nxZ=nbZ+.009
def nxTextline(f,txt,u,v,z,h,m=nxInk,w=None):
 plate_label(f,txt,u,v,z,w or h*len(txt)*1.079,h,m,.00106,'实验室 · 导视和屏幕字')
def nxSpots(f,z,L):
 f(0,0,z,.041,L,.066,nxDark)
 f(0,0,z-.003,.019,L-.084,.012,nxWhite)
 nc=max(2,int(L/1.831))
 for j in range(nc):
  y=L*((j+.5)/nc-.5)
  tube(*f.xy(0,y),z+.059,.007,.387,nxSkirt,8)
  f(0,y,z-.047,.069,.168,.047,nxDark)
  f.pipe((0,y,z-.023),(0,y,z-.093),.014,nxSkirt,12)
  m=.097 if j%3 else -.119
  a=Vector((0,y,z-.081));b=Vector((m,y+.025,z-.21));v=(b-a).normalized()
  f.pipe(a,b,.04,pvc,16)
  f.pipe(b,b+v*.019,.042,nxSkirt,18)
  f.pipe(b+.014*v,b+.027*v,.033,nxWhite,17)
def nxBoard(f,z,title,sub,variant=0):
 f(0,-.051,z+.059,2.948,.123,2.897,nxW)
 f(0,-.112,z+.251,2.822,.023,2.393,nxTile)
 f(0,-.142,z+.681,2.755,.074,1.589,nxSkirt)
 f(0,-.174,z+.699,2.722,.032,1.55,black)
 f(0,-.192,z+.726,2.663,.009,1.494,nxPanel)
 # Layered line art sits behind the anti-reflective protective face.
 def line(p,mat=nxNeon,r=.003):path3(f,[(u,-.209,z+h)for u,h in p],r,mat,6)
 for a in [-1,1]:
  line([(.03*a,.81),(1.069*a,.81),(1.26*a,.986),(1.26*a,2.073),(.977*a,2.073),(.941*a,2.032),(.174*a,2.032)],nxNeon,.0064)
  line([(1.297*a,1.073),(1.297*a,1.887)],nxText)
  for j in range(16):f(a*(.664+.0321*j),-.209,z+2.131,.017,.004,.028,nxNeon)
 if variant==1:
  for i in range(3):
   for k in range(3):
    u=-.483+.476*i;h=1.228+.245*k
    for l in range(4):
     u1=u-.057+.047*l
     f(u1,-.211,z+h,.028,.005,.153,nxNeon if l%2 else nxText)
  for j in (-1,1):
   for i in range(7):f(j*.928,-.211,z+1.13+i*.091,.35-i*.026,.006,.012,nxCyan if i==6 else nxNeon)
 else:
  for level,r in enumerate([.246,.297,.32,.379]):
   ls=[(r*cos(k),1.541+r*sin(k))for k in np.linspace(level*.92,level*.92+5.11,41)]
   line(ls,nxNeon if level!=1 else nxYellow,.0037 if level<3 else .014)
  for j in range(6):
   p=j*pi/3;u=.417*cos(p);h=1.542+.327*sin(p)
   q=1 if cos(p)>0 else -1
   line([(u,h),(.491*q,h),(.538*q,h+.047),(.84*q,h+.047)],nxCyan,.0035)
   f(.971*q,-.213,z+h+.024,.193,.007,.049,nxNeon if j%2 else nxText)
  nxTextline(f,'NEU',0,-.218,z+1.541,.057,nxText,.232)
 nxTextline(f,title,0,-.218,z+2.114,.049,nxText)
 nxTextline(f,sub,0,-.214,z+.927,.047,nxText)
 f.sheet(0,-.226,z+.721,2.664,1.497,clear)
 for z0 in (.222,2.316):
  f(0,-.127,z+z0,2.771,.066,.376,nxW)
  if z0<1:nxTextline(f,'展示内容',-1.111,-.166,z+z0+.233,.062,nxInk)
  if z0>1:
   nxTextline(f,'计算机科学与工程学院',-.681,-.168,z+z0+.243,.056,nxInk)
   nxTextline(f,'COLLEGE OF COMPUTER SCIENCE AND ENGINEERING',-.452,-.168,z+z0+.125,.034,nxInk2,1.664)
   nxTextline(f,'NEU',1.053,-.168,z+z0+.192,.098,nxInk,.287)
  else:
   nxTextline(f,sub,-.253,-.171,z+z0+.232,.053,nxInk2)
   nxTextline(f,'NORTHEASTERN UNIVERSITY',.235,-.169,z+z0+.12,.033,nxInk2,1.047)
   for j in range(15):f(.874+j*.024,-.169,z+z0+.088,.009,.006,.069+j*.008,nxInk if j%3==0 else nxSkirt)
 f(0,-.113,z+2.726,1.855,.071,.182,nxWhite)
 nxTextline(f,title,0,-.152,z+2.811,.084,nxInk)
 for k in (-1,1):
  f(.952*k,-.141,z+2.727,.032,.057,.184,nxSkirt)
  f(.998*k,-.139,z+2.727,.013,.044,.184,nxText)
 f(0,-.072,z+.022,2.983,.122,.093,nxSkirt)
def nxChip(f,z):
 f(0,0,z,.449,.352,.024,nxGreen)
 for j in range(4):
  for k in range(5):
   x=(j-1.5)*.088;y=(k-2)*.056
   f(x,y,z+.024,.077,.046,.019,nxDark)
   f(x,y,z+.044,.069,.041,.006,nxSkirt)
   for u in range(8):f(x-.029+u*.008,y,z+.049,.0033,.039,.011,iron)
 for k in range(5):f((k-2)*.082,-.176,z+.021,.071,.051,.039,nxSkirt)
 for j in (-1,1):f(j*.207,0,z+.023,.014,.288,.011,raisedGold)
def nxPodium(f,z,L):
 soft_rect(f,0,0,z,L-.294,.838,.073,.065,.015,nxSkirt)
 soft_rect(f,0,0,z+.069,L-.166,.957,.652,.072,.026,nxW)
 soft_rect(f,0,0,z+.691,L+.081,1.141,.085,.076,.016,nxCyan)
 soft_rect(f,0,0,z+.759,L+.138,1.213,.234,.083,.023,nxW)
 soft_rect(f,0,0,z+.978,L+.146,1.22,.053,.083,.011,nxSkirt)
 soft_rect(f,0,0,z+1.026,L+.157,1.227,.021,.081,.007,nxW)
 for k in range(-1,2):
  x=k*L*.294
  f(x,.041,z+1.051,.491,.375,.02,black)
  if not k:nxChip(f.off(x,.031),z+1.072)
  else:
   g=f.off(x,0)
   for j in [-1,1]:
    soft_rect(g,j*.123,.048,z+1.072,.217,.311,.346,.018,.007,nxDark)
    for h in range(9):g(j*.123,-.11,z+1.124+h*.029,.142,.008,.006,iron)
    for h in range(4):g(j*.123+(h-1.5)*.034,-.111,z+1.384,.019,.01,.006,nxNeon if h==0 else nxSkirt)
    tube(*g.xy(j*.124,.17),z+1.417,.012,.231,black,10,.007)
  f(x,-.369,z+1.049,.276,.136,.006,white)
  for j in range(7):f(x,-.415+j*.011,z+1.054,.197-j*.009,.003,.004,inkBlue)
 for k in (-1,1):
  o=fit_lamp('实验室 · 展台灯槽',f,0,k*.576,z+.711,47,L*.894,.082,(.115,.43,1.))

def nxLabRobot(f,z):
 # Tabletop mechatronics display on the floor, polycarbonate covers and joint housings.
 soft_rect(f,0,0,z+.371,.219,.609,.183,.093,.055,nxW,12)
 soft_rect(f,0,0,z+.552,.122,.334,.018,.045,.008,nxSkirt,8)
 for sx in (-1,1):
  for v in (-.219,.219):
   g=f.off(0,v)
   pts=[(sx*.119,0,z+.441),(sx*.159,-.174,z+.211),(sx*.189,.007,z+.043)]
   for a,b in zip(pts,pts[1:]):
    g.pipe(a,b,.029,nxSkirt,16)
    g.pipe(Vector(a).lerp(Vector(b),.081),Vector(a).lerp(Vector(b),.836),.041,nxW,20)
   for x,y,h in pts[:-1]:
    g.pipe((x-.034,y,h),(x+.034,y,h),.053,nxDark,26)
    g.pipe((x-.037,y,h),(x+.037,y,h),.043,nxW,26)
    g.pipe((x-.038,y,h),(x+.038,y,h),.02,nxSkirt,19)
   soft_rect(g,sx*.189,.002,z,.069,.109,.054,.033,.023,nxDark,7)
 soft_rect(f,0,-.271,z+.392,.17,.149,.149,.041,.043,nxW,8)
 soft_rect(f,0,-.344,z+.434,.128,.039,.068,.014,.019,nxDark,7)
 for s0 in (-.04,.04):roundel(f,s0,-.364,z+.471,.016,nxPanel,18,.004)
def nxPortal(f,z):
 for side in [-1,1]:
  shape(f,[(side*x,z+y)for x,y in [(1.262,0),(1.262,2.338),(.806,2.793),(0,2.936),(0,3.576),(2.293,3.255),(2.293,0)]],0,.235,nxPlaster)
  p=[(side*x,-.246,z+y)for x,y in [(1.546,.0),(1.546,2.452),(.994,3.014),(.201,3.182)]]
  path3(f,p,.0181,nxWhite)
  f(1.767*side,.217,z,1.009,.526,2.353,nxPlaster)
  f(.049,.217,z+2.905,2.685,.527,.457,nxPlaster)
def nxRoof(f,a,b,z1,z2,mt,lo=72.287,hi=98.675,th=.063):
 v=[f.at(x,y,z)for x,y,z in ((lo,a,z1),(hi,a,z1),(hi,b,z2),(lo,b,z2))]
 solid_xy(v,th,mt)
def nxLab():
 f=Face(0,0);z=nxZ
 # Three intersecting soffits; inset diffusers match the long edge of the brighter crease.
 tilezone(72.237,98.47,442.319,449.296,z,.082,nxTile)
 tilezone(77.08,95.206,440.512,442.185,z,.104,nxTile)
 tilezone(79.463,85.91,439.996,440.514,z,.065,nxTile)
 f(85.415,449.319,z,26.291,.244,3.291,nxPlaster)
 f(85.417,449.17,z,26.29,.101,.11,nxSkirt)
 shape(Face(72.336,0,pi/2),[(442.304,z),(449.322,z),(449.322,3.51),(446.389,4.159),(442.304,3.348)],.049,.199,nxPlaster)
 for x1,x2 in [(72.299,78.811),(85.061,98.551)]:
  f((x1+x2)/2,442.335,z,x2-x1,.239,3.126,nxPlaster)
  f((x1+x2)/2,442.469,z,x2-x1,.047,.119,nxSkirt)
 f(81.949,442.351,3.031,6.704,.25,.358,nxPlaster)
 f(82.188,441.473,3.267,7.443,1.809,.077,nxPlaster)
 for x1 in [78.626,85.316]:
  f(x1,441.375,z,.255,2.177,3.087,nxPlaster)
 nxRoof(f,442.361,444.804,3.301,3.781,nxPlaster)
 nxRoof(f,444.804,446.39,3.781,4.073,nxPlaster)
 nxRoof(f,446.39,449.314,4.073,3.378,nxPlaster)
 for j in range(5):
  x=72.595+j*5.302
  nxRoof(f,443.767,445.859,3.558,3.941,nxWhite,x,x+3.767,.064)
  for w in [.0,1.244,2.523,3.748]:
   f.pipe((x+w,443.746,3.537),(x+w,445.891,3.929),.028,pvc)
  fit_lamp('实验室 · 面光漫射',f,x+1.817,444.916,3.491,196,3.36,1.717,(.812,.916,1.))
 for j in range(4):
  x=74.69+6.417*j
  nxSpots(Face(x,447.692,pi/2),3.462,6.413)
  nxSpots(Face(x,443.193,pi/2),3.169,6.42)
  fit_lamp('实验室 · 展墙',f,x,447.102,3.441,76,4.633,.876,(.951,.97,1.))
 titles=[('先进计算实验室','计算机科学与工程'),('计算系统','异构计算'),('工业场景数字化','先进计算'),('计算与应用','系统与应用'),('未来先进计算实验室','计算机科学与工程'),('先进计算','实验与展示')]
 for j,x in enumerate([74.373,78.21,81.823,86.981,91.822,95.776]):
  nxBoard(Face(x,449.178),z,*titles[j],j%2)
 for x in [76.811,89.66,94.093]:nxPodium(Face(x,445.018),z,3.141 if x<80 else 3.677)
 for j,x in enumerate([74.186,87.685,91.724,95.888]):
  nxBoard(Face(x,442.504,pi),z,*titles[2+j],(j+1)%2)
 for j in range(4):
  x=76.103+j*.796
  soft_rect(f,x,442.829,z,.674,.526,.617,.034,.014,nxW,4)
  f(x,442.829,z+.604,.648,.497,.047,nxSkirt)
  tube(x,442.829,z+.647,.056,.479,nxDark,15,.041)
  f(x,442.767,z+.928,.635,.073,.446,nxDark)
  for i in range(5):f(x+(i-2)*.053,442.808,z+1.036,.016,.004,.169,nxSkirt)
  for v in (-1,1):f(x+v*.083,442.821,z+1.047,.013,.072,.235,nxDark)
 nxLabRobot(Face(81.38,448.06,-pi*.427),z)
 nxPortal(Face(98.44,445.791,-pi/2),z)
 for y in [443.,448.345]:
  f(98.592,y,z,.327,1.616,3.313,nxPlaster)
 shape(Face(98.543,0,pi/2),[(442.28,3.302),(449.3,3.302),(449.3,3.57),(446.39,4.16),(442.28,3.535)],.111,.218,nxPlaster)
 f(99.71,446.01,z-.018,3.808,4.886,.018,nxTile)
 f(101.073,446.664,z,.337,4.381,3.361,nxPlaster)
 for y in (444.503,448.467):f(99.937,y,z,2.427,.217,3.397,nxPlaster)
 for j in range(5):
  f(100.89,445.033+j*.742,z+.587,.042,.658,1.591,nxPanel)
 f(99.955,446.431,3.465,2.82,4.028,.067,nxPlaster)
 fit_lamp('实验室 · 出口',f,99.61,445.931,3.362,98,.933,1.896)
 flush('未来先进计算实验室 · 大屏、背光岛台、四足机器人与折面灯槽',.00094)
 report['computing']={'floor_m':z,'entry':[82.685,440.109],'area_shown_m2':194,'display':'展台图文、展品为示意，未复刻真实研究数据'}
nxLab()
