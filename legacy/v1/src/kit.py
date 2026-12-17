col('16  家具样式与工艺')
def arcwall(x,y,z,rad,th,h,lo,hi,m,n=42):
 rays=[lo+(hi-lo)*i/n for i in range(n+1)]
 v=[(x+a*cos(t),y+a*sin(t),z+b)for t in rays for a,b in [(rad-th*.5,0),(rad+th*.5,0),(rad+th*.5,h),(rad-th*.5,h)]]
 B.add(v,[(3,2,1,0),(4*n,4*n+1,4*n+2,4*n+3)]+[(4*j+k,4*j+(k+1)%4,4*j+4+(k+1)%4,4*j+4+k) for j in range(n) for k in range(4)],m)
def crown(x,y,z,w,d,h,m):
 N=36;v=[(x+w*cos(tau*q/N)*sin(pi*k/14),y+d*sin(tau*q/N)*sin(pi*k/14),z+h*cos(pi*k/14))for k in range(15)for q in range(N)]
 B.add(v,[(k*N+i,(k+1)*N+i,(k+1)*N+(i+1)%N,k*N+(i+1)%N)for k in range(14)for i in range(N)],m)
def furniture():
 # library seats, a slightly raked frame and curved back slats
 for a in [-1,1]:
  for b in [-1,1]:
   box(.205*a,.197*b,.008,.043,.043,.417 if b>0 else .847,wood2)
   tube(.205*a,.197*b,0,.019,.01,black,10)
  box(0,.19*a,.363,.394,.026,.072,wood2)
  box(.206*a,0,.347,.036,.4,.083,wood2)
  box(.206*a,0,.185,.026,.401,.036,wood2)
  box(.21*a,.004,.612,.048,.427,.03,oakx)
  box(.21*a,.167,.409,.034,.034,.21,wood2)
 box(0,.024,.427,.477,.465,.041,oakx)
 for h in [.69,.797]:arcwall(0,.607,h,.833,.038,.077,-pi/2-.245,-pi/2+.245,wood2,18)
 for i in range(-2,3):box(i*.067,-.216,.46,.037,.022,.235,wood2)
 chair=proto('橡木阅览椅 · 曲背',.0048)
 for k in [-1,1]:
  box(.76*k,0,.038,.065,1.087,.674,wood)
  box(.76*k,0,.006,.071,1.094,.04,gray)
  for j in [-1,1]:box(k*.37,j*.253,.765,.171,.086,.009,gray)
 box(0,0,.708,1.696,1.184,.052,oakx)
 box(0,0,.423,1.56,.055,.314,wood)
 box(0,0,.758,1.68,.031,.215,wood)
 for j in [-1,1]:box(0,j*.021,.886,1.49,.005,.056,steelD)
 table=proto('双面阅览桌 · 插座与隔板',.004)
 for k in [-1,1]:
  box(k*.205,0,.04,.039,.404,.079,steelD)
  box(k*.205,.071,.089,.053,.069,.359,steelD)
  box(k*.273,0,.355,.102,.476,.183,wood2)
  box(k*.273,0,.531,.105,.499,.032,oakx)
 box(0,0,.338,.465,.413,.105,pred)
 box(0,-.181,.417,.489,.113,.48,pred)
 box(0,-.251,.411,.468,.036,.483,walnut)
 hall=proto('报告厅 · 软包座椅',.018)
 return chair,table,hall
chair,table,hall=furniture()
def shelf_parts():
 for g in [-1,1]:
  y=1.819*g
  box(0,y,.023,.601,.047,2.146,wood)
  box(0,y+g*.026,.457,.464,.016,1.623,oak3)
  for xi in [-.257,.257]:box(xi,y+g*.024,.066,.04,.021,2.074,wood2)
  cappts=[(u,y+g*.039,2.049+.068*(1-(u/.244)**2)**2) for u in np.linspace(-.244,.244,35)]
  for p0,q0 in zip(cappts,cappts[1:]):cyl(p0,q0,.0094,wood2,9)
  for zi in [.435]:box(0,y+g*.031,zi,.496,.017,.032,wood2)
  for r in [.112,.085]:arc_rim=[(r*cos(t),y+g*.036,.241+r*sin(t)) for t in np.linspace(0,tau,33)];[cyl(p,q,.0041,walnut,6)for p,q in zip(arc_rim,arc_rim[1:])]
  for h in range(5):box(0,y+g*.038,.207+h*.016,.083-.007*abs(h-2),.004,.006,walnut)
  box(0,y+g*.036,1.5555,.282,.019,.163,brass)
  box(0,y+g*.048,1.5665,.263,.008,.141,paper)
  for h in [0,2]:box(0,y+g*.053,1.591+h*.043,.239,.002,.003,ink)
 for j in range(5):
  y=-1.79+.895*j
  box(0,y,.06,.073,.045,2.069,inox)
  for x in [-.253,.253]:
   box(x,y,.09,.035,.028,2.033,inox)
   for h in range(20):box(x+copysign(.018,x),y,.261+h*.09,.003,.009,.022,gray)
 box(0,0,0,.471,3.6,.102,steelD)
 for j in range(7):
  z=.103+j*.331
  box(0,0,z,.576,3.6,.036,inox)
  if j<6:box(0,0,z+.097,.018,3.6,.07,gray)
  for x in [-.289,.289]:box(x,0,z-.013,.011,3.59,.04,inox)
 return proto('双面书架 · 白橡端板与金属层板',.0036)
