"""Liang Sicheng Memorial Hall. The A-wing, floor, area, functions and six themes follow NEU.
The internal registration and the sequence of rooms are inferred from photographs."""
col('41  建筑学馆  |  梁思成纪念馆')
lsW=7.887;lsL=265/lsW;lsStart=-3.162;lsEnd=lsL+lsStart
lsF=Face(-84.446,295.426,pi/2)
lsZ=.941
lsDoor=lsF.off(-.5*lsW+.071,-1.856,-pi/2)
lsData={'zone':'建筑学馆 A 座一层北翼，设计首层平面编号 11','area_m2':lsL*lsW,'station':'https://www.720yun.com/t/83vkbyfwg7h','direction':'主厅从东向西，展墙、放映厅和进门方向据公开预览推断','entrance':lsDoor.at(0,0,lsZ),'tower':lsF.at(0,10.342,lsZ+.878)}
report['liang']=lsData
run('arch_site')
lsChrome=plaque_alloy('纪念馆 · 淡金收边',(.526,.315,.128),.34,.521,.142)
lsAlum=shade('纪念馆 · 亚光条板',(.298,.282,.258),.361,.527,.173,.013,.000204)
lsStone=shade('纪念馆 · 展台石材',(.366,.339,.302),.461,.012,.276,.017,.000239)
lsLight=shade('纪念馆 · 乳白展墙',(.734,.712,.68),.679,noise=.081,scale=.063,bump=.00077)
lsMat=shade('纪念馆 · 深灰布帘',(.172,.171,.163),.833,noise=.517,scale=.004,bump=.000136)
lsFloor=varnish(modular('纪念馆 · 高光淡米色地砖',(.498,.415,.306),(.203,.168,.12),.832,.832,.00097,0,.058,False,rough=.116,relief=.00049),.366,.075)
lsRed=varnish(shade('纪念馆 · 绛红条题',(.451,.016,.009),.499,.054,.219,.018,.000081))
lsInk=shade('纪念馆 · 版画深墨',(.049,.031,.027),.517)
lsPaper=shade('纪念馆 · 灰粉印刷纸',(.665,.574,.536),.684,noise=.124,scale=.046,bump=.00012)
lsSepia=[shade('纪念馆 · 档案灰 %d'%k,tuple(a*c for c in (.83,.738,.689)),.557,noise=.334,scale=.005,bump=.000044)for k,a in enumerate([.053,.117,.21,.369,.491,.713,.951])]
lsLamp=make('纪念馆 · 柜底暖光',(.98,.583,.193),.393,emit=7.96)
lsHalo=make('纪念馆 · 乳白导光条',(.982,.854,.744),.321,emit=7.32)
lsDisplay=pane('纪念馆 · 展柜超白玻璃',(.965,.982,.99),.003,.016,.895)
lsTint=shade('纪念馆 · 玻璃磨边',(.19,.377,.307),.167,.681)
lsWood=timber_finish('纪念馆 · 柚木展架',(.331,.162,.064),(4.85,38.,18.),.323,.246)
lsVelvet=shade('纪念馆 · 红绒布',(.367,.022,.015),.791,noise=.368,scale=.005,bump=.00039)
lsMaple=timber_finish('纪念馆 · 旧匣',(.319,.145,.046),(.71,134.,122.),.362,.171)
run('pagoda')
def lsBeam(f,x,y,z,u,v,h,watt,cone=48,mt=(1.,.88,.716),fixture=True):
 at=Vector(f.at(x,y,z));axis=(Vector(f.at(u,v,h))-at).normalized()
 if fixture:
  tube(*f.xy(x,y),z,.036,.052,iron,16)
  tube(*f.xy(x,y),z+.052,.014,.079,iron,16)
  cyl(at-axis*.012,at+axis*.108,.047,iron,24)
  cyl(at+axis*.101,at+axis*.125,.052,black,24)
  cyl(at+axis*.123,at+axis*.126,.039,lsHalo,24)
 data=bpy.data.lights.new('梁思成纪念馆 · 射灯','SPOT')
 data.color=mt;data.energy=watt;data.spot_size=radians(cone);data.spot_blend=.674;data.shadow_soft_size=.056
 ob=obj('梁思成纪念馆 · 射灯',data);ob.location=at+axis*(.151 if fixture else 0)
 ob.rotation_euler=axis.to_track_quat('-Z','Y').to_euler()
