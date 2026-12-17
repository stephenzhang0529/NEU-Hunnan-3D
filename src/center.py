"""Reconciling the mapped water and the footpaths with oblique photographs of the landscape."""
from bankline import bank_y
col('53  滨水园路  |  小桥、亲水岸与南侧湿地')
def adjustBank():
 for ob in bpy.data.objects:
  if ob.type!='MESH' or not ob.name.startswith('中轴溪流 · '):continue
  count=len(ob.data.vertices)
  q=np.empty(count*3,dtype=np.float32);ob.data.vertices.foreach_get('co',q)
  x,y,z=q.reshape((-1,3)).T
  if y.min()>-218.5:continue
  y[:]=bank_y(x,y);ob.data.vertices.foreach_set('co',q);ob.data.update()
adjustBank()
creekStain=shade('溪岸 · 雨痕',(.218,.16,.122),.704,noise=.553,scale=.042)
creekDark=shade('桥 · 风化钢索',(.126,.078,.052),.419,.633,.227,.025,.00017)
creekPulley=shade('桥 · 钢索索夹',(.191,.163,.138),.325,.716,.135,.041)
creekCap=shade('桥 · 金属灰扶手',(.342,.387,.431),.354,.594,.172,.028,.00014)
creekFeet=shade('桥 · 热镀锌钢板',(.291,.334,.354),.41,.51,.223,.019,.00027)
creekBed=shade('桥 · 素混凝土腹板',(.341,.305,.265),.73,noise=.515,scale=.173,bump=.0029)
creekTile=rdTile('小桥浅灰铺面',(.354,.317,.288),.586,.289,.0031,.11)
def streamFootbridge():
 # 7 wires below one top rail in the graduation photo. Beam support and spacing inferred.
 y=-95.052
 west,east=17.168,46.876
 a,b=27.012,39.858
 stations=[(west,.1581),(a,.617),(b,.617),(east,.1581)]
 def H(x):return .1581+.4589*min(1,max(0,(x-west)/(a-west)),max(0,(east-x)/(east-b)))
 def slab(i,j,c,d,s1,s2,mat):
  v=[(x,t+y,H(x)+z)for z in (s1,s2) for x,t in ((i,c),(j,c),(j,d),(i,d))]
  B.add(v,cube,mat)
 for i,(p,q) in enumerate(zip(stations,stations[1:])):
  l=p[0];r=q[0]
  slab(l+.003,r-.003,-1.857,1.857,-.212,-.022,creekBed)
  slab(l,r,-1.818,1.818,-.023,0.,creekTile)
  for k in (-1,1):
   slab(l+.011,r-.011,1.815*k-.039,1.815*k+.039,-.022,.003,rdKerb[3])
   for t in range(27):
    x=U(l+.036,r-.036);w=U(.0021,.031)
    B.add([(x+xx,y+1.8572*k,H(x+xx)+z)for xx,z in ((-w,-.019),(w,-.017),(w*.351,-U(.083,.185)),(-.25*w,-U(.139,.21)))],[(0,1,2,3)],creekStain)
  if i!=1:
   slab(l+.002,r-.002,-1.737,1.737,-.638,-.212,creekBed)
  for x in (l,r):
   box(x,y,H(x)-.019,.012,3.656,.019,iron)
 for x in (a,b):
  box(x,y,-.119,.625,3.456,.479,creekBed)
  box(x,y,.353,.823,3.574,.052,dkgran)
  for w in (-1.411,0.,1.411):
   box(x,y+w,.324,.823,.523,.06,creekBed)
 for v in (-1.39,-.27,.27,1.39):box((a+b)/2,y+v,.296,b-a,.162,.113,creekBed)
 flush('北侧小桥 · 桥台、伸缩缝和混凝土板',.0039)
 # Thin double blades, hexagonal terminal fittings and a little catenary slack between the posts.
 for k in (-1,1):
  y0=y+k*1.721
  pts=[]
  for j0,j1,n in [(west,a,5),(a,b,6),(b,east,4)]:
   for j in range(n):pts.append(j0+(j1-j0)*j/n)
  pts.append(east)
  for j,x in enumerate(pts):
   z=H(x)
   box(x,y0,z-.011,.124,.21,.026,creekFeet)
   for sign in (-1,1):
    box(x+sign*.034,y0,z+.009,.011,.104,1.069,creekCap)
    for ext in (-1,1):tube(x+sign*.043,y0+ext*.078,z+.015,.013,.015,creekPulley,6)
   box(x,y0,z+1.059,.13,.114,.021,creekFeet)
   for level in (.063,.872,1.007):
    cyl((x-.058,y0,z+level),(x+.058,y0,z+level),.011,creekPulley,12)
   if x<east:
    x1=pts[j+1]
    cyl((x-.006,y0,z+1.098),(x1+.006,y0,H(x1)+1.098),.0326,creekCap,28)
   else:x1=x
   for t in range(7):
    offset=.143+t*.109
    cyl((x-.065,y0,z+offset),(x+.065,y0,z+offset),.0134,creekDark,9)
    for sign in [-1,1]:
     a0=x+sign*.057
     cyl((a0,y0,z+offset),(a0+sign*.034,y0,z+offset),.0094,creekPulley,9)
    if x>=east:continue
    sag=U(.005,.018)
    p=[(x+(x1-x)*r,y0+sin(pi*r)*.002,H(x+(x1-x)*r)+offset-4*r*(1-r)*sag)for r in (0.,.2,.4,.6,.8,1.)]
    for l,r in zip(p,p[1:]):cyl(l,r,.00513,creekDark,7)
  for x in (west,east):
   px=x+(-1 if x==west else 1)*.041
   box(px,y0,H(x)+.001,.059,.123,1.124,creekFeet)
   box(px,y0,H(x)+1.123,.071,.132,.0082,creekCap)
 flush('小桥 · 双板立柱、七道横索与索夹')
 report['steel_bridge']={'wire_courses':7,'sides':2,'width_m':3.714,'stations':stations,'y':y,'bed_height_m':.058,'clearance_at_channel_m':.238}
