"""The near landscape in the limits of the supplied aerial. Beyond these streets the city is schematic."""
col('64  校界  |  转角、林带、浅辙和西南空地')
def edgeField(tag,start,end,ridges):
 m=make('校界草地 · '+tag,start,.899);t=m.node_tree;L=t.links.new;bs=t.nodes['Principled BSDF']
 geo=node(t,'NewGeometry',-1481,404);pos=geo.outputs['Position']
 def pat(x,y,sc,detail):
  r=node(t,'TexNoise',x,y);L(pos,r.inputs['Vector']);r.inputs['Scale'].default_value=sc
  r.inputs['Detail'].default_value=detail;r.inputs['Roughness'].default_value=.693
  return r.outputs[0]
 def mix(x,y,f,p,q,kind='MIX'):
  mx=node(t,'MixRGB',x,y);mx.blend_type=kind
  for i,v in enumerate([f,p,q]):
   if isinstance(v,(int,float,tuple)):mx.inputs[i].default_value=v
   else:L(v,mx.inputs[i])
  return mx.outputs[0]
 g=pat(-1203,446,.044,4.81);u=pat(-1203,31,2.812,5.11);fine=pat(-1203,-387,48.12,3.18)
 ramp=node(t,'ValToRGB',-888,452)
 ramp.color_ramp.elements[0].position=.292;ramp.color_ramp.elements[1].position=.723
 ramp.color_ramp.elements[0].color=rgba(start);ramp.color_ramp.elements[1].color=rgba(end);L(g,ramp.inputs[0])
 sand=mix(-913,14,u,(.582,.552,.538,1.),(1.461,1.37,1.241,1.))
 col0=mix(-582,328,1.,ramp.outputs[0],sand,'MULTIPLY')
 normal=node(t,'Bump',-466,-374);normal.inputs['Distance'].default_value=.011;normal.inputs['Strength'].default_value=.578
 L(fine,normal.inputs['Height'])
 if ridges:
  wave=node(t,'TexWave',-844,-369);L(pos,wave.inputs[0]);wave.bands_direction='X'
  wave.inputs['Scale'].default_value=.258;wave.inputs['Distortion'].default_value=2.41
  wave.inputs['Detail'].default_value=2.94;wave.inputs['Detail Scale'].default_value=.181
  v=mix(-527,-14,wave.outputs[0],(.663,.633,.601,1.),(1.102,1.126,1.051,1.))
  col0=mix(-272,246,.564,col0,v,'MULTIPLY')
  micro=node(t,'Bump',-205,-374);micro.inputs['Distance'].default_value=.059;micro.inputs['Strength'].default_value=.822
  L(wave.outputs[0],micro.inputs['Height']);L(normal.outputs[0],micro.inputs['Normal']);normal=micro
 L(col0,bs.inputs['Base Color']);L(normal.outputs[0],bs.inputs['Normal'])
 return m
def periphery():
 params={'dry':('草茬',(.094,.058,.024),(.339,.264,.092),0),'east':('路边荒草',(.088,.107,.023),(.253,.235,.075),0),
         'loam':('翻土',(.071,.033,.012),(.299,.211,.082),0),'ridge':('浅垄',(.104,.075,.039),(.217,.174,.065),1),
         'earth':('踩实的土径',(.204,.132,.064),(.428,.338,.207),0)}
 arts=R7['margins']
 for k,h in arts['meshes'].items():
  mt=edgeField(*params[k])
  B.add([(x,y,.026 if k=='earth'else .022)for x,y in h['v']],h['f'],mt)
  o=flush('校界 · '+params[k][0]);o['footprint_m2']=h['area']
 for x,y,height,k in arts['trees']:plant(x,y,height,.009,.829,k)
 report['margins']={'trees':len(arts['trees']),'ground':{k:v['area']for k,v in arts['meshes'].items()}}
