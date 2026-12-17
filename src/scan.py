import bpy,sys,numpy as np, json,collections
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
P=Path(__file__).resolve().parents[1]/'info'
data=[];inst=[];cams=[]
for o in s.objects:
 if o.type=='CAMERA':
  cams.append([o.name,[round(v,3) for v in o.location],o.data.lens]);continue
 if o.type=='EMPTY':
  if o.instance_collection:inst.append([o.name,o.instance_collection.name, [round(x,3) for x in o.location],[round(x,3) for x in o.scale],o.users_collection[0].name])
  continue
 if o.type!='MESH':continue
 p=np.array([o.matrix_world@Vector(t) for t in o.bound_box])
 data.append([o.name,o.users_collection[0].name,np.round(p.min(axis=0),3).tolist(),np.round(p.max(axis=0),3).tolist(),len(o.data.polygons),[m.name for m in o.data.materials if m]])
meta={'meshes':data,'instances':inst,'cameras':cams,'mats':[m.name for m in bpy.data.materials],'lights':[o.name for o in s.objects if o.type=='LIGHT'],'font':[f.name for f in bpy.data.fonts],'scene':s.name}
(P/'scan.json').write_text(json.dumps(meta,ensure_ascii=False))
print('SCANNED',len(data),len(inst),len(cams),meta['font'][:8])
print(collections.Counter(t[1] for t in inst).most_common(8))