streamFootbridge()
def bayMasonry():
 pts=R7['bay']
 for i,(p,q) in enumerate(zip(pts,pts[1:])):
  n=max(1,ceil(math.dist(p,q)/.97))
  for j in range(n):
   a,b=[tuple(x+(y-x)*(t/n) for x,y in zip(p,q))for t in (j+.003,j+.997)]
   segment(a,b,-.013,.323,.159,dkgran,.004)
   segment(a,b,.133,.374,.068,pick(rdKerb))
 flush('校园溪畔 · 亲水石铺地压顶',.003)
bayMasonry()
def archJoints():
 # The crown stones had 7 mm gaps with an open depth of up to 43 mm.
 # Give the actual longitudinal and transverse joints a recessed, continuous mortar bed.
 m=shade('石拱桥 · 深色勾缝',(.124,.122,.109),.723,noise=.32,scale=.042,bump=.0011)
 span=21.82
 steps=192
 def xyz(x,sign):
  h=.083+2.39*max(0.,cos(pi*x/(2.*span)))**1.58
  hw=4.42+1.28*max(0.,(abs(x)-17.02)/4.8)**2
  return (31.89+x,-179.62-.023*x-.68*(x/span)**2+sign*(hw-.071),h-.0053)
 v=[xyz(-span+2*span*i/steps,d) for i in range(steps+1)for d in (-1.,1.)]
 B.add(v,[(j,j+2,j+3,j+1) for j in range(0,2*steps,2)],m)
 flush('单跨石拱 · 弧面石板勾缝层')
 for j,p in enumerate(R7['library_curve']):
  for a,b in zip(p,p[1:]):
   h=.14 if j else .217
   segment(a,b,.03,.187,h,pick(rdKerb),.01)
 flush('南广场 · 林下浅弧石凳与望水步道',.008)
archJoints()
run('waterside')
