import bpy,json,math,collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'info'
s=bpy.context.scene
f=next(c for c in s.collection.children if c.name.startswith('10 '))
trees=[[o.name,*[round(t,3)for t in o.location],*[round(t,3) for t in o.scale],o.hide_render]for o in f.objects if abs(o.location.x)<520 and -580<o.location.y<540]
(p/'forest.json').write_text(json.dumps(trees,ensure_ascii=False))
print(len(trees),trees[:3],f.hide_render,f.hide_viewport,flush=True)
def obvh(obs):
 v=[];faces=[];idx=[]
 for o in obs:
  m=o.data;start=len(v);v.extend(o.matrix_world@x.co for x in m.vertices)
  faces.extend(tuple(start+i for i in face.vertices)for face in m.polygons)
  idx.extend([o.name[:5]+'|'+m.materials[f.material_index].name if m.materials else o.name for f in m.polygons])
 return BVHTree.FromPolygons(v,faces),idx
obs=[o for o in s.objects if o.type=='MESH' and o.name.startswith(('校内路网','场地 · ','路网、','小西门 · 人','创新路','西门 · 三孔','生活中心 · 入口','西门车道','标准跑道 · 足球'))]
t,it=obvh(obs)
ret={}
for y in [-397,-413,-430,-515,-345,-285,-242,-210,-198,-188,-176,-172,-169,-166,-163,-161,-158,-146,-121,-96,-86,-65,-59,-48,180,190,204,222]:
 q=[];old=()
 for j in range(-1060,781):
  x=j*.5
  h,_,k,_=t.ray_cast(Vector((x,y,.9)),Vector((0,0,-1)),2)
  val=(round(h.z,3),it[k])if h else (None,'')
  if val!=old:q.append([x,*val]);old=val
 ret[y]=q
(p/'grade.json').write_text(json.dumps(ret,ensure_ascii=False))
print('OK',len(obs))
