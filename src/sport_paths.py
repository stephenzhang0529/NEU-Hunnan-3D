"""Permeable practice nets, hard courts, white loop and ten working gate connections.
Extruded nets are not painted onto the fence or the ground.
"""
col('58  室外球场  |  实拍球场地坪、架网与入口')
netGreen=shade('室外球场 · 喷塑立柱',(.011,.082,.058),.384,.412,.185,.052)
netMesh=shade('室外球场 · 抗晒黑线',(.015,.018,.017),.706)
netTwill=shade('室外球场 · 缝合包边',(.728,.707,.611),.644,.05,.259,.022,.00028)
courtLime=shade('室外网球场 · 橄榄绿',(.173,.22,.049),.705,0,.571,.025,.00067)
courtIndigo=shade('室外网球场 · 靛蓝',(.014,.054,.181),.705,0,.527,.028,.00052)
courtCool=modular('室外球场 · 墨绿拼装地板',(.006,.154,.122),(.033,.085,.067),.305,.305,.0012,0,.067,False,rough=.629,relief=.0011)
courtBerry=modular('室外球场 · 莓红拼装地板',(.421,.015,.029),(.237,.025,.031),.305,.305,.0011,0,.064,False,rough=.635,relief=.0012)
courtJade=shade('室外网球场 · 练习墙',(.039,.085,.064),.722,0,.274,.513,.0013)
courtPole=shade('室外球场 · 白色条带',(.809,.802,.749),.604,.06,.22,.114,.00056)
def outdoorNet(g,tennis):
 # The binding, cords, net posts and centre strap are geometry; the tennis net drops in the middle.
 L=12.79 if tennis else 9.61
 H=1.07 if tennis else 2.363
 T=.156 if tennis else .031
 dz=.925 if tennis else 1.003
 n=round(L/(.042 if tennis else .1));rows=round(dz/(.042 if tennis else .1))
 def upper(x):return H-T*(1-(x*2/L)**2)
 def lower(x):return upper(x)-dz if not tennis else .017
 for j in range(n+1):
  x=L*(j/n-.5)
  g.pipe((x,0,max(.009,lower(x))),(x,0,upper(x)-.03),.00131 if tennis else .00159,netMesh,5)
 for j in range(1,rows+1):
  row=[]
  for x in np.linspace(-L/2,L/2,17):
   z=upper(x)-(upper(x)-lower(x))*j/rows
   row.append((x,.0018,z))
  path3(g,row,.00121 if tennis else .00159,netMesh,5)
 for u in np.linspace(-.5,.5-1/48,48)*L:
  v=u+L/48
  for top in (True,False):
   fn=upper if top else lower
   a,b=(.002,-.059)if top else ((.015,0.) if tennis else (.044,0.))
   vs=[g.at(x,0.,fn(x)+t)for x,t in [(u,a),(u,b),(v,b),(v,a)]]
   B.add(vs,[(0,1,2,3)],netTwill if not tennis or top else netMesh)
 if tennis:g(0,0,0,.05,.026,.918,netTwill)
 for k in (-1,1):
  x=k*(L/2+(.036 if tennis else .241))
  for z,r,h,m in [(0,.093,.021,zinc),(.019,.048,H+.018,netGreen),(H+.035,.054,.024,zinc),(.186,.052,.105,iron)]:
   tube(*g.xy(x,0),z,r,h,m,18)
  g.pipe((x,0,H-.014),(x-k*.28,0,upper(x-k*.28)-.014),.0041,satin,8)
  if tennis:
   g(x,-.066,.646,.112,.066,.154,zinc)
   roundel(g,x,-.109,.714,.049,iron,21,.036)
   g(x+.033,-.164,.675,.024,.136,.024,satin)
  else:
   for ht in [H-.101,H-.90,H-.502]:g.pipe((x,0,ht),(k*L/2,0,ht-.029),.0037,netTwill,7)
   g(x,0,.0,.19,.19,1.887,netGreen)
   for q in range(4):g(k*4.496,0,H+q*.198,.017,.019,.107,ringRed)
   g(k*4.496,0,H-.111,.012,.017,.874,white)
