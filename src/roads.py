"""Rebuild the internal network and remove the superseded pavement solids, retaining public streets."""
import gzip
R7=json.loads(gzip.decompress((root/'info'/'roads7.json.gz').read_bytes()))
rdPlantsAtStart=len(plantings)
report['routes']={k:R7[k]for k in ('version','datum','summary','paint_stats','connected','surface_m2','geocheck','plant_change')}
report['routes']['length_km']=R7['road_bounds']['centerline_km']
report['routes']['parking']={k:len(v)for k,v in R7['parking'].items()}
def rdLegacy(o):
 return o.name.startswith(('校内路网 · ','中轴 · 雨篦和检修井盖','西门车道衔接','场地 · 教学楼和活动中心沿街林带'))
replace('旧面层、单色路缘、错位涂料与旧雨篦',rdLegacy)
replace('旧停车模型、道路市政底图及西北接段',lambda o:o.name.startswith(('路网、停车场与路缘','创新路 · 西北接段')))
def rdLegacyPad(x,y,z,w,d,h):
 # Original rectangles extended through the two axis lawns. Keep the detailed southern plaza itself.
 if abs(x-34)<.01 and abs(y-350)<.01 and abs(w-89)<.04:return False
 if -40.<x<108. and -22.95<y<73.88 and z<.245 and w<121. and d<110. and h<.12:return False
 if y>381 and y<537 and -4.<x<58 and h<.024 and w>12:return False
 if x>349 and x<417 and 185<y<227 and w>15 and z<.085:return False
 if 9<x<52.61 and (abs(y+245)<3.04 or abs(y+95)<3.041) and w<40:return False
 return True
report['replaced']['北端旧矩形场地及简化木桥']=filter_parts('场地 · 草坪、步道、水系',rdLegacyPad)
report['replaced']['原北广场折线']=filter_parts('场地 · 六院步道、林带、扇形草地与生活区环',lambda x,y,z,w,d,h: not (-70<x<128 and 391<y<436))
run('yard_cut')
# Remove obsolete rectilinear turf mats that cut across the new route, preserving the beds around the library.
def rdBeds():
 o=bpy.data.objects['街景花床 · 草叶和花岗岩边石'];me=o.data
 v=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);x,y,z=v.reshape((-1,3)).T
 parts=[(122.,438.,178.,272.),(-213.,-94.,55.,88.),(-214.,-193.,87.,128.),(-209.,-69.,10.,43.),(-185.,-102.,211.,230.),(-125.,-101.,306.,341.),
        (85.,174.,-77.,-64.),(194.,231.,-171.,-97.),(-292.71,-145.,-158.,-81.),(-254.,-147.,403.,418.),
        (172.,270.,30.,48.),(212.,318.,129.,177.),(119.,207.,354.,377.),(373.,389.,396.,459.)]
 cut=np.zeros(len(x),dtype=bool)
 for a,b,c,d in parts:cut|=(x>a)&(x<b)&(y>c)&(y<d)
 edges=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',edges)
 a,b=edges.reshape((-1,2)).T
 for _ in range(5):
  wrong=cut[a]^cut[b]
  if not np.any(wrong):break
  cut[a[wrong]]=True;cut[b[wrong]]=True
 m=bmesh.new();m.from_mesh(me);m.verts.ensure_lookup_table()
 pool=[m.verts[i]for i in np.flatnonzero(cut)]
 bmesh.ops.delete(m,geom=pool,context='VERTS');m.to_mesh(me);me.update();m.free()
 return int(cut.sum())
report['replaced']['旧矩形绿化带顶点']=rdBeds()
def rdLegacyLamp(x,y,z,w,d,h):
 # The city street poles were duplicated for each side of a separate plaza loop.
 if y< -545 or x>=441.71 or x<=-440.19:return False
 if z>1.04 or .353<h<.498 and (max(w,d)<.453 or abs(z-.31)<.005):return False
 if 115.<x<410 and 180<y<223:return False
 if -15<y<-9 and 20<x<55:return False
 return True
