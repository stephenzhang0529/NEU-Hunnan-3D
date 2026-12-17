"""Architecture A entrance lobby facing north, perpendicular corridor to the museum and courtyard screen."""
def aDuct(f,l,r,b,t,z):
 # Grey square ceiling grating under exposed round ducts and trunking. Split mesh and structural frame.
 f((l+r)/2,(b+t)/2,z+.507,r-l,t-b,.148,roofBlack)
 for k in range(5):
  x=l+(r-l)*(k+.5)/5
  if k in (0,1,4):
   f.pipe((x,b,z+.27),(x,t,z+.27),.118 if k==4 else .158,aPipe,24)
   for j in range(ceil((t-b)/1.16)):
    v=min(b+j*1.16,t-.018)
    f.pipe((x,v,z+.27),(x,v+.018,z+.27),.126 if k==4 else .165,apron,18)
  else:
   f(x,(b+t)/2,z+.156,.336,t-b,.256,aPipe)
   for j in range(ceil((t-b)/.991)):
    f(x,b+j*.99,z+.145,.367,.039,.287,apron)
  for x1 in (x+.347,x+.426,x+.519):
   f.pipe((x1,b,z+.221),(x1,t,z+.221),.028,lsAlum,10)
 for j in range(round((r-l)/.867)+1):
  u=l+(r-l)*j/round((r-l)/.867)
  f(u,(b+t)/2,z,.036,t-b,.048,aGRID)
  for k in range(1,ceil((t-b)/2.355)):tube(*f.xy(u,b+k*2.352),z+.046,.0053,.517,aGRID,6)
 for j in range(round((t-b)/.867)+1):
  y=b+(t-b)*j/round((t-b)/.867)
  f((l+r)/2,y,z+.001,r-l,.036,.048,aGRID)
 # Fine open mesh is modelled without an opaque ceiling between it and the pipes.
 for j in range(round((r-l)/.034)):
  x=l+j*.034
  f(x,(b+t)*.5,z+.031,.0028,t-b,.0029,aGRID)
 for j in range(round((t-b)/.034)):
  y=b+j*.034
  f((l+r)/2,y,z+.035,r-l,.0028,.0029,aGRID)
 for i in range(3):
  for j in range(round((t-b)/2.674)):
   x=l+(r-l)*(i+.5)/3;y=b+(t-b)*(j+.5)/round((t-b)/2.674)
   tube(*f.xy(x,y),z-.018,.102,.143,pvc,28)
   tube(*f.xy(x,y),z-.021,.083,.014,swingWhite,24)
   fit_lamp('建筑学馆 · 方格网上筒灯',f,x,y,z-.046,73,.297,.273,(.913,.957,1.))
def aSideDoor(f,x,v,z,w=1.416,h=2.46,mat=lsWood,k=0):
 f(x,v,z,w,.132,h,mat)
 for q in [-1,1]:
  f(x+q*w*.5,v,z,.058,.221,h+.041,aGRID)
  f(x+q*.052,v-.093,z+.958,.025,.072,.242,nickel)
 f(x,v,z+h,w+.074,.218,.044,aGRID)
 f(x,v-.069,z,.014,.009,h,black)
 f(x,v-.074,z+1.841,.202,.031,.111,aBlue)
 if k:f.label(str(k),x,v-.095,z+1.899,.069,pvc,.001,'建筑学馆 · 门牌')