def lsShade(f,x,v,z,w,h):
 n=round(w/.113)*15
 pts=[]
 for i in range(n+1):
  t=w*(i/n-.5);angle=t*tau/.121
  dy=.041*sin(angle)+.007*cos(2*angle+.1)
  pts+=[f.at(x+t,v+dy*(1+(1-u)*.33)+.024*(1-u)*sin(t*12),z+h*u+.003*sin(angle)) for u in (0,.09,.5,.92,1)]
 B.add(pts,[(5*i+j,5*i+5+j,5*i+6+j,5*i+j+1)for i in range(n) for j in range(4)],lsMat)
def lsCases(f,z,w,idx):
 c=f.off(0,-.259)
 # Freestanding brass and oak display furniture, drawer pulls and warm edge lighting.
 for q in [-1,1]:
  for r in [-1,1]:c((w*.5-.019)*q,.217*r,z,.033,.038,.829,lsWood)
  c((w*.5-.021)*q,0,z+.02,.041,.462,.038,lsWood)
  c(0,.217*q,z+.019,w,.037,.039,lsWood)
  c(0,.214*q,z+.812,w,.043,.04,lsChrome)
 c(0,0,z+.673,w,.446,.154,lsWood)
 c(0,0,z+.823,w-.018,.437,.018,lsVelvet if idx%2==0 else lsPaper)
 for i in range(3):
  x=w*(i-1)/3
  c(x,-.224,z+.689,w/3-.009,.018,.119,lsMaple)
  c.pipe((x-.062,-.242,z+.752),(x-.062,-.254,z+.747),.009,lsChrome)
  c.pipe((x+.062,-.242,z+.752),(x+.062,-.254,z+.747),.009,lsChrome)
  path3(c,[(x-.061*cos(a),-.256,z+.751-.047*sin(a))for a in np.linspace(0,pi,13)],.0054,bronze)
  for d in [-.061,.061]:roundel(c,x+d,-.234,z+.747,.019,lsChrome,18,.008)
  v=c.off(x,U(-.014,.056),U(-.086,.059))
  v(0,0,z+.841,.207,.285,.012,lsPaper if idx%2==0 else lsSepia[5])
  v(0,0,z+.853,.211,.29,.0016,lsSepia[6])
  for j in range(10):v(U(-.004,.005),.084-j*.015,z+.855,U(.132,.182),.0018,.00036,lsSepia[3])
  v(0,.107,z+.855,.089,.0051,.00035,lsRed)
  c(x,-.181,z+.842,.133,.041,.002,lsSepia[6])
 for q in [-1,1]:
  c((.5*w-.009)*q,0,z+.827,.018,.459,.252,lsWood)
  c(0,.220*q,z+1.051,w,.018,.041,lsChrome)
  c.sheet(0,.213*q,z+.835,w-.024,.231,lsDisplay)
  c(0,q*.197,z+1.063,w-.034,.018,.01,lsLamp)
  for t in [-1,1]:c((w*.5-.027)*q,t*.212,z+.827,.019,.028,.231,lsChrome)
 c(0,0,z+1.081,w-.029,.427,.006,lsDisplay)
 c(0,-.207,z+1.081,w-.026,.006,.006,lsTint)
 for j in range(round(w/.022)):
  c(-w/2+.023+j*.022,-.194,z+1.058,.012,.013,.006,lsLamp)
 fit_lamp('梁思成纪念馆 · 柜内灯',c,0,-.111,z+1.037,6.641,w-.086,.161,(1.,.644,.256))
