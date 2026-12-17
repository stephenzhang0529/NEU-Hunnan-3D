"""Three generic, unbranded parked vehicles. Small repeated parts are instanced as a single linked mesh per trim.
X points forward, the contact patches lie on local Z=0. Cars and bay stops are independent of the road paint.
"""
col('52  停车区  |  轮挡、轮毂与停泊车辆')
carPaint=[varnish(shade('车漆 · '+n,c,.237,.512 if i else .217,.029,.011,.000067),.524,.146)
 for i,(n,c)in enumerate([('珠光白',(.727,.724,.688)),('钛银',(.392,.402,.414)),('墨灰',(.086,.094,.106)),
 ('曜石黑',(.016,.018,.022)),('钢蓝',(.027,.061,.108)),('绯红',(.331,.019,.014)),('岩灰',(.173,.177,.171)),('浅金',(.466,.392,.275)),('灰绿',(.034,.108,.077))])]
carTint=varnish(shade('车辆 · 深色侧窗',(.009,.015,.023),.129,.382),.427,.061)
carWind=varnish(shade('车辆 · 前挡',(.022,.033,.043),.119,.338),.412,.072)
carBumper=shade('车辆 · 防擦塑料',(.016,.017,.018),.573,.061,.157,.037,.00033)
carLine=shade('车辆 · 黑胶条',(.005,.006,.007),.49)
carBlack=varnish(shade('车辆 · 亮黑饰条',(.009,.01,.013),.227,.251),.544,.12)
carWheel=shade('车辆 · 铝合金轮毂',(.368,.361,.355),.297,.78,.166,.036,.00022)
carChrome=shade('车辆 · 镀铬',(.718,.721,.731),.168,.953)
carRim=shade('车辆 · 碳钢盘',(.084,.089,.091),.371,.733,.124,.101,.00014)
carRubber=shade('车辆 · 磨耗胎纹',(.023,.022,.021),.708,.002,.338,.044,.00052)
carPlate=varnish(shade('车辆 · 蓝色号牌底',(.012,.054,.246),.371,.164))
carGreen=varnish(shade('车辆 · 渐绿底板',(.146,.357,.179),.471,.142))
carHead=varnish(shade('车辆 · 透镜亮面',(.451,.493,.53),.164,.572),.457,.076)
carRear=varnish(shade('车辆 · 红色灯罩',(.432,.011,.009),.218,.331),.58,.114)
carBlink=varnish(shade('车辆 · 琥珀色灯组',(.581,.151,.009),.212,.367),.58,.113)
carBulb=shade('车辆 · 光导条',(.721,.781,.769),.282,.24)
carGuard=shade('车位 · 本色橡胶',(.034,.033,.03),.697,.014,.28,.064,.00047)
def wheelstop(f):
 for k in [-1,1]:
  x=.523*k
  def section(a,b,m,offset=0.):
   pts=[(-.076,0),(.076,0),(.076,.053),(.044,.096),(-.043,.096),(-.076,.053)]
   v=[(u,t*(1+offset),h*(1+offset)) for u in (x+a,x+b)for t,h in pts]
   B.add(v,[(0,5,4,3,2,1),(6,7,8,9,10,11)]+[(j,(j+1)%6,(j+1)%6+6,j+6)for j in range(6)],m)
  section(-.291,.291,carGuard)
  for s0 in [-1,1]:
   section(s0*.159-.053,s0*.159+.053,rdBox,.023)
   tube(x+s0*.237,0,.094,.016,.009,rdCast,8)
stopper=prefab('倒车轮挡标准件',wheelstop)
for x,y,a in R7['parking']['controls']:
 aa=radians(a)
 place('停车区 · 黄黑橡胶挡车器',stopper,Face(x+cos(aa)*1.973,y+sin(aa)*1.973,aa+pi/2),.105)
