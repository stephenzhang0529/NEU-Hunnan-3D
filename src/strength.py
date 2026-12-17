"""Equipment specific to the strength room and the red running aisle.
Position and equipment counts are inferred from the university sports gallery."""
gymMetal=shade('训练器械 · 暖灰金属漆',(.522,.494,.453),.294,.597,.132,.024,.000064)
gymEnamel=varnish(gymMetal,.233,.261)
gymBeam=shade('训练区 · 深灰铝型材',(.054,.062,.075),.289,.641,.105,.014,.000159)
gymWhite=make('训练区 · 天井漫射板',(.835,.912,1.),.43,emit=2.444)
gymWhite2=make('训练区 · 上窗漫射板',(.891,.933,1.),.39,emit=5.118)
gymFoam=shade('力量区 · 细纹软垫',(.021,.019,.017),.54,.018,.244,.0078,.000267)
gymGrit=shade('力量区 · 哑光握把',(.011,.01,.009),.517,.017,.218,.004,.000223)
gymTie=shade('训练器械 · 浅色包边',(.112,.094,.071),.419,.046,.101,.003,.0001)
def gymRound(g,pts,r,mt,n=18):
 # A single swept tube around sampled centreline points.
 p=[Vector(q) for q in pts]
 guide=Vector((1,0,0))if abs(p[-1].x-p[0].x)<.01 and all(abs(x.x-p[0].x)<.02 for x in p)else Vector((0,1,0))
 loops=[]
 for i,q in enumerate(p):
  v=(p[min(i+1,len(p)-1)]-p[max(i-1,0)]).normalized()
  b=v.cross(guide).normalized();a=b.cross(v).normalized();guide=a
  loops.append([g.at(*(q+r*(cos(k*tau/n)*a+sin(k*tau/n)*b)))for k in range(n)])
 loft(loops,mt)
def gymRail(g,ps,r,mt,n=12):
 out=[]
 for k in range(0,len(ps)-3,3):
  a,b,c,d=map(Vector,ps[k:k+4])
  for j in range(n):
   t=j/n;q=1-t
   out.append(tuple(a*q**3+3*t*q*q*b+3*t*t*q*c+t**3*d))
 gymRound(g,out+[ps[-1]],r,mt)
def gymCushion(g,x,y,h,w,d,t,angle):
 # Padded rectangles pitched about U. Two parallel welt seams are part of the mesh.
 def layer(z,width,length,cr):
  return [g.at(x+u,y+v*cos(angle)-z*sin(angle),h+v*sin(angle)+z*cos(angle))for u,v in ringbox(width,length,cr,10)]
 loft([layer(z,w-k,d-k,.047-k*.48)for k,z in ((.037,0),(.022,.003),(.009,.009),(.003,.016),(0,t*.44),(.001,t*.63),(.003,t*.78),(.009,t*.873),(.018,t*.947),(.032,t*.99),(.057,t+.002),(.122,t+.003))],gymFoam)
 loft([layer(t*.577,w+.0001,d+.0001,.047),layer(t*.585,w+.0016,d+.0016,.048),layer(t*.601,w+.0016,d+.0016,.048),layer(t*.615,w,d,.047)],gymTie,False)
 loft([layer(-.012,w-.015,d-.015,.04),layer(0,w-.015,d-.015,.04),layer(.004,w-.026,d-.026,.033)],iron)
