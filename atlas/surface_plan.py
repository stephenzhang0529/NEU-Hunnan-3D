"""Export the actual paving contours and paint from the same metric meshes that drive Blender."""
from pathlib import Path
import math, numpy as np, shapely as sh,json,gzip
from shapely import Polygon,LineString,Point,box
root=Path(__file__).resolve().parents[1]
info=root/'info';out=root/'delivery'/'assets'
import sys
tag=sys.argv[1] if len(sys.argv)>1 else 'NEU-Hunnan-07R'
def get(key):return json.loads((info/(tag+'-'+key+'.json')).read_text())
def load(name):return json.loads(gzip.decompress((info/(name+'.json.gz')).read_bytes()))
r=load('roads7');site=load('site7');allshapes={}
def collect(meshes,prefix=''):
 for k,v in meshes.items():
  faces=sh.polygons(np.asarray(v['v'])[np.asarray(v['f'])])
  try:
   geom=sh.coverage_union_all(faces)
   if not geom.is_valid:raise ValueError
  except Exception:
   geom=sh.union_all(faces,grid_size=.0001)
  allshapes[prefix+k]=geom
def union(parts):
 return sh.union_all(list(parts),grid_size=.001)
def paths(geom,eps=.012):
 parts=[]
 def part(g):
  if g.is_empty:return
  if g.geom_type=='Polygon':
   for ring in [g.exterior,*g.interiors]:
    if len(ring.coords)<4:continue
    parts.append('M'+' '.join(('%.3f,%.3f'%(x,y))for x,y in list(ring.coords)[:-1])+'z')
  elif hasattr(g,'geoms'):
   for p in g.geoms:part(p)
 part(geom.simplify(eps,preserve_topology=True))
 return ''.join(parts)
def topology(walk,lines,cc,foot):
 # How far do real formed pathways extend beyond the sloped ends of the crossing?
 sh.prepare(walk)
 report=[];links=[]
 for (x,y,a,w),entry in zip(r['crossings'],cc):
  a=math.radians(a)
  def xy(t,u=0):return x+math.cos(a)*u-math.sin(a)*t,y+math.cos(a)*t+math.sin(a)*u
  ends=[]
  for side in [-1,1]:
   q=next(v for v in entry[2:]if v[0]==side and v[1]==0)
   start=math.dist(q[2:4],(x,y))
   ends.append(xy(side*(start+.66)))
   sample=[]
   for u in (-1.51,0,1.51):
    z=next(v for v in entry[2:]if v[0]==side and v[1]==u)
    start=math.dist(z[2:4],xy(0,u))
    seq=[]
    for step in np.arange(.11,12.03,.1):
     xx,yy=xy(side*(start+float(step)),u)
     if not sh.contains_xy(walk,xx,yy):break
     seq.append(step)
    sample.append(round(float(seq[-1]),1)if seq else 0.)
   report.append([entry[0]+1,side,round(q[2],2),round(q[3],2),sample])
  links.append(LineString(ends).buffer(1.54,cap_style=2))
 # This is surface continuity. It deliberately excludes unmapped doors and also stairs, bridges
 # and paving already part of a building. It is not an accessible-route graph.
 both=union([walk,*links])
 linkmap=sorted([t for t in sh.get_parts(both)if t.area>=.05],key=lambda q:-q.area)
 grouped=[set()for _ in linkmap]
 for j,q in enumerate(linkmap):
  for n,v in enumerate(links):
   if q.intersects(v):grouped[j].add(n+1)
 print('Coverage',[(round(a.area,1),sorted(v))for v,a in zip(grouped,linkmap)if v or a.area>2600])
 print('Short approaches',[(n,i,x,y,k)for n,i,x,y,k in report if max(k)<2.0])
 mask=walk.intersection(foot)
 results={'n':len(links),'ends':report,'zones':[dict(area=round(a.area,2),crossings=sorted(v))for v,a in zip(grouped,linkmap)if v], 'surface_intersections':round(mask.area,3)}
 (info/(tag+'-surface.json')).write_text(json.dumps(results,ensure_ascii=False,indent=1))