def lsArtwork(f,x,y,z,w,h,idx):
 # Hand-drawn elevations and structural study drawings in the photo mounts.
 g=f.off(x,y)
 g(0,0,z,w,.009,h,lsPaper)
 def panel(a,b,W,H,k,l=1):
  g.sheet((a-.5)*w,-.005-.00071*l,z+b*h,W*w,H*h,lsSepia[k])
 if idx%3==0:
  panel(.5,.078,.898,.843,5)
  panel(.5,.071,.914,.218,2,2)
  for q in range(16):
   u=.071+q*.057
   panel(u,.276,.041,.228+.039*sin(q*.188),3,3)
   for k in range(3):panel(u,.29+.063*k,.03,.037,1,4)
  for j in range(3):
   panel(.5,.274+j*.218,.913,.018,1,5)
   panel(.5,.291+j*.218,.916,.009,4,6)
  for k in range(15):
   a=.071+.061*k
   panel(a,.524,.044,.162,4,4)
   panel(a,.526,.024,.121,1,5)
  panel(.5,.724,.92,.019,1,4)
  for q in range(15):panel(.5,.733+q*.008,.884-.043*q,.0092,2 if q%4 else 3,5)
 elif idx%3==1:
  panel(.5,.055,.925,.896,6)
  for j in range(2):
   for i in range(5):
    x0=.129+.187*i
    panel(x0,.139+.366*j,.008,.274,1,3)
    panel(x0,.401+.366*j,.064,.016,1,4)
    panel(x0,.381+.366*j,.042,.013,2,4)
   for h1 in [.127,.419,.446]:panel(.5,h1+.366*j,.816,.012,1,5)
  for j in range(7):panel(.5,.849+j*.007,.787-.042*j,.005,4,2)
 else:
  panel(.5,.02,.951,.949,4)
  for j in range(6):
   w0=.612-j*.043
   y=.104+j*.119
   panel(.5,y,w0*.7,.092,2,3)
   for k in range(5):panel(.5+(k-2)*w0*.119,y+.006,w0*.08,.069,1,4)
   for i in range(6):
    panel(.5,y+.092+i*.006,w0-.032*i,.007,0 if i<2 else 3,5)
  panel(.5,.807,.012,.098,0,6)
def lsSheet(f,x,z,w,h,k):
 g=f.off(x,-.031)
 g(0,.0,z,w,.013,h,lsPaper)
 g(-.271*w,-.007,z+h-.047,w*.352,.004,.018,lsInk)
 for j in range(max(0,int((h-.081)/.019))):
  t=.071+j*.019
  if j%10==9:continue
  l=U(.352,.706) if j%10==8 else U(.825,.899)
  g.sheet((-0.441+.5*l)*w,-.009,z+h-t,w*l,.0034,lsSepia[2])
 if k%3==0:g(.35*w,-.01,z+.033,.037,.004,.037,lsRed)
def lsPanel(f,z,t,k):
 f.label(t,-.516,-.046,z+2.691,.129,lsRed,.004,'梁思成纪念馆 · 六个主题')
 for q in (-1,1):f(.23+q*.388,-.052,z+2.611,.718,.009,.011,lsRed)
 f.label(['宾夕法尼亚大学','东北大学建筑系','中国建筑教育','培养建筑人才','古建筑调查','建筑设计'][k],.025,-.057,z+2.612,.068,lsRed,.0026,'梁思成纪念馆 · 展区副题')
 for j in range(3):
  for a in range(2):
   x=(j-1)*.535
   h=.455 if a else .531
   dz=1.398+.581*a
   if (k+j+a*5)%3==0:lsArtwork(f,x,-.034,z+dz,.492,h,k*3+j+a)
   else:lsSheet(f,x,z+dz,.492,h,j+k+a)
 lsCases(f,z,1.664,k)
def lsCircular(f,z,H=3.422,r=1.037):
 w=1.823;d=.225;c=1.802
 # Divide a rectangle into radial strips bounded by the circular opening. Real through-hole and inset rim.
 for sg in [-1,1]:
  f(sg*(r+w)*.5,d*.5,z,w-r,d,H,lsLight)
  f(sg*(r+w)*.5,d*.5,z,w-r,.257,.081,dkgran)
 for sg in [-1,1]:
  pts=[(-r,z+c),(r,z+c),(r,z+(H if sg>0 else 0)),(-r,z+(H if sg>0 else 0))]
  arcpoints=[(r*cos(a),z+c+sg*r*sin(a))for a in np.linspace(pi,0,129)]
  endheight=z+(H if sg>0 else 0)
  shape(f,arcpoints+[(r,endheight),(-r,endheight)],d,d,lsLight)
 f(0,0,z,2*r,.252,.081,dkgran)
 for k in range(3):
  radius=r+[.0,.047,.091][k]
  mat=[lsHalo,lsLight,lsLight][k];y=[.011,.033,.065][k]
  pts=[(radius*cos(th),y,z+c+radius*sin(th)) for th in np.linspace(0,tau,181)]
  path3(f,pts,.0062 if not k else .0041,mat,9)
 for j in range(42):
  a=tau*j/42
  x=(r+.131)*cos(a);h=z+c+(r+.131)*sin(a)
  o=fit_lamp('梁思成纪念馆 · 洞口漫反射',f,x,-.199,h,.824,.195,.169,(1.,.948,.82))
  o.rotation_euler=(Vector(f.at(x,0,h))-o.location).to_track_quat('-Z','Y').to_euler()
