"""Inspect the saved mesh in Blender; do not rely on generated metadata for aperture clearances."""
import bpy,json,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
name=Path(bpy.data.filepath).stem
root=Path(__file__).resolve().parents[1]
source=json.loads((root/'info'/(name+'-build.json')).read_text())
out={'transoms':[], 'bench':[]}
geo=[]
for o in s.objects:
 if o.type!='MESH':continue
 if o.name.startswith(('一号教学楼 · 阶梯、讲台','一号教学楼 · 切角','一教 · 教学翼','一教 · 西门厅','一教 · 南向')):
  geom=BVHTree.FromObject(o,dg)
  geo.append((o,geom))
def cast(q,d):
 hits=[]
 for o,g in geo:
  p,n,i,a=g.ray_cast(q,d,3.1)
  if p is not None:
   ev=o.evaluated_get(dg);mesh=ev.data
   hits.append([round(a,4),o.name,mesh.materials[mesh.polygons[i].material_index].name])
 return min(hits)if hits else None
for door in source['splayed_doors']['doors']:
 pos=Vector(door['fanlight_center']);axis=Vector(door['out']).normalized()
 t=Vector((-axis.y,axis.x,0))
 rr=[]
 for x in [-.613,-.302,-.081,.082,.307,.611]:
  for dz in [-.12,.008,.121]:
   q=pos+t*x+Vector((0,0,dz))
   first=cast(q+axis*.211,-axis);wall=cast(q-axis*.013,-axis)
   rr.append([x,dz,first,wall])
 glass=[h for h in rr if h[2] and '上亮窗清透' in h[2][2]and abs(h[2][0]-.211)<.008]
 clear=[h for h in glass if h[3] and h[3][0]>.512]
 out['transoms'].append({'axis':list(axis),'samples':len(rr),'glass_first':len(glass),'behind_clear':len(clear),'depth_m':[min(x[3][0]for x in clear),max(x[3][0]for x in clear)] if clear else None,'detail':rr})
 print('WINDOW',door['signed_angle_vs_board'],len(rr),len(glass),len(clear),rr[2],flush=True)
for o in s.objects:
 if o.type!='MESH' or not o.name.startswith('阶梯连体桌椅'):continue
 g=BVHTree.FromObject(o,dg)
 # Probe the actual narrow gap between the two wood panels at the centre of the curved crown.
 p=Vector((0,-.325,.722));d=Vector((0,1,0))
 a,b=[g.ray_cast(p,v,.055)[3] for v in (d,-d)]
 out['bench']={'paired_instances':sum(t.type=='MESH' and t.data==o.data for t in s.objects),'gap_at_722mm':round(1000*(a+b),3)if a is not None and b is not None else None}
 print('BENCH',out['bench'],flush=True)
 break
(root/'info'/(name+'-class.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2))