def romanBench(g):
 # 45-degree extension bench, split hip rests, ankle cylinders and ribbed footplate.
 for t in (-.494,.456):
  soft_rect(g,0,t,.024,.757,.079,.063,.028,.013,gymEnamel,7)
  for j in (-1,1):
   soft_rect(g,j*.355,t,.0,.081,.128,.079,.019,.012,gymMat,6)
   tube(*g.xy(j*.271,t),.085,.013,.007,nickel,6)
 soft_rect(g,0,-.011,.048,.112,1.151,.071,.031,.016,gymEnamel)
 for k in (-1,1):
  gymRail(g,[(k*.059,-.459,.078),(k*.059,-.562,.201),(k*.059,-.541,.352),(k*.059,-.387,.403)],.034,gymEnamel)
  # Low retaining pad roller with two end caps.
  u=g.off(.062*k,-.39,k*pi/2)
  roundel(u,0,.012,.407,.029,nickel,32,.288)
  roundel(u,0,-.015,.407,.067,gymGrit,56,.182)
  roundel(u,0,-.013,.407,.064,iron,48,.009)
  roundel(u,0,-.194,.407,.065,iron,48,.011)
  roundel(u,0,-.205,.407,.024,gymMetal,36,.005)
  roundel(u,0,-.211,.407,.013,iron,8,.005)
  # Foot rest and traction ribs.
  q=g.off(.217*k,-.399,pi/2)
  shape(q,[(-.092,.09),(-.075,.083),(.066,.248),(.052,.261)],.102,.204,gymMat)
  for j in range(9):
   yy=-.482+j*.016;z=.108+j*.0182
   g.pipe((k*.129,yy,z),(k*.305,yy,z),.0036,gymBeam,12)
  g.pipe((k*.189,-.484,.071),(k*.189,-.351,.211),.019,gymMetal,16)
 # Sleeve, telescopic stem and locking knob.
 tapered(g,0,-.281,.093,.109,.16,.467,0,.402,gymEnamel,.932)
 tapered(g,0,.092,.504,.065,.097,.258,0,.229,nickel,.986)
 for j in range(5):roundel(g.off(0,0,-pi/2),-.106-.033*j,-.033,.532+.036*j,.0087,iron,18,.004)
 g.pipe((-.105,.097,.524),(.098,.097,.524),.016,nickel,20)
 g.pipe((-.137,.097,.524),(-.098,.097,.524),.026,black,24)
 gymRail(g,[(0,.396,.088),(0,.267,.089),(0,.104,.227),(0,.001,.396)],.034,gymEnamel)
 g(0,.315,.732,.424,.105,.061,gymEnamel)
 for side in (-1,1):
  g(side*.127,.299,.735,.076,.142,.061,gymBeam)
  gymCushion(g,.14*side,.298,.777,.251,.283,.074,.756)
  gymRail(g,[(side*.202,.309,.754),(side*.256,.334,.759),(side*.346,.355,.786),(side*.36,.417,.795),(side*.36,.479,.801),(side*.36,.566,.809),(side*.36,.634,.814)],.0162,nickel)
  g.pipe((side*.36,.451,.8),(side*.36,.63,.814),.022,gymGrit,20)
romanData=prefab('力量区 · 罗马椅、足踏与分体软垫',romanBench)
def inclineBench(g,angle):
 for y in (-.454,.43):
  soft_rect(g,0,y,.025,.539,.09,.06,.028,.016,gymEnamel,6)
  for side in (-1,1):soft_rect(g,side*.244,y,0,.082,.124,.071,.017,.012,gymMat)
  tapered(g,0,y,.072,.07,.085,.296,0,-.49*y,gymEnamel,.989)
 g(0,0,.059,.086,.91,.063,gymEnamel)
 g(0,-.027,.337,.061,.698,.075,iron)
 g(0,-.366,.388,.086,.39,.032,iron)
 g.pipe((-.149,-.222,.398),(.149,-.222,.398),.023,nickel,24)
 for k in (-1,1):
  roundel(g.off(0,-.222,k*pi/2),0,-.137,.398,.027,gymMat,28,.022)
  g.pipe((k*.243,-.538,.057),(k*.243,-.538,.091),.021,iron)
  roundel(g.off(.243*k,-.52,k*pi/2),0,.024,.054,.054,gymMat,28,.037)
  g(.047*k,.067,.245,.017,.661,.09,gymMetal)
  for j in range(11):roundel(g.off(.054*k,-.192+j*.055,k*pi/2),0,0,.301,.011,gymBeam,16,.002)
  g.pipe((k*.038,.306,.33),(k*.038,-.21+.511*cos(angle),.404+.511*sin(angle)),.016,nickel,16)
  g.pipe((k*.052,-.21,.396),(k*.052,-.21+.856*cos(angle),.404+.856*sin(angle)),.019,gymBeam,16)
 gymCushion(g,0,-.445,.422,.328,.416,.081,-.092)
 gymCushion(g,0,-.196+.432*cos(angle),.417+.432*sin(angle),.326,.855,.076,angle)