def lsBody(f,z):
 # Entry at the west end, cases on two sides and a separate projection room.
 H=3.785
 a=lsStart;b=lsEnd;y=(a+b)/2
 f(0,y,z-.073,lsW,lsL,.073,lsFloor)
 f(0,y,z+3.682,lsW,lsL,.151,roofBlack)
 for q in [-1,1]:
  edges=[(a,-2.648),(-1.072,b)]if q<0 else [(a,b)]
  for v0,v1 in edges:
   f(q*(lsW/2-.071),(v0+v1)/2,z,.142,v1-v0,H,lsLight)
   f(q*(lsW/2-.147),(v0+v1)/2,z,.031,v1-v0,.084,dkgran)
  f(q*3.879,9.598,z,.213,12.284,H,lsLight)
  f(q*3.758,9.591,z,.046,12.301,.083,dkgran)
 f(-lsW/2+.071,-1.857,z+2.472,.142,1.61,H-2.472,lsLight)
 for d in [lsStart+.082,lsEnd-.082]:
  f(0,d,z,lsW,.164,H,lsLight)
  f(0,d+.093*(1 if d<0 else -1),z,lsW,.035,.091,dkgran)
 # A full-height panel separates the Foguang model from the tower. Both aisles remain clear.
 f(0,3.186,z,3.542,.309,H,lsLight)
 f(0,3.181,z,3.551,.357,.084,dkgran)
 # Warm-grey slatted annulus, suspended black grid and center lightboxes.
 for q in [-1,1]:
  f(q*2.801,9.612,z+3.393,2.017,12.581,.214,dkgran)
  for j in range(253):
   f(q*2.789,3.344+j*.05,z+3.314,1.992,.033,.087,lsAlum)
  f(q*1.774,9.632,z+3.302,.058,12.657,.386,roofBlack)
  f(q*1.231,9.331,z+3.057,.035,11.17,.037,black)
  for y in [4.211,6.24,8.873,11.618,14.23]:
   tube(*f.xy(q*1.232,y),z+3.076,.0051,.619,iron,8)
 for j in range(5):
  y=4.826+j*2.144
  f(0,y,z+3.565,1.481,.239,.116,iron)
  f(0,y,z+3.555,1.413,.189,.027,swingWhite)
  fit_lamp('梁思成纪念馆 · 顶部柔光',f,0,y,z+3.501,76,1.41,.27,(1.,.941,.889))
 for y in [5.13,9.879,14.21]:
  f(0,y,z+3.059,2.481,.042,.044,iron)
  for q in [-1,1]:
   lsBeam(f,.711*q,y,z+2.962,.312*q,10.235,z+1.482,23 if y==9.879 else 18,37)
 for k in range(2):
  q=[1,-1][k]
  for j in range(3):
   y=[6.063,9.751,13.282][j]
   side=f.off(q*3.761,y,-q*pi/2)
   ix=5-j if k==0 else j
   lsPanel(side,z,['宾大求学','结缘东大','开创先河','桃李天下','古建保护','创作实践'][ix],ix)
   for dy in [-.522,.553]:
    lsBeam(f,q*2.98,y+dy,z+3.182,q*3.763,y+.547*dy,z+2.112,28,54,(1.,.886,.772))
    lsBeam(f,q*1.239,y+dy,z+2.935,q*3.763,y+dy,z+1.843,18,61,(1.,.916,.796))
  for y in [4.193,7.886,11.556,15.148]:
   lsShade(f.off(q*3.663,y,-q*pi/2),0,.0,z+.032,.604,3.291)
   f(q*3.67,y,z+3.261,.239,.692,.058,iron)
 lsCircular(f.off(0,15.745),z)
 for q in [-1,1]:lsBeam(f,1.015*q,7.61,z+2.947,.0,10.342,z+1.669,25,43,(1.,.841,.671))
 flush('梁思成纪念馆 · 三展厅、圆洞展墙、金属条顶和柜下照明')
 f(0,10.342,z,1.571,1.527,.125,apron)
 f(0,10.342,z+.11,1.617,1.583,.695,lsStone)
 f(0,9.547,z+.099,.002,.008,.701,dkgran)
 f(0,10.342,z+.805,1.798,1.729,.062,lsStone)
 f(0,10.342,z+.865,1.809,1.739,.013,lsStone)
 f(-.7,9.672,z+.879,.255,.22,.006,lsLight)
 flush('梁思成纪念馆 · 木塔中岛石台',.0036)
 o=f.label('应县木塔',-.703,9.701,z+.886,.031,lsInk,.00044,'梁思成纪念馆 · 木塔展签')
 o.rotation_euler=(0,0,f.a)
 for j in range(5):f(-.701,9.656-.012*j,z+.888,.168 if j!=4 else .119,.0018,.0005,lsInk)
 flush('梁思成纪念馆 · 展签细线')
 woodenTower(f.off(0,10.342),z+.878)