def outdoorBasket(g):
 # Anchor and braced single stem, clear board and twelve-strand net, see sport-08.
 g(0,0,0,.533,.531,.054,netGreen)
 for x in (-.178,.178):
  for y in (-.178,.178):
   tube(*g.xy(x,y),.048,.032,.044,zinc,6)
 g(0,0,.041,.233,.212,3.863,netGreen)
 g(0,0,3.884,.258,.235,.055,zinc)
 for k in (-1,1):
  g.pipe((k*.078,.047,3.809),(k*.759,-2.306,3.036),.032,netGreen,12)
  g.pipe((k*.078,-.093,3.811),(k*.791,-2.293,3.911),.023,netGreen,12)
  g.pipe((k*.073,-1.152,3.087),(k*.583,-2.283,3.722),.027,netGreen,12)
  if k>0:g(0,-1.137,3.05,.169,2.307,.132,netGreen)
  g(k*.896,-2.32,2.902,.041,.067,1.066,netGreen)
  g(k*.306,-2.362,3.031,.046,.008,.458,white)
 g.sheet(0,-2.324,2.912,1.796,1.043,opalGlass)
 for z in (2.897,3.925):g(0,-2.324,z,1.843,.068,.043,netGreen)
 for z in (3.039,3.444):g(0,-2.362,z,.653,.01,.045,white)
 g(0,-2.397,2.969,.206,.147,.189,ringRed)
 g(0,-2.464,3.018,.137,.187,.052,ringRed)
 wire_ring(g,0,-2.718,3.05,.231,.0098,ringRed,64,10)
 for i in range(12):
  a=tau*i/12
  for k in (-1,1):
   vs=[]
   for j,r in enumerate([.226,.214,.199,.175,.155,.145,.14,.149]):
    t=a+k*j*pi/12
    vs.append((r*cos(t),-2.718+r*sin(t),3.045-j*.061))
   path3(g,vs,.0031,netTwill,7)
  g.pipe((cos(a)*.222,-2.718+sin(a)*.222,3.025),(cos(a)*.232,-2.718+sin(a)*.232,3.048),.0047,ringRed,8)
 wire_ring(g,0,-2.718,2.616,.15,.0028,netTwill,48,7)
def outdoorFields():
 global courtBase
 old=bpy.data.objects['标准跑道 · 足球场与球场群']
 groups={'tennis':[],'volleyball':[],'basketball':[]}
 for q in old.data.polygons:
  x,y,z=q.center
  if y<215 or q.normal.z<.999 or abs(z-.093)>.0005 or q.area<130:continue
  mat=old.data.materials[q.material_index].name
  if not '体育场地' in mat:continue
  groups['tennis'if y<255 else 'basketball'if y<363 else 'volleyball'].append((x,y))
 assert [len(groups[k])for k in ('tennis','volleyball','basketball')]==[6,8,18],groups
 report['replaced']['过界塑胶面、旧球场线、实心网片和简易篮架']=filter_parts(old,lambda x,y,z,w,d,h:y<211)
 old.name='标准跑道 · 足球场'
 region(-399.82,-290.38,219.79,388.56)
 baseBack=courtBase;courtBase=.0951
 nets=[prefab('室外 · 网球网' if q else '室外 · 排球网',outdoorNet,q)for q in (True,False)]
 backboard=prefab('室外 · 玻璃篮板及实织篮网',outdoorBasket)
 tilezone(-399.817,-290.373,219.784,255.601,.094,.088,courtLime)
 tilezone(-399.817,-290.373,255.601,388.521,.094,.088,courtBerry)
 for x,y in groups['basketball']:
  f=Face(x,y)
  f(0,0,.094,15.037,28.038,.00062,courtCool)
  for k in (-1,1):f(0,k*11.1,.0946,4.895,5.801,.00041,courtBerry)
  basketMarks(f)
  for a in (0,pi):
   g=f.off(0,0,a)
   place('室外球场 · 固定立柱篮架',backboard,g.off(0,15.143),.094)
 for x,y in groups['volleyball']:
  f=Face(x,y)
  f(0,0,.094,9.017,18.026,.00065,courtCool)
  edgeRect(f,9.,18.)
  marks(f,0,0,9.,.05)
  for k in (-1,1):
   marks(f,0,k*3,9.,.05)
   for sg in (-1,1):
    for j in range(4):marks(f,sg*(4.751+j*.338),k*3,.156,.05)
    marks(f,sg*4.501,k*9.272,.05,.15)
  place('室外球场 · 排球架与绳网',nets[1],f,.094)
 flush('室外球场 · 篮球、排球界线与拼装地面')
 for x,y in groups['tennis']:
  f=Face(x,y)
  f(0,0,.094,10.979,23.798,.00078,courtIndigo)
  edgeRect(f,10.97,23.77)
  for k in (-1,1):
   marks(f,0,k*6.4,8.23,.05)
   marks(f,k*4.115,0,.05,23.77)
   marks(f,0,k*11.83,.054,.102)
  marks(f,0,0,.05,12.8)
  place('室外球场 · 网球场柱、中心带与几何细绳',nets[0],f,.094)
 flush('室外球场 · 蓝绿网球场与单、双打边线')
 # Screens correspond to the dark low rebound walls between green wire gates in the reference.
 for x0,x1 in [(-396.6,-374.049),(-368.21,-348.835),(-340.77,-320.189),(-312.275,-293.35)]:
  x=(x0+x1)/2;w=x1-x0
  g=Face(x,255.154)
  g(0,0,.094,w,.186,3.884,courtJade)
  g(0,0,3.944,w+.119,.279,.093,netGreen)
  g(0,-.097,.976,w,.015,.04,netTwill)
  for i in range(7):g((i/6-.5)*(w-.14),.142,.094,.105,.126,3.826,netGreen)
 flush('室外球场 · 网前练习墙与护边',.006)
 courtBase=baseBack
 report['outdoor_courts']={k:len(v)for k,v in groups.items()}
