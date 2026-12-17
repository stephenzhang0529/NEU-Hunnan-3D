"""Intersect actual walls, roof planes and instances with road geometry. Shapely 2.1 required.
Findings are candidates: the glazing of a closed porch and a tree near an overhang have to be judged in context.
"""
from pathlib import Path
import sys,json,gzip,collections
import numpy as np
import shapely as sh
root=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
def get(s):
 if s.endswith('.gz'):return json.load(gzip.open(root/(tag+'-'+s)))
 return json.loads((root/(tag+'-'+s+'.json')).read_text())
m=get('sections.json.gz');b=get('build');v=get('site')
forest=np.asarray([q[:7]for q in v['forest']])
trees=sh.points(forest[:,:2]);index=sh.STRtree(trees)
r=json.load(gzip.open(root/'roads7.json.gz'))
def mesh(keys):
 polys=[]
 for k,d in r['meshes'].items():
  if keys(k):polys.append(sh.polygons(np.asarray(d['v'])[np.asarray(d['f'])]))
 return sh.union_all(np.concatenate(polys),grid_size=.0001)
road=mesh(lambda k:k=='road')
lots=mesh(lambda k:k in ('park','gravel'))
ped=mesh(lambda k:k.startswith('walk_')and k not in ('walk_retaining','walk_gate','walk_sill','walk_court'))
track=sh.LineString(b['track_wire']['outline']+b['track_wire']['outline'][:1])
courts=sh.box(-399.8,219.8,-290.4,388.5)
campus=sh.box(-451,-552,451,540)
report={'tree_count':len(trees),'z_m':m['station'],'walls':{},'roofs':{},'track':{},'spines':{},'contacts':{}}
def tree_hits(g):
 ids=index.query(g,predicate='contains')
 return [v['forest'][j][:3]+v['forest'][j][6:]for j in ids]
def near(k,arr):
 return [round(t,3)for t in arr]
for key,geom in [('road',road),('parking',lots),('pedestrians',ped)]:
 limit=geom.buffer(-.027,quad_segs=3)
 sh.prepare(limit)
 inside={}
 for name,seg in m['walls'].items():
  q=sh.linestrings(np.asarray(seg))
  hit=q[sh.intersects(limit,q)]
  if not len(hit):continue
  section=sh.intersection(hit,limit)
  L=sh.length(section).sum()
  if L<.05:continue
  p=section[np.argmax(sh.length(section))].representative_point()
  inside[name]=[round(L,3),len(section),*near(name,p.coords[0])]
 report['walls'][key]=inside
 report['track'][key]=[round(geom.intersection(track).length,3),round(geom.intersection(courts).area,3)]
 print('SECTIONS',key,len(inside),str(sorted(inside.items(),key=lambda a:-a[1][0])[:3])[:251],flush=True)
# Check the entirety of each confirmed footprint. Canopies over public paving are not ground-floor walls.
def testfoot(name,p):
 g=sh.make_valid(sh.Polygon(p))
 ov=road.intersection(g).area+lots.intersection(g).area
 report['roofs'][name]=[round(ov,4),tree_hits(g)]
for n,p in m['footprints'].items():testfoot(n,p)
for n,wing in b['life_sciences']['wings'].items():testfoot('生命学馆 · '+n,wing[-1])
testfoot('风雨操场',[(-332,436),(-307,435),(-271,489),(-252,488),(-249,435),(-120,435),(-121,508),(-279,523)])
testfoot('室外球场',list(courts.exterior.coords))
testfoot('实验楼 B 西翼',[(362.1,314.96),(398.,314.96),(398.,368.96),(362.1,368.96)])
testfoot('实验楼 B 东翼',[(413.8,292.36),(428.594,292.36),(428.594,368.96),(413.8,368.96)])
print('FOOTPRINTS',len(report['roofs']),[(name,t[0],len(t[1]))for name,t in report['roofs'].items()if t[0] or t[1]][:8],flush=True)
for label,geom in [('tennis',courts),('road',road),('parking',lots),('pedestrian',ped)]:report['contacts'][label]=tree_hits(geom)
# From actual top faces, take the highest overhead hit per tree per object and the nearest low hard surface.
canopy=collections.defaultdict(dict);base=collections.defaultdict(dict)
garden=[]
soil=('松针','种植','草','草地','泥土','地被','落叶','栽培','树池','土壤','沙土','树穴','花床','种植土','土层','花圃','竹林','树篦','树箅','树篱','树干','旱溪','绿化','石子','林地','黑土')
for nm,pp in m['panels'].items():
 for mat,z,p in pp:
  if z<=.51 and any(k in mat for k in soil):
   a=sh.Polygon(p)
   if a.is_valid and a.area<3000:garden.append(a)
beds=sh.union_all(garden,grid_size=.002)
sh.prepare(beds)
for nm,pp in m['panels'].items():
 for mat,z,p in pp:
  if any(t in mat for t in soil):continue
  a=sh.Polygon(p)
  if a.is_empty or a.area<1 or not a.is_valid:continue
  for j in index.query(a,predicate='contains'):
   x,y,h,sw,sz,w,tall=forest[j]
   if x<-450 or x>450 or y< -552 or y>536:continue
   target=base if z<.611 else canopy
   if z<.611 and (z<h-.005 or sh.contains_xy(beds,x,y)):continue
   if z>.611 and z<h+1.:continue
   prev=target[nm].get(j)
   if prev is not None and prev[-2]>z:continue
   target[nm][j]=[x,y,h,tall,z,mat]
for k,data in [('overhead',canopy),('base',base)]:
 report[k]={nm:list(q.values())for nm,q in data.items()}
 print(k,len(data),'possible',sum(map(len,data.values())),[(nm[:17],len(q))for nm,q in sorted(data.items(),key=lambda t:-len(t[1]))[:6]])
print('TRACK',report['track'],'TREES',[(k,len(vv))for k,vv in report['contacts'].items()])
(root/(tag+'-audit.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1))