lsBody(lsF,lsZ)
lsAlabaster=varnish(shade('梁思成纪念馆 · 米白展台',(.491,.473,.436),.363,.057,.159,.042,.00044))
lsCover=[shade('梁思成纪念馆 · 书封 %d'%i,c,.502,.038,.25,.0027,.00011)for i,c in enumerate([(.129,.068,.032),(.35,.182,.089),(.049,.079,.124),(.176,.041,.031),(.041,.046,.039),(.224,.279,.207),(.759,.531,.287),(.553,.438,.292)])]
lsSheetM=shade('梁思成纪念馆 · 书芯',(.697,.592,.487),.722,noise=.267,scale=.011,bump=.000123)
def lsGridCeiling(f,z,ystart,yend,reverse=False):
 length=yend-ystart;y=(ystart+yend)/2
 f(0,y,z+3.551,7.794,length,.081,roofBlack)
 for k in [-1,1]:
  n=round(length/.054)
  for i in range(n):
   v=ystart+length*(i+.5)/n
   f(k*2.729,v,z+3.316,2.177,.033,.163,lsAlum)
   if not reverse:f(0,v,z+3.317,3.303,.038,.128,lsAlum)
  for j in range(3):
   x=k*2.9;v=ystart+length*(j+.5)/3
   lsBeam(f,x,v,z+3.19,k*3.81,v,z+2,19,59)
 if reverse:
  for u in [-1.112,1.112]:f(u,y,z+3.117,.042,length,.042,roofBlack)
  for j in range(3):
   v=ystart+length*(j+.5)/3
   f(0,v,z+3.113,2.246,.039,.043,roofBlack)
   f(0,v,z+3.369,1.597,.42,.176,black)
   f(0,v,z+3.361,1.559,.396,.012,swingWhite)
   fit_lamp('梁思成纪念馆 · 后厅天光',f,0,v,z+3.312,86,1.53,.384,(1.,.966,.91))
   for sg in [-1,1]:
    tube(*f.xy(sg*1.11,v),z+3.136,.006,.426,iron,6)
    lsBeam(f,.587*sg,v,z+3.011,.836*sg,v+1.919,z+1.351,19,61)
 else:
  for u in [-1.332,1.332]:
   for v in [-2.306,.018,2.412]:
    ceiling_disc(f,u,v,z+3.281,.081)
    fit_lamp('梁思成纪念馆 · 序厅',f,u,v,z+3.223,52,.476,.266,(1.,.929,.813))