rack=shelf_parts()
titles={}
def books_mod(n):
 glyphs=[]
 count=0
 for g in [-1,1]:
  for h in range(6):
   z=.14+.331*h
   for j in range(4):
    y=-1.754+j*.895
    run=pick(spines);prev=0;H=U(.195,.26)
    tail=U(.105,.29) if R.random()<.64 else U(.292,.694)
    if R.random()<.056:continue
    while y<(-.91+.895*j-tail):
     if prev<1:
      prev=pick([1,1,1,2,3,4,6,8]);run=pick(spines);H=U(.202,.276);d=U(.149,.218)
     prev-=1;w=U(.017,.052);hh=H+U(-.006,.006);c=y+w/2;y+=w+U(.0007,.0026)
     x=U(.218,.258);count+=1
     first=len(B.v);lean=y>=(-.91+.895*j-tail) and R.random()<.77
     box(g*(x-d/2),c,z,d,w,hh,run)
     box(g*(x-d*.524),c,z+hh-.0003,d-.016,w-.003,.0011,paper)
     box(g*(x+.0008),c,z+.025,.002,w+.0004,.031,paper)
     box(g*(x+.002),c,z+.032,.001,w*.87,.003,pick([blue,red,ink,mint]))
     if g==-1 and w>.031 and not lean: glyphs.append((x,c,z+hh,w,run))
     tint=ink if run in spines[:4] else paper
     if h%2 or R.random()<.65:
      for k in [0,1,2,3,4]:box(g*(x+.00084),c,z+hh-.036-.013*k,.002,min(w*.54,U(.005,.013)),U(.004,.011),tint)
     else:box(g*(x+.00086),c,z+hh-.041,.002,w*.89,.016,tint)
     if lean:
      theta=U(.064,min(.3,tail/.33));si,co=sin(theta),cos(theta)
      for t in range(first,len(B.v)):
       vx,vy,vz=B.v[t];u=vy-c-w/2;v=vz-z
       B.v[t]=(vx,c+w/2+u*co+v*si,z+v*co-u*si)
     if R.random()<.071:y+=.049
 o=proto('馆藏 · 分类色签 %02d'%n);titles[o.name]=glyphs;return o,count
volumes=[books_mod(i)for i in range(8)]
bookcount=0
def stack(x,y,z,a=0):
 global bookcount
 repeat(rack,x,y,z,a);v,n=pick(volumes);repeat(v,x,y,z,a);bookcount+=n
 if z==Z[3] and x>0 and y<0 and abs(y+30.21)<.3:
  label(x,y+1.875,z+1.638,'TP   '+str(int(10*x)),.047,ink,pi)
  if x<21:
   words=['编译原理','数据结构','图形学','人工智能','软件工程','计算机组成','算法设计','并行计算','离散数学','操作系统','数值分析','线性代数','高等数学']
   for j,(dep,dy,h,w,mt) in enumerate(titles[v.name]):
    if dy<-.5 or j%3==0:continue
    box(x-dep-.0022,y+dy,z+h-.088,.0021,w-.001,.074,mt)
    label(x-dep-.0036,y+dy,z+h-.056,'\n'.join(words[j%len(words)]),.0116,ink if mt in spines[:4] else paper,-pi/2)
def props():
 box(0,0,0,.36,.244,.014,gray)
 box(0,.018,.014,.326,.131,.002,steelD)
 for j in range(6):
  for i in range(15):
   box(-.151+.0215*i,-.034+.021*j,.016,.019,.018,.0026,black)
 box(0,-.083,.014,.135,.063,.002,steelD);box(0,-.083,.016,.133,.061,.002,gray)
 def slant(y,z,w,h,m):
  p=[(x,y+dz*.213,z+dz) for x,dz in [(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)]]
  B.add(p,[(0,1,2,3)],m)
 slant(.116,.008,.368,.236,black);slant(.117,.008,.368,.236,gray);slant(.117,.023,.348,.209,screen)
 slant(.115,.033,.257,.186,paper)
 for i in range(15):slant(.118+.00232*i,.042+.011*i,.211 if i%4 else .125,.002,gray)
 laptop=proto('笔记本电脑 · 独立键帽')
 box(0,0,.001,.321,.238,.009,blue)
 for sg in [-1,1]:
  box(sg*.078,0,.009,.153,.23,.009,paper);box(sg*.079,0,.018,.152,.229,.002,ceramic)
  for k in range(22):
   box(sg*.077,.087-k*.008,.0201,U(.078,.12),.00079,.00032,gray)
 cyl((.065,-.127,.026),(.172,.018,.026),.005,ink,10)
 book=proto('翻开的书页与钢笔')
 tube(0,0,.0,.036,.009,gray,32);tube(0,0,.009,.036,.194,pick([mint,gray]),32)
 tube(0,0,.203,.036,.01,steel,32);tube(0,0,.213,.036,.035,ceramic,32)
 cup=proto('保温杯')
 return laptop,book,cup