def archBlankets(f,z):
 f(-74.64,275.493,z-.162,11.916,31.828,.162,aFloor)
 f(-97.986,289.918,z-.111,35.016,3.214,.111,aFloor)
 f(-86.655,286.141,z-.107,14.822,4.431,.107,aFloor)
 f(-73.026,290.189,z,8.946,.282,3.804,lsLight)
 # lift vestibule in the short wing with paired wood doors
 f(-74.774,273.794,z+3.618,11.261,33.133,.211,roofBlack)
 for x,w,mt in [(-77.001,1.621,lsWood),(-72.209,1.457,lsWood)]:
  aSideDoor(f,x,289.976,z,w,2.271,mt)
 for x,w in [(-79.466,1.834),(-70.224,2.252)]:f(x,290.092,z,w,.329,3.32,aAmber)
 f(-74.343,289.892,z+.073,.313,.312,.592,aGRID)
 f(-74.343,289.802,z+.554,.208,.244,.077,iron)
 f(-79.796,289.917,z,1.173,.273,2.342,apron)
 f(-79.796,289.768,z,1.141,.046,2.26,nickel)
 f(-79.796,289.742,z,.009,.009,2.217,iron)
 f(-79.127,289.828,z+1.361,.122,.022,.356,aGRID)
 # Photographic cues at the lift hall. Narrow polished returns and hall call indicators.
 for x,w in [(-77.001,1.621),(-72.209,1.457)]:
  for t in [-1,1]:
   f(x+t*(w*.5+.146),289.912,z,.203,.244,3.049,lsWood)
   f(x+t*(w*.5+.052),289.783,z,.061,.032,2.423,steelTurn)
   f(x+t*(w*.247),289.818,z,w*.487,.052,2.324,steelSheet)
   f(x+t*(w*.491),289.771,z+.164,.011,.013,1.914,steelTurn)
  f(x,289.833,z+2.324,w+.048,.119,.172,steelTurn)
  f(x,289.824,z+2.493,w+.1,.133,.528,lsWood)
  f(x,289.746,z+2.56,.241,.025,.151,iron)
  f(x,289.73,z+2.578,.063,.016,.063,lsRed)
  f(x+w/2+.403,289.938,z+1.103,.106,.152,.323,steelSheet)
  f(x+w/2+.401,289.79,z+1.219,.063,.033,.067,aBlue)
  for z1 in [1.12,1.232]:roundel(f,x+w*.5+.401,289.755,z+z1,.029,steelTurn,32,.031)
  f(x,289.701,z-.009,w+.218,.384,.022,steelTurn)
  for i in range(4):f(x,289.577+.048*i,z+.013,w+.107,.013,.004,aGRID)
 for k in range(7):
  xx=-78.741+k*1.475
  f(xx,289.942,z+3.037,1.471,.266,.439,lsWood)
 f(-74.249,289.992,z,2.28,.347,3.073,aIvory)
 f(-74.191,289.721,z+2.226,.056,.023,.304,lsRed)
 f(-74.191,289.719,z+2.094,.189,.022,.062,lsRed)
 f(-74.423,289.462,z,.478,.372,.776,aGRID)
 f(-74.423,289.248,z+.628,.323,.075,.104,iron)
 # A deeper tone behind the left outer door reproduces its view across the entrance lobby.
 ag=Face(-80.18,267.166,pi/2)
 ag(0,-.006,z,8.608,.041,.146,aWarm)
 ag(0,-.028,z+.158,8.613,.069,3.451,lsWood)
 for i in range(8):ag((i-3.5)*1.079,-.066,z+.141,.012,.023,3.335,aGRID)
 for i in [-2.021,.09]:
  ag(i,-.084,z,1.624,.179,2.573,lsInk)
  ag(i,-.173,z+.126,1.455,.079,2.278,aGRID)
  for k in [-1,1]:ag(i+k*.456,-.218,z+.435,.492,.058,1.711,aBay)
  ag(i,-.241,z,.056,.051,2.456,steelSheet)
 if 'pot' in globals():
  for i in [-3.297,1.917]:pot(ag,i,-.706,z,1.288)
 # The room 11 door remains open in the north wall for the full width.
 f(-79.878,291.582,z,2.864,.184,3.756,warmW)
 f(-80.161,291.422,z,2.264,.111,.114,aWarm)
 f(-74.945,259.46,z,11.831,.285,3.812,lsWood)
 f(-69.307,283.263,z,.251,9.897,3.861,lsWood)
 f(-69.307,266.438,z,.251,4.572,3.881,lsWood)
 inner=Face(-69.226,273.482,-pi/2)
 cuts=[(x-.757,x+.757,z,z+2.415)for x in [-3.858,.0,3.858]]
 lsVoidWall(inner,-16.753,13.922,z,z+3.837,cuts,lsLight,.275,.0)
 for q in [-1,1]:
  g=inner.off(7.947*q,0)
  g(0,-.241,z,5.673,.433,3.071,lsWood)
  g(0,-.479,z+1.068,4.615,.074,1.559,pvc)
  g(0,-.523,z+2.251,4.617,.022,.071,lsRed)
  for k in range(5):
   g((k-2)*.812,-.533,z+1.281,.648,.048,.803,lsPaper)
   for j in range(8):g((k-2)*.812,-.561,z+1.416+j*.066,.465,.017,.014,aGRID)
  g(0,-.444,z,5.628,.114,.114,aWarm)
 f(-80.364,265.975,z,.317,11.447,3.76,lsLight)
 f(-80.338,280.807,z,.427,4.819,3.78,lsLight)
 f(-80.256,275.038,z+2.612,.32,6.913,1.141,aIvory)
 g=Face(-80.233,275.009,pi/2)
 entry(g,0,.211,z,6.883,2.62,iron,skyGlass,2.312)
 for x in [-79.316,-89.03,-98.921,-108.476]:
  f(x,288.083,z-.006,.619,.514,3.791,aAmber)
  f(x,288.083,z,.626,.525,.091,aWarm)
 for x in [-79.354,-78.17]:
  f(x,284.914,z,.597,.581,3.746,aAmber)
 # Wider grille in the passage right outside the exhibition.
 for j in range(237):
  u=-115.79+j*.158
  f(u,289.901,z+3.109,.048,3.345,.14,aGRID)
  f(u,289.901,z+3.126,.069,3.345,.033,lsAlum)
 f(-96.882,289.901,z+3.581,37.981,3.486,.238,lsLight)
 for y in [288.536,289.476,290.648]:
  f(-96.828,y,z+3.274,37.918,.274,.176,aPipe)
 f(-97.172,288.087,z+3.082,37.079,.397,.724,lsLight)
 for i in range(11):
  u=-80.518-i*3.236
  ceiling_disc(f,u,289.981,z+3.08,.081)
  fit_lamp('建筑学馆 · 展厅门外',f,u,289.8,z+3.031,71,.574,.531,(.977,.979,1.))
 f(-115.462,289.685,z,.146,4.139,3.648,lsLight)
 f(-104.451,288.588,z,19.917,.277,3.728,lsLight)
 f(-104.537,288.738,z,19.818,.036,.074,aWarm)
 for x in [-110.425,-101.654,-97.22]:
  aSideDoor(Face(x,288.736,pi),0,.0,z,1.496,2.3,lsWood)
 aDuct(f,-80.235,-69.381,259.311,289.889,z+3.008)
 flush('建筑学馆 · 灰色网架、风管、砖柱和展厅前走廊')
