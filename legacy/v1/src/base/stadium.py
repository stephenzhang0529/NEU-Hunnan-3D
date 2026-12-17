# West grandstand. Local u runs north from the half-way line, v runs toward the back of the stand.
R.seed(20261215)
XC,YC=-395.7,43
def xyz(u,v,z):return (XC-v,YC+u,z)
def bb(u,v,z,w,d,h,m):box(*xyz(u,v,z),d,w,h,m)
def post(u,v,z,r,h,m,n=16,r2=None):tube(*xyz(u,v,z),r,h,m,n,r2)
def bar(a,b,r,m,n=12):cyl(xyz(*a),xyz(*b),r,m,n)
def rail(a,b,base=1.03,spacing=1.52,mat=None):
 a=Vector(a);b=Vector(b);d=b-a;length=d.length
 if length<.031:return
 mat=railmat if mat is None else mat
 n=ceil(length/spacing)
 for j in range(n+1):
  u,v,z=a+d*j/n
  post(u,v,z,.029,base,mat);post(u,v,z,.067,.037,mat)
 for t in [base,base*.67,base*.335]:
  bar(a+Vector((0,0,t)),b+Vector((0,0,t)),.033 if t==base else .016,mat,16)
def lintel_stair(u,w,v0,z0,v1,z1,m,thick=.42):
 B.add([xyz(u+dx,v,z) for dx in [-w/2,w/2] for v,z in [(v0,z0-thick),(v1,z1-thick),(v1,z1),(v0,z0)]],cube,m)
def mc(name):col('14 · 西看台  /  '+name)
mc('01　浅灰基座和横窗')
cast=make('看台 · 暖灰石材',(.405,.362,.302),.73,noise=(.61,1.42),scale=1.41,bump=.0047)
riser=make('看台 · 水泥立板',(.28,.282,.255),.75,noise=(.63,1.34),scale=.53,bump=.003)
stairmat=make('看台 · 混凝土踏面',(.436,.433,.403),.83,noise=(.72,1.23),scale=.26,bump=.005)
seatmat=make('看台 · 连排银灰坐凳',(.317,.364,.362),.42,.33,noise=(.78,1.16),scale=.136,bump=.0006)
seatedge=make('看台 · 铝材包边',(.242,.278,.284),.34,.58)
railmat=make('看台 · 不锈钢栏杆',(.358,.4,.431),.246,.82)
stepyellow=make('看台 · 黄色踏步线',(.93,.665,.036),.54,emit=.04)
snow=make('看台 · 白色桁架',(.77,.784,.748),.33,.28)
fabric=make('看台 · 白色张拉膜',(.843,.811,.739),.59,.04,noise=(.88,1.09),scale=1.2,bump=.002)
thread=make('看台 · 膜面压缝',(.665,.664,.617),.61)
rubber=make('看台 · 弹性胶条',(.045,.044,.04),.8)
lens=make('赛场 · 灯芯',(.98,.973,.9),.21,.08,emit=.34)
nt=fabric.node_tree
b0=nt.nodes.get('Principled BSDF');out=nt.nodes.get('Material Output')
trans=nt.nodes.new('ShaderNodeBsdfTranslucent');trans.inputs[0].default_value=(.95,.926,.84,1)
mix=nt.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.245
nt.links.new(b0.outputs[0],mix.inputs[1]);nt.links.new(trans.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],out.inputs[0])
# Under-stand envelope. The staggered portals leave a real recess to the glazing.
bb(0,6.73,0,92.8,12.48,3.92,cast)
bb(0,7.51,-.028,96,19.25,.116,tile)
bb(0,.236,.075,92.8,.482,.914,cast)
bb(0,.21,2.66,92.8,.57,1.187,cast)
bb(0,.012,.08,92.81,.148,.294,gran)
bb(0,.109,3.85,93.07,.748,.197,stone)
bb(0,.071,4.048,93.18,.827,.07,gran)
for k in range(-11,12):
 u=4*k
 entry=k in [-7,0,7]
 bb(u-1.702,.244,.94,.61,.488,1.74,cast)
 bb(u+1.702,.244,.94,.61,.488,1.74,cast)
 z=.94
 if entry:
  # main doors stand proud of the wall behind a projecting steel header
  z=.15;bb(u,-.134,.087,3.07,.24,2.74,metal)
  bb(u,-.84,2.951,3.81,1.88,.182,cap);bb(u,-1.756,2.878,3.85,.09,.114,zinc)
  for j in [-1,1]:bb(u+j*.11,-.372,.89,.036,.095,.68,railmat)
  bb(u,-.15,.077,3.27,.8,.091,gran)
 gv=-.287 if entry else .218
 bb(u,gv+.104,z,2.803,.174,2.666-z,metal)
 for side in [-1,1]:
  bb(u+side*.688,gv-.006,z+.077,1.315,.041,2.523-z,pane())
  bb(u+side*.69,gv-.066,z+.078,1.308,.012,2.519-z,outer)
 for xx in [-1.366,0,1.366]:bb(u+xx,gv-.054,z,.065,.158,2.672-z,metal)
 bb(u,gv-.06,2.276,2.79,.19,.049,metal)
 if not entry:bb(u,.066,.927,2.91,.519,.085,cap)
 for j in [-1,1]:bb(u+j*1.997,-.008,.406,.016,.018,3.4,riser)
 if k in [-9,-4,3,8]:
  bb(u+1.82,-.137,3.16,.52,.232,.14,cap);bb(u+1.82,-.181,3.137,.443,.224,.034,lens)
