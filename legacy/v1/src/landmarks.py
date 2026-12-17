"""Localised site replacements on the existing campus. Coordinates remain in the campus frame."""
import bmesh
origin_copy=origin.copy();origin=Vector((0,0,0))
def remove_pieces(tag,match):
 total=0
 for ob in [o for o in s.objects if o.type=='MESH' and o.name.startswith(tag)]:
  bm=bmesh.new();bm.from_mesh(ob.data)
  pool=set(bm.verts);kill=[]
  while pool:
   pts=[pool.pop()]
   for v in pts:
    for edge0 in v.link_edges:
     u=edge0.other_vert(v)
     if u in pool:pool.remove(u);pts.append(u)
   if len(pts)>64:continue
   xyz0=np.asarray([v.co[:]for v in pts]);pmin=xyz0.min(0);pmax=xyz0.max(0)
   if match(*((pmin+pmax)/2),*(pmax-pmin)):
    kill+=pts;total+=1
  if kill:
   bmesh.ops.delete(bm,geom=kill,context='VERTS')
   bm.to_mesh(ob.data);ob.data.update()
  bm.free()
 print('SITE removal',tag,total,flush=True);return total
old=remove_pieces('场地 · 草坪、步道、水系',lambda x,y,z,w,d,h:abs(y+182)<2.55 and 12<x<50 and (w>35 or w<.145) and z<1.03)
assert old==51
paving=remove_pieces('路网、停车场与路缘',lambda x,y,z,w,d,h:abs(y+182)<.9 and 15<x<55 and 4.89<d<6.2 and h<.035)
col('06D  中轴溪流 · 石拱桥')
seed_bridge=R.Random(23701)
granites=[pat('石桥 · 芝麻灰花岗岩 '+str(i),(.427*t,.428*t,.406*t),.565,.014,.00156,.456)for i,t in enumerate([.791,.84,.915,.961,1,1.064])]
pale=pat('石桥 · 浅灰栏板与望柱',(.654,.648,.591),.464,.02,.00093,.26)
course=pat('石桥 · 凿毛青石',(.196,.202,.201),.658,.025,.0013,.46)
mortar0=make('石桥 · 凹缝',(.096,.103,.105),.78)
pathfinish=pat('石桥 · 中间铺路石',(.228,.232,.224),.68,.033,.0012,.473)
bx,by=31.89,-179.62
half=21.82
def Y(x):return by-.023*x-.68*(x/half)**2
def lift(x):return .083+2.39*cos(pi*x/(2*half))**1.58 if abs(x)<half else .083
def hw(x):return 4.42+1.28*max(0.,(abs(x)-17.02)/4.8)**2
def cross(a,b,lo,hi,m,left,right):
 # Variable-width sloping masonry block. left/right offsets are signed cross-stations.
 v=[(bx+x,Y(x)+y(x),z(x))for z in [lo,hi]for x,y in [(a,left),(b,left),(b,right),(a,right)]]
 B.add(v,cube,m)
def const(c):return lambda x:c
def sides(shift,d):return (lambda x:hw(x)*shift-d*.5,lambda x:hw(x)*shift+d*.5)
# Segmental intrados, actual opening over the river. Adjacent stones have radial bed joints.
span=8.09;rise=1.58;radius=(span**2+rise**2)/(2*rise);zc=rise+.074-radius
def soffit(x):return zc+sqrt(max(0,radius**2-x*x)) if abs(x)<span else -.027
an=asin(span/radius)
def ring(a,b,r0,r1,v0,v1,material):
 points=[]
 for v in [v0,v1]:
  for t,r in [(a,r0),(b,r0),(b,r1),(a,r1)]:
   x=r*sin(t);points.append((bx+x,Y(x)+v,zc+r*cos(t)))
 B.add(points,[tuple(reversed(i))for i in cube],material)
