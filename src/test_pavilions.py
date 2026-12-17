"""Detect interior assemblies emerging through the pitched roofs. Read the saved Blender meshes."""
import bpy,json,collections,math
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
p=Path(__file__).resolve().parents[1]/'info'
root=bpy.context.scene
out={}
for tag in ('西','东'):
 meshes=[o for o in root.objects if o.type=='MESH'and o.name.startswith('北广场 · '+tag+'翼')and '后侧覆土'not in o.name]
 v=[];q=[]
 for o in meshes:
  a=o.data;ofs=len(v);v.extend(o.matrix_world@w.co for w in a.vertices)
  for t in a.polygons:
   if t.center.z>2.816 and t.normal.z>.02:q.append(tuple(ofs+i for i in t.vertices))
 roof=BVHTree.FromPolygons(v,q)
 hi={};bad=[]
 col=next(o for o in root.collection.children if o.name.startswith('47.1'if tag=='东'else '47.2'))
 for o in col.objects:
  if o.type!='MESH':continue
  mats=[m.name for m in o.data.materials];m=o.data;inds={}
  for face in m.polygons:
   if face.center.z<2.77:continue
   for j in face.vertices:inds[j]=face.material_index
  for j,pt in enumerate(m.vertices):
   l=o.matrix_world@pt.co
   if l.z<2.981:continue
   a=(math.floor(l.x*10),math.floor(l.y*10));h=hi.get(a)
   if h is None or h[0].z<l.z:hi[a]=(l,mats[inds[j]]if j in inds else o.name)
 for (ix,iy),(l,name) in hi.items():
  h=roof.ray_cast(Vector((l.x,l.y,10)),Vector((0,0,-1)),8.)[0]
  if not h or l.z>h.z-.027:bad.append([name,*[round(v,4)for v in l],round(h.z,4)if h else 0.])
 print(tag,'tested',len(hi),'collisions',len(bad),list(collections.Counter(q[0]for q in bad).items())[:7],bad[:2],flush=True)
 out[tag]=[len(hi),bad]
(p/(Path(bpy.data.filepath).stem+'-twins.json')).write_text(json.dumps(out,ensure_ascii=False))