for k in [-1,1]:
 bb(k*46.18,.1,.04,.5,.856,4,cast)
 bb(k*46.11,6.71,3.93,.52,13.32,.862,cast)
 lintel_stair(k*46.09,.417,1.39,5.122,11.47,9.91,cast,1.46)
 lintel_stair(k*46.09,.502,1.39,5.122,11.47,9.91,gran,.077)
 bb(k*46.11,12.17,4,.52,1.97,5.96,cast)
 bb(k*46.11,12.14,9.97,.59,2.14,.097,gran)
 for j in range(7):
  u=k*(46.83+j*.322);bb(u,9.3,.09,.325,6.38,3.99-.178*j,cast)
 bb(k*46.7,11.6,.11,.23,2.35,5.83,cast)
bb(0,12.81,4.06,92.66,.41,5.67,cast)
bb(0,12.78,9.73,92.82,.55,.093,gran)
for j in range(25):
 u=(j-12)*3.8;bb(u,12.584,8.74,.014,.031,.98,riser)
for k in [-1,1]:
 u=k*42.79;bb(u,12,8.24,4.12,2.65,2.12,cast);bb(u,12,10.36,4.29,2.86,.126,gran)
 bb(u,10.621,9.08,2.52,.115,.962,metal)
 for q in [-1,1]:bb(u+q*.604,10.55,9.134,1.168,.025,.864,glass[2])
 bb(u,10.51,9.03,2.694,.35,.084,cap)
flush('下层用房 · 檐口、横窗、门厅与端墙',.012)
mc('02　连续坐席、疏散通道和护栏')
nrow=14;run=.77;rise=.337;start=1.44;plinth=4.10
bb(0,6.73,3.92,92,12.51,.18,stairmat)
bb(0,.765,3.88,92.08,1.53,.22,stairmat)
aisles=[-38.4,-25.6,-12.8,0,12.8,25.6,38.4]
def seatbay(l,r,v,z,i):
 w=r-l;u=(l+r)*.5
 if w<.18:return
 bb(u,v+.385,4.06,w,.7699,z-4.076,riser)
 bb(u,v+.38,z-.033,w,.776,.037,stairmat)
 bb(u,v-.009,z-.054,w,.024,.036,cap)
 n=max(1,round(w/2.44));dl=w/n
 for k in range(n):
  a=l+(k+.5)*dl
  for t in [-.33,.33]:
   bb(a+dl*t,v+.188,z+.003,.072,.356,.053,zinc)
  bb(a,v+.199,z+.06,dl-.012,.391,.063,seatmat)
  bb(a,v+.007,z+.056,dl-.013,.031,.062,seatedge)
  for g in range(5):bb(a,v+.073+g*.059,z+.121,dl-.023,.009,.004,cap)
  for g in [-1,1]:
   for d in [.054,.349]:post(a+dl*.34*g,v+d,z+.122,.009,.004,seatedge,10)