def rdBezier(profile,n=5):
 # Monotone piecewise cubic spline with clamped extrema at the hinges of the body.
 vs=np.array(profile,float)
 xs=vs[:,0];ys=vs[:,1:]
 delta=(ys[1:]-ys[:-1])/np.diff(xs)[:,None]
 s0=np.zeros_like(ys);s0[0]=delta[0];s0[-1]=delta[-1]
 s0[1:-1]=np.where(delta[:-1]*delta[1:]>0,2*delta[:-1]*delta[1:]/(delta[:-1]+delta[1:]+1.e-12),0.)
 def at(x):
  j=min(len(xs)-2,max(0,int(np.searchsorted(xs,x)-1)))
  dx=xs[j+1]-xs[j];t=max(0.,min(1.,(x-xs[j])/dx))
  return (1-3*t*t+2*t**3)*ys[j]+dx*t*(1-t)**2*s0[j]+(3*t*t-2*t**3)*ys[j+1]-dx*t*t*(1-t)*s0[j+1]
 return at
def carTube(x,y,z,r0,r1,w,m,n=36):
 sg=1 if y>=0 else -1
 vs=[(x+r*cos(tau*i/n),y+sg*d,max(.074,z+r*sin(tau*i/n))) for d,r in ((0,r0),(w,r1))for i in range(n)]
 fs=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)]
 if sg==1:fs=[q[::-1]for q in fs]
 B.add(vs,fs,m)
def carAlloy(f,x,sg,z,r,typ):
 y=sg*(.805 if typ!=1 else .831)
 # Radial profile includes a flat contact, shoulders, sidewall, tread grooves and a tyre bead.
 n=84
 vv=[];faces=[]
 section=[(-.093,.618),(-.113,.733),(-.115,.837),(-.108,.932),(-.085,.996),
          (-.054,1),(-.048,.976),(-.043,1),(-.012,1),(-.008,.978),(-.003,1),
          (.033,1),(.037,.976),(.042,1),(.076,.99),(.103,.953),(.112,.875),(.119,.768),(.114,.664),(.091,.611)]
 for i,(dy,k0)in enumerate(section):
  for j in range(n):
   a=tau*j/n
   vv.append((x+r*k0*cos(a),y+sg*dy,max(0.,z+r*k0*sin(a))))
   if i:
    a0=(i-1)*n
    g=(a0+j,a0+(j+1)%n,a0+n+(j+1)%n,a0+n+j)
    faces.append(g if sg<0 else g[::-1])
 B.add(vv,faces,carRubber)
 carTube(x,y+sg*.04,z,.64*r,.632*r,.054,carRim,n)
 carTube(x,y+sg*.095,z,.547*r,.55*r,.004,carWheel,n)
 carTube(x,y+sg*.1,z,.43*r,.432*r,.004,carRim)
 carTube(x,y+sg*.105,z,.294*r,.251*r,.023,carWheel,24)
 carTube(x,y+sg*.127,z,.117*r,.104*r,.009,carBlack,20)
 # Bead and turned rim with a narrow specular edge visible between tyre and spokes.
 for profile,coating in [
   ([(.094,.633),(.103,.65),(.116,.642),(.119,.631),(.118,.611),(.114,.601),(.096,.592)],carChrome),
   ([(.114,.694),(.119,.701),(.12,.708),(.117,.722)],carRubber),
   ([(.112,.863),(.114,.867),(.114,.874),(.111,.878)],carRubber),
   ([(.098,.544),(.109,.539),(.111,.53),(.106,.517),(.099,.511)],carRim)]:
  pts=[(x+r*q*cos(tau*j/n),y+sg*dy,z+r*q*sin(tau*j/n))for dy,q in profile for j in range(n)]
  fs=[]
  for k in range(len(profile)-1):
   for j in range(n):
    a=k*n+j;b=k*n+(j+1)%n
    fs.append((a,b,b+n,a+n)if sg<0 else(a+n,b+n,b,a))
  B.add(pts,fs,coating)
 count=(10,5,7)[typ]
 for j in range(count):
  a=tau*j/count
  for sign in ([1,-1]if typ==1 else [1]):
   pts=[]
   for d,t in [(.168,-.154),(.619,sign*.121-.073),(.619,sign*.121+.086),(.164,.164)]:
    pts.append((x+r*d*cos(a+t),y+sg*(.126-.013*d),z+r*d*sin(a+t)))
   B.add(pts,[(3,2,1,0)if sg==1 else (0,1,2,3)],carChrome if j%3 else carWheel)
 for j in range(5):
  a=tau*j/5
  carTube(x+.059*cos(a),y+sg*.123,z+.059*sin(a),.009,.008,.01,carRim,6)