report['replaced']['校园旧悬臂灯及横过新步道的座椅']=filter_parts('路灯、长椅与挡车柱',rdLegacyLamp)
col('50  校内路网  |  行车道、实铺路缘、标线与人行道')
def rdAsphalt(name,a,b,rough,base=None):
 # The dry mixed aggregate is visible across three scales. Noise is evaluated in world metres.
 m=base.copy()if base else make(name,a,rough)
 m.name=name;m.diffuse_color=rgba(tuple((p+q)*.5 for p,q in zip(a,b)))
 nt=m.node_tree;L=nt.links.new;bs=nt.nodes.get('Principled BSDF')
 old=bs.inputs['Base Color'].links[0].from_socket if bs.inputs['Base Color'].links else None
 oldN=bs.inputs['Normal'].links[0].from_socket if bs.inputs['Normal'].links else None
 bs.inputs['Roughness'].default_value=rough
 def noise(k,sc,detail):
  n=node(nt,'TexNoise',-1090,k)
  L(ref,n.inputs['Vector']);n.inputs['Scale'].default_value=sc
  n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.661
  return n.outputs[0]
 def mix(y,blend,f,p,q):
  t=node(nt,'MixRGB',-632,y);t.blend_type=blend
  for j,tap in enumerate((f,p,q)):
   if isinstance(tap,(float,tuple)):t.inputs[j].default_value=tap
   else:L(tap,t.inputs[j])
  return t.outputs[0]
 ref=node(nt,'NewGeometry',-1610,-1100).outputs['Position']
 macro=noise(-723,.152,5.0);sand=noise(-1127,57.27,3.71);dust=noise(-1522,226.2,1.85)
 t0=mix(-728,'MIX',macro,rgba(a),rgba(b))
 t1=mix(-1168,'MIX',sand,(.224,.201,.185,1.),(1.772,1.754,1.765,1.))
 t2=mix(-1451,'MULTIPLY',.84,t0,t1)
 if old:t2=mix(-1798,'MIX',.621,old,t2)
 L(t2,bs.inputs['Base Color'])
 for n,h,q in [(sand,.0031,.459),(dust,.00107,.373)]:
  g=node(nt,'Bump',-355,-476-h*90310);L(n,g.inputs['Height'])
  g.inputs['Distance'].default_value=h;g.inputs['Strength'].default_value=q
  if oldN:L(oldN,g.inputs['Normal'])
  oldN=g.outputs['Normal']
 L(oldN,bs.inputs['Normal'])
 return m
rdBlack=rdAsphalt('校内 · 粗集料干燥沥青',(.054,.056,.057),(.205,.205,.188),.753,asphalt)
rdPark=rdAsphalt('车位 · 细粒沥青和石粉',(.068,.067,.064),(.191,.18,.162),.787,asphalt)
rdDust=rdAsphalt('服务中心东 · 浅灰砾面',(.149,.134,.109),(.397,.352,.279),.816)
rdGrey=rdAsphalt('北广场 · 深色透水面层',(.103,.105,.106),(.211,.195,.177),.713)
rdWhite=rdAsphalt('路面 · 白色热熔玻璃微珠',(.408,.397,.363),(.671,.651,.602),.636)
rdSpeed=rdAsphalt('路面 · 减速带浅骨料',(.396,.376,.328),(.74,.719,.641),.621)
rdYellow=rdAsphalt('路面 · 铬黄热熔边线',(.376,.185,.023),(.752,.546,.134),.591)
rdBox=rdAsphalt('路面 · 出入口黄色禁停线',(.593,.318,.061),(.919,.602,.172),.6)
rdParking=rdAsphalt('车位 · 磨损白线',(.288,.279,.256),(.519,.512,.486),.727)
rdKerb=[shade('路缘 · 火烧花岗岩 %02d'%i,tuple(c*f for c in (.409,.391,.356)),.701,.012,.473,.026,.0017) for i,f in enumerate((1.,.941,.877,1.074,.973,1.1))]
rdAsher=rdAsphalt('路缘 · 低位排水石',(.136,.129,.109),(.268,.257,.242),.771)
rdJoint=shade('路缘石灰缝',(.129,.121,.104),.786,noise=.427,scale=.042)
def rdTile(n,c,w,h,g=.004,r=.171,offset=.5):
 return modular('步道 · '+n,c,tuple(.468*p for p in c),w,h,g,offset,r,False,rough=.722,relief=.0019)