def lsFoyer(f,z):
 lsGridCeiling(f,z,lsStart,3.112)
 # First hall and its central model are seen through the entrance from the first floor corridor.
 f(0,1.306,z,1.971,1.244,.099,apron)
 f(0,1.306,z+.097,2.014,1.315,.782,lsStone)
 f(0,1.306,z+.879,2.128,1.415,.047,lsAlabaster)
 f(0,.637,z+.1,.002,.027,.779,apron)
 for q in [-1,1]:f(q*.562,.64,z+.093,.002,.023,.799,apron)
 foguang(f.off(0,1.31),z+.924)
 back=f.off(0,3.014)
 for k,(u,h,w,d) in enumerate([(-1.112,1.728,.933,.477),(-1.014,2.263,.656,.398),(-.484,2.212,.249,.526),(.048,2.206,.701,.532),(.599,2.282,.329,.357),(1.139,1.728,.59,.564),(.597,1.864,.433,.351)]):
  lsArtwork(back,u,.0,z+h,w,d,k)
 lsBeam(f,0,-.527,z+3.168,0,1.173,z+1.281,43,48)
 for q in (-1,1):
  lsBeam(f,q*.692,2.276,z+3.17,q*.727,2.993,z+2.3,26,49)
  h=f.off(q*3.794,.761,-q*pi/2)
  h.label('序  言'if q<0 else '梁思成',0,-.052,z+2.589,.163,lsRed,.004,'梁思成纪念馆 · 序厅展墙')
  for i in range(4):
   if i%2:lsSheet(h,(i-1.5)*.665,z+1.246,.606,1.035,i)
   else:
    for j in range(2):lsArtwork(h,(i-1.5)*.666,-.023,z+1.238+.578*j,.577,.498,i+j)
  if q<0:lsCases(h,z,1.818,1)
  else:
   lsShade(h,1.91,-.129,z+.026,.564,3.282)
   lsCases(h,z,1.806,2)
 end=f.off(0,lsStart+.179,pi)
 end.label('梁思成先生生平',0,-.031,z+2.617,.159,lsRed,.004,'梁思成纪念馆 · 生平展板')
 for k in [-2,-1,0,1,2]:
  x=k*.837
  lsSheet(end,x,z+1.122,.763,.546,k)
  lsArtwork(end,x,-.025,z+1.741,.744,.554,k)
 door=lsDoor
 for q in [-1,1]:
  door(q*.767,.004,z,.06,.237,2.484,iron)
  door(q*.734,.042,z,.016,.13,2.451,black)
 door(0,.004,z+2.421,1.593,.229,.067,iron)
 door(0,-.037,z,1.546,.302,.016,iron)
 hinged=door.off(.736,.066,-1.157)
 hinged(-.714,.001,z+.021,1.403,.058,2.369,roofBlack)
 hinged(-1.201,-.031,z+.946,.081,.016,.304,lsChrome)
 hinged(-1.191,-.057,z+1.014,.029,.065,.09,lsInk)
 hinged(-1.256,-.092,z+1.071,.148,.019,.023,lsChrome)
 plate_trim(door,-1.208,-.152,z+1.949,.695,.473,brassSheet,brassTurn,-.058,.029,.009,.0074)
 plate_border(door,-1.208,-.152,z+1.949,.613,.391,.00121,brassDark)
 plate_neu(door,-1.208,-.152,z+2.036,.336,inkBrown,.0014,'梁思成纪念馆 · 馆名上款')
 plate_label(door,'梁思成纪念馆',-1.208,-.152,z+1.882,.568,.084,inkBrown,.0027,'梁思成纪念馆 · 入口')
 door(1.127,-.094,z+1.618,.461,.061,.626,iron)
 door(1.127,-.13,z+1.648,.429,.014,.577,lsSepia[5])
 door(1.127,-.144,z+1.691,.324,.009,.171,aBlue)
 for j in range(9):door(1.127,-.142,z+1.911+j*.029,.334,.009,.012,lsSepia[2])
 for j in range(3):door(-1.827-j*.133,-.085,z+1.268,.084,.031,.116,pvc)
 door(2.004,-.371,z,.712,.531,.089,dkgran)
 door(2.004,-.373,z+.088,.744,.554,1.047,warmW)
 door(2.004,-.378,z+1.135,.777,.59,.022,lsAlabaster)
 # A small sculptural silhouette and sloping display label stand on a white pier beside the door.
 lathe(door,1.855,-.384,z+1.157,[(.11,.001),(.11,.028),(.061,.031),(.054,.061),(.096,.123),(.122,.258),(.08,.301),(.039,.31),(.048,.32),(.054,.392),(.046,.409),(.017,.424)],teak,28)
 door(2.166,-.425,z+1.16,.263,.082,.184,aBlue)
 for j in range(4):door(2.166,-.469,z+1.199+.033*j,.201,.006,.006,lsChrome)
 flush('梁思成纪念馆 · 黄铜匾、黑色单开门、序厅陈列与金属条板')