def carMesh(f,typ,paint):
 isTall=typ==1;short=typ==2
 body=carPaint[paint]
 xf=(2.302,2.316,2.189)[typ];xb=(-2.359,-2.285,-2.103)[typ]
 front=(1.421,1.438,1.337)[typ];back=(-1.381,-1.366,-1.33)[typ]
 r=(.329,.362,.315)[typ];rw=r+.047;cz=r-.006
 ybase=.93 if isTall else .899
 bump=.078 if isTall else 0.
 high=(1.435,1.676,1.497)[typ]
 # Lower shell, three crease lines, actual wheelarch apertures.
 section=rdBezier([(xb,.608,.858+bump),(xb+.058,.777,.917+bump),(xb+.182,.861,.973+bump),
                   (back,ybase+.019,1.014+bump),(-.62,ybase,.963+bump),(.29,ybase-.014,.927+bump),(.969,ybase,.902+bump),
                   (front,ybase+.011,.868+bump),(xf-.316,.864,.77+bump),(xf-.114,.741,.714+bump),(xf,.481,.685+bump)])
 def lower(x):
  half,z=section(x);z0=.159+bump*.634
  d=min(abs(x-front),abs(x-back))
  if d<rw:z0=cz+sqrt(max(.0,rw**2-d**2))
  elif d<rw+.017:z0+=(cz-z0)*(rw+.017-d)/.017
  z0=min(z0,z-.042)
  return half,z,z0
 xs=set(round(x,6)for x in np.linspace(xb,xf,48))
 for mid in (back,front):
  for j in range(23):xs.add(round(mid+rw*cos(pi*j/22),6))
  for k in (-1,1):xs.add(mid+k*(rw+.017))
 for u in (.026,.074,.157,.246,.333):xs.update((xb+u,xf-u))
 rows=[]
 for x in sorted(xs):
  half,z,lo=lower(x);d=z-lo
  # Ring starts below the sills; positive y is the driver's side.
  side=[(.754,lo+.012),(.974,lo),(.992,lo+.017),(1.008,lo+.189*d),(.997,lo+.412*d),(1.006,lo+.747*d),
        (1.007,lo+.777*d),(.996,lo+.792*d),(.974,lo+.886*d),(.941,z-.022),(.881,z),(.747,z+.029),(.517,z+.048)]
  rows.append([(x,half*u,s0)for u,s0 in side]+[(x,0,z+.057)]+[(x,-half*u,s0)for u,s0 in side[::-1]])
 loft(rows,body)
 for x in (back,front):
  for sg in [-1,1]:
   carAlloy(f,x,sg,cz,r,typ)
   pts=[];inner=[]
   for j in range(31):
    a=pi*j/30
    for arr,k in ((pts,1.),(inner,.989)):
     xx=x+rw*cos(a)*k
     arr.append((xx,sg*(section(xx)[0]+.009),cz+rw*sin(a)*k))
   for j in range(30):
    cyl(pts[j],pts[j+1],.017 if isTall else .009,carBumper if isTall else body,7)
    cyl(inner[j],inner[j+1],.013,carLine,6)
   carTube(x,sg*.721,cz,rw*.998,rw*.992,.011,carBumper,40)
 box(0,0,.152+bump,2.867,1.432,.21,carBumper)
 # Cabin belt, greenhouse and roof. Polygons are sampled on the same doubly-curved patch.
 tail=xb+(.145 if isTall or short else .518)
 b0=back+(.02 if isTall or short else .271);a0=.411 if isTall else .228
 toe=1.158 if isTall else 1.119
 roof=rdBezier([(tail,.735,section(tail)[1]+.05),(b0-.144,.694,high-.074),(b0,.669,high-.034),(-.433,.654,high),
                (a0,.642,high-.038),(a0+.151,.649,high-.098),(toe,.755,section(toe)[1]+.046)])
 def edge(x):
  t=min(1.,max(0.,(x-tail)/(toe-tail)))
  return section(x)[0]*.951,section(x)[1]-.019
 def flank(x,sg,t,ext=.0):
  w,z=edge(x);a,b=roof(x)
  return (x,sg*(w*(1-t)+a*t+.014*sin(pi*t)+ext),z+(b-z)*t)
 def top(x,t,lift=0):
  a,b=roof(x)
  return (x,a*t,b+.087*(1-t*t)+lift)
 def patch(fn,n,k,m,flip=False):
  vs=[fn(i/n,j/k)for i in range(n+1)for j in range(k+1)]
  fs=[]
  for i in range(n):
   for j in range(k):
    l=i*(k+1)+j
    q=l,l+k+1,l+k+2,l+1;fs.append(q[::-1] if flip else q)
  B.add(vs,fs,m)
 patch(lambda t,j:top(tail+(toe-tail)*t,2*j-1),34,13,body)
 for xe,xf0 in [(tail+.058,b0-.089),(a0+.079,toe-.067)]:
  patch(lambda t,k:top(xe+(xf0-xe)*t,(2*k-1)*.957,.0162),16,16,carWind)
  for sg in [-1,1]:
   path3(f,[top(xe+(xf0-xe)*t,sg*.96,.013)for t in np.linspace(0,1,14)],.012,carBlack,6)
 for x in (toe,tail):
  z=section(x)[1]-.059
  for j in range(14):
   p,q=j/7-1,(j+1)/7-1
   u,v=top(x,p),top(x,q)
   B.add([u,v,(v[0],v[1],z),(u[0],u[1],z)],[(0,1,2,3)],body)
 for sg in [-1,1]:
  patch(lambda x,t:flank(tail+(toe-tail)*x,sg,t),44,7,body,sg==1)
  for i,(u0,u1,v0,v1)in enumerate([(tail+.145,-.369,b0+.021,-.363),(-.326,toe-.109,-.286,a0+.041)]):
   def paneCar(p,t,off=.008):
    xx=(u0+(u1-u0)*p)*(1-t)+(v0+(v1-v0)*p)*t
    return flank(xx,sg,.143+.77*t,off)
   patch(paneCar,16,6,carTint,sg==1)
   for j in [0,1]:
    path3(f,[paneCar(t,j,.0131)for t in np.linspace(0,1,14)],.011,carChrome if j==0 else carLine,7)
    path3(f,[paneCar(j,t,.0146)for t in np.linspace(0,1,10)],.021 if (i+j)==1 else .013,carBlack,8)
  for t in (-.349,.889,back+.409):
   w,z,zz=lower(t)
   path3(f,[(t+dx,sg*w*r0,q)for dx,q,r0 in [(0,z,.956),(0,z-.102,.988),(.008,z-.157,1.011),(.029,.598,1.005),(.044,zz+.194,1.013),(.013,zz+.056,1.)]],.0032,carLine,5)
  for u in (-.738,-.082):
   w,z,z0=lower(u)
   soft_rect(f,u,sg*(w+.012),z-.144,.19,.037,.033,.016,.011,carChrome,3)
  sx=.712
  f.pipe((sx,sg*.801,1.015+bump),(sx+.046,sg*.948,1.063+bump),.032,carBlack,9)
  soft_rect(f,sx,sg*.982,1.026+bump,.163,.197,.095,.053,.037,body,5)
  f(sx-.083,sg*.982,1.055+bump,.009,.122,.045,carWheel)
  if isTall:
   f.pipe((b0,sg*.589,high-.036),(b0,sg*.589,high+.041),.03,carBlack,11)
   f.pipe((a0,sg*.589,high-.046),(a0,sg*.589,high+.041),.03,carBlack,11)
   f.pipe((b0,sg*.589,high+.04),(a0,sg*.589,high+.04),.022,carChrome,13)
  f((front+back)*.5,sg*(ybase-.013),.157+bump*.634,front-back-.788,.041,.049,carBumper)

 # Locate every lens from the sampled surface of the fender so none are buried in the body.
 # At each height take the outside extremum, allowing the cut-out to wrap past the front panel.
 profileDepth={}
 for isfront in (False,True):
  points=[]
  for u in np.linspace(0.,.443,145):
   x=xf-u if isfront else xb+u
   w,z,l=lower(x)
   points.append((u,w,z,l))
  profileDepth[isfront]=np.array(points,float).T
 def lensDepth(front,y,h):
  ds,w,z,l=profileDepth[front]
  denom=np.maximum(z-l,.004)
  ratio=np.interp((h-l)/denom,[0.,.2,.42,.776,.815,.895,.947,1.,1.025,1.052,1.126],
                   [.973,1.009,.997,1.007,.991,.97,.939,.88,.79,.635,.156])
  width=np.maximum.accumulate(w*ratio)
  return np.interp(y,width,ds)
 # Headlamps wrap from the front shut line around the shoulders.
 for sg in [-1,1]:
  def lampshell(u,t,front=True,offset=.0):
   if front:
    y=sg*(.385+.482*u)
    zz=.557+bump+.032*u+.083*u*u+.121*t-.052*t*u
    xx=xf-lensDepth(True,abs(y),zz)+offset
   else:
    y=sg*(.281+.593*u)
    zz=.642+bump+.026*u+.039*u*u+.154*t-.065*t*u
    xx=xb+lensDepth(False,abs(y),zz)-offset
   return (xx,y,zz)
  for front0 in (False,True):
   patch(lambda p,q:lampshell(p,q,front0,.017),10,3,carHead if front0 else carRear,(sg==-1)==front0)
   for kk in [0,1]:
    patch(lambda p,q:lampshell(p,kk,front0,-.018+.037*q),17,1,carBlack,sg==1)
    path3(f,[lampshell(i/17,kk,front0,.02)for i in range(18)],.006,carLine,7)
   if not front0:
    patch(lambda p,q:lampshell(.024+.945*p,.578+.273*q,False,.021),17,3,carBlack,sg==1)
    for h0 in (.124,.359,.743):
     path3(f,[lampshell(i/25,h0,False,.024)for i in range(1,25)],.0076,carRear,7)
    for i in range(7,17):
     path3(f,[lampshell(i/24,t,False,.025)for t in (.076,.315)],.0036,carBlink,6)
   for u0 in [0.,1.]:
    path3(f,[lampshell(u0,t,front0,.024)for t in (0,1)],.006,carLine,6)
   path3(f,[lampshell(j/18,.22 if front0 else .478,front0,.024)for j in range(1,18)],.007,carBulb if front0 else carBlink,7)
   if front0:
    for t in (.156,.432):
     v=lampshell(t,.555,True,.034)
     qv=Face(*v[:2],sg*.472+pi/2)
     roundel(qv,0,0,v[2],.039,carChrome,16,.008)
     roundel(qv,0,-.009,v[2],.029,carTint,16,.005)
     roundel(qv,0,-.015,v[2],.013,carBulb,12,.006)
 # Upper shut line, bumper, grille. Only fictional project identifiers are used.
 g=Face(xf,0,pi/2)
 h=Face(xb,0,-pi/2)
 shape(g,[(-.416,.429+bump),(.416,.429+bump),(.469,.692+bump),(-.469,.692+bump)],-.004,.026,carBlack)
 if short:
  shape(g,[(-.406,.461),(.406,.461),(.449,.674),(-.449,.674)],-.034,.009,body)
  for j in (-1,1):g(j*.32,-.047,.625,.284,.014,.019,carBlack)
  g(0,-.046,.655,.793,.017,.006,carChrome)
 else:
  for i in range(6):
   z=.431+bump+i*.042
   g(0,-.036,z,.819+.021*i,.011,.008,carWheel if i%3==0 else carRim)
  for i in range(21):g((i-10)*.039,-.032,.44+bump,.007,.013,.241,carRim if isTall else carLine)
  if isTall:
   for i in range(13):g((i-6)*.0618,-.041,.441+bump,.01,.009,.244,carWheel)
  else:g(0,-.041,.617+bump,.897,.017,.018,carChrome)
 roundel(g,0,-.051,.613+bump,.046,carChrome,32,.011)
 roundel(g,0,-.062,.613+bump,.035,carRim,32,.004)
 g(0,-.068,.609+bump,.065,.007,.006,carChrome)
 for i in [-1,1]:
  g(i*.347,-.037,.322+bump,.197,.027,.031,carBlack)
  h(i*.356,-.021,.321+bump,.286,.022,.066,carBumper)
  h(i*.356,-.033,.347+bump,.273,.009,.009,carRear)
 for u in [-.601,.601]:
  g(u,.013,.29+bump,.208,.071,.116,carBumper)
  g(u,.009,.321+bump,.197,.082,.026,carHead)
  h(u,.019,.278+bump,.219,.089,.035,carRear)
 for j in (0,1):
  b= h if j else g
  b(0,-.027,.263+bump,1.032,.011,.11,carBumper)
  b(0,-.044,.314+bump,1.071,.012,.014,carChrome)
  z=(.527 if j else .395)+bump
  b(0,-.017,z+.005,.503,.052,.171,body)
  b(0,-.043,z,.46,.016,.159,carBlack)
  b(0,-.053,z+.011,.435,.015,.137,carPlate if typ!=2 else carGreen)
  for l in [-1,1]:b(l*.169,-.064,z+.136,.011,.005,.008,satin)
 h(0,-.013,.785+bump,.664,.024,.014,carChrome)
 roundel(h,0,-.026,.766+bump,.04,carChrome,24,.01)
 roundel(h,0,-.037,.766+bump,.03,carBlack,24,.004)
 for q in (-1,1):
  h(q*.369,-.008,.572+bump,.119,.019,.022,carChrome)
  for j in range(4):h(q*(.331+j*.026),-.021,.576+bump,.014,.009,.011,carBlack)
 if typ==2:h(0,-.022,.83+bump,1.21,.014,.044,carRear)
 # Dark cowl and swept wipers.
 for sg in (-1,1):
  start=top(toe-.103,.354*sg,.028)
  end=top(toe-.131,.847*sg,.026)
  cyl(start,end,.011,carLine,6)
  cyl(top(toe-.032,.123*sg,.013),start,.012,carLine,6)
