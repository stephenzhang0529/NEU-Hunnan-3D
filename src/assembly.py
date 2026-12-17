"""Fold-away theatre. Seen from the stage and the control room in the university's 2023 student-centre photos.
Seat spacing, section and rake are a reconstruction. Seating shown parked upright, not animated.
"""
col('35.2  学生中心  |  多功能厅与灯光控制室')
auFrame=Face(-19.18,-226.555)
auZ=5.063;auW=27.72;auL=41.73
auDeck=shade('多功能厅 · 灰白伸缩台面',(.438,.426,.411),.567,.074,.161,.067,.00098)
auClad=modular('多功能厅 · 吸声墙板',(.613,.442,.259),(.239,.136,.063),1.615,1.203,.0014,0,.039,rough=.61,relief=.00064)
auScrim=shade('剧场 · 幕布绒黑',(.004,.005,.007),.958,0,.429,.016,.0007)
auShell=shade('剧场 · 暗色顶板',(.011,.01,.009),.699,0,.259,.045)
auLamp=make('多功能厅 · 米色灯带',(.999,.745,.406),.253,emit=14.91)
auFilm=make('多功能厅 · 圆射灯芯',(1.,.95,.837),.229,emit=23.63)
auExit=make('多功能厅 · 通道绿灯',(.009,.462,.123),.295,emit=1.804)
auWood=timber_finish('剧场 · 穿孔枫木',(.659,.373,.117),(28.316,21.36,1.49),.372,.168)
auRail=shade('剧场 · 深色过道扁钢',(.116,.111,.107),.384,.636,.155,.054)
auOak=timber_finish('剧场 · 扶手上漆榉木',(.67,.343,.106),(18.3,1.478,29.223),.282,.295)
auChair=shade('剧场 · 胭脂红阻燃织物',(.276,.005,.009),.843,0,.438,.00216,.00039)
auBs=auChair.node_tree.nodes.get('Principled BSDF')
auBs.inputs['Sheen Weight'].default_value=.172
auBs.inputs['Sheen Tint'].default_value=(.46,.023,.018,1)
auFold=shade('剧场 · 红色缝线',(.237,.003,.006),.821)
auJoin=shade('剧场 · 阴影缝',(.057,.033,.013),.836)
auSurf=modular('剧场 · 薄板舞台',(.471,.267,.106),(.173,.071,.018),2.754,.143,.0015,.5,.101,False,rough=.404,relief=.00094)
auNeutral=shade('剧场 · 暖白顶板',(.691,.654,.593),.584,0,.069,.041)
auBlue=make('控制台 · 液晶蓝',(.035,.143,.411),.302,emit=1.377)
auPitch=.579;auRun=1.032;auRise=.279;auRows=19;auRowY=-6.737;auGap=1.417
def auDrilled(f,w,h,v,z):
 # The seat pan folds up to reveal a moulded maple front, with real chamfered holes and dark return.
 nx=10;ny=9;dx=.033;dy=.033
 wi=dx*nx;hi=dy*ny
 g=f.off(0,v)
 y=-.026;th=.021;L=wi/2
 for sg in [-1,1]:
  g((L+w*.5)*sg/2,y+th/2,z-hi/2,w*.5-L,th,hi,auWood)
  g(0,y+th/2,z+(hi*.5 if sg==1 else -h*.5),w,th,(h-hi)/2,auWood)
 g(0,.004,z-h*.5+.005,w-.005,.014,h-.01,auJoin)
 # Square cell boundaries and coaxial rings are wound around the normal of the folded seat.
 n=12
 for i in range(nx):
  for j in range(ny):
   x=(i-(nx-1)/2)*dx;zz=z+(j-(ny-1)/2)*dy
   rows=[]
   for a0,r in [(0,0),(.0,.0062),(.0017,.00505),(.0192,.00495)]:
    row=[]
    for k in range(n):
     a=2*pi*k/n+.25*pi;c=cos(a);s0=sin(a)
     scale=r or .5*dx/max(abs(c),abs(s0))
     row.append(g.at(x+scale*c,y+a0,zz+scale*s0))
    rows.append(row)
   for k in range(3):
    B.add(rows[k]+rows[k+1],[(p,(p+1)%n,(p+1)%n+n,p+n)for p in range(n)],auWood if k<2 else auJoin)