rdMain=rdTile('细点米灰花岗岩',(.391,.369,.336),.916,.458,.0049,.094)
rdRed=rdTile('透水红陶',(.314,.112,.071),.292,.146,.0032,.247)
rdPink=rdTile('绛灰互锁砖',(.253,.143,.104),.219,.109,.0025,.312)
rdSand=rdAsphalt('园路 · 素土颗粒',(.181,.119,.079),(.461,.335,.18),.915)
rdWalk=rdTile('芝麻灰',(.305,.282,.261),.497,.248,.004,.122)
rdTop=rdTile('广场大板',(.494,.461,.424),.953,.962,.0047,.092,0)
rdClass=rdTile('教室外花岗岩',(.429,.405,.361),.946,.624,.004,.11)
rdTheatre=rdTile('学生活动中心浅石',(.439,.399,.346),.817,.402,.003,.109)
rdTrim=rdTile('路侧边带',(.217,.202,.178),.444,.222,.003,.157,0)
rdOchre=rdTile('沿岸透水砖',(.29,.176,.129),.214,.106,.003,.212)
rdMap={'road':(rdBlack,.105,'主路'),'park':(rdPark,.105,'停车区'),'gravel':(rdDust,.105,'砾石车场'),
 'cross':(rdWhite,.1095,'过街斑马线'),'white':(rdWhite,.1091,'停车线与箭头'),'yellow':(rdYellow,.1085,'黄色车道线'),
 'box':(rdBox,.1095,'黄色禁停框'),'reduce':(rdSpeed,.115,'震荡标线'),'parkline':(rdParking,.1087,'车位白线')}
rdHard=rdAsphalt('田径场北 · 冰场旱季粒面',(.257,.219,.184),(.518,.471,.388),.851)
rdCourtPlaza=rdTile('风雨操场 · 喷砂灰麻石广场',(.287,.278,.246),1.194,.597,.004,.109,0.)
rdCourtLine=rdTile('风雨操场 · 米色花岗石过门带',(.501,.474,.424),.794,.397,.003,.071,0.)
rdWalkMat={'gym':(rdCourtPlaza,'风雨操场灰麻外场'),'gymedge':(rdCourtLine,'风雨操场浅色铺石带'),'court':(rdHard,'浅色开敞场地'),'sill':(rdKerb[5],'旱地收边'),'access':(rdWalk,'横道接坡'),'student':(rdTheatre,'学生中心前院'),'teaching':(rdClass,'教学楼步道'),
 'dorm':(rdWalk,'宿舍架空层通道'),'landing':(rdMain,'石桥衔接'),'sidebrick':(rdRed,'红色人行道'),'north':(rdTop,'北端双翼广场'),
 'retaining':(rdMain,'草坡围边'),'stone':(rdMain,'院馆入口与穿行线'),'grey':(rdMain,'东西步行轴'),'red':(rdRed,'东西步行轴红边'),
 'inlay':(rdTrim,'石材拼带'),'border':(rdTrim,'镶边'),'sand':(rdSand,'草坪穿行路'),'side':(rdWalk,'灰麻步道'),
 'brick':(rdPink,'透水步道'),'gate':(green,'东门绿岛'),'mill':(rdGrey,'次入口与通道'),'river':(rdOchre,'溪畔与湖边'),'riveredge':(rdTrim,'水边灰石收口'),'bay':(rdMain,'溪尾弧形石铺地'),'axis':(rdMain,'南门弧形步道'),'edge':(rdTrim,'南门镶带'),'shelf':(rdMain,'临水半圆形小广场')}
def rdLayer(k,h):
 walk=k.startswith('walk_')
 if walk:m,tag=rdWalkMat[k[5:]];z=h['z']
 else:
  m,t,tag=rdMap[k];z=h.get('z',[t]*len(h['v']))
 vs=[(x,y,a)for (x,y),a in zip(h['v'],z)]
 fs=list(h['f'])
 # Welded open subgrade. Only real boundary edges receive a vertical return.
 ed=set()
 for a,b,c in fs:
  for u,v in [(a,b),(b,c),(c,a)]:
   if (v,u) in ed:ed.remove((v,u))
   else:ed.add((u,v))
 down=len(vs)
 floorZ=.017 if walk or k in ('road','park','gravel') else .1047
 vs.extend([(x,y,floorZ)for x,y in h['v']])
 fs.extend((u,u+down,v+down,v)for u,v in ed)
 B.add(vs,fs,m)
 ob=flush('地面复核 · '+tag)
 ob['network_part']=k;ob['area_m2']=h['area'];ob['top_faces']=len(h['f'])
for rdK,rdH in R7['meshes'].items():rdLayer(rdK,rdH)

