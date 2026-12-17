"""Talent apartments. Six independent buildings profiled from the public north-up site plan."""
replace('人才公寓',lambda o:o.name.startswith('人才公寓 ') and o.type=='MESH')
def keep_district(x,y,z,w,d,h):return not (154<=x<=354 and -535<y<-402)
report['replaced']['原公寓车道']=filter_parts(next(o for o in s.objects if o.name.startswith("场地 · 六院步道")),keep_district)
region(163,357,-544,-402)
col('27  人才公寓  |  北侧院门与六栋住宅')
tea=brick('茶色陶土砖',(.164,.052,.038))
tallBrick=brick('灰红长砖',(.198,.055,.039))
prof=shade('人才公寓 · 喷涂深铜',(.084,.058,.048),.367,.37)
lintel=shade('人才公寓 · 檐口铝板',(.124,.129,.118),.355,.441,noise=.127)
shale=shade('人才公寓 · 阴影槽',(.032,.028,.028),.632)
jglass=pane('人才公寓 · 夹胶玻璃',(.759,.812,.806),.142,.046)
def home_window(f,u,w,z,h,persian=False):
 a=u-w*.5;b=u+w*.5
 f(u,.156,z,w+.032,.332,h,tea)
 f(u,-.032,z+.157,w-.089,.109,h-.251,pick(behind))
 f(u,-.113,z+.203,w-.128,.073,h-.382,pick(curtain) if R.random()<.28 else behind[2])
 glazed(f,u,-.204,z+.205,w-.178,h-.387,jglass,prof,1.089,.444)
 f(u,-.169,z+.112,w+.032,.347,.091,lintel)
 for k in (-1,1):f(u+k*(w*.5-.043),-.148,z+.151,.074,.27,h-.294,prof)
 if persian:
  for j in range(3):f(u,-.339,z+.359+j*.234,w,.048,.039,iron)
  for i in range(4):f(a+(i+.23)*w/3.45,-.339,z+.19,.028,.04,.678,iron)
def home_ground(f,w,z0,num):
 f(0,-.194,z0,w+.136,.401,3.042,dkgran)
 entry(f,0,-.422,z0+.012,w-.388,2.684,prof,smoke)
 f(0,-.715,z0+2.804,w+.591,1.902,.142,lintel)
 f(0,-.748,z0+2.941,w+.616,1.931,.085,zinc)
 f(0,-1.038,z0-.106,w+.569,2.394,.108,gran)
 f(0,-2.46,z0-.17,w+.654,.521,.094,sidewalk)
 f(0,-.429,z0+2.563,w-.157,.044,.22,prof)
 f.label('%d 号楼'%num,0,-.461,z0+2.678,.132,cap,.004,'北庭 · 单元号')
def balcony(f,w,z,pitch,front):
 # Glazing, terrace deck, nose and guard rails are separate planes in depth.
 f(0,1.618,z,w,.21,pitch,pick(behind))
 glazed(f,0,1.498,z+.153,w-.108,pitch-.298,jglass,prof,1.045,.63)
 f(0,.839,z,w,1.72,.152,cement)
 f(0,.831,z+.151,w,1.71,.031,dkgran)
 f(0,.818,z+pitch-.051,w,1.639,.049,limestone)
 f(0,.056,z-.083,w,.159,.368,limestone if not front else prof)
 if front:
  f.sheet(0,-.024,z+.321,w-.04,.786,smoke)
 else:
  for j in range(2):f(0,.015,z+.473+j*.151,w,.065,.039,iron)
 n=max(4,round(w/1.25))
 for j in range(n+1):f((j/n-.5)*(w-.039),0,z+.173,.034,.089,1.062,prof)
 f(0,-.017,z+1.19,w,.096,.055,iron)
 f(0,-.017,z+.327,w,.072,.035,zinc)
 if not front:
  for j in range(n*7):f((j/(7*n)-.5)*(w-.023),.026,z+.163,.015,.029,1.026,iron)
 for sig in (-1,1):f(sig*(w/2-.087),.835,z,.171,1.7,pitch,tea)