def auSeat(f,variant):
 w=.487
 for q in [-1,1]:
  f(q*.207,.045,.019,.045,.354,.034,auRail)
  f(q*.199,.16,.051,.028,.049,.538,auRail)
  roundel(f.off(q*.201,.149,q*pi*.5),0,0,.322,.084,auRail,26,.024)
 soft_rect(f,0,.112,.184,.473,.129,.631,.039,.041,auChair,5,dy=.095,dw=.026)
 soft_rect(f,0,.248,.184,.482,.026,.526,.011,.008,auWood,5,dy=.063)
 for q in (-1,1):
  path3(f,[(q*.201,.063+.095*k/12,.265+.502*k/12)for k in range(13)],.0028,auFold,7)
 # Folded cushion and warm plywood plate, hinged either side.
 soft_rect(f,0,-.046,.117,w,.124,.568,.049,.041,auChair,5,dw=-.006,dy=.015)
 for q in (-1,1):
  g=f.off(q*.225,.14,pi*.5*q)
  g(0,.011,.097,.092,.053,.476,auRail)
  g(.031,.008,.298,.096,.058,.127,black)
  roundel(g,.031,-.029,.361,.026,steelSheet,24,.032)
 # Split inner and border to keep the 3D apertures in a shared mesh.
 auDrilled(f,.466,.483,-.111,.361)
 for i in [-1,0,1]:
  path3(f,[(.034*i,.012,.59),(.035*i,-.015,.678),(.035*i,-.047,.685),(.035*i,-.087,.654),(.035*i,-.098,.602)],.00149,auFold,6)
  path3(f,[(.041*i,.241,.685),(.041*i,.251,.743),(.041*i,.232,.799),(.041*i,.193,.816),(.041*i,.145,.803),(.041*i,.13,.744)],.00152,auFold,6)
 for s1 in [-1,1]:
  f(s1*.235,-.123,.121,.009,.013,.48,auWood)
  for t in [-1,1]:
   u=.235*s1
   f.pipe((u,-.116,.141 if t<0 else .582),(u,-.116,.153 if t<0 else .589),.005,auOak,9)
 if variant:
  for j in range(-3,4):roundel(f,j*.059,.034,.76,.013,auJoin,12,.014)
def auArm(f):
 f(0,.075,.023,.045,.314,.031,auRail)
 f(0,.164,.025,.035,.078,.514,auRail)
 f(0,.172,.477,.047,.091,.108,auShell)
 # Steam-bent beech armrest with a rounded cap, set at the stored angle.
 rows=[]
 for a in range(19):
  t=a/18;w=.052 if a<17 else (.049 if a==17 else .032)
  d=.081*(.932+.169*sin(t*pi)) if a<17 else (.073 if a==17 else .054)
  y=.172-.131*t-.043*t*t
  z=.513+.298*t
  rows.append([f.at(x,y+v,z+.489*v)for x,v in ringbox(w,d,min(.019,w*.4),6)])
 loft(rows,auOak)
 f.pipe((-.027,.143,.541),(.027,.143,.541),.014,auRail,18)