carTemplates={}
for typ in range(3):
 basePaint=carPaint[0]
 data=prefab('静态车辆 · %d'%typ,carMesh,typ,0)
 idx=list(data.materials).index(basePaint)
 # Preserve the smooth specular response of windows, bodywork and tyres; hard trim is left flat.
 mats=set([i for i,m in enumerate(data.materials) if m in (basePaint,carTint,carWind,carRubber,carRear,carHead)])
 for p0 in data.polygons:p0.use_smooth=p0.material_index in mats and len(p0.vertices)==4
 for i,p0 in enumerate(carPaint):
  sample=data.copy()if i else data
  sample.materials[idx]=p0;sample.name='停泊'+['轿车','跨界车','两厢车'][typ]+' · '+p0.name
  carTemplates[typ,i]=sample
for idx0,(x,y,a,typ,i,tag)in enumerate(R7['parking']['cars']):
 # The safety volume in the survey already includes the full width of the rear-view mirrors.
 o=place('车场 · '+tag,carTemplates[typ,i],Face(x,y,radians(a)),.105)
 o['bay_number']=idx0;o['body_type']=typ
report['vehicles']={'copies':len(R7['parking']['cars']),'templates':len(carTemplates),'stops':len(R7['parking']['controls']),'roles':'停放示意，车位边缘按地面影像定位；未设置车流'}
run('car_trim')