laptop,book,cup=props()
def clutter(x,y,z,a,d=.7):
 if R.random()>d:return
 repeat(laptop if R.random()<.45 else book,x,y,z,a+U(-.21,.21))
 if R.random()<.61:repeat(cup,*localpt(x,y,a,.269,.017),z)
def seat(x,y,z,a):repeat(chair,x,y,z,a+U(-.068,.068))
def desk(x,y,z,a=0):
 repeat(table,x,y,z,a)
 for j in [-1,1]:
  for k in [-1,1]:
   seat(*localpt(x,y,a,k*.403,j*U(.74,.858)),z,a+(pi if j>0 else 0))
   clutter(*localpt(x,y,a,k*.402,j*.377),z+.761,a+(pi if j>0 else 0),.255)
def foliage(size,slim=False):
 for k in range(33 if not slim else 53):
  a=U(0,tau);r=size*U(.068,.48);h=size*U(.38,1.12);w=size*U(.028,.076) if not slim else size*.012
  x=U(-.065,.065);y=U(-.065,.065)
  v=[];f=[]
  for j in range(10):
   t=j/9;b=a+.167*t
   u=x+cos(b)*r*t**1.34;l=y+sin(b)*r*t**1.34
   e=w*(.014+sin(pi*t)**.69);z=h*(t*1.41-.55*t**3)
   for i in [-1,0,1]:v.append((u-i*e*sin(b),l+i*e*cos(b),z-.27*e*abs(i)+.021*e*sin(j*2)))
   if j:
    for i in [0,1]:p=3*(j-1)+i;f.append((p,p+1,p+4,p+3))
  B.add(v,f,pick(leaves))
 return proto('观叶植物 · 叶片与主脉')
ferns=[foliage(.72),foliage(.94,True),foliage(1.85),foliage(2.41),foliage(.458)]
def plant(x,y,z,h=2):
 tube(x,y,z,.178,.026,gray,36);tube(x,y,z+.026,.174,.388,ceramic,44,.243)
 tube(x,y,z+.411,.246,.027,ceramic,44);tube(x,y,z+.438,.225,.004,soil,36)
 repeat(ferns[h],x,y,z+.443,U(-pi,pi))
def counter(x,y,z,angle=0):
 for r,dep,dz,height,mt in [(1.723,.11,0,.131,steelD),(1.706,.12,.132,.735,oak3),(1.72,.48,.874,.068,marble),(1.809,.035,.788,.052,tape)]:
  arcwall(x,y,z+dz,r,dep,height,angle-pi+.066,angle-.066,mt,96)
 f=frame(x,y,angle)
 for i in [-1,1]:
  f(i*.634,-1.407,z+.94,.232,.143,.022,steelD);f(i*.634,-1.419,z+.94,.043,.046,.239,steelD)
  f(i*.634,-1.436,z+1.08,.451,.055,.259,steelD);f(i*.634,-1.401,z+1.09,.427,.012,.237,screen)
  seat(*localpt(x,y,angle,i*.79,-.648),z,angle+pi)
def linebar(a,b,z,depth=.57,chairs=True):
 x,y=a;dx=b[0]-x;dy=b[1]-y;w=hypot(dx,dy);th=atan2(dy,dx);f=frame(x,y,th)
 # occupied side on local +y
 f(w/2,.038,z,w,.122,.799,oakx);f(w/2,.038,z+.781,w,.141,.04,oakx)
 f(w/2,.044,z+.821,w,.015,.226,crystal);f(w/2,.043,z+1.046,w,.123,.063,oakx)
 f(w/2,.003,z+1.025,w,.025,.022,tape)
 n=max(1,round(w/.96))
 if chairs:f(w/2,depth*.5+.124,z+.723,w,depth,.049,oakx)
 for i in range(n):
  t=(i+.5)*w/n;f(i*w/n+.019,.042,z+.803,.042,.059,.248,brass)
  if chairs:
   f(i*w/n+.02,.367,z,.057,.48,.721,wood)
   f(t+.236,.101,z+.858,.122,.023,.068,ceramic)
   for k in [-1,1]:f(t+.236+.021*k,.115,z+.89,.006,.005,.013,black)
   seat(*localpt(x,y,th,t,U(.901,1.026)),z,th+pi)
   clutter(*localpt(x,y,th,t,.418),z+.773,th+pi,.781)