auSeats=[prefab('多功能厅 · 穿孔折椅',auSeat,t)for t in (0,1)]
auHandle=prefab('多功能厅 · 折椅扶手',auArm)
for _m in auSeats:bkSoftNormals(_m,{auChair,auFold},48)
bkSoftNormals(auHandle,{auOak},58)
def auBleachers(f,z):
 total=0
 for j in range(auRows):
  y=auRowY+j*auRun;H=z+.311+j*auRise
  # Each tread has a double-step auxiliary aisle, telescopic base and separate aluminium nosing.
  f(0,y,z-.027,26.379,auRun-.013,H-z-.046,scChar)
  f(0,y,H-.076,26.432,auRun-.007,.076,auDeck)
  f(0,y-auRun/2+.022,H-.104,26.46,.054,.059,steelTurn)
  f(0,y-auRun/2+.031,H-.007,26.453,.061,.008,scChar)
  for i in [-1,0,1]:
   x0=i*(auPitch*13+auGap)
   skip= j>=auRows-3 and not i or (j in [6,7] and not i)
   l=6;sel=[k for k in range(-l,l+1) if not (skip and abs(k)<(3 if j>12 else 1))]
   f(x0,y+.101,H,auPitch*13,.227,.033,bkDrip)
   for k in sel:
    x=x0+auPitch*k
    place('多功能厅 · 可收拢座席',auSeats[1 if (j%8==1 and k%4==1) else 0],f.off(x,y),H+.022)
    total+=1
   for k in range(-l,l+2):
    if (k in sel)or(k-1 in sel):place('多功能厅 · 座间扶手',auHandle,f.off(x0+(k-.5)*auPitch,y),H+.023)
  for t in [-1,1]:
   X=t*(auPitch*13+auGap)*.5
   f(X,y-auRun*.75,H-.263,auGap-.021,auRun*.5,.125,auDeck)
   f(X,y-auRun+.028,H-.149,auGap-.106,.045,.013,auRail)
   if j%2==0:
    f(X,y-auRun-.013,H-.214,.387,.023,.031,scLit)
   q=f.off(t*13.037,0)
   if j%2==0:
    q(0,y,H-.029,.033,.044,1.061,auRail)
    if j<auRows-1:
     q.pipe((0,y,H+1.021),(0,y+2*auRun,H+1.021+2*auRise),.019,auRail,10)
     for b in (.264,.578):q.pipe((0,y,H+b),(0,y+2*auRun,H+b+2*auRise),.009,auRail,8)
   f(t*13.19,y,H-.32,.022,auRun,.329,scNeutral)
 end=auRowY+(auRows-.5)*auRun;zh=z+.311+auRise*(auRows-1)
 f(0,(end+17.93)/2,z,27.683,17.93-end,zh-z,auDeck)
 for n in (-1,1):
  f(0,auRowY+auRun*(auRows-2)-.163+n*.386,zh-.691,2.863,.178,.696,scChar)
 f(0,auRowY+auRun*(auRows-2),zh-.026,3.002,2.986,.052,auShell)
 report['assembly']={'tier_rows':auRows,'bank_pitch':auPitch,'tier_seats':total,'aisles':2,'control_room':list(f.at(0,17.02,zh))}
 flush('学生中心 · 双踏步伸缩看台、收纳台和两侧扶手')
 return zh
auRear=auBleachers(auFrame,auZ)