def main():
 ca=get('cameras')['414']
 assert ca['ortho']==1304 and ca['tilt']==-90 and ca['vertical_shift']==0
 collect(r['meshes']);collect(r['outside']['parts'],'out_')
 a=allshapes
 drive=union(a[t]for t in ('road','park','gravel'))
 walk=union(v for k,v in a.items() if k.startswith('walk_') and k not in ('walk_gate','walk_retaining'))
 ground=union(Polygon(poly[0],poly[1:]) for poly in site['occupied'])
 water=union(Polygon(pt)for pt in site['water'])
 route=get('routes')
 cc=route['crossings']['stations']
 topology(walk,drive,cc,ground)
 outline=union([drive,walk]);outer=a['out_asphalt'].intersection(box(-652,-652,652,652))
 print('Areas',round(drive.area,3),round(walk.area,3),round(ground.area,3),round(water.area,3),len(cc))
 assert abs(drive.area-r['surface_m2'])<.25 and abs(walk.area-r['geocheck']['walk_area'])<1
 # Supplement the survey mesh with the small batches that are part of the gates and dorm street.
 # Clip every municipal surface to the exact orthographic limit before serializing the SVG.
 local=get('frontage')['layers']
 def frontage(*names):
  return union(Polygon(x)for name in names for x in local[name])
 campus=box(-652,-652,652,652)
 def street(*names):
  return union(a['out_'+name]for name in names).intersection(campus)
 apron=frontage('asphalt','slope','apron')
 local_walk=frontage('dorm_foot','paving','east_floor')
 old_paint=frontage('cycle','slope_line','white','ramp_line')
 edge=frontage('hatch','yellow','dorm_line')
 assert len(local['dorm_line'])==4 and len(local['west_walk'])==10 and len(local['east_walk'])==50
 regions={
  'shore':paths(water,.035),
  'retained':paths(union([a['walk_gate'],a['walk_retaining']])),
  'walk':paths(union([walk,local_walk,street('walk')]),.024),
  'streets':paths(outer,.02),
  'roads':paths(union([a['road'],apron])),
  'parking':paths(union([a['park'],a['gravel']])),
  'crossing':paths(union([a['cross'],frontage('west_walk')]),.001),
  'other':paths(union([a['white'],a['reduce'],a['parkline'],old_paint]),.002),
  'yellow':paths(union([a['box'],a['yellow'],edge]),.002),
  'cityline':paths(union([street('dashes','band'),frontage('east_walk')]),.002),
  'cityyellow':paths(union([street('spine'),frontage('divider')]),.002),
 }
 points=[]
 for i,(station,(x,y,angle,width))in enumerate(zip(cc,r['crossings'])):
  left,right=(next(q[2:4] for q in station[2:] if q[0]==sign and not q[1])for sign in (-1,1))
  points.append([i+1,x,y,station[1],angle,width,round(math.dist(left,right),2),left,right])
 def marks(items):return [[round(float(v),3)for v in p[:2]]for p in items]
 furniture={'drain':marks(r['grates']),'cover':marks(r['covers']),'lamp':marks(r['roadlamps'])}
 # Quick locations use a camera-independent square extent in metres.
 places=[
  ['west','西门',-414.9,204.04,99.5,'西门内的 10 道白条、西侧黄网格和东西接坡由门区模型单独提取。'],
  ['small','小西门',-433.63,-165.72,78.2,'从两排宿舍之间的行人通道到沈营大街，候车位在南侧。'],
  ['dorm','宿舍街',-362.74,-166.81,64.82,'车道边线贴合两段街道的走向。路北标出自行车停放线，路南有人行铺装。'],
  ['life','生活服务中心',-201.32,-117.2,169.5,'一食堂东侧的硬化场地与宿舍区连通。底图中可对照四跨屋面和停车区。'],
  ['east','东门',416.36,199.57,135.6,'两个禁停网格围绕题名石分开。东侧可见白塔一街南北两处过街标线。'],
  ['axis','图书馆南广场',34,49.91,179.8,'大台阶、扇形草地与弧形步道向南收拢。原工程已有的广场石面可切到底图查看。'],
  ['wenguan','文管南路',-132.76,-8.23,91.1,'南侧两条短路错开，交叉标线沿北侧的短支路铺开。楼前的东西步道与路端衔接。'],
  ['bend','一教南弯',152.55,-266.5,91.2,'内侧是灰色小路，外侧红色步道沿路缘转向。斑马线与东北方向的六道减速标线分开。'],
  ['gym','风雨操场',-277.71,390.16,81.42,'西边支路上的黄色小框和六道短线与主路分开。东侧横道通向场馆入口。'],
  ['gate','南门',140.29,-521.33,95.5,'小南湖南侧的车道经过南门，两座值班室分列两侧。']
 ]
 config=dict(regions=regions,points=points,hardware=furniture,wide=ca['ortho'],places=places,profiles=route.get('profiles'))
 if tag=='NEU-Hunnan-07R':
  assert len(config['profiles']['heights_mm'])==len(points)
  assert all(len(probes)==6 and all(None not in probe and len(probe)>45 for probe in probes)for probes in config['profiles']['heights_mm'])
 out.mkdir(exist_ok=True,parents=True)
 (out/'plan.js').write_text('window.ROAD_PLAN='+json.dumps(config,separators=(',',':'))+';\n')
 print('Paths',[(k,len(v))for k,v in regions.items()])
if __name__=='__main__':main()