inclineData=[prefab('力量区 · 可调训练凳 %d'%i,inclineBench,a)for i,a in enumerate((.046,.396,1.019))]
def weightsRow(g):
 for x in (-.752,.752):
  soft_rect(g,x,0,.017,.086,.604,.07,.021,.012,gymEnamel,6)
  for j in (-1,1):g(x,.254*j,0,.11,.106,.043,gymGrit)
  tapered(g,x,.153,.086,.089,.096,.804,0,-.22,gymEnamel,.952)
 for j in (0,1):
  z=.359+j*.351;v=.11-j*.143
  g(0,v,z,1.742,.231,.043,gymEnamel)
  for s in (-1,1):g(0,v+.106*s,z+.043,1.741,.027,.029,iron)
  for k in range(6):
   x=(k-2.5)*.282;r=.086+.004*k+.012*(1-j)
   g.pipe((x,v-.215,z+.05+r),(x,v+.183,z+.05+r),.019,nickel,24)
   for s in (-1,1):
    p=g.off(x,v,pi if s==1 else 0)
    roundel(p,0,-.073,z+.05+r,r,gymMat,44,.121)
    roundel(p,0,-.192,z+.05+r,r*.945,gymBeam,44,.011)
    roundel(p,0,-.203,z+.05+r,r*.226,gymGrit,32,.009)
    roundel(p,0,-.212,z+.05+r,r*.125,nickel,20,.005)
weightsData=prefab('力量区 · 包胶哑铃架',weightsRow)
def gymEndLight(f,z):
 # The university photo shows a luminous gallery and a high horizontal window.
 # Keep both inside the folded western envelope. No inferred hole in the external roof.
 x=62.989;y=16.572;g=f.off(x,y,-pi/2)
 f(x,5.675,z,.269,11.459,8.253,poolBlue)
 security_door(f.off(x,5.724,-pi/2),0,-.137,z,1.877,2.698,apron,False)
 for u in (-4.797,4.797):g(u,0,z,.646,.269,7.218,poolBlue)
 for h,b in [(0,.183),(4.573,1.326),(6.487,.82)]:g(0,0,z+h,9.035,.269,b,poolBlue)
 glazed(g,0,.002,z+.157,8.989,4.425,clear,gymBeam,1.176,1.381)
 glazed(g,0,.004,z+5.893,8.989,.603,clear,gymBeam,2.966,.0)
 for h in (.248,2.098,3.276,4.485):g(0,-.037,z+h,9.023,.076,.055,gymBeam)
 for u in (-1.209,.0,1.209):
  g(u,-.011,z+4.524,.221,.681,1.424,poolBlue)
  g(u,-.173,z+3.513,.061,.187,1.087,gymBeam)
 # Model the light well behind the end glass, with a second line of posts and a soffit.
 g(0,2.599,z-.035,10.198,5.196,.049,ashlar)
 g(0,2.599,z+6.626,10.198,5.194,.18,structBlue)
 for u in (-5.001,5.001):g(u,2.599,z,.133,5.194,6.682,ashlar)
 g(0,5.121,z,10.17,.091,6.629,gymWhite)
 g(0,4.962,z+5.671,10.16,.057,.931,gymWhite2)
 for j in range(8):
  u=-4.767+1.383*j
  g(u,4.538,z,.046,.109,6.648,apron)
  g(u,3.869,z,.108,.12,6.673,ashlar)
  g(u,3.869,z,.267,.274,1.129,ashlar)
 for u in (-3.51,-1.745,1.954,3.704):g(u,1.541,z,.17,.185,6.689,apron)
 # Narrow blue fabric returns partially screen each side of the end windows.
 for side in (-1,1):
  g.pipe((side*4.497,-.238,z+4.641),(side*2.981,-.238,z+4.641),.024,iron,20)
  points=[]
  for j in range(86):
   t=j/85;u=side*(4.39-t*.65)
   for h in (.173,1.226,3.416,4.599):
    points.append(g.at(u+side*t*.055*cos(h),-.26+.084*cos(t*tau*7+h*.061),z+h+.013*sin(t*54.4)))
   if j%9==2:g.pipe((u,-.238,z+4.632),(u,-.26+.084*cos(t*tau*7+.289),z+4.578),.014,gymBeam,12)
  B.add(points,[(i,i+4,i+5,i+1) for i in range(340)if i%4!=3],padBlue)
 for u in (-2.645,2.645):
  wa=fit_lamp('力量区 · 端墙窗光',g,u,.459,z+2.634,1422,3.019,3.698,(.958,.946,.89))
  wa.visible_glossy=False
  wa.rotation_euler=(Vector(g.at(u+.598,-6.2,z+1.431))-wa.location).to_track_quat('-Z','Y').to_euler()
 a=fit_lamp('力量区 · 高位窗光',g,0,.614,z+6.218,741,7.39,.522,(.793,.862,1.))
 a.rotation_euler=(Vector(g.at(-2.316,-5.631,z+2.341))-a.location).to_track_quat('-Z','Y').to_euler()
