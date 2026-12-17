"""Exhibit graphics are interpretive. No original photographs or scans are stored in this file."""
sepiaInk=[shade('厅内重绘 · 墨色 %02d'%i,c,.483) for i,c in enumerate([(.036,.027,.019),(.106,.071,.058),(.177,.123,.083),(.254,.181,.124),(.365,.278,.179),(.519,.417,.307),(.62,.568,.476),(.761,.711,.613)])]
coolInk=[shade('厅内重绘 · 彩色 %02d'%i,c,.457) for i,c in enumerate([(.009,.015,.027),(.039,.059,.081),(.048,.082,.132),(.072,.158,.249),(.141,.307,.468),(.269,.417,.561),(.503,.621,.692),(.798,.801,.753)])]
def histories(g,x,z,w,h,k,mt,number):
 # Geometric relief on printed panels. A restrained colour range keeps the archive and later periods distinct.
 pal=coolInk if mt else sepiaInk
 f=g.off(x,-.061)
 z0=z+.19
 h1=h-.202
 def px(x,y,l,H,m,layer=0):
  x1,y1=max(0,x),max(0,y);x2,y2=min(1,x+l),min(1,y+H)
  if x2<=x1 or y2<=y1:return
  f.sheet((.5*(x1+x2)-.5)*w,-.001*layer,z0+y1*h1,(x2-x1)*w,(y2-y1)*h1,pal[m] if type(m)==int else m)
 def plate(x,y,r,m,layer):
  roundel(f,(x-.5)*w,-.001*layer,z0+y*h1,r*h1,pal[m]if type(m)==int else m,19,.00056)
 f(0,.032,z,w,.042,h,hPoster)
 f(0,.01,z+.164,w,.011,h-.163,vanillaPlate)
 px(0,0,1,1,5)
 for j in range(31):px(j/31,.237,1/31,1,pick([3,4,5,5,5,5,6,6]),1)
 px(0,0,1,.27,2,2)
 if k%5==0:
  # A bank of panels, analog dials, patch cords, toggles and rotary controls.
  for j in range(5):
   u=.014+j*.191;y=.104+.035*j
   px(u,y,.187,.69,2,3);px(u+.008,y+.018,.169,.639,4,4)
   for v in range(6):
    py=y+.041+.098*v
    px(u+.011,py,.163,.084,6 if j%3 else 5,5)
    if (j+v)%2==1:
     px(u+.024,py+.018,.12,.05,2,6)
     for e in range(5):px(u+.029+e*.022,py+.023,.016,.036,pick([3,4,5,6]),7)
    else:
     for e in range(4):
      plate(u+.03+e*.042,py+.041,.014,0,6)
      px(u+.029+e*.042,py+.041,.003,.017,7,7)
 elif k%5==1:
  # Manuscript, book spine, inset diagram and two drafting sheets.
  px(.022,.044,.956,.909,3,3)
  for j in range(2):
   x=.043+.475*j;y=.074-.016*j
   px(x,y,.452,.858,7 if j else 6,4);px(x,y,.011,.853,4,5)
   px(x+.119,y+.736,.217,.034,1,6)
   for i in range(18):
    for p in range(3):px(x+.056+p*.12,y+.077+.034*i,U(.056,.114),.008,pick([2,3,4]),6)
  px(.566,.189,.261,.256,6,7)
  for i in range(4):
   px(.584,.22+i*.058,.204,.026,4,8)
   px(.594+i*.059,.201,.006,.223,3,9)
 elif k%5==2:
  # A multistorey college elevation in the style of an archival architectural rendering.
  px(0,0,1,.87,6,3);px(0,0,1,.173,2,4)
  for j in range(3):
   x=.014+j*.329
   px(x,.183,.326,.423+.131*(j==1),4,5)
   for i in range(5):
    for t in range(4):
     u=x+i*.065+.012;y=.21+t*.092
     px(u,y,.036,.076,2,6);px(u+.011,y,.003,.076,6,7)
     px(u-.007,y,.056,.009,7,8)
  for j in range(13):
   u=U(.021,.98);y=U(.19,.43)
   px(u,.132,.011,y-.1,1,9)
   for i in range(18):
    cx=u+U(-.043,.044)
    if .053<cx<.947:plate(cx,y+U(-.054,.082),U(.018,.049),pick((1,2,2,3,4)),10+i%4)
 elif k%5==3:
  # Stylised oscilloscope and chart.
  px(.033,.073,.936,.817,2,3);px(.063,.128,.883,.72,5,4)
  px(.084,.18,.487,.647,1,5);px(.105,.207,.447,.587,0,6)
  for j in range(11):px(.12+j*.041,.221,.002,.55,3,7)
  for j in range(8):px(.112,.241+j*.073,.429,.002,3,7)
  for j in range(123):px(.113+j*.00346,.445+.155*sin(.135*j)*sin(.026*j),.004,.021,6,8)
  for i in range(3):
   for j in range(4):
    xx=.651+i*.109;yy=.239+j*.18
    plate(xx,yy,.046,2,6);plate(xx,yy,.027,4,7)
    px(xx,yy,.004,.034,7,8)
 else:
  # Technology across generations, cathode ray terminals in the lab.
  px(0,.632,1,.2,1,3)
  for j in range(5):px(.012+.201*j,.637,.174,.192,4,4)
  for j in range(3):
   xx=.057+j*.312
   px(xx,.263,.251,.481,6,5)
   px(xx+.018,.326,.215,.373,2,6)
   px(xx+.029,.358,.197,.327,1,7)
   for t in range(11):px(xx+.044,.411+.019*t,U(.041,.153),.007,4,8)
   px(xx-.011,.159,.261,.082,6,9)
   for t in range(9):px(xx+t*.027,.168,.016,.061,5,10)
   px(xx+.157,.273,.043,.016,hRed if mt else 1,8)
 f.label(str(number),-.5*w+.134,-.005,z+.117,.069,white,.001,'华天馆 · 纪年')
 for i in range(2):f(-w*.041,-.004,z+.054+.019*i,w*(.773-.176*i),.006,.0045,opalm)