lsFoyer(lsF,lsZ)
def lsBooks(f,z):
 # Six stacks, center mirrored drawers with ring pulls, varying book heights and gaps.
 w=.493;d=.361
 f(0,0,z,.132+6*w,d,.096,lsMaple)
 for j in range(-3,4):
  f(w*j,0,z+.086,.026 if j else .042,d,2.216,lsWood)
 for k in range(6):
  g=f.off((k-2.5)*w,0)
  g(0,.169,z+.033,w-.01,.023,2.261,lsMaple)
  g(0,0,z+.093,w,.373,.054,lsWood);g(0,0,z+2.294,w,.382,.028,lsWood)
  h1=[.151,.552,.958,1.353,1.788,2.31]
  if k in (0,5):h1=[.151,.645,1.043,1.474,2.31]
  if k in (1,4):h1=[.151,.563,1.146,1.556,1.956,2.31]
  for i,(a,b)in enumerate(zip(h1,h1[1:])):
   g(0,0,z+a,w-.011,.377,.027,lsWood)
   if (k in [1,4]and i==1)or(k in [0,5]and i==2):
    for l in [0,1]:
     h=(b-a-.037)/2
     g(0,-.031,z+a+.028+h*l,w-.038,.341,h-.004,lsWood)
     g(0,-.188,z+a+.041+h*l,w-.052,.041,h-.027,lsMaple)
     for x in [-1,1]:roundel(g,x*.049,-.213,z+a+.041+h*(l+.531),.015,lsChrome,21,.012)
     path3(g,[(.051*cos(v),-.233,z+a+.041+h*(l+.541)-.045*sin(v))for v in np.linspace(0,pi,15)],.0066,lsChrome)
   elif k+i in [0,5,8]or (i%2 and k%2==0):
    if (i==0 and k==0)or (i==4 and k==4):continue
    c=pick(lsCover)
    for j in range(3):
     g(-.017+j*.014,-.017,z+a+.029+j*.036,.274,.226,.035,lsSheetM)
     g(-.017+j*.014,-.017,z+a+.063+j*.036,.277,.232,.004,c)
    g(-.016,-.051,z+a+.143,.127,.054,.132,c)
    g(-.016,-.082,z+a+.206,.104,.009,.016,lsChrome)
   else:
    p=-.198
    for j in range(R.randint(4,10)):
     width=U(.018,.062);h=U(.211,min(.309,b-a-.039))
     if p+width>.208:break
     c=pick(lsCover);d1=U(.134,.242)
     g(p+width/2,.022,z+a+.029,width,d1,h,c)
     g(p+width/2,.019,z+a+h+.025,width-.006,d1-.011,.002,lsSheetM)
     for t in [.026,.063,h*.814]:
      g(p+width/2,.019-d1*.5,z+a+.033+t,width*.749,.006,.006,lsSheetM if R.random()>.371 else lsChrome)
     p+=width+.003
 flush('梁思成纪念馆 · 六列木书橱、铜环小抽屉与模型书籍',.00124)