for i in range(nrow):
 v=start+i*run;z=plinth+(i+1)*rise
 a=-45.89
 for u in aisles:
  w=1.38
  if i<5 and abs(u)==12.8:w=3.05
  seatbay(a,u-w/2,v,z,i)
  a=u+w/2
  if i<5 and abs(u)==12.8:continue
  for j in range(2):
   top=z-(1-j)*rise/2
   bb(u,v+.1925+j*.385,z-rise,w-.012,.383,top-(z-rise),stairmat)
   bb(u,v+.047+j*.385,top-.021,w-.024,.094,.024,stepyellow)
   bb(u,v-.003+j*.385,top-.057,w-.024,.012,.062,stepyellow)
   for side in [-1,1]:bb(u+side*(w/2-.094),v+.112+j*.385,top-.001,.15,.186,.005,stepyellow)
   for q in range(3):bb(u,v+.089+j*.385+q*.028,top-.001,w-.37,.011,.0034,rubber)
 seatbay(a,45.89,v,z,i)
 if i in [4,9,13]:flush('银灰长凳、踏步与防滑线 · 排 %02d'%(i+1),.0038)
bb(0,12.42,4.094,91.76,.4,4.728,stairmat)
for u in aisles:
 special=abs(u)==12.8
 if special:
  for k in [-1,1]:
   lintel_stair(u+k*1.453,.17,1.29,5.056,5.286,6.53,cast,2.75)
   lintel_stair(u+k*1.453,.22,1.29,5.113,5.286,6.584,gran,.09)
  bb(u,3.38,4.106,2.74,3.94,.032,metal)
  for j in range(10):
   bb(u,1.636+j*.385,4.118,2.72,.385,(j+1)*rise/2,stairmat)
   bb(u,1.46+j*.385,4.12+(j+1)*rise/2,2.67,.086,.01,stepyellow)
  rail((u,1.45,4.24),(u,5.14,5.856),.94,1.42)
 for k in [-1,1]:
  j=5 if special else 0
  rail((u+k*.676,1.65+j*run,plinth+.175+j*rise),(u+k*.676,12.08,plinth+rise*nrow),.872,2.32)
for i in range(8):
 l=([-45.89]+aisles)[i];r=(aisles+[45.89])[i]
 rail((l+.82,.134,4.12),(r-.82,.134,4.12),.936,1.61)
 for v in [.33,.68]:bar((l+.8,.14,4.12+v),(r-.8,.14,4.12+v),.021,railmat)
for k in [-1,1]:
 rail((k*45.78,1.54,4.42),(k*45.78,12.14,8.83))
flush('扶手、踢脚与双侧通道')
mc('03　白色张拉膜和端部翼角')
span=3.64
def corner(u):return .74*(u/16.38)**2
def roofpoint(j,t,q,dh=0):
 # q from 0 at high leading edge to 1 at rear steel bearing
 b=sin(pi*t);u=(j+t-4.5)*span*(1-.092*q)
 v=-2.55+14.33*q+.19*b*(1-q)
 z=14.91-corner(u)-2.08*q-2.17*q*q +.874*sin(pi*q)-(.16+.66*sin(q*pi*.86))*b+dh
 return (u,v,z)
def surf(fn,nu,nv,m):
 vertices=[xyz(*fn(i/nu,j/nv))for j in range(nv+1)for i in range(nu+1)]
 cells=[(k,k+1,k+nu+2,k+nu+1) for j in range(nv)for i in range(nu) for k in [j*(nu+1)+i]]
 B.add(vertices,cells,m)
def chain(f,n,r,m):
 p=f(0)
 for j in range(n):
  q=f((j+1)/n);bar(p,q,r,m,12);p=q