def gymClock(g,z):
 g(0,0,z+.0,.556,.147,.563,iron)
 g(0,-.081,z+.028,.496,.024,.501,cap)
 for k in range(60):
  t=k*tau/60
  roundel(g,.211*cos(t),-.091,z+.279+.211*sin(t),.012 if k%5==0 else .004,iron,14,.006)
 for h,a,r,mt in [(.119,.437,.009,iron),(.189,-1.051,.006,iron),(.199,2.156,.003,ringRed)]:
  g.pipe((-.02*cos(a),-.109,z+.279-.02*sin(a)),(h*cos(a),-.109,z+.279+h*sin(a)),r,mt,14)
 roundel(g,0,-.111,z+.279,.024,nickel,20,.013)
def roomSpeaker(f,z):
 f(0,.033,z+.232,.138,.288,.243,iron)
 soft_rect(f,0,-.139,z,.419,.307,.656,.038,.017,black,6)
 for h,r in [(.219,.179),(.517,.092)]:
  roundel(f,0,-.29,z+h,r,gymGrit,42,.019)
  roundel(f,0,-.307,z+h,r*.88,gymBeam,40,.008)
  roundel(f,0,-.314,z+h,r*.79,gymMat,40,.011)
  roundel(f,0,-.327,z+h,r*.42,gymGrit,35,.006)
 for j in range(24):f(-.175+.015*j,-.334,z+.015,.0025,.003,.625,iron)
def gymAccessory(f,z):
 # Mirrors, warm metal ledge, clock, speakers and exposed cable runs.
 f(32.389,21.369,z+3.002,60.31,.12,.047,gymEnamel)
 f(32.388,21.473,z+.056,60.292,.163,.111,iron)
 f(32.388,11.506,z+.011,60.292,.096,.126,iron)
 for u in (16.412,48.304):
  gymClock(f.off(u,21.495),z+3.086)
 for u in (10.631,27.911,42.213,59.657):
  roomSpeaker(f.off(u,21.357,-.15),z+3.539)
  roomSpeaker(f.off(u,10.918,.056),z+3.189)
  for v in (10.949,21.411):
   f(u+.064,v,z+3.756,.025,.021,3.169,gymBeam)
   f(u+.066,v,z+4.165,.142,.051,.148,frostSteel)
 for u in (6.901,22.917,39.33,53.612):
  g=f.off(u,21.517)
  g(0,0,z+3.414,.211,.154,.235,gymMetal)
  for t in (-1,1):
   g.pipe((0,-.052,z+3.449),(.217*t,-.109,z+3.559),.011,nickel)
   g(.22*t,-.117,z+3.503,.133,.097,.117,apron)
   g(.22*t,-.167,z+3.512,.119,.017,.097,cap)
 for k in range(6):
  place('力量区 · 双层包胶哑铃架',weightsData,f.off(51.991+k*1.837,12.299,pi),z)
 # Two dark metal runs flank the central strip, as seen against the high ceiling.
 for v in (14.014,18.52):f(32.445,v,z+6.718,60.764,.126,.213,gymBeam)
 for j in range(10):
  x=4.648+j*6.184
  for v in (14.014,18.52):f(x,v,z+6.853,.166,.179,.387,gymBeam)
  f(x,16.505,z+6.634,.097,10.159,.098,gymBeam)
  if j%2:
   for v in (14.611,18.074):
    tube(*f.xy(x,v),z+6.4,.112,.271,iron,20,.051)
    tube(*f.xy(x,v),z+6.388,.1,.018,gymBulb,24)
  for u in (x-.328,x+.328):
   f(u,16.335,z+6.928,.031,.029,.281,gymBeam)
  for v in (3.893,7.112):
   f(x,v,z+7.353,.051,.081,.816,structBlue)
 # wall-mounted barre runs alongside the bikes in the real gym.
 for i in (0,1,2):
  u0=5.714+18.69*i
  for h in (.877,1.073):
   f.pipe((u0,8.997,z+h),(u0+14.813,8.997,z+h),.023,gymEnamel,20)
  for j in range(6):
   a=u0+j*2.962
   f(a,8.996,z+.012,.045,.043,1.068,gymEnamel)
   tube(*f.xy(a,8.996),z,.108,.023,apron,20)