def north_core(f,w,dep,H,peak,n,number,pitch,idx):
 # Tower ends slightly proud of the main block. The projecting top encloses the stair.
 z=Z+H
 f(0,dep/2,-.015,w,dep,H+.244,tallBrick)
 f(0,dep/2,z,w-.09,dep-.077,peak-H-.156,tallBrick)
 f(0,dep/2,Z+peak-.208,w+.251,dep+.219,.159,lintel)
 f(0,dep/2,Z+peak-.052,w+.127,dep+.139,.052,roofSkin)
 f(0,-.041,Z,w*.551,.097,peak-.306,shale)
 for side in (-1,1):
  f(side*(w*.5-.214),-.007,Z,.431,.237,peak-.252,tallBrick)
  f(side*.281*w,-.093,Z,.067,.159,peak-.271,prof)
 for i in range(1,n):
  zi=Z+pitch*i
  home_window(f,0,w*.482,zi+.517,2.267)
  f(0,-.148,zi+.005,w*.507,.22,.566,tea)
 louver(f,0,-.112,z-.236,w*.462,1.29,prof,17)
 home_ground(f,w,Z,number)
 for sign0 in (-1,1):
  g=f.off(sign0*w*.5,dep/2,sign0*pi/2)
  g(0,-.027,Z+.038,dep,.086,.356,dkgran)
  g(0,-.016,z-.467,dep,.112,.229,lintel)
  if idx%2:
   for i in range(n):
    home_window(g,-sign0*dep*.247,.96,Z+pitch*i+.742,1.801)
def home_unit(row):
 number,cx,cy,L,D0,n,H,peak=row;south=cy-D0/2;z=Z+H
 tall=n==15;pitch=3.0
 base=Face(cx,south)
 recess=6.79 if tall else 7.292
 deep=D0-recess
 f=base;g=Face(cx,south+deep,pi)
 coreLoc=[-.377,-.126,.126,.377]if tall else [-.349,0,.349]
 widths=[4.402,3.859,3.859,4.402]if tall else [3.657,3.37,3.657]
 label='人才公寓 %02d · '%number
 f(0,(deep+.527)*.5,-.087,L-.114,deep-.49,H+.013,tea)
 f(0,deep*.5,.012,L,deep,.778,dkgran)
 # South bays alternate loggias, main room windows and service grilles.
 count=4
 for k in range(count):
  W=L/count;u=(k-1.5)*W;b=(1 if k%2 else -1);front=f.off(u,-.21)
  front(0,.368,Z,W-.032,.754,H-.333,redCool)
  front(0,.297,z-.494,W-.026,.908,.281,prof)
  front(0,.379,z-.211,W,.875,.168,lintel)
  for y in range(n):
   q=Z+y*pitch
   a=front.off(-W*.302*b,-.522)
   a(0,.522,q,W*.385,.913,pitch,tea)
   home_window(a,0,W*.343,q+.439,2.247,True)
   a(0,-.031,q+.251,W*.384,.214,.133,prof)
   a(0,-.05,q+2.736,W*.396,.196,.188,prof)
   balcony(front.off(W*.056*b,-1.73),W*.294,q,pitch,True)
   home_window(front,W*.334*b,W*.213,q+.614,2.162)
   louver(front,W*.459*b,-.029,q+.516,W*.066,1.647,prof,18)
   front(W*.335*b,-.057,q+.032,W*.289,.187,.244,prof)
  front(-W*.302*b,-.211,z-1.031,W*.393,.662,.969,tallBrick)
  front(-W*.302*b,-.239,z-.129,W*.407,.708,.128,lintel)
  front(W*.056*b,-.827,z-1.128,W*.305,1.837,.959,redCool)
  front(W*.056*b,-.833,z-.17,W*.311,1.927,.157,prof)
  for sig in (-1,1):front(sig*(W/2-.085),-.114,Z,.177,.259,H-.421,red)
 for sig in (-1,1):
  end=f.off(sig*L*.5,deep/2,sig*pi/2)
  end(0,.031,.14,deep,.123,H-.309,tea)
  end(0,-.016,z-.453,deep+.166,.199,.351,lintel)
  end(0,-.042,.13,deep,.133,.613,dkgran)
  # Narrow service window by the back corner.
  for level in range(n):
   yy=Z+level*pitch
   home_window(end,sig*deep*.348,1.013,yy+.846,1.871)
   end(0,-.015,yy+2.832,deep,.063,.074,tallBrick)
  hopper(end,-sig*deep*.43,-.213,.468,H-.785,prof)
 flush(label+'南向起居窗、分户阳台与侧墙')
 frontier=-L*.5
 for j in range(len(coreLoc)+1):
  right=coreLoc[j]*L-widths[j]/2 if j<len(coreLoc)else L*.5
  u=(frontier+right)*.5;span=right-frontier
  if j not in (0,len(coreLoc)):
   sub=span*.238
   for side in (-1,1):
    nf=g.off(u+side*(span*.5-sub*.5),-3.591)
    nf(0,1.85,Z,sub,3.769,H-.326,tallBrick)
    nf(0,1.81,z-.358,sub+.162,3.891,.358,lintel)
    for level in range(n):home_window(nf,0,sub*.733,Z+.499+level*pitch,2.142)
   mid=span-2*sub
   for level in range(n):
    balcony(g.off(u,-1.713),mid,Z+level*pitch,pitch,False)
   g(u,-.831,z-1.054,mid,1.813,.768,tea)
   g(u,-.811,z-.29,mid,1.838,.29,prof)
  else:
   for level in range(n):
    home_window(g,u,span-.566,Z+level*pitch+.496,2.216)
    g(u,-.018,Z+level*pitch,span,.12,.31,prof)
  if j<len(coreLoc):
   loc=coreLoc[j]*L;dep=recess-(.605 if j==1 else .076)
   north_core(g.off(loc,-dep),widths[j],dep,H,peak if j in (0,len(coreLoc)-1) else peak-.268,n,number,pitch,j)
   frontier=loc+widths[j]/2
 flush(label+'北侧凹廊、楼梯塔与门厅')
 f(0,deep/2,z-1.521,L,deep,.744,roofSkin)
 for sig in (-1,1):
  f(sig*(L*.5-.151),deep/2,z-.826,.273,deep,.745,tallBrick)
  f(sig*(L*.5-.153),deep/2,z-.087,.373,deep,.087,lintel)
  f(0,deep*.5+sig*(deep*.5-.22),z-.793,L,.399,.698,tea)
  f(0,deep*.5+sig*(deep*.5-.214),z-.105,L,.493,.106,lintel)
 f(0,deep*.5,z-.778,L-.554,.431,.161,zinc)
 for j in range(round(L/3.3)):
  u=-L*.5+1.41+j*3.305
  for v in (1.357,deep-1.133):
   f(u,v,z-.778,.722,.612,.467,cement)
   f(u,v,z-.311,.844,.711,.066,lintel)
   tube(*f.xy(u,v),z-.254,.167,.178,zinc,12)
   tube(*f.xy(u,v),z-.078,.221,.069,lintel,14,.157)
 if number==2:
  f(0,deep*.561,z-.78,6.015,5.322,peak-H+.595,cement)
  f(0,deep*.561,Z+peak-.187,6.251,5.574,.187,roofSkin)
  louver(f,0,deep*.561-2.722,z+.126,4.439,1.876,prof)
 flush(label+'屋面设备层、雨水立管与压顶')