archBlankets(Face(0,0),lsZ)
def aLobbyObjects():
 # The first panorama shows the low reception desk, blue directory, a parked scooter and wood panelled returns.
 f=Face(-78.058,276.783)
 f(-.296,0,aZ,4.311,.202,3.18,warmW)
 f(1.771,1.778,aZ,.228,3.629,3.16,lsLight)
 f(-.296,-.112,aZ,4.309,.03,.09,aWarm)
 f(-.218,-.122,aZ+1.464,2.719,.042,1.096,nickel)
 f(-.218,-.158,aZ+1.489,2.683,.039,.864,aBlue)
 f.label('A座  楼层指引',.503,-.161,aZ+2.452,.123,aBlue,.003,'建筑学馆 · 楼层指引')
 for j in range(4):
  x=-1.171+.641*j
  f.label(str(j+1)+'F',x,-.189,aZ+2.194,.088,pvc,.002,'建筑学馆 · 楼层')
  for i in range(7):
   f(x,-.185,aZ+1.559+.071*i,.403,.012,.016,pvc)
   f(x-.236,-.186,aZ+1.554+.071*i,.048,.01,.024,pvc)
 g=Face(-77.106,275.604,0)
 g(0,0,aZ,3.219,.686,.11,aGRID)
 g(0,0,aZ+.099,3.286,.725,.822,lsWood)
 g(0,0,aZ+.919,3.371,.799,.049,iron)
 g(0,-.382,aZ+.131,2.98,.078,.731,lsMaple)
 g.label('东北大学',0,-.433,aZ+.644,.163,nickel,.013,'建筑学馆 · 门厅服务台')
 g.label('江河建筑学院',0,-.433,aZ+.389,.121,nickel,.013,'建筑学馆 · 门厅服务台')
 for i in range(7):g(1.047,.093,aZ+.969+.022*i,.302,.219,.023,pick(lsCover))
 g(-.749,-.031,aZ+.968,.253,.16,.021,iron);g(-.749,.039,aZ+.974,.039,.07,.258,iron)
 g(-.749,0,aZ+1.078,.541,.05,.322,iron)
 g(-.749,.03,aZ+1.113,.497,.006,.268,reflect)
 flush('建筑学馆 · 门厅综合服务台、蓝色楼层导视')
 # Scale models in clear dust covers at the intersection.
 f=Face(-85.716,287.089)
 for j in range(2):
  g=f.off(4.217*j,0)
  g(0,0,aZ,2.413,.954,.798,lsVelvet)
  g(0,0,aZ+.792,2.433,.984,.016,lsVelvet)
  g(0,0,aZ+.808,2.276,.847,.029,lsStone)
  for sg in [-1,1]:
   g.sheet(0,.456*sg,aZ+.809,2.301,.506,lsDisplay)
   g.off(sg*1.151,.0,sg*pi/2).sheet(0,0,aZ+.809,.912,.501,lsDisplay)
   for t in [-1,1]:g(sg*1.151,t*.456,aZ+.81,.007,.008,.504,lsTint)
   g(0,sg*.456,aZ+1.309,2.307,.006,.006,lsTint)
  g(0,0,aZ+1.312,2.311,.918,.005,lsDisplay)
  g.label('东北大学',0,-.487,aZ+.552,.124,pvc,.004,'建筑学馆 · 校区模型桌')
  g.label('浑南校区建筑学馆' if j==0 else '南湖校区建筑学馆',0,-.488,aZ+.373,.068,white,.002,'建筑学馆 · 校区模型桌')
  if j:
   g(0,.171,aZ+.837,1.591,.19,.291,aAmber)
   for i in range(-2,3):g(.386*i,-.034,aZ+.837,.134,.474,.261,aAmber)
   for k in [0,1,2]:
    for i in range(27):g((i-13)*.058,.071,aZ+.858+k*.084,.023,.018,.054,lsStone)
  else:
   for q in [-1,1]:
    h=g.off(q*.461,.031*q,(-.329 if q<0 else 0))
    for k in range(4):
     side=h.off(0,0,k*pi/2)
     height=.246 if q>0 else .351
     side(0,-.247,aZ+.837,.587,.114,height,aIvory if k!=1 else aAmber)
     for n in range(4 if q>0 else 6):
      for r in range(-5,6):side(.049*r,-.308,aZ+.849+.055*n,.022,.012,.029,iron)
    h(0,.0,aZ+.844,.546,.591,.025,aPav)
   g(.011,0,aZ+.952,.397,.067,.086,aBay)
 flush('建筑学馆 · 浑南与南湖校区建筑学馆模型展台')