for j in range(9):
 surf(lambda u,v:roofpoint(j,u,v),36,68,fabric)
 for u in [.15,.5,.85]:
  chain(lambda t:roofpoint(j,u,t,.006),48,.009,thread)
 for v in [.03,.32,.68,.963]:chain(lambda t:roofpoint(j,t,v,-.01),32,.012,thread)
 for v in [0,1]:
  chain(lambda t:roofpoint(j,t,v,-.027),38,.052,snow)
 l=roofpoint(j,0,0,.82);r=roofpoint(j,1,0,.82)
 chain(lambda t:tuple((1-t)*l[i]+t*r[i]-(.069*sin(pi*t) if i==2 else 0) for i in range(3)),10,.02,railmat)
for k in [-1,1]:
 def endwing(t,q):
  u,v,z=roofpoint(0 if k<0 else 8,0 if k<0 else 1,q)
  return (u*(1-t)+k*(21.5+1.3*sin(pi*q))*t,v+(6.36-10.76*q)*t,z*(1-t)+(10.17+.19*sin(pi*q))*t-.562*sin(pi*t))
 surf(endwing,38,56,fabric)
 for v in [0,.5,1]:chain(lambda t:endwing(t,v),28,.058 if v!=.5 else .026,snow)
 chain(lambda q:endwing(1,q),32,.072,snow)
 bar((k*16.38,-2.55,15.34),endwing(1,0),.029,railmat)
 bar(endwing(1,0),endwing(1,1),.058,snow)
 bar(endwing(1,0),(k*14.87,11.78,9.36),.085,snow)
m=flush('九跨连续曲面与两翼 · 张拉膜')
for p in m.data.polygons:p.use_smooth=True
mc('04　钢结构、拉索、节点板')
for j in range(10):
 u,v,z=roofpoint(j,0,0)
 post(u,v,z-.23,.073,1.23,snow,24,.061);post(u,v,z+.8,.101,.05,railmat,20)
 post(u,v,z+.98,.098,.044,cap,20)
 for k in [-1,1]:
  bar((u,v,z+.79),roofpoint(min(8,j),0 if j<9 else 1,.32),.018,railmat)
  bb(u+k*.085,v+.18,z-.225,.043,.53,.281,snow)
 rear=roofpoint(j,0,1)
 u2=rear[0]
 post(u2,11.78,8.77,.129,rear[2]-8.6,snow,24)
 bb(u2,11.78,8.808,.511,.54,.046,railmat)
 for dx in [-1,1]:
  for dy in [-1,1]:post(u2+.18*dx,11.78+.184*dy,8.85,.029,.057,zinc)
 def bottom(t):
  a,b,h=roofpoint(j,0,t)
  return a,b,h-.14-.899*sin(t*pi)
 chain(lambda t:roofpoint(j,0,t,-.086),42,.091,snow)
 chain(bottom,40,.072,snow)
 for k in range(14):
  bar(bottom(k/14),roofpoint(j,0,(k+.64)/14,-.09),.033,snow)
  bar(bottom((k+1)/14),roofpoint(j,0,(k+.64)/14,-.09),.033,snow)
 bar((u2,11.78,8.92),bottom(.66),.106,snow)
 bar((u2,11.78,9.27),bottom(.832),.074,snow)
 bar((u2,11.78,9.57),(u2,13.02,9.01),.075,snow)
 for k in [-1,1]:
  if 0<=j+k<10:
   a0=(j+k-4.5)*span*.908
   bar((u2,11.78,10.32),((a0+u2)/2,11.78,8.98),.064,snow)
   bar((u2,11.78,9.066),((a0+u2)/2,11.78,10.03),.048,snow)
   bar((u2,11.78,9.43),roofpoint(j+k,0,.775,-.22),.045,snow)
 if j<9:
  bar((u2,11.78,9.06),(u2+span*.908,11.78,9.06),.082,snow)
  bar((u2,11.8,9.985),(u2+span*.908,11.8,9.985),.079,snow)
  for d in [.214,.57,.856]:bar(bottom(d),roofpoint(j+1,0,d,-.182),.033,snow)
  for t in [.34,.71]:
   a,b,h=roofpoint(j,.5,t)
   bb(a,b,h-.233,.496,.848,.094,cap);bb(a,b,h-.258,.416,.78,.045,lens)
 for k in [-1,1]:
  bb(u2+k*.142,11.78,9.72,.035,.42,.55,snow)
  for b in range(3):bar((u2+k*.15,11.7,9.833+b*.138),(u2+k*.181,11.7,9.833+b*.138),.037,cap)
