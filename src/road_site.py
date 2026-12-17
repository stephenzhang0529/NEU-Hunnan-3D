"""Ground constraints from a saved combination of the building modules before the road work.
Copy only dimensions, object categories and small coordinate arrays into this portable survey.
usage: python src/road_site.py built3
"""
from pathlib import Path
import sys,json,math,gzip
from shapely import Polygon,box,Point,union_all,simplify,set_precision,make_valid,get_parts,orient_polygons
root=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
def data(name):return json.loads((root/(tag+'-'+name+'.json')).read_text())
site=data('site');surfaces=data('grade')
def outline(p):
 if p.is_empty:return []
 if type(p)!=Polygon:
  if hasattr(p,'geoms'):return [q for part in p.geoms for q in outline(part)]
  return []
 return [[[[round(x,3),round(y,3)]for x,y in ring.coords[:-1]] for ring in [p.exterior,*p.interiors]]]
def trimmed(arr):
 return outline(orient_polygons(simplify(union_all(arr,grid_size=.006),.025)))
# Hardscape constraints exclude the historical rectangular terrain pads, swept road and visible turf.
clear=[];footings=[];plantbeds=[];oldplants=[];mobile=[]
for k,vs in surfaces.items():
 if k.startswith(('轻量','景观块','远景','校外','沈阳浑南','路网、停车','创新路','中轴 · 雨','路灯、长','中轴溪流','南侧湿地','校内路网','北广场','未来先进','智慧安全','街景花床')):continue
 for material,z,v in vs:
  a=Polygon(v)
  if a.area<.478 or a.area>53500 or not a.is_valid:continue
  if z<.059 or z>1.:continue
  x=a.centroid.x;y=a.centroid.y
  if not(-448.121<x<448.28 and -542<y<528):continue
  if any(f in material for f in ('草','地被','釉砖墙','冷季','种植','沙土','黑土','花床','铁艺','栽培','绿化','矮篱','草坡','土壤','花境','植土','泥土','湿地')):plantbeds.append(a);continue
  if k.startswith('场地 · 草坪') and (z<.076 or a.area>1327 or y<-32):continue
  if k.startswith('场地 · 六院')or k.startswith('场地 · 教学楼'):continue
  if k.startswith('单跨石拱')or (z>.067 and a.area>1.02):footings.append(a)
  if a.area<1.38 or k.startswith(('场地 · 草坪','场地 · 六院','场地 · 教学楼','西门 · 候行','西门 · 三孔')):continue
  if any(f in material for f in ('广场','花岗岩','花岗石','石板','石材','方格','沥青','地砖','透水','花岗','地坪','铺地','踏步','水泥','路面','混凝土','步石','防滑','麻石','仿石','跑道','运动','看台','人行道','素砼','铺装')):clear.append(a)
  if z>.194 and a.area>75:footings.append(a)
# Smaller objects such as elevated flower planters are cleared only after subtracting actual planted areas.
plant=union_all(plantbeds,grid_size=.005)
protect=union_all(clear,grid_size=.005).difference(plant.buffer(.176))
for x,y,z,w,r,s,h,t in site['forest']:
 if -452<x<454 and -545<y<546:oldplants.append([x,y,z,s,h,t[:2],int('复核' in t)])
out={'occupied':trimmed(footings),'hard':outline(simplify(protect,.025)),
 'vegetation':oldplants,'beds':outline(simplify(plant,.027)),
 'water':[[[x,y]for x,y,z in ring]for ring in site['water'].values()]}
with (root/'site7.json.gz').open('wb') as fp:
 with gzip.GzipFile(fileobj=fp,mode='wb',compresslevel=6,mtime=0)as z:z.write(json.dumps(out,ensure_ascii=False,separators=(',',':')).encode())
print('BASELINE CONSTRAINTS',[(k,len(v))for k,v in out.items()])