periphery()
def courtArrival():
 # facade1: paired bollards towards the right and closely grouped white granite spheres
 # to the left of an open run. Their height is inferred from the foreground.
 name='风雨操场 · 入口、白色球墩、雨篷与采光带'
 def take(x,y,z,w,d,h):
  if abs(y-428.)<.022 and abs(w-77)<.008 and abs(d-29)<.008:return False
  if abs(x+260)<.01 and abs(y-453)<.01 and abs(w-31)<.002:return False
  return not(-308.21<=x<-250.117 and 419.<y<421. and .59<z<.651 and 1.09<w<1.15 and 1.09<h<1.15)
 gone=filter_parts(name,take)
 bpy.data.objects[name].name='风雨操场 · 原有入口、雨篷与采光带'
 assert gone==21,('original white stones and rectangular slabs',gone)
 # Fine quartz aggregate, with an eased joint at the top of the rebated stone foot.
 mt=rdAsphalt('风雨操场 · 白麻球面花岗石',(.381,.364,.345),(.779,.737,.693),.422)
 def single(f):
  lathe(f,0,0,0.,[(.174,.0),(.18,.003),(.182,.01),(.181,.04),(.178,.047),(.171,.052),(.137,.053)],cap,64)
  prof=[(.129,.052),(.134,.058)]
  for j in range(42):
   a=-1.047+(pi*.4999+1.047)*j/41
   prof.append((.271*cos(a),.296+.271*sin(a)))
  lathe(f,0,0,0.,prof,mt,72)
 data=prefab('白麻花岗石球墩 · 旋制石座',single)
 for face in data.polygons:
  if len(face.vertices)==4:face.use_smooth=True
 positions=[-289.94,-287.802,-285.638,-284.86,-284.07,-283.3,-282.53,-279.269,-278.571,-277.871,
            -271.177,-269.163,-267.287,-266.627,-265.967,-265.314,-264.651,-259.724,-259.036,-256.887,-256.192]
 for x in positions:
  y=424.2-(x+294.1)*2.324/42.8
  place('风雨操场 · 花岗石球墩',data,Face(x,y),.091)
 report['gym']['bollards']={'positions':len(positions),'diameter_estimated_m':.542,'source':'校区风采 · 风雨操场，前景石墩分组观测，数量估算'}
courtArrival()
col('65  校界  |  沈营大街、白塔一街及南北道路')
def publicWays():
 urban=R7['outside'];streetTarmac=rdAsphalt('街面 · 浅灰粗集料沥青',(.082,.081,.078),(.216,.217,.208),.769,asphalt)
 mats={
  'asphalt':(streetTarmac,.0997,'城市车行面'),
  'walk':(rdTrim,.127,'外侧步道'),
  'kerbs':(rdKerb[3],.177,'街道转角侧石'),
  'band':(rdWhite,.1043,'路口斑马线'),
  'spine':(rdYellow,.1036,'街心分道线'),
  'dashes':(rdWhite,.1039,'外侧车道线'),
  'island':(green,.135,'创新路中央分隔带')}
 for k,part in urban['parts'].items():
  mt,z,nm=mats[k];top=[]
  for x,y in part['v']:
   zs=z
   if k=='walk' and -464.<x<-450. and -188.<y<-156.:
    # Match the ramp and the boarding strip without changing the crown farther along the street.
    a0=min(1.,max(0.,(abs(y+165.71)-4.875)/3.341))
    b0=min(1.,max(0.,(abs(y+178.864)-5.554)/2.736))
    zs=min(.069+.058*a0,.087+.04*b0)
   top.append((x,y,zs))
  faces=list(part['f']);N=len(top)
  if k in ('asphalt','walk','kerbs','island'):
   edges=set()
   for a,b,c in faces:
    for p,q in [(a,b),(b,c),(c,a)]:
     if (q,p) in edges:edges.remove((q,p))
     else:edges.add((p,q))
   top.extend((x,y,.082 if k=='kerbs'else -.172)for x,y in part['v'])
   faces.extend((u,u+N,v+N,v) for u,v in edges)
  B.add(top,faces,mt)
  ob=flush('沿街 · '+nm);ob['outside_part']=k;ob['top_faces']=len(part['f'])
 # The west apron is 52 mm above the crown. Include a slope between the two actual planes.
 rdSlope(-457.261,-454.329,185.148,222.932,.1002,.152,streetTarmac)
 for y in (185.217,222.871):
  rdSlope(-457.119,-454.331,y-.053,y+.053,.1067,.156,rdWhite)
 flush('沈营大街 · 西门缓坡')
 for x,y,a in urban['lamps']:
  place('市政照明 · 弯臂双头路灯',rdLightSet[1],Face(x,y,a),.128,(1.098,1.098,1.196))
 report['city_roads']={'lamps':len(urban['lamps']),'junction_crossings':len(urban['crossings']),
   'boundary':'校园外四条街道依航片定位，车道端头、标线间隔和灯杆位置推断'}
publicWays()

def clear_city_pavement():
 # Test retained v6 trees as well as new vegetation, including the distant side of each street.
 from mathutils.bvhtree import BVHTree
 obs=R7['outside']['parts']
 field=[]
 for k in ('asphalt','walk'):
  m=obs[k]
  field.append(BVHTree.FromPolygons([(x,y,0.)for x,y in m['v']],m['f'],all_triangles=True))
 def obstruction(x,y):
  if abs(x)<395. and -504.<y<485.:return False
  if not(-698<x<707 and -688<y<690):return False
  return any(a.find_nearest((x,y,0.),.207)[0]is not None for a in field)
 retired=[o for o in forest.objects if obstruction(o.location.x,o.location.y)]
 if retired:bpy.data.batch_remove(ids=retired)
 before=len(plantings)
 plantings[:]=[t for t in plantings if not obstruction(t[0],t[1])]
 report['city_roads']['removed']=len(retired)+before-len(plantings)
 print('CLEAR OUTSIDE',report['city_roads']['removed'],flush=True)