flush('V 形叉撑与空间桁架 · 索头与螺栓')
mc('05　场灯、围网和排水')
for u in [-70.5,70.5]:
 for v in [-98.8,1.42]:
  sign=1 if v>0 else -1
  post(u,v,.047,.59,.61,stone,32);post(u,v,.612,.367,.244,railmat,32)
  post(u,v,.851,.212,20.65,cap,32,.116)
  for j in range(1,10):post(u,v,j*2.235,.243-j*.011,.041,railmat,24)
  bb(u,v,19.68,3.721,.25,2.63,zinc)
  for j in range(6):
   for k in range(4):
    uk=u+(j-2.5)*.61;zz=19.74+k*.64
    bb(uk,v-.145*sign,zz,.58,.22,.588,cap);bb(uk,v-.281*sign,zz+.026,.509,.068,.522,metal)
    bb(uk,v-.322*sign,zz+.064,.445,.028,.439,lens)
    for a in range(5):bb(uk,v+.212*sign,zz+.071+a*.097,.52,.18,.024,metal)
  for a in [-1,1]:bar((u,v,18.46),(u+a*1.58,v,20.04),.046,cap)
for k in [-1,1]:
 bb(k*27.5,13.453,0,.16,.192,9.63,cap)
 for i in range(10):bb(k*27.5,13.43,.433+i*.96,.19,.226,.06,zinc)
 for i in range(9):
  u=k*(48+i*2.56)
  post(u,1.81,.08,.044,2.08,cap)
  for g in range(7):bb(u,1.81,.19+.28*g,2.57,.023,.019,cap)
for u in [-43.8,-24.6,-7.1,6.92,24.2,43.8]:
 bb(u,-.377,.089,2.56,.59,.156,gran)
 for k in [-1,1]:bb(u+k*1.083,-.386,.23,.086,.364,.264,seatedge)
 for j in range(5):bb(u,-.586+j*.095,.48,2.58,.084,.072,wood)
for i in range(86):
 u=i-42.5;bb(u,-.988,.089,.993,.26,.013,zinc)
 for j in range(13):bb(u-.473+j*.077,-.988,.102,.026,.258,.013,cap)
flush('体育场灯杆和灯具 · 遮阳座、格栅')
for t in [-1,1]:
 u=t*52.5
 for j in range(35):
  v=-50.7-3.66+j*.215
  bar((u,v,2.56),(u+1.8*t,v,.17),.008,paint,5)
  bar((u,v,2.56),(u+t*.72,v,2.566),.007,paint,5)
 for k in range(13):
  bar((u+t*1.8*k/12,-54.36,2.56-.199*k),(u+t*1.8*k/12,-47.04,2.56-.199*k),.008,paint,5)
flush('球网')
# Cameras share the same full-scale campus.
mc('06　摄影机')
cam(11,'西看台 · 草坪平视',(-321,42,1.48),(-402,43,1.48),25,-27,27,.07)
cam(12,'西看台 · 南侧斜视',(-374,-10,6.46),(-401.7,39,6.58),36,-49,26,.027)
cam(13,'棚下 · 张拉膜结构',(-395,26,5.33),(-404,45,11.48),26,-51,33)
cam(14,'西看台 · 夜场灯光',(-337.6,29,1.26),(-402,40,1.26),33,-41,20,.088)
cam(15,'西看台 · 通道与前排',(-398.5,51.4,6.62),(-403.2,56.9,6.48),27,-40,30)
s.camera=next(o for o in C.objects if o.name.startswith('12'))
sunangle(-49,26)
s['west_stand']='参考用户实拍 0 至 2.3 秒。约 92.8 米，14 排坐席，7 条纵向通道，9 跨膜棚。均为估建。'
s['west_triangles']=sum(len(o.data.loops)-2*len(o.data.polygons)for cl in s.collection.children if cl.name.startswith('14 ·')for o in cl.objects if o.type=='MESH')
print('WEST STAND',s['west_triangles'],flush=True)
