"""Ensure the new, wider bridge and railings have clear approaches in final and proxy geometry."""
import bpy,bmesh,os
import numpy as np
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
def clear_bridge():
 def inside(x,y):
  u=x-31.89
  return abs(u)<25.1 and abs(y+179.62+.023*u+.68*(u/21.82)**2)<(5.38+1.6*max(0,(abs(u)-17)/5)**2)
 vegetation=next(c for c in s.collection.children if c.name.startswith('10 '))
 targets=[o for o in vegetation.objects if inside(o.location.x,o.location.y)]
 if targets:
  for ob in next(c for c in s.collection.children if c.name.startswith('13 ')).objects:
   if ob.type!='MESH':continue
   m=bmesh.new();m.from_mesh(ob.data)
   candidates={v for v in m.verts if -198<v.co.y<-160 and -10<v.co.x<74};dead=[]
   while candidates:
    vs=[candidates.pop()]
    for v in vs:
     for e in v.link_edges:
      q=e.other_vert(v)
      if q in candidates:candidates.remove(q);vs.append(q)
    x,y,z=np.mean([t.co[:]for t in vs],0)
    if inside(x,y):dead.extend(vs)
   if dead:
    bmesh.ops.delete(m,geom=dead,context='VERTS');m.to_mesh(ob.data);ob.data.update()
   m.free()
  s['plants_removed_for_clearance']+=len(targets)
  s['tree_instances']-=len(targets);bpy.data.batch_remove(ids=targets)
  s['bridge_clearance_removed']=len(targets)
 assert not any(inside(o.location.x,o.location.y)for o in vegetation.objects)
 print('CROSSING CLEAR',len(targets),flush=True)
 c=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('16 '))
 c.location=(28.24,-137.02,6.12)
 c.rotation_euler=(Vector((32.32,-177.96,1.16))-c.location).to_track_quat('-Z','Y').to_euler()
 c.data.lens=30.7
 c=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('09 '))
 c.location.z=12.082
 # Close the exposed vertical edge of the blue synthetic track with a matching low kerb.
 venue=next(o for o in s.objects if o.name.startswith('标准跑道'))
 mesh=venue.data;m=bmesh.new();m.from_mesh(mesh)
 target=next((f for f in m.faces if mesh.materials[f.material_index].name.startswith('田径场 · 蓝灰') and len(f.verts)>85),None)
 if target and all(len(e.link_faces)==1 for e in target.edges):
  for e in list(target.edges):
   v0,v1=e.verts;w0=m.verts.new((v0.co.x,v0.co.y,.029));w1=m.verts.new((v1.co.x,v1.co.y,.029))
   f=m.faces.new([w0,w1,v1,v0]);f.material_index=target.material_index
  m.to_mesh(mesh);mesh.update()
 m.free()
clear_bridge()
if os.getenv('UPDATE_CROSSING'):
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'NEU-Hunnan.blend'),compress=True)