def rdCurb():
 i=0
 for chain0 in R7['kerbs']:
  for a,b in zip(chain0,chain0[1:]+chain0[:1]):
   if not a[5]:continue
   dx=b[0]-a[0];dy=b[1]-a[1];L=hypot(dx,dy)
   if L<.004:continue
   gap=min(.00312/L,.11)
   def profile(p,q,tt):
    x,y,n,m,k=[p[j]*(1-tt)+q[j]*tt for j in range(5)]
    V=lambda u,z:(x+n*u,y+m*u,z)
    # 120 mm batter with two small bevels. The dropped noses are 4 mm above the tarmac.
    row=[V(0.,.049),V(.256,.049),V(.256,.109+.091*k),V(.246,.109+.098*k),V(.118,.109+.098*k),
         V(.099,.109+.088*k),V(.008,.109+.009*k),V(.0,.107+.004*k)]
    gutter=[V(-.263,.066),V(-.002,.066),V(-.002,.107+.002*k),V(-.262,.106)]
    return row,gutter
   r0,g0=profile(a,b,gap);r1,g1=profile(b,a,gap)
   def stripSection(row1,row2,mt):
    n=len(row1)
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]
    fs.extend((j,n+j,n+(j+1)%n,(j+1)%n)for j in range(n))
    B.add(row1+row2,fs,mt)
   stripSection(r0,r1,pick(rdKerb))
   stripSection(g0,g1,rdAsher)
   i+=1
   if i%3200==0:flush('道路节点 · 路缘分块、转角及接坡')
 flush('道路节点 · 路缘分块、转角及接坡')
 report['routes']['curb_count']=i
rdCurb()
rdBed=R7['apron_bedding']
B.add([(x,y,.1046)for x,y in rdBed['v']],rdBed['f'],rdJoint)
flush('道路节点 · 路缘分块 · 人行坡道与沥青之间的嵌缝砂浆')
report['routes']['joint_m2']=rdBed['area']
# Ease the old western raised portal paving back to asphalt. Road crown and rain channel meet at the same level.
def rdSlope(l,r,b,t,h0,h1,mat):
 pts=rect((l+r)*.5,(b+t)*.5,r-l,t-b)
 B.add([(x,y,.047)for x,y in pts]+[(x,y,h0 if x<r-.002 else h1)for x,y in pts],cube,mat)
run('west_paving')
rdSlope(-391.311,-386.27,199.264,208.818,.1813,.1052,rdBlack)
for rdQ in [-1,1]:
 y0=204.04+rdQ*4.565
 rdSlope(-391.311,-386.27,y0-.056,y0+.056,.1856,.1095,rdWhite)
 rdSlope(-391.961,-386.37,min(204.04+rdQ*4.777,204.04+rdQ*15.926),max(204.04+rdQ*4.777,204.04+rdQ*15.926),.167,.158,rdWalk)
 path([(-406.461,204.04+rdQ*4.843),(-391.6,204.04+rdQ*4.843)],.147,.111,.041,gran)
# Two short sets of crossing bars on the raised apron. The photograph is not clear enough
# to assign a precise bar width. Do not carry the road shoulder through the raised forecourt.
for i in range(10):
 box(-397.018,204.038+(i-4.5)*.915,.18,4.62,.464,.0058,rdWhite)
report['routes']['gateway_bars']=10
flush('道路节点 · 西门接坡和石边')
col('51  校园道路  |  铸件、灯具与停车设施')
rdCast=shade('雨水设施 · 旧铸铁',(.064,.061,.053),.528,.617,.467,.031,.0014)
rdRust=shade('雨水设施 · 氧化膜',(.137,.056,.021),.745,.153,.471,.043,.0012)
rdZinc=shade('校园灯杆 · 氟碳银灰漆',(.444,.45,.44),.394,.546,.109,.093,.00013)
rdLamp=shade('灯具 · 乳白聚碳酸酯',(.61,.619,.568),.261,.02)
rdInstWhite=shade('行道树 · 石灰涂层',(.483,.481,.422),.853,noise=.54,scale=.058,bump=.00194)
def rdDrainUnit(f):
 # Dark slots, rolled casting edges, recessed washers on both seats.
 soft_rect(f,0,0,-.012,.714,.342,.0133,.012,.0015,black,4)
 for h in [-1,1]:
  soft_rect(f,h*.345,0,.0002,.0174,.337,.0086,.006,.0015,rdRust)
  soft_rect(f,0,h*.149,.0006,.676,.023,.0095,.006,.0016,rdCast)
  soft_rect(f,h*.339,0,.001,.005,.309,.008,.002,.0008,rdCast)
  for u in [-.272,.272]:
   tube(u,h*.15,.010,.0103,.0013,black,24)
   tube(u,h*.15,.0111,.0088,.0013,rdRust,24)
   tube(u,h*.15,.0121,.0071,.0024,zinc,6,.0066)
   tube(u,h*.15,.0144,.0031,.0002,black,6)
 for i in range(26):
  soft_rect(f,(i-12.5)*.0259,0,.0004,.0116,.286,.00955,.0035,.00195,rdCast,3)
 soft_rect(f,0,0,.0004,.689,.014,.00975,.0036,.0018,rdCast,3)