aLobbyObjects()
def aCourtyard():
 # Screen set parallel to the skew edge of the first-floor court. Finish is a warm grey open-bond brick.
 a=(-101.66,285.021);b=(-82.148,277.887)
 L=dist(a,b);f=Face((a[0]+b[0])/2,(a[1]+b[1])/2,atan2(b[1]-a[1],b[0]-a[0]))
 x=-4.041;w=6.347
 jU=x-w/2;jV=x+w/2
 f(0,-.177,.071,L+.28,.611,aZ-.071,aGrey)
 lsVoidWall(f,-L*.5,L*.5,aZ,5.109,[(jU,jV,aZ,aZ+2.926)],aGrey,.415)
 entry(f,x,.243,aZ,w,2.912,iron,smoke,2.354)
 for j in range(8):
  u=x+(j-3.5)*w/8
  f(u,.151,aZ+.11,w/8-.047,.05,1.916,aBay)
  for i in range(12):f(u-.315+.056*i,.119,aZ+.171,.009,.021,1.723,apron)
 f(-.741,-1.205,aZ+3.076,14.417,3.018,.14,aGRID)
 f(-.741,-2.72,aZ+3.165,14.58,.111,.154,nickel)
 for i in range(15):f(-7.494+i*.98,-1.313,aZ+2.993,.059,2.837,.109,aGRID)
 # Two shifted lattices in front of a shadow cavity. Slots are genuine open joints.
 gz=5.096
 for sg in [-1,1]:
  f(sg*(L/2-.766),.233,gz,1.547,.46,10.184,aGrey)
 f(0,.453,gz,L-.762,.186,10.233,behind[0])
 f(0,.133,15.219,L,.584,.648,aGrey)
 f(0,.231,15.831,L,.638,.076,zinc)
 width=L-3.048
 pitch=width/89
 for j in range(100):
  z=gz+j*.1013
  if j in (0,1,47,48,49,98,99):
   f(0,.125,z,width,.277,.103,aGrey);continue
  for k in range(89):
   u=(k-44+.5*(j%2))*pitch
   f(u,.092+U(-.011,.008),z,pitch*.691,.208,.096,aGrey)
  f(0,.204,z+.004,width,.013,.009,aGRID)
 f(0,1.929,aZ-.122,L,3.907,.118,aFloor)
 f(0,1.939,aZ+3.363,L,3.844,.317,warmW)
 for sg in [-1,1]:
  f(sg*(L/2-.107),1.87,aZ,.219,3.847,14.248,aGrey)
 # Step up from the light hall, carry the paving into the daylight and cover the old sill.
 isx=Face(-94.817,273.866)
 pts=[(-109.917,259.814),(-80.24,259.814),(-80.24,281.096),(-100.233,288.47),(-109.922,288.47)]
 poly(pts,.237,aPav,aZ-.241)
 f(-.21,-.594,aZ-.221,L+.152,2.411,.219,aPav)
 for j in range(7):
  f(j*2.421-7.971,-.952,aZ+3.049,.087,.087,.048,lsLamp)
 # Two ends of the lower gallery stand on piers. The central planted islands avoid the east door.
 f0=Face(0,0)
 for px in [-104.136,-96.678,-89.42]:
  bed(f0,px,264.173,2.258,2.289,aZ+.012,green,.087,gran)
  plant(px,264.173,U(4.93,7.01),aZ+.019,.733)
  for k in [1,2,3]:
   t=k*2*pi/3
   cyl((px+.849*cos(t),264.173+.849*sin(t),aZ),(px+.073*cos(t),264.173+.073*sin(t),aZ+1.597),.029,walnut)
 # West open colonnade and its shallow granite steps.
 for y in [262.547,270.08,278.489,286.488]:
  f0(-109.688,y,.101,.883,.817,4.689,aAmber)
  f0(-109.688,y,aZ,.92,.85,.121,dkgran)
 for i in range(6):
  f0(-110.121-i*.432,273.826,.11,.444,29.206,aZ-.111-i*.132,gran)
 region(-109.99,-82.,260,267.)
 for k in [-1,1]:
  x0=-97.89;k1=271.821+k*3.77
  for j in range(5):
   for r in range(9):
    f0(x0+(r-4)*.286+(j%2)*.11,k1,aZ+.139*j,.173,.391,.127,aGrey)
    f0(x0+(r-4)*.286+.067,k1,aZ+.139*j+.126,.273,.358,.013,aGrey)
 flush('建筑学馆 · 斜向灰砖花墙、长雨篷与石砌内庭')
