"""Horizontal projection test of as-built paving. Classify top panels for manual inspection.
A projection overlap alone is not a collision. A sidewalk can intentionally pass below a step.
Run with Python + Shapely after Blender inspect_build.py, inspect_grade.py and verify_routes.py.
"""
import gzip,json,math,sys,collections
import shapely as sh,numpy as np
from pathlib import Path
base=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
def read(n):return json.loads((base/(tag+'-'+n+'.json')).read_text())
site=read('site');grade=read('grade')
r=json.loads(gzip.decompress((base/'roads7.json.gz').read_bytes()))
def shapes(keys):
 arr=[]
 for k,m in r['meshes'].items():
  if not keys(k):continue
  a=np.asarray(m['v'])[np.asarray(m['f'])]
  arr.append(sh.polygons(a))
 return sh.union_all(np.concatenate(arr),grid_size=.0001)
carriage=shapes(lambda k:k=='road')
vehicles=shapes(lambda k:k in ('road','park','gravel'))
pedestrian=shapes(lambda k:k.startswith('walk_')and k not in ('walk_gate','walk_retaining','walk_sill','walk_court'))
wet=sh.union_all([sh.Polygon(v)for v in site['water'].values()])
for q in (carriage,vehicles,pedestrian,wet):sh.prepare(q)
def report(start=0):
 forest=np.array([p[:7]for p in site['forest']if p[6]>2.4])
 for item,geom in [('routes',vehicles),('walks',pedestrian),('wet',wet)]:
  idx=sh.contains_xy(geom,forest[:,0],forest[:,1])
  print('ORIGINS',item,int(idx.sum()),forest[idx,:2][:3].tolist())
 tally=collections.defaultdict(list);verts=[];labels=[];roads=[];over=[]
 for key,polys in grade.items():
  if key.startswith(('地面复核 ·','道路节点 ·','车场 ·','停放示意','校外示意','沈阳浑南远景','北侧小桥','溪畔')):continue
  for mat,z,p in polys:
   if z<.1033:continue
   a=sh.Polygon(p)
   if not a.is_valid or a.area<.261:continue
   x,y=a.centroid.coords[0]
   if not(-680<x<680 and -760<y<760):continue
   verts.append(a);labels.append((key,mat,z))
 v=np.asarray(verts,dtype=object)
 for geom,n,lower in [(carriage,'road',.106),(vehicles.difference(carriage),'parking',.106),(pedestrian,'paving',.133)]:
  ii=np.nonzero(sh.intersects(geom,v))[0]
  ol=sh.intersection(v[ii],geom,grid_size=.001)
  for it,part in zip(ii,ol):
   k,m,z=labels[it]
   if z<=lower or part.area<.093:continue
   tally[n,k,m].append((z,part))
 for key,ts in tally.items():
  zmax=max(v[0]for v in ts)
  area=sh.union_all([q[1]for q in ts],grid_size=.002)
  if area.area<.13:continue
  x,y=max(ts,key=lambda t:t[1].area)[1].representative_point().coords[0]
  over.append([round(area.area,2),*key,round(zmax,3),len(ts),round(x,2),round(y,2)])
 over.sort(reverse=True)
 for name in ['road','parking','paving']:
  a=[v for v in over if v[1]==name]
  print(name,len(a),[u[:5]+u[6:]for u in a[:4]])
 stats={'overlap':over,'wet_walk_m2':round(wet.intersection(pedestrian).area,5),'wet_drive_m2':round(wet.intersection(vehicles).area,5),
        'walk_drive_m2':round(vehicles.intersection(pedestrian).area,4)}
 for key,geom in [('vehicle',vehicles),('walk',pedestrian)]:
  components=sorted(sh.get_parts(geom),key=lambda t:t.area,reverse=True)
  cc=[t for t in components if t.area>.8]
  stats[key+'_parts_m2']=[round(t.area,2)for t in cc]
  print('PARTS',key,len(cc),stats[key+'_parts_m2'][:7])
 (base/(tag+'-overlap.json')).write_text(json.dumps(stats,ensure_ascii=False,indent=1))
report()