for j in range(53):
 a=-an+2*an*j/53;b=-an+2*an*(j+1)/53
 for g in [-1,1]:
  yy=4.45 if j==26 else 4.398
  ring(a+.00028,b-.00028,radius-.03,radius+(.506 if j==26 else .399),min(4.146*g,yy*g),max(4.146*g,yy*g),pale if j==26 else seed_bridge.choice(granites[2:]))
 ring(a+.0003,b-.0003,radius-.024,radius+.38,-4.158,4.158,seed_bridge.choice(granites[:3]))
for j in range(144):
 a=-half+j*(2*half)/144;b=-half+(j+1)*(2*half)/144
 cross(a,b,soffit,lambda x:lift(x)-.11,course,lambda x:-hw(x)+.147,lambda x:hw(x)-.147)
 cross(a,b,lambda x:lift(x)-.114,lambda x:lift(x)-.043,pathfinish,lambda x:-hw(x),hw)
 for g in [-1,1]:
  cross(a,b,lambda x:lift(x)-.222,lambda x:lift(x)-.052,pale,*sides(g,.146))
for g in [-1,1]:
 for j in range(64):
  a=-half+j*(2*half)/64;b=a+2*half/64-.008
  for t in range(9):
   c0=lambda x,t=t:max(soffit(x)+.047,t*.256-.045)
   c1=lambda x,t=t:min(lift(x)-.207,t*.256+.201)
   if min(c1(x)-c0(x) for x in (a,b))>.018:
    cross(a,b,c0,c1,seed_bridge.choice(granites[:4]),*sides(g*.969,.075))
 # raised curb and cut-stone balustrade
 for j in range(27):
  u=-half+2*half*j/26;v=Y(u)+g*hw(u);b=lift(u);x=bx+u
  for z,w,h,m in [(-.21,.47,.349,granites[3]),(.127,.39,.101,pale),(.224,.288,.801,pale),(1.016,.314,.057,granites[3]),(1.07,.361,.099,pale),(1.165,.299,.068,pale)]:
   box(x,v,b+z,w,w,h,m)
  tube(x,v,b+1.227,.124,.047,pale,24,.082)
  if j==26:continue
  end=u+2*half/26
  for z,d,h,m in [(.025,.33,.176,granites[3]),(.212,.207,.061,pale),(.842,.174,.13,pale),(.967,.203,.051,pale)]:
   cross(u,end,lambda q:lift(q)+z,lambda q:lift(q)+z+h,m,*sides(g,d))
  for t in range(1,7):
   q=u+(end-u)*(t+.45)/7.98;vy=Y(q)+g*hw(q)
   for z,w,h in [(.268,.11,.051),(.316,.078,.474),(.787,.115,.059)]:box(bx+q,vy,lift(q)+z,w,.12,h,pale)
 # End blocks and buttresses
 for side in [-1,1]:
  for j in range(5):
   x=side*(span+.71)
   box(bx+x,Y(x)+g*4.382,j*.271-.053,1.19,.415,.264,granites[(j+1)%6])
  box(bx+x,Y(x)+g*4.382,1.301,1.326,.552,.139,pale)
for j in range(72):
 a=-half+j*half/36;b=a+half/36-.007
 for k in range(10):
  left=lambda x:hw(x)*(k/5-1)+.004
  right=lambda x:hw(x)*((k+1)/5-1)-.004
  cross(a,b,lambda x:lift(x)-.061,lift,seed_bridge.choice(granites[1:]) if k in (0,9) else pathfinish,left,right)
for g in [-1,1]:
 x=half*g
 pts=[(bx+x,Y(x)+d*hw(x)) for d in [-1,1]]+[(bx+x+g*5.85,-182.27-g*.55+d*2.53)for d in [1,-1]]
 poly(pts,.063,pathfinish,.0195)
