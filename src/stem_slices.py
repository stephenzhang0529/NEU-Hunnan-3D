"""Collect low trunk cross-sections and full local transforms from the saved file.
Use matrix_basis for unparented instances that are intentionally disabled in the viewport.
"""
import bpy,numpy as np,json,gzip
from pathlib import Path
from mathutils import Vector
from mathutils.geometry import convex_hull_2d
sc=bpy.context.scene
tag=Path(bpy.data.filepath).stem
root=Path(__file__).resolve().parents[1]/'info'
prims=next(c for c in sc.collection.children if c.name.startswith('10 '))
stems={};plants=[]
def round4(a):return [round(float(x),5)for x in a]
def measure(me):
 xyz=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',xyz)
 xyz=xyz.reshape(-1,3)
 edges=np.empty(len(me.edges)*2,np.int32);me.edges.foreach_get('vertices',edges)
 a,b=xyz[edges.reshape(-1,2)].transpose(1,0,2)
 top=float(xyz[:,2].max())
 result=[]
 for u in (.0537,.1061,.1761):
  z=u*top
  cut=(a[:,2]>z)!=(b[:,2]>z)
  p,q=a[cut],b[cut]
  pts=p+(q-p)*((z-p[:,2])/(q[:,2]-p[:,2]))[:,None]
  # Select timber intersecting the stem. Low-hanging leaf billboards are not trunks.
  # Include all connected stems within the lower crown, splitting leaf planes at distant tips.
  ds=np.linalg.norm(pts[:,:2],axis=1)
  local=pts[ds<top*.088]
  if len(local)<3:continue
  ids=convex_hull_2d([Vector(v[:2])for v in local])
  if len(ids)>=3:result.extend(round4(local[j])for j in ids)
 return {'v':result,'z':round(top,5),'mats':[m.name for m in me.materials if m]}
for o in prims.objects:
 if o.type!='MESH' or o.hide_render:continue
 if not o.name.startswith(('乔木','阔叶','云杉')):continue
 nm=o.data.name
 if nm not in stems:stems[nm]=measure(o.data)
 T=o.matrix_world if o.parent else o.matrix_basis
 if stems[nm]['z']*T.to_scale().z<2.37:continue
 x,y,z=T.translation
 if not(-686<x<686 and -678<y<680):continue
 plants.append([o.name,nm,round4(T[0]),round4(T[1]),round(z,5)])
with gzip.open(root/(tag+'-stems.json.gz'),'wt',encoding='utf-8')as f:
 json.dump({'species':stems,'trees':plants},f,ensure_ascii=False,separators=(',',':'))
print('STEM DATA',len(plants),[(k,len(v['v']))for k,v in stems.items()],flush=True)