def auShellRoom(f,z,zh):
 R=auW/2;T=z+11.76;Y=16.04
 f(0,-.172,z-.141,2*R+.212,auL,.141,auDeck)
 f(0,-.573,T,2*R+.46,auL+.728,.447,auShell)
 # Rear wall is interrupted by the actual window onto the control room.
 g=f.off(0,Y)
 h0=zh+.974;h1=zh+2.627
 trimmed_wall(g,-R-.05,R+.05,zh,T+.019,[(-5.334,5.334,h0,h1)],auClad,.347)
 glazed(g,0,.147,h0,10.666,h1-h0,clear,scGray,1.181,0.)
 g(0,-.012,h0-.066,10.891,.418,.071,scWhite)
 for x in [-9.132,9.132]:
  security_door(g,x,-.013,zh,1.807,2.441,auClad,False)
  g(x,-.07,zh+2.612,.347,.141,.116,auRail);g(x,-.144,zh+2.634,.305,.016,.09,auExit)
 for k in [-1,0,1]:
  for j in (-1,1)if k else (0,):
   u=j*(4.383 if k==-1 else 8.332)
   g(u,-.036,T-1.194,1.345,.093,.366,auShell)
   for i in range(9):g(u+(i-4)*.141,-.097,T-1.19,.019,.047,.355,auRail)
 for u in [-10.14,-5.711,0,5.711,10.14]:
  g(u,-.327,T-2.342,.463,.399,.724,auShell)
  g(u,-.547,T-2.191,.386,.066,.489,scChar)
  g(u,-.122,T-2.08,.132,.369,.131,iron)
  for j in [-1,1]:g(u+j*.269,-.33,T-1.984,.036,.39,.431,iron)
 for sg in [-1,1]:
  # View toward each lateral wall from the seating. Box seats and handrails flank the open floor.
  a=f.off(sg*R,-2.422,-sg*pi/2)
  a(0,.163,z-.09,37.091,.327,T-z+.112,auClad)
  for i in [-1,1]:
   u=-sg*(i*3.049-3.955)
   security_door(a,u,-.07,z,2.613,2.891,auClad,False)
   a(u,-.164,z+3.044,.356,.12,.167,auExit)
  for i in range(7):
   y=-10.684+3.766*i
   q=f.off(sg*(R-.032),y,-sg*pi/2)
   q(0,-.149,z+7.042,.337,.256,.415,auShell)
   q(0,-.291,z+7.067,.282,.042,.334,scChar)
   q(0,-.272,z+7.441,.379,.211,.031,auRail)
  for j in [-5.306,2.881]:
   p=f.off(R*sg,j,-sg*pi/2)
   p(0,-.009,T-3.547,2.423,.056,1.328,scGray)
   p(0,-.043,T-3.472,2.273,.017,1.186,scLit)
   for u in [-.587,0,.587]:p(u,-.055,T-3.483,.019,.041,1.197,scNeutral)
  a(0,-.042,z,36.6,.065,.186,auNeutral)
 # Rear eye-level sound booth, separate floor and desk, not painted on the glass.
 g(0,2.797,zh-.13,27.202,6.137,.13,scLime)
 g(0,5.697,zh,27.188,.229,3.136,scNeutral)
 g(0,2.962,zh+3.026,27.183,5.983,.192,scWhite)
 for i in range(-5,6):
  x=i*1.661;ceiling_light(g,x,2.131,zh+3.016,.521,.521,auFilm)
  if i%2:fit_lamp('多功能厅 · 控制室',g,x,2.327,zh+2.946,89,.581,.58,(.92,.952,1.))
 ag=g.off(0,1.233,pi)
 ag(0,-.245,zh+.694,10.823,1.017,.079,scChar)
 for k in range(-3,4):ag(k*1.699,-.252,zh,.117,.975,.708,scChar)
 for x in [-2.521,0,2.521]:
  # Broad console with two angled touch panels, fader lanes and near-field monitors.
  d=ag.off(x,-.129)
  d(0,-.336,zh+.774,1.516,.527,.116,scChar)
  for k in [-1,1]:
   d(k*.819,-.022,zh+.778,.207,.277,.349,auShell)
   d(k*.819,-.167,zh+.778,.201,.016,.339,black)
   for z0,r0 in [(.901,.079),(1.041,.043)]:
    roundel(d,k*.819,-.178,zh+z0,r0,auRail,32,.024)
    roundel(d,k*.819,-.201,zh+z0,r0*.874,auShell,32,.011)
    roundel(d,k*.819,-.211,zh+z0,r0*.324,black,32,.009)
  def angled(x1,x2,y0,y1,v,mat):
   def p(u,t,depth):
    return d.at(u,t*.697-.123+depth*.717,zh+.883+.717*t-depth*.697)
   B.add([p(u,v0,depth)for depth in (v,v-.016) for u,v0 in [(x1,y0),(x2,y0),(x2,y1),(x1,y1)]],cube,mat)
  angled(-.731,.731,-.024,.387,.021,black)
  for k in [-1,1]:
   u=.326*k
   angled(u-.302,u+.302,.018,.349,-.014,navBand)
   for j in range(14):
    xx=u-.279+j*.0397
    angled(xx,xx+.033,.027,.321,-.034,auBlue if j%5 else navBg)
    angled(xx+.006,xx+.023,.084,U(.126,.273),-.053,auExit if j%3 else navMag)
    for i in range(3):angled(xx,xx+.021,.278+i*.022,.291+i*.022,-.055,scWhite)
  for k in range(2):
   for j in range(15):
    u=(-.701 if k==0 else .045)+.0441*j
    d(u,-.426,zh+.891,.009,.235,.006,black)
    d(u,-.404+U(-.092,.086),zh+.897,.027,.057,.017,scGray)
    for r in [0,1,2]:
     t=-.173-.039*r
     tube(*d.xy(u,t),zh+.89,.011,.02,black,12)
     tube(*d.xy(u,t),zh+.909,.006,.003,auBlue if (j+r)%3 else auLamp,12)
    d(u,-.559,zh+.893,.022,.023,.011,auExit if j%4 else auBlue)
  for i in [-1,1]:
   path3(d,[(i*.624,.014,zh+.904),(i*.78,.133,zh+1.122),(i*.934,.133,zh+1.016),(i*1.073,.056,zh+.804),(i*1.087,.216,zh+.751)],.0039,auShell)
  loc=ag.off(x,-1.523,pi)
  tube(loc.x,loc.y,zh+.103,.056,.362,auRail,16)
  for k in range(5):
   t=loc.off(0,0,k*tau/5)
   t.pipe((0,0,zh+.133),(.316,0,zh+.094),.022,scChar)
   tube(*t.xy(.31,0),zh,.044,.107,auShell,16)
  soft_rect(loc,0,0,zh+.412,.501,.463,.108,.073,.037,scChar)
  soft_rect(loc,0,-.21,zh+.46,.502,.086,.581,.042,.018,auShell,dy=-.127)
 # Stage and access flanking the stage. The camera faces the auditorium in the published photographs.
 f(0,-16.298,z,24.459,9.089,1.092,auSurf)
 f(0,-11.691,z+.081,24.432,.223,.95,scWood)
 f(0,-11.709,z+1.061,24.612,.244,.061,scOak)
 f(0,-20.673,z+.051,27.938,.376,11.846,auShell)
 for q in [-1,1]:
  for j in range(6):
   f(12.97*q,-11.651+j*.293,z,1.427,.296,1.092-j*.182,auWood)
  for k in range(20):tube(*f.xy(q*(9.039+k*.231),-18.912+cos(k*pi)*.146),z+1.023,.192,9.793,auScrim,13)
 f(0,-19.086,z+2.071,17.94,.268,7.004,scNeutral)
 f(0,-18.916,z+2.229,17.576,.112,6.712,auShell)
 f(0,-18.853,z+2.311,17.441,.028,6.512,auNeutral)
 for j in range(9):
  f((j-4)*1.907,-19.934,z+10.802,1.921,1.58,.168,auRail)
 flush('多功能厅 · 墙板、舞台和幕后控制室')