outdoorFields()
# The old outer line protruded into the north and south carriageways. Re-station the fence
# from each surveyed path centre so repeated gate widths do not accumulate a longitudinal drift.
replace('越过支路的旧白网',lambda o:o.name.startswith('田径场围网 · 双扇门、钢柱、焊接网片'))
col('59  田径场  |  两米白色焊网与出入口')
courtPowder=findmat('田径场 · 白色粉末涂装')
courtWire=findmat('包塑网丝 · 暖白')
courtHinge=findmat('网扣及门轴 · 镀锌钢')
def whitePanel(f,w,leaf):
 # Left edge of the panel is local zero. Both side and top bars follow the clear span.
 for z in (.076,1.894):f(w/2,0,z,w,.044,.044,courtPowder)
 for x in (.018,w-.018):f(x,0,.076,.036,.046,1.861,courtPowder)
 for z in ((.198,.81,1.681)if leaf else (.198,1.681)):
  f(w/2,.002,z,w,.031,.025,courtPowder)
 if leaf:
  f.pipe((.03,.008,.118),(w-.03,.008,1.894),.016,courtPowder,9)
  f(w-.101,-.052,.831,.064,.069,.194,courtHinge)
  f(w-.154,-.101,.941,.164,.031,.029,iron)
  for z in (.28,1.58):f(.005,0,z,.141,.079,.099,courtHinge)
 # Paired orthogonal welded wire mesh. Square-pixel visibility comes from actual projected width.
 n=max(1,round(w/.058))
 for j in range(1,n):f.pipe((w*j/n,0,.099),(w*j/n,0,1.91),.00215,courtWire,6)
 for j in range(1,18):f.pipe((.019,.0042,.095+j*.1),(w-.019,.0042,.095+j*.1),.00215,courtWire,6)
def whitePost(f):
 f(0,0,0,.19,.18,.089,cement)
 f(0,0,.087,.126,.127,.016,courtHinge)
 f(0,0,.101,.071,.071,1.861,courtPowder)
 f(0,0,1.955,.086,.083,.045,courtPowder)
 for z in (.206,1.,1.869):f(0,0,z,.082,.092,.032,courtHinge)
 for k in (-1,1):
  for j in (-1,1):tube(*f.xy(k*.05,j*.05),.097,.009,.019,satin,6)