def rdCoverUnit(f):
 tube(0,0,-.023,.397,.028,rdRust,64)
 tube(0,0,.004,.381,.007,rdCast,64)
 tube(0,0,.0108,.343,.0019,black,72)
 tube(0,0,.012,.337,.0021,rdCast,72)
 for r,w in [(.365,.0033),(.315,.0032),(.204,.0035),(.103,.0031)]:
  path(arc(0,0,r,0,tau,64),.0141,w,.0021,zinc,.0004)
 for j in range(4):
  n=(16,22,27,34)[j]
  for i in range(n):
   a=tau*(i+.23*(j%2))/n;r=.136+.047*j
   box(r*cos(a),r*sin(a),.0139,.029,.012,.0023,rdCast,a+.411)
 for j in range(2):
  f((j-.5)*.501,0,.016,.033,.021,.001,black)
def rdStreetLamp(f,dual):
 # Local +X reaches over the kerb; a shorter arm serves the path on the reverse.
 tube(0,0,-.189,.241,.214,dkgran,12,.204)
 tube(0,0,.022,.202,.041,rdCast,24,.186)
 for i in range(4):
  a=(i+.5)*pi*.5
  tube(.154*cos(a),.154*sin(a),.059,.021,.024,satin,6)
 tube(0,0,.053,.139,.118,rdZinc,24,.116)
 tube(0,0,.171,.116,.613,rdZinc,24,.083)
 tube(0,0,.778,.084,5.483,rdZinc,24,.053)
 f(0,-.095,.181,.132,.019,.423,rdCast)
 f(0,-.108,.199,.118,.012,.38,rdZinc)
 for h in (.22,.557):tube(0,-.114,h,.007,.009,satin,7)
 def arm(sg,h,scale):
  t=[(0.,0.),(.0,.261),(.015,.465),(.052,.681),(.116,.832),(.204,.952),(.327,1.061),(.512,1.143),(.777,1.241),(1.081,1.341),(1.495,1.476),(1.799,1.574)]
  pts=[(u*sg*scale,0,h+v*scale)for u,v in t]
  for j,p in enumerate(pts[:-1]):f.pipe(p,pts[j+1],.053 if sg==1 else .046,rdZinc,16)
  cap=f.off(sg*2.107*scale,0)
  def housing(z,w,d,dep,m):
   rows=[]
   for dx,k in [(0.,.801),(.021,.997),(dep*.692,.968),(dep,.627)]:
    rows.append([cap.at(u*k,v*k,h+1.624*scale+z+dx+.258*u*sg) for u,v in ringbox(w,d,d*.493,7)])
   loft(rows,m)
  housing(-.03,.947*scale,.356*scale,.13,rdZinc)
  housing(-.082,.801*scale,.294*scale,.065,rdLamp)
  for i in range(7):
   u=(i-3)*.061*sg
   cap(u,0,h+1.623*scale+.263*u*sg+.091,.023,.191,.026,rdZinc)
 arm(1,6.247,1.)
 if dual:
  tube(0,0,4.477,.096,.184,rdZinc,24)
  arm(-1,4.513,.799)
rdSewer=prefab('市政雨水篦标准件',rdDrainUnit)
rdLid=prefab('检修井盖标准件',rdCoverUnit)
rdLightSet=[prefab('弯臂灯标准件',rdStreetLamp,q)for q in (0,1)]
for x,y,a in R7['grates']:place('道路 · 雨水篦',rdSewer,Face(x,y,a),.105)
for x,y,a in R7['covers']:place('道路 · 检修井盖',rdLid,Face(x,y,a),.105)
for x,y,a,h,t,z in R7['roadlamps']:place('道路 · 弯臂路灯',rdLightSet[t],Face(x,y,a),z,(1.,1.,h/7.924))
run('road_furniture')
run('seasonal')
run('east_yards')
run('sport_paths')
run('entrance_works')
run('lab_access')
run('skyline')
run('perimeter')