def cardioConsole(g):
 # Standby panel, tucked partly below the clear front cover, in a pitched local frame.
 keyLight=cardioBlue
 t0=len(B.v)
 def bezel(w,h,r,y,t,mt,x0=.0,z0=.0):
  shape(g,[(x0+x,z0+z) for x,z in ringbox(w,h,r,9)],y,t,mt)
 bezel(.508,.249,.026,.027,.028,gymBeam)
 bezel(.491,.23,.021,.001,.006,gymGrit)
 bezel(.436,.144,.016,-.005,.004,gymPanel,0,.026)
 bezel(.224,.022,.007,-.005,.002,gymPanel,.069,-.075)
 # Indicator strip, miniature progress grid and two seven-segment indicators.
 layout={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'}
 for u in (-.16,-.019,.121):
  bezel(.127,.066,.009,-.009,.0013,black,u+.018,.034)
  for j in range(3):
   x=u+(j-.267)*.026
   for k,(dx,dz,w,h)in enumerate(((0,.021,.012,.0023),(.007,.011,.0023,.016),(.007,-.011,.0023,.016),(0,-.021,.012,.0023),(-.007,-.011,.0023,.016),(-.007,.011,.0023,.016),(0,0,.012,.0023))):
    g(x+dx,-.0109,.035+dz-h/2,w,.0014,h,keyLight if 'abcdefg'[k]in layout[0]else gymBeam)
   if j==1:roundel(g,x+.011,-.011,.014,.00167,keyLight,10,.001)
  g(u+.016,-.011,.075,.039,.001,.004,gymMetal)
  for k in range(15):g(u-.03+k*.00691,-.011,-.031,.005,.001,.015,cardioBlue if k==0 else gymBeam)
 for side in (-1,1):
  for j in range(4):
   x=side*(.078+.043*j)
   bezel(.036,.029,.008,-.006,.003,gymBeam if j else gymBlue,x,-.075)
   g(x,-.0092,-.076,.012,.0007,.002,gymMetal)
   if j==0:g(x,-.0092,-.081,.002,.0007,.012,gymMetal)
 bezel(.074,.038,.012,-.007,.005,rubberGreen,0,-.075)
 bezel(.042,.027,.007,-.012,.001,apron,0,-.075)
 shape(g,[(-.007,-.083),(.009,-.075),(-.007,-.067)],-.013,.001,rubberGreen)
 # Digit strip is normal to the sloped plastic housing.
 a=.466
 B.v[t0:]=[g.at(-x,-.6884-y*cos(a)-z*sin(a),1.306+z*cos(a)-y*sin(a)) for x,y,z in B.v[t0:]]
 # Pull tab, tether and spring clip over the tray's front edge.
 soft_rect(g,0,-.494,1.153,.077,.069,.019,.013,.006,black,5)
 tube(*g.xy(0,-.482),1.168,.029,.031,ringRed,24)
 gymRail(g,[(0,-.482,1.187),(.004,-.391,1.235),(.089,-.445,1.084),(.088,-.437,1.04),(.087,-.412,.989),(.069,-.456,.931),(.073,-.443,.858)],.00286,ringRed)
 soft_rect(g,.073,-.443,.83,.026,.011,.041,.004,.002,ringRed)
 for t in (-1,1):
  x=t*.386
  for j in range(7):
   t=.351+j*.028
   def p(t):
    a=1-t
    return (x,-.564*a**3-.139*3*a*a*t+.05*3*a*t*t+.162*t**3,1.147*a**3+1.124*3*a*a*t+1.029*3*a*t*t+1.007*t**3)
   g.pipe(p(t),p(t+.0073),.0295,gymGrit,24)
def equipmentNormals(me,limit=47):
 # Keep lips, faces and lettering flat. Interpolate only shallow profile turns.
 me.set_sharp_from_angle(angle=radians(limit))
 me.polygons.foreach_set("use_smooth",np.array([p.loop_total==4 for p in me.polygons],dtype=bool))
 me.update()
gymPanel=varnish(shade('健身区 · 显示窗',(.004,.011,.012),.139,.129),.172,.219)
cardioBlue=make('健身区 · 仪表段码',(.039,.326,.348),.286,emit=.843)