def whiteLoop():
 z=.0775
 polyline=[(-407.78,-50.961),(-294.34,-50.961),(-294.34,136.552),(-407.78,136.552),(-407.78,93.03),(-413.33,93.03),(-413.33,-7.03),(-407.78,-7.03)]
 doors={0:[-365.221,-310.771],1:[-44.331,28.277,107.151],2:[-397.274,-297.452],3:[114.65],5:[42.95],7:[-17.65]}
 foot=prefab('田径场焊网柱帽与底脚',whitePost)
 samples={};bays=0;points=[];metres=0.
 def panel(d,leaf):
  k=(round(d,4),leaf)
  if k not in samples:samples[k]=prefab('田径场焊网模数 %d'%len(samples),whitePanel,d,leaf)
  return samples[k]
 for j,(p,q) in enumerate(zip(polyline,polyline[1:]+polyline[:1])):
  L=dist(p,q);metres+=L;f=Face(*p,atan2(q[1]-p[1],q[0]-p[0]))
  axis=0 if abs(p[0]-q[0])>.1 else 1
  gates=sorted([abs(pos-p[axis]) for pos in doors.get(j,[])])
  u=0
  for center in gates+[None]:
   half=1.395
   t=L if center is None else center-half
   count=max(1,ceil((t-u)/2.869));width=(t-u)/count
   for i in range(count):
    x=u+i*width
    place('田径场围网 · 镀锌立柱',foot,f.off(x),z)
    place('田径场围网 · 双向钢丝',panel(width-.098,False),f.off(x+.049),z)
    bays+=1
   if center is None:break
   place('田径场围网 · 门柱',foot,f.off(t),z)
   h=f.off(center)
   for k in (-1,1):
    place('田径场围网 · 内开门扇',panel(half-.068,True),h.off(k*(half-.081),.022,pi*.5+k*.079),z)
   # A short, cast threshold goes from the walk to the existing apron, with the doors open inwards.
   h(0,.572,.018,2.799,1.173,.0596,tread)
   if j==5:h(0,-.585,.027,2.807,1.171,.0611,tread)
   solid_xy([h.at(dx,dy,dz)for dx,dy,dz in [(-1.398,1.158,.0455),(1.398,1.158,.0455),(1.398,2.022,.0011),(-1.398,2.022,.0011)]],.032,tread)
   for k in (-1,1):
    h(k*1.209,.413,.075,.039,.671,.009,dkgran)
    h(k*1.197,.408,.083,.093,.138,.11,courtHinge)
   points.append([*h.xy(0,0),h.a,'track'])
   u=center+half;bays+=1
 flush('田径场围网 · 门槛、斜面及门挡')
 s['track_mesh_height_m']=2.;s['track_mesh_length_m']=metres;s['track_mesh_bays']=bays
 s['track_mesh_note']='白色和两米高依据现场使用者描述。围网退到两条支路人行道以内，步道对准开启的网门。门位、颜色细差、网目、柱距属推定。'
 for i in (10,25):points.append([-399.8+(i+.5)*109.4/36,219.8,0.,'tennisS'])
 for i in (4,15,28,44,52):points.append([-290.4,219.8+(i+.5)*168.7/56,pi/2,'sportE'])
 for i in (11,25):points.append([-290.4-(i+.5)*109.4/36,388.5,pi,'sportN'])
 for i in (11,29,46):points.append([-399.8,388.5-(i+.5)*168.7/56,-pi/2,'sportW'])
 report['field_gates']=points
 report['track_wire']={'length_m':round(metres,2),'posts':bays,'height':2.0,'outline':polyline}
whiteLoop()
# Four-panel lamps visible in the sports photographs. The old single-headed poles
# had an air gap above the new sports surface and touched the basketball sidelines.
replace('室外球场旧悬空立柱',lambda o:o.name=='场边灯具')
def sportsLight(f):
 head=shade('室外球场 · 泛光灯玻璃',(.452,.477,.419),.144,.46)
 # Mounting base is local z=0. Rotate each group toward the play area.
 f(0,0,0,.396,.391,.079,dkgran)
 f(0,0,.073,.352,.352,.025,zinc)
 for k in (-1,1):
  for j in (-1,1):tube(*f.xy(k*.135,j*.135),.092,.021,.043,satin,6)
 tube(*f.xy(0,0),.089,.133,1.018,netGreen,16,.112)
 tube(*f.xy(0,0),1.103,.112,10.208,netGreen,16,.058)
 for t in (1.103,6.678,9.531,11.217):tube(*f.xy(0,0),t,.115 if t<3 else .094,.047,zinc,16)
 f(0,-.097,.388,.186,.035,.41,iron)
 for i in (0,1):
  z=10.782-i*.662
  f(0,0,z-.13,1.639,.103,.091,netGreen)
  for k in (-1,1):
   g=f.off(.411*k,0)
   for q in (-1,1):
    g(q*.31,-.136,z-.103,.051,.346,.053,iron)
    g(q*.31,-.279,z-.103,.031,.051,.312,iron)
   def at(u,v,s):return g.at(u,-.27+v*.872-.488*s,z+.142+v*.488+.872*s)
   def casing(w,y0,y1,h,mt):
    B.add([at(u,v,q)for q in [-h/2,h/2]for u,v in [(-w/2,y0),(w/2,y0),(w/2,y1),(-w/2,y1)]],cube,mt)
   casing(.612,-.048,.092,.447,iron)
   casing(.543,-.061,-.047,.387,head)
   for j in range(5):
    g.pipe((-.216+j*.105,.01,z+.048),(-.216+j*.105,-.194,z+.374),.019,zinc,9)
def courtTowers():
 pref=prefab('运动区 · 四联泛光灯',sportsLight)
 for x,ang in [(-398.912,pi/2),(-291.271,-pi/2)]:
  for y in [231.,265.62,302.757,337.853,372.848]:
   place('室外球场 · 四灯灯杆',pref,Face(x,y,ang),.094)
 for x in (-366.906,-324.807):
  for y in (225.3,249.366):place('室外网球场 · 双向场边泛光灯',pref,Face(x,y,0 if y>237 else pi),.094,(.849,.849,.874))
courtTowers()