for apartment in site['faculty']:home_unit(apartment)
report['faculty']=site['faculty']
def residential_gate():
 # Looking south from the north (u positive to the west). Gate M1 is 32.6 m across.
 f=Face(260.32,-419.54,pi);z=.194
 def bevel_band(u,v,w,d,zz,h):
  f(u,v,zz,w,d,h,limestone)
  f(u,v-.028,zz+.028,w+.131,d+.176,.062,cap)
  f(u,v-.012,zz+h-.054,w+.177,d+.205,.061,gran)
  count=max(1,round(w/.839))
  for j in range(1,count):f(u+w*(j/count-.5),v-d/2-.006,zz+.044,.009,.016,h-.11,dkgran)
 f(0,2.619,z,4.547,5.29,5.918,redCool)
 f(0,-.063,z+.851,1.767,.136,2.941,shale)
 glazed(f,0,-.171,z+1.158,1.563,2.448,skyGlass,iron,.656,.689)
 f(0,-.222,z+1.064,1.784,.194,.113,dkgran)
 for p in range(12):f((p-5.5)*.166,-.106,z+3.861,.083,.227,.409,limestone)
 bevel_band(0,2.528,4.671,5.429,z,.934)
 bevel_band(0,2.528,4.892,5.409,z+4.665,.752)
 f(0,2.569,z+5.42,4.621,5.294,.61,limestone)
 bevel_band(0,2.565,4.803,5.459,z+5.922,.248)
 f(0,2.59,z+6.165,4.615,5.326,.035,zinc)
 for k in (-1,1):
  # Gatehouse cornice, flanking brick supports, passage and outer parking ramp.
  u=7.322*k
  f(u,2.744,z,1.289,5.444,5.628,tea)
  for a in (0,5.461):
   f(u,a,z,1.342,.4,5.393,tallBrick)
   for dz,h in ((0,.729),(4.722,.21),(5.467,.219)):bevel_band(u,a,1.413,.566,z+dz,h)
   for r in range(8):f(u+(r-3.5)*.15,a-.3,z+5.012,.096,.161,.452,limestone)
   f(u,a,z+5.685,1.512,.715,.073,cap)
  f(k*4.412,2.678,z+4.123,4.518,5.273,1.493,tea)
  bevel_band(k*4.45,2.729,4.508,5.429,z+4.111,.37)
  bevel_band(k*4.45,2.721,4.507,5.43,z+5.429,.295)
  f(k*4.45,2.711,z+5.714,4.489,5.417,.048,zinc)
  for j in (-1,1):lightpanel(f,4.391*k,2.267+1.317*j,z+4.066,1.114,.385)
  for leaf in (0,1):
   # One pair set open on the pedestrian side.
   if k==-1:q=f.off(k*(2.486+4.011*leaf),.748,pi/2).off(.997,0)
   else:q=f.off(k*(3.485+leaf*2.031),.821)
   for sign0 in (-1,1):q(sign0*.979,0,z+.041,.094,.141,3.933,iron)
   for dz in (.07,.207,.681,3.692,3.908):q(0,0,z+dz,2.022,.118,.084,iron)
   for i in range(14):q((i-6.5)*.134,0,z+.216,.043,.089,3.684,iron)
   q(0,0,z+.127,1.867,.082,.496,iron)
  # Stone lintel over the secondary openings.
  x=k*10.482
  f(x,2.841,z+3.469,5.078,5.229,.831,tea)
  bevel_band(x,2.821,5.082,5.316,z+3.229,.465)
  bevel_band(x,2.82,5.081,5.34,z+4.158,.269)
  for q in (-1,1):
   f(x+q*2.411,2.834,z,.34,5.266,3.281,ashlar)
  f(x,5.455,z,4.59,.128,3.351,shale)
  f(x,5.279,z,4.523,.208,2.613,behind[1])
  # Descending paving within the visible mouth of the ramp.
  for j in range(16):
   f(x,.716+j*.276,z-.018,.0+4.502,.076,.024,dkgran)
  f(x,4.86,z,4.491,.086,.197,iron)
  f(k*14.65,2.91,z,3.30,5.102,3.872,redCool)
  bevel_band(k*14.65,2.903,3.338,5.339,z+3.314,.673)
  bevel_band(k*14.65,2.898,3.321,5.311,z,.685)
  f(k*6.416,-.105,z,.22,.221,1.252,iron)
  f(k*6.41,-.143,z+1.25,.256,.252,.13,satin)
  f(k*6.41,-.242,z+1.253,.149,.071,.077,kiosk)
  f(k*8.184,-.191,z,.213,.31,1.066,iron)
  f(k*8.184,-.192,z+.979,.233,.39,.244,metalRed)
  for j in range(9):f(k*8.184,-.189,z+1.188+j*.41,.067,.081,.412,white if j%2 else redLight)
  f(k*3.791,-.076,z+5.682,.173,.19,.209,iron)
  f(k*5.038,-.076,z+5.682,.173,.19,.209,iron)
  f(k*4.412,-.109,z+5.762,2.681,.113,.102,prof)
  for k0 in [k]:
   f(k0*1.589,-.053,z+3.502,.154,.134,.212,prof)
   f(k0*1.589,-.146,z+3.529,.083,.081,.156,fixture)
 f.label('人 才',-4.386,-.21,z+6.054,.65,prof,.062,'人才公寓 · 楼名')
 f.label('公 寓',4.386,-.21,z+6.054,.65,prof,.062,'人才公寓 · 楼名')
 f(0,1.914,-.063,35.63,23.74,z+.061,tread)
 f(0,-12.948,-.064,13.718,8.398,z+.049,sidewalk)
 for i in (-1,1):
  f(i*2.576,-7.124,.191,.145,5.441,.013,gran)
  f(i*8.455,-4.081,.191,.131,11.224,.016,gran)
 tube(*f.xy(0,-3.381),z,1.728,.214,dkgran,72,1.841)
 tube(*f.xy(0,-3.381),z+.212,1.879,.112,gran,72)
 tube(*f.xy(0,-3.381),z+.321,1.678,.021,earth,72)
 for k in range(14):
  a=k*tau/14
  plant(*f.xy(cos(a)*1.262,-3.381+sin(a)*1.262),.386,z+.343,.813,4)
 flush('人才公寓 · 门卫、双侧门、车库入口及石带',.005)
 report['gate_m1']=[260.32,-419.54,32.6,5.2,6.2]