auShellRoom(auFrame,auZ,auRear)

def auMovingHead(f):
 # Yoke, power connector, swivel, paired ears and many-sided projector barrel.
 soft_rect(f,0,0,-.161,.548,.317,.163,.062,.024,auRail,4)
 lathe(f,0,0,-.239,[(.167,.0),(.166,.051),(.137,.083)],auShell,20)
 for k in [-1,1]:
  soft_rect(f,.241*k,0,-.543,.074,.216,.321,.036,.033,auShell,4)
  f.pipe((k*.192,0,-.471),(k*.299,0,-.471),.084,auRail,18)
  f.pipe((k*.281,0,-.471),(k*.307,0,-.471),.031,black,16)
 lathe(f,0,0,-.848,[(.158,.0),(.196,.044),(.193,.131),(.162,.171),(.185,.196),(.188,.331),(.146,.482),(.107,.519)],auShell,24)
 lathe(f,0,0,-.851,[(.13,0.),(.142,.038),(.174,.062)],scChar,24)
 tube(f.x,f.y,-.855,.11,.022,scTint,28)
 for i in range(4):wire_ring(f,0,0,-.667+.056*i,.187,.009,auRail,26,5)
 for i in range(8):f(.163-.047*i,-.163,-.093,.019,.016,.054,black)
