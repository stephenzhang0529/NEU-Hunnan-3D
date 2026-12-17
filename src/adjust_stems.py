"""Compute local planting adjustments from a measured earlier pass. The release includes the result.
Run only when the vegetation, boundaries or the approach geometry have changed."""
from pathlib import Path
import shapely as sh,numpy as np,sys,gzip,json
root=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
def data(key):
 p=root/key
 return json.load(gzip.open(p)if key.endswith('.gz')else open(p))
r=data('roads7.json.gz')
t=data(tag+'-stems.json.gz')
u=data(tag+'-treecheck.json')
s=data('site7.json.gz')
m=data(tag+'-sections.json.gz')
def mask(key):
 return [sh.make_valid(sh.Polygon(f[0],f[1:]))for f in s[key]]
avoid=mask('hard')+mask('occupied')+mask('beds')+[sh.Polygon(q)for q in s['water']]
avoid.extend([sh.Polygon(q)for q in m['footprints'].values()])
avoid.extend([sh.Polygon(f[0],f[1:])for f in data('limits7.json')])
avoid.extend(sh.buffer(sh.points(np.asarray(r['roadlamps']+[])[:,:2]),1.153))
avoid.extend(sh.buffer(sh.points(np.asarray(r['outside']['lamps'])[:,:2]),1.04))
avoid.extend([sh.box(-400,219,-290,389),sh.box(-408,-52,-294,136),sh.box(-413.,-7.,-407.,93.),sh.box(-106,-279,.32,-190),
              sh.box(362,-215,435,-75),sh.box(-336,434,-118,523),sh.box(364,-528,429,-406),sh.box(391,-369,438,-273)])
faces=[sh.polygons(np.asarray(a['v'])[a['f']])for k,a in r['meshes'].items()if k in('road','park','gravel')or k.startswith('walk_')]
faces.extend([sh.polygons(np.asarray(a['v'])[a['f']])for k,a in r['outside']['parts'].items()if k in ('asphalt','walk')])
index=sh.STRtree(np.concatenate(faces+[np.asarray(avoid)]))
locations={q[0]:(i,q)for i,q in enumerate(t['trees'])}
a=np.asarray([v[2:4]for v in t['trees']])
centers=a[:,:,-1].copy();changes=[]
for key,n,x,y,z,overlap,size in u['overlaps']:
 i,(_,kind,A,B,Z)=locations[n]
 old=np.array([x,y]);local=np.asarray(t['species'][kind]['v'])@a[i,:,:3].T
 ma=max(1.,np.max(np.linalg.norm(local,axis=1))+.263)
 found=None
 ang=np.arange(80)*np.pi/40.;delta=np.column_stack([np.cos(ang),np.sin(ang)])
 for rad in np.arange(.318,6.703,.153):
  candidates=old+rad*delta
  ok=np.ones(len(ang),bool)
  pts=sh.points(candidates)
  ok[index.query(pts,predicate='dwithin',distance=ma)[0]]=False
  if not ok.any():continue
  ids=np.where(ok)[0];sample=candidates[ids]
  d2=np.sum((sample[:,None,:]-centers[None,:,:])**2,axis=-1);d2[:,i]=100000
  clearance=d2.min(axis=1)
  j=clearance.argmax()
  if clearance[j]<1.834**2:continue
  found=list(map(lambda q:round(float(q),4),sample[j]));break
 if found is None:raise ValueError((x,y,kind))
 centers[i]=found
 changes.append([x,y,*found])
print('STEMS',len(changes),'furthest',max(round(np.linalg.norm(np.array(x[:2])-x[2:]),2)for x in changes))
(root/'replant7.json').write_text(json.dumps(changes,indent=1))