aCourtyard()
def archScooter(f,z):
 # Small parked step-through scooter visible beside the A-wing desk in the first-floor panorama.
 wheelBlack=shade('建筑馆 · 橡胶轮胎',(.016,.017,.017),.707,.071,.254,.004,.00031)
 paleShell=varnish(shade('建筑馆 · 电动车白漆',(.538,.571,.519),.218,.138,.116,.014),.362)
 vinyl=shade('建筑馆 · 深褐色车座',(.051,.033,.021),.55,.064,.346,.009,.00025)
 for k in [-1,1]:
  y=k*.536
  for r,sr,mt in [(.188,.045,wheelBlack),(.148,.019,nickel),(.133,.013,iron)]:
   n=60
   rows=[[f.at(sr*sin(phi),y+(r+sr*cos(phi))*cos(a),z+.231+(r+sr*cos(phi))*sin(a))for phi in np.linspace(.0,tau,15)[:-1]]for a in np.linspace(.0,tau,n+1)]
   loft(rows,mt,False)
  for l in range(9):
   a=tau*l/9
   f.pipe((.0,y,z+.233),(.0,y+.14*cos(a),z+.233+.14*sin(a)),.009,lsAlum,7)
  f.pipe((-.057,y,z+.233),(.057,y,z+.233),.067,iron,27)
  for q in [-1,1]:
   f.pipe((q*.069,y,z+.232),(q*.107,y*.694,z+.466),.021,satin,11)
  for j in range(20):
   a=j*pi/23+.185
   p=[f.at(x,y+.243*cos(h),z+.231+.243*sin(h))for h in (a,a+pi/23)for x in (-.064,.064)]
   B.add(p,[(0,1,3,2)],paleShell)
 soft_rect(f,0,-.021,z+.161,.329,.724,.083,.072,.021,iron,5)
 soft_rect(f,0,.354,z+.298,.351,.621,.312,.101,.033,paleShell,6,0,.061)
 soft_rect(f,0,.359,z+.578,.383,.708,.122,.127,.045,vinyl,7)
 soft_rect(f,0,-.394,z+.275,.337,.129,.483,.043,.036,paleShell,5,0,-.04,.093)
 soft_rect(f,0,-.501,z+.566,.343,.173,.186,.066,.047,aGRID,7)
 soft_rect(f,0,-.584,z+.616,.237,.052,.084,.024,.018,lsAlabaster,6)
 f.pipe((.0,-.454,z+.62),(.0,-.317,z+.981),.028,iron,17)
 for q in [-1,1]:
  f.pipe((.0,-.317,z+.978),(.241*q,-.298,z+.988),.018,iron,16)
  f.pipe((.196*q,-.298,z+.988),(.32*q,-.261,z+1.005),.022,vinyl,16)
  f.pipe((.201*q,-.301,z+.988),(.249*q,-.356,z+1.138),.0055,iron,9)
  roundel(f,.25*q,-.367,z+1.142,.058,iron,28,.013)
  roundel(f,.25*q,-.366,z+1.143,.049,nickel,28,.007)
  f.pipe((.0,.037,z+.18),(.177*q,.18,z+.004),.014,iron,11)
 # A small forward basket with a welded perimeter and wire rail.
 for i in [-1,1]:
  for j in range(13):
   x=.145*i;y=-.648+.012*j
   f.pipe((x,y,z+.619),(x*1.11,y,z+.82),.0028,iron,6)
   f.pipe((j*.024-.145,-.574+.073*i,z+.61),(j*.0265-.16,-.574+.074*i,z+.82),.0028,iron,6)
 for j in range(8):
  w=.143+j*.0026
  path3(f,[ (x,y,z+.618+j*.029)for x,y in [(-w,-.649),(w,-.649),(w,-.499),(-w,-.499),(-w,-.649)]],.0027,iron,6)
 for i in [-1,1]:
  f(.465*i,0,z+.001,.078,1.801,.003,black)
  for j in range(12):f(.465*i,-.863+.15*j,z+.004,.076,.067,.001,paintY)
 flush('建筑学馆 · 接待台旁的停放区、车篮与后视镜',.00046)
archScooter(Face(-77.623,274.366,.279),aZ)