auHead=prefab('剧场 · 摇头灯',auMovingHead)
def auRoof(f,z):
 T=z+10.821
 for k in [-1,1]:
  f(k*10.924,-.562,T-.684,6.105,34.497,.827,auNeutral)
  f(k*7.957,-.594,T-.451,.221,34.556,.942,auNeutral)
  f(k*7.917,-.65,T+.158,.447,34.509,.073,auLamp)
  f(k*7.754,-.608,T-.703,.183,34.62,.275,auClad)
  for j in range(17):
   v=-15.762+1.956*j
   for q in (9.977,12.55):
    tube(*f.xy(k*q,v),T-.717,.131,.059,scWhite,18)
    tube(*f.xy(k*q,v),T-.723,.096,.027,auFilm,18)
   if j%2==0:fit_lamp('多功能厅 · 侧席照明',f,k*10.591,v,T-.729,317,2.033,.881,(1.,.788,.513))
   if j%2==1:
    o=fit_lamp('多功能厅 · 侧墙反射',f,k*12.607,v,T-.776,208,1.54,.956,(1.,.701,.393))
    o.rotation_euler=(Vector(f.at(13.877*k,v,T-2.365))-o.location).to_track_quat('-Z','Y').to_euler()
  for bar in [-5.136,7.448]:
   for q in [-1,1]:
    f.pipe((k*12.632,bar-4.012,T-1.529+q*.083),(k*12.632,bar+4.012,T-1.529+q*.083),.039,auRail,12)
   for mid in range(7):
    v=bar+(mid-3)*1.198
    loc=f.off(k*12.631,v,-k*pi*.5)
    ob=place('剧场 · 侧光',auHead,loc,T-1.627,(.776,)*3)
    ob.rotation_euler.x=k*.047
    if mid in [1,5]:tube(loc.x,loc.y,T-1.565,.032,.894,auRail,10)
 for j in range(5):
  v=-14.213+j*6.82
  f(0,v+2.708,T-.026,15.804,4.827,.459,auNeutral)
  for i in range(14):f((i-6.5)*1.14,v+2.703,T-.032,.009,4.831,.009,bkSand)
  for i in range(5):f(0,v+.596+i*.996,T-.031,15.803,.012,.009,bkSand)
  for y in [v+1.44,v+3.706]:
   for i in [-3,-2,-1,0,1,2,3]:
    x=2.198*i
    tube(*f.xy(x,y),T-.047,.127,.043,scWhite,20)
    tube(*f.xy(x,y),T-.053,.089,.032,auFilm,20)
    if i%2:fit_lamp('多功能厅 · 主顶漫射',f,x,y,T-.115,274,1.996,1.116,(1.,.871,.696))
   for i in [-2,0,2]:
    x=i*2.214+.603
    tube(*f.xy(x,y),T-.049,.186,.062,auNeutral,24)
    tube(*f.xy(x,y),T-.055,.126,.009,auRail,24)
    tube(*f.xy(x,y),T-.068,.087,.044,bkSoffit,24)
  v-=.682
  for sx in [-5.351,0.,5.351]:tube(*f.xy(sx,v),T-.463,.023,1.339,auRail)
  for dy in [-.072,.072]:
   f.pipe((-6.673,v+dy,T-.453),(6.673,v+dy,T-.453),.026,auRail,12)
   f.pipe((-6.668,v+dy,T-.268),(6.668,v+dy,T-.268),.029,auRail,12)
  for i in range(26):
   x=(i-13)*.511
   f.pipe((x,v-.051,T-.452),(x+.256,v-.051,T-.268),.014,iron,8)
   f.pipe((x+.256,v-.051,T-.268),(x+.513,v-.051,T-.452),.014,iron,8)
  for xx in [-2,-1,0,1,2]:
   g=f.off(xx*2.63,v)
   place('剧场 · 面光排灯',auHead,g,T-.475)
   g(0,0,T-.481,.119,.211,.085,auRail)
 # Transition at the proscenium and rear termination above the booth.
 f(0,16.086,T-.174,16.739,3.813,.392,auNeutral)
 f(0,-17.707,T-.182,26.208,3.129,.34,auShell)
 for x in (-11.,-5.54,0,5.54,11.):
  fit_lamp('多功能厅 · 台口灯光',f,x,-15.883,T-.854,417,3.089,2.548,(1.,.795,.547))
 for i in [-1,0,1]:
  o=fit_lamp('多功能厅 · 观众区反光',f,i*7.438,-6.478,T-1.776,1514,6.477,7.331,(1.,.772,.581))
  o.rotation_euler.x=.581
 flush('剧场 · 暗槽、声学顶棚、可转动面光与侧灯')
auRoof(auFrame,auZ)
def auRack(f,z):
 for u,v,zh in [(0,auRowY+(auRows-2)*auRun,auRear+.027),(.0,auRowY+6.5*auRun,auZ+.311+auRise*6+.034)]:
  w=2.339 if v>2 else .763
  f(u,v,zh,w,.785,.698,scChar)
  f(u,v,zh+.689,w+.068,.883,.071,auShell)
  f(u,v-.347,zh+.496,w*.78,.126,.448,auRail)
  f(u,v-.429,zh+.544,w*.77,.041,.332,black)
  for i in range(int(w/.116)):f(u-w*.343+.078*i,v-.451,zh+.612,.055,.009,.148,scChar)
  if w>1.6:
   for k in [-1,0,1]:
    f(u+k*.719,v,zh+.753,.563,.216,.22,black)
    f(u+k*.719,v-.116,zh+.756,.561,.017,.212,auBlue)
 flush('剧场 · 场中灯光与音响桌',.008)
auRack(auFrame,auZ)