flush('单跨石拱 · 拱腹、楔形券石与石栏杆',.011)
cam16=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('16 '))
cam16.location=(15.88,-140.2,7.68);cam16.rotation_euler=(Vector((32.1,-178.35,1.07))-cam16.location).to_track_quat('-Z','Y').to_euler()
cam16.data.lens=31.3;cam16['az']=42.;cam16['el']=28.;cam16.name='16 · 中轴 · 溪流与石拱桥'
s['bridge_note']='影像记录桥位和走向。石拱形式据用户现场描述，单孔、石栏和尺寸为视觉推估。'
# Athletics perimeter follows the outer footprint, keeping the track and home straight inside.
col('07B  田径场 · 白色两米钢丝围网')
remove_pieces('体育场灯杆和灯具',lambda x,y,z,w,d,h:abs(x+397.51)<.04 and 47.92<=abs(y-43)<=70.5 and z<2.2 and d<2.59)
blue_running=pat('田径场 · 蓝灰色合成跑道',(.105,.197,.296),.803,.039,.0014,.361)
venue=next(o for o in s.objects if o.name.startswith('标准跑道'))
mesh=venue.data;mesh.materials.append(blue_running)
for face0 in mesh.polygons:
 if face0.center.y<145 and face0.center.x<-286 and mesh.materials[face0.material_index].name=='塑胶跑道':
  face0.material_index=len(mesh.materials)-1
powder=pat('田径场 · 白色粉末涂装',(.795,.801,.772),.38,.005,.000086,.152,.21)
zincwire=make('包塑网丝 · 暖白',(.803,.82,.816),.375,.29)
clamp=make('网扣及门轴 · 镀锌钢',(.416,.449,.476),.355,.719)
runlength=0;baycount=0
def mesh_run(A,D,gates=()):
 global baycount,runlength
 dx=D[0]-A[0];dy=D[1]-A[1];length=hypot(dx,dy);yaw=atan2(dy,dx)
 n=math.ceil(length/2.875);d=length/n;f=frame(*A,yaw)
 def pos(u,z,v=0):return (*localpt(*A,yaw,u,v),z+.072)
 for i in range(n):
  u=i*d
  f(u,0,.072,.19,.18,.089,con)
  f(u,0,.161,.126,.127,.014,clamp)
  f(u,0,.169,.071,.071,1.867,powder)
  f(u,0,2.031,.082,.082,.041,powder)
  for t in (.26,1.06,1.94):f(u,0,t,.081,.088,.03,clamp)
  isgate=i in gates
  count=2 if isgate else 1
  for q in range(count):
   l=u+.049+d*q/count;r=u+d*(q+1)/count-.049;w=r-l
   for z in [.145,1.966]:f((l+r)/2,0,z,w,.041,.046,powder)
   for u1 in (l,r):f(u1,0,.145,.036,.046,1.86,powder)
   if isgate:
    for t in [.32,.94,1.739]:f(l if q==0 else r,0,t,.15,.057,.091,clamp)
    f((l+r)/2,0,.856,w,.035,.046,powder)
    cyl(pos(l,.19),pos(r,1.953),.014,powder,9)
   # White plastic-coated welded mesh with horizontal ribs. Individual 4.2 mm wires.
   nx=round(w/.058)
   for j in range(1,nx):
    a=l+w*j/nx;cyl(pos(a,.12),pos(a,1.91),.0021,zincwire,6)
   for j in range(1,18):cyl(pos(l,.115+j*.1,.004),pos(r,.115+j*.1,.004),.0021,zincwire,6)
   for z in (.26,1.745):f((l+r)/2,0,z,w,.021,.016,powder)
   baycount+=1
 runlength+=length;flush('田径场围网 · 双扇门、钢柱、焊接网片')
loop=[(-407.78,-53.31),(-294.34,-53.31),(-294.34,139.81),(-407.78,139.81),(-407.78,93.03),(-413.33,93.03),(-413.33,-7.03),(-407.78,-7.03)]
for i,(a,b) in enumerate(zip(loop,loop[1:]+loop[:1])):mesh_run(a,b,{0:[28],1:[9,34,56],2:[8,35],3:[13],5:[17],7:[3]}.get(i,()))
s['track_mesh_height_m']=2.;s['track_mesh_length_m']=runlength;s['track_mesh_bays']=baycount
s['track_mesh_note']='白色及两米高度来自用户描述。场外圈形状参考卫星影像，西看台正面保持畅通。网格、柱间距与门扇位置推估。'
print('PERIMETER',runlength,baycount,flush=True)
origin=origin_copy

