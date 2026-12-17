"""Intersect the projected hull of three low trunk sections with the final paving.
Shapely 2.1. Solid branches or needles can conservatively flag a location for review.
"""
import shapely as sh,numpy as np,sys,json,gzip,collections
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
r=json.load(gzip.open(root/'roads7.json.gz'));t=json.load(gzip.open(root/(tag+'-stems.json.gz')))
trees=t['trees']
data=np.asarray([x[2:4]for x in trees])
result={'instances':len(trees),'presets':{},'sets':{},'overlaps':[]}
polygons=np.empty(len(trees),dtype=object)
for nm,a in t['species'].items():
 ids=[i for i,x in enumerate(trees)if x[1]==nm]
 p=np.asarray(a['v'])
 if len(p)<3:raise RuntimeError(nm)
 points=np.column_stack([p,np.ones(len(p))])
 q=np.einsum('ndt,mt->nmd',data[ids],points)
 polygons[ids]=sh.convex_hull(sh.multipoints(q))
 result['presets'][nm]=[len(ids),round(np.percentile(sh.area(polygons[ids]),50),5)]
def report(key,primitives):
 idx=sh.STRtree(primitives)
 j,k=idx.query(polygons,predicate='intersects')
 if len(j):
  area=sh.area(sh.intersection(polygons[j],primitives[k]))
  sums=np.bincount(j,weights=area,minlength=len(trees))
  hits=np.where(sums>.00001)[0]
 else:hits=[]
 result['sets'][key]=len(hits)
 for i in hits:
  result['overlaps'].append([key,trees[i][0],*map(float,data[i,:,-1]),trees[i][4],round(sums[i],5),round(polygons[i].area,5)])
for name,parts,keys in [('vehicle',r['meshes'],['road','park','gravel']),('campus',r['meshes'],[n for n in r['meshes']if n.startswith('walk_')and n not in('walk_gate','walk_retaining')]),('street',r['outside']['parts'],['asphalt','walk'])]:
 tri=[np.asarray(parts[k]['v'])[np.asarray(parts[k]['f'])]for k in keys]
 report(name,sh.polygons(np.vstack(tri)))
print('TREE HULL CHECK',result['instances'],result['sets'],result['overlaps'][:3])
(root/(tag+'-treecheck.json')).write_text(json.dumps(result,ensure_ascii=False,indent=1))