vanillaPlate=shade('华天馆 · 展板磨砂边',(.594,.572,.489),.482)
def hDisplays():
 f=JH;z=zH
 def chapter(g,x,title,sub,y0,y1):
  g(x,-.096,z+.165,1.549,.101,3.048,hCopper)
  g(x,-.082,z+.131,1.593,.066,.044,hGold)
  g.label(title,x-.166,-.158,z+2.678,.182,hGold,.006,'华天馆 · 展区')
  g.label(sub,x+.122,-.158,z+2.45,.182,hGold,.006,'华天馆 · 展区')
  g.label(str(y0)+' - '+str(y1),x,-.159,z+2.176,.083,hGold,.002,'华天馆 · 年表')
 north=f.off(0,4.997)
 chapter(north,-3.35,'求学之路','赤子归国',1922,1949)
 chapter(north,3.061,'教书育人','开创学科',1952,1983)
 west=f.off(-10.49,0,pi/2)
 east=f.off(10.49,0,-pi/2)
 chapter(east,.31,'敢为人先','光耀百年',1984,2007)
 chapter(west,-2.8,'科教报国','薪火相传',2004,2023)
 for i,(x,year) in enumerate([(-8.234,1922),(-6.591,1943),(-5.003,1947),(-1.726,1948),(-.187,1949),(1.307,1952),(4.746,1975),(6.213,1980),(7.573,1981),(8.857,1983)]):
  w=1.163 if i>=6 else 1.296
  if i in (1,4,6,8):
   for k in [0,1]:histories(north,x,z+.714+.996*k,w,.912,i+k,i>4,year)
  else:histories(north,x,z+.919,w,1.449,i+1,i>5,year)
 for g,layout in [(west,[(-1.25,2004),(.065,2007),(1.524,2023),(2.839,2023)]),(east,[(-3.172,1984),(-1.92,1991),(-.81,1993),(1.918,2004),(3.126,2007)])]:
  for i,(x,year)in enumerate(layout):
   if i==2 and g==east:x=-.986
   if i in (0,2):histories(g,x,z+.974,1.027 if i!=2 else .734,1.384,i,1,year)
   else:
    for k in [0,1]:histories(g,x,z+.703+.98*k,1.002,.898,i+k+2,1,year)
 south=f.off(0,-4.997,pi)
 for i,(x,yr) in enumerate([(-8.133,1991),(-6.515,1994),(-4.986,1998),(.465,1943),(2.147,1947),(3.889,1952),(5.512,1975),(7.062,1980),(8.612,1981)]):
  histories(south,x,z+1,1.354,1.478,i,yr>=1975,yr)
 flush('华天馆 · 主题展板、时间轴与计算机发展浮雕')
hDisplays()
