"""Collect site surfaces from actual world transforms, to prepare the plan and compare the result."""
import bpy,json,os,collections
import numpy as np
from pathlib import Path
sc=bpy.context.scene
out=Path(__file__).resolve().parents[1]/'info'
data={}
for c in sc.collection.children_recursive:
 if c.hide_render or c.name.startswith(('10 ','13 ','51 ','53 ','54 ','55 ')):continue
 for o in c.objects:
  if o.type!='MESH' or o.hide_render or not o.name or not len(o.data.materials):continue
  if min((o.matrix_world@__import__('mathutils').Vector(t)).z for t in o.bound_box)>.967:continue
  mm=o.data;N=len(mm.polygons)
  if not N:continue
  ps=mm.polygons
  areas=np.empty(N,np.float32);ps.foreach_get('area',areas)
  if max(areas)<.22:continue
  T=o.matrix_world
  names=[a.name if a else ''for a in mm.materials]
  chunk=[]
  for i in np.where(areas>.22)[0]:
   q=ps[int(i)]
   if q.normal.z<.788:continue
   z=(T@q.center).z
   if z<-.1 or z>1.151:continue
   if c.name[:2] in ('50','52')and q.area<1:continue
   vv=[[round(x,4)for x in (T@mm.vertices[j].co)[:2]]for j in q.vertices]
   chunk.append([names[q.material_index],round(z,4),vv])
  if chunk:data[o.name]=chunk
print('GRADE',len(data),sum(map(len,data.values())),flush=True)
(out/(Path(bpy.data.filepath).stem+'-grade.json')).write_text(json.dumps(data,separators=(',',':'),ensure_ascii=False))