residential_gate()
def courtways():
 for x in [174.008,346.669]:
  box(x,-472.511,.039,6.024,131.62,.057,asphalt)
  for k in [-1,1]:
   for y,d in [(-430.331,37.66),(-477.726,37.025),(-518.947,27.041)]:
    box(x+k*3.795,y,.053,1.619,d,.093,sidewalk)
    box(x+k*3.039,y,.121,.169,d,.069,gran)
 for y in [-407.918,-454.271,-500.533,-537.257]:
  box(260.31,y,.045,178.817,6.345,.056,asphalt)
  for k in (-1,1):
   for x in (208.522,312.118):
    box(x,y+k*3.881,.021,59.89,1.454,.121,sidewalk)
    box(x,y+k*3.201,.084,59.866,.162,.103,gran)
 for k in (-1,1):
  x=260.32+k*6.522
  box(x,-480.866,.033,5.491,112.921,.088,asphalt)
  for j in (-1,1):box(x+k*j*2.776,-480.884,.073,.111,98.822,.071,gran)
  for yy in (-441.282,-475.104,-519.134):
   y=yy
   h=13.437 if yy>-450 else 31.266 if yy>-500 else 26.755
   if k==1:bed(Face(260.32,y),0,0,6.393,h,.206,green,2.986)
   for i in range(round(h/4.5)):
    sy=y-h/2+3.05+i*4.38
    plant(260.32+k*1.354,sy,U(2.97,5.94),.203,.697,pick((0,1)))
 for num,x,y,L,D,n,h,ht in site['faculty']:
  edge=y+D*.5;front=4.772
  box(x,edge+2.87,.029,L+2.705,5.914,.139,sidewalk)
  for j in range(4):
   xx=x+L*(j-1.5)*.239
   bed(Face(xx,edge+4.136),0,0,5.442,2.344,.192,lawn,.43)
   plant(xx,edge+4.1,U(4.817,7.14),.19,.787,pick((1,0)))
   for k in (-1,1):plant(xx+k*1.821,edge+4.114,U(.586,1.28),.185,.892)
  y0=y-D/2-2.579;span={1:1.8,3:5.01,5:5.85}[num if num%2 else num-1]
  box(x,y0,-.048,L+1.455,2.173,.205,tread)
  if span>2:
   bed(Face(x,y0-span*.5-1.238),0,0,L,span,.179,green)
   for i in range(10):
    X=x+L*(i-4.5)/10
    plant(X,y0-span*.5-1.22,U(4.308,7.31),.176,.67,pick([1,0]))
    for k in (-1,1):plant(X+1.561*k,y0-span*.5-1.397,U(.417,.983),.178,.835)
  for j in [-1,1]:
   box(x+j*(L/2+1.616),y,.03,2.131,D+6.451,.127,sidewalk)
   bench(Face(x+j*(L/2+2.131),y,j*pi/2),.157)
   bin2(Face(x+j*(L/2+1.943),y-2.081,j*pi/2),.157)
 for k in (-1,1):
  x=260.32+k*15.106
  for y in [-440.188,-478.029,-517.133]:
   bed(Face(x,y),0,0,7.375,15.158,.178,lawn,1.084)
   for slot in range(3):
    plant(x+U(-.85,.85),y+(slot-1)*4.237,U(4.24,7.47),.173,.714)
    for a in (-1,1):plant(x+1.8*a,y+(slot-1)*4.174,U(.581,.971),.175,.908,3)
 flush('人才公寓 · 内部环路、树阵与单元步道')
courtways()