def lsRear(f,z):
 y=23.046
 lsGridCeiling(f,z,15.826,y+.118,True)
 for k,sg in enumerate([-1,1]):
  for j in range(2):
   y1=17.698+3.483*j
   g=f.off(sg*3.807,y1,-sg*pi/2)
   g.label(['东北之后','梁奖群星','东大建筑','重整旗鼓'][2*k+j],-.436,-.042,z+2.631,.124,lsRed,.004,'梁思成纪念馆 · 后厅')
   g(0,-.038,z+2.509,1.72,.012,.015,lsRed)
   for i in range(3):
    a=(i-1)*.574
    lsArtwork(g,a,-.034,z+1.836,.526,.554,i+k+j)
    lsSheet(g,a,z+1.331,.534,.41,i+2*j)
   lsCases(g,z,1.977,2*k+j+3)
  for v in [16.242,19.438,22.531]:lsShade(f.off(sg*3.728,v,-sg*pi/2),0,.046,z+.033,.581,3.292)
 lsVoidWall(f,-lsW/2,lsW/2,z,z+3.756,[(-3.042,-2.129,z,z+2.391),(2.129,3.042,z,z+2.391)],lsLight,.218,y)
 for a,b in [(-lsW/2,-3.042),(-2.129,2.129),(3.042,lsW/2)]:wall(f,a,b,z,.081,dkgran,.04,y-.037)
 for sg in [-1,1]:
  f(sg*2.591,y,z+2.331,1.028,.253,.061,iron)
  for x in [3.042,2.109]:f(sg*x,y,z,.061,.251,2.382,iron)
  f(sg*2.568,y+.087,z,.922,.023,.018,dkgran)
 lsBooks(f.off(.0,y-.238),z)
 # No audio, recording or movie frame is embedded. A bespoke illustrated still is shown on the screen.
 roomEnd=lsEnd-.167
 m=f.off(.0,y+.253,pi)
 m(0,0,z+.546,3.974,.122,2.592,roofBlack)
 m(0,-.064,z+.672,3.851,.04,2.371,lsInk)
 lsSky=make('放映厅 · 蓝灰投影幕',(.223,.461,.581),.646,emit=.925)
 m(0,-.088,z+.747,3.767,.029,2.181,lsSky)
 m.label('梁思成',0,-.112,z+2.108,.263,lsInk,.002,'纪念馆 · 片名')
 m.label('与 东 北 大 学',0,-.111,z+1.755,.101,lsInk,.002,'纪念馆 · 片名下款')
 for i in range(3):
  mt=make('放映厅 · 远山 %d'%i,(.032,.052,.074),.613,emit=.48)
  p=[(-1.881,z+.751),(1.881,z+.751)]
  for k in range(41):
   x=1.881-3.762*k/40
   p.append((x,z+1.345-.217*i+.118*sin(x*3.353+1.814*i)+.066*sin(7.974*x+i)))
  shape(m,p,-.111-.009*i,.003,mt)
 f(0,(y+roomEnd)/2,z+3.223,7.721,roomEnd-y,.235,roofBlack)
 for q in (-1,1):
  lsShade(f.off(q*3.701,.5*(roomEnd+y),-q*pi/2),0,.0,z+.027,roomEnd-y,3.227)
  f(q*3.836,(roomEnd+y)/2,z,.115,roomEnd-y,3.416,roofBlack)
 f(0,roomEnd,z,7.799,.149,3.327,lsMat)
 for v in [y+2.631,y+3.672,y+4.714,y+5.738]:
  for q in [-1,1]:
   for j in range(3):
    x=q*(.889+.576*j)
    g=f.off(x,v,pi)
    for a in [-1,1]:
     g(a*.239,0,z,.038,.466,.029,iron)
     g(a*.223,0,z+.023,.053,.331,.433,iron)
     soft_rect(g,a*.236,-.046,z+.527,.071,.427,.061,.025,.012,lsWood)
    soft_rect(g,0,.151,z+.119,.456,.129,.777,.059,.034,lsMat,5,0,.128)
    soft_rect(g,0,-.071,z+.345,.432,.431,.14,.042,.026,lsMat)
 for v in [y+1.172,y+4.971]:
  fit_lamp('梁思成纪念馆 · 放映室微光',f,0,v,z+3.067,22,3.111,1.477,(.889,.947,1.))
 o=fit_lamp('梁思成纪念馆 · 画面反光',m,.0,-.192,z+1.982,51,3.349,1.713,(.624,.851,1.))
 o.rotation_euler=(Vector(m.at(0,-3,z+1.313))-o.location).to_track_quat('-Z','Y').to_euler()
 flush('梁思成纪念馆 · 后厅档案、两侧出入口及第三区后的放映厅')
lsRear(lsF,lsZ)
run('arch_east')
run('arch_lobby')
