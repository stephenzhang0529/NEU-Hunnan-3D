"""Read back the road paint and plaque interfaces from the saved mesh and shader nodes."""
import bpy,math,collections,gzip,json,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
scene=bpy.context.scene;view=bpy.context.view_layer;view.update()
dg=bpy.context.evaluated_depsgraph_get()
here=Path(__file__).resolve().parents[1]/'info'
tag=Path(bpy.data.filepath).stem
build=json.loads((here/(tag+'-build.json')).read_text())
meshes=[o for o in scene.objects if o.type=='MESH' and not o.hide_render]
network={o['network_part']:o for o in meshes if 'network_part'in o}
def tris(o):
 m=o.data
 return [tuple(p.vertices) for p in m.polygons[:o['top_faces']]]
v=[];f=[]
for key in ['road','park','gravel']:
 o=network[key];ofs=len(v);v.extend(o.matrix_world@a.co for a in o.data.vertices)
 f.extend([tuple(ofs+i for i in ids)for ids in tris(o)])
base=BVHTree.FromPolygons(v,f,all_triangles=True)
paint={}
for key in ['cross','reduce','white','yellow','box','parkline']:
 o=network[key];samp=[];fail=[];negative=0
 for k,poly in enumerate(o.data.polygons[:o['top_faces']]):
  loc=o.matrix_world@poly.center
  if poly.normal.z<.94:negative+=1
  face=base.ray_cast((loc.x,loc.y,.62),(0,0,-1),.7)[0]
  d=round((loc.z-face.z)*1e3,3)if face is not None else None
  if d is None or d<=.01 or d>11.1:fail.append([k,[round(x,4)for x in loc],d,round(poly.area,7)])
  if d is not None:samp.append(d)
 paint[key]=dict(tested=o['top_faces'],low=min(samp),high=max(samp),fails=fail,inverted=negative)
 print('PAINT',key,o['top_faces'],min(samp),max(samp),len(fail),negative,fail[:2],flush=True)
plates=build['metal_plates']
finish={}
for name in sorted(m.name for m in bpy.data.materials if m.name.startswith('标牌工艺') and m.use_nodes and any(z.type=='BUMP' for z in m.node_tree.nodes)and sum(z.type=='BUMP' for z in m.node_tree.nodes)>=4):
 m=bpy.data.materials.get(name);bs=m.node_tree.nodes.get('Principled BSDF')
 if not finish:print('DIRECTION SOCKET',next(i.identifier for i in bs.inputs if i.name in ('Anisotropic','Anisotropic IOR Level')),flush=True)
 direction=next((i for i in bs.inputs if i.name in ('Anisotropic IOR Level','Anisotropic','Anisotropic Level')),None)
 finish[name]={'metallic':round(bs.inputs['Metallic'].default_value,4),'aniso':round(direction.default_value,5) if direction else None,
  'rotation':round(bs.inputs['Anisotropic Rotation'].default_value,4),
 'links':{p:bs.inputs[p].is_linked for p in ['Base Color','Tangent','Roughness','Normal']},'bumps':sum(k.type=='BUMP'for k in m.node_tree.nodes)}
print('ALLOYS',len(finish),[(k,v['metallic'],v['bumps'])for k,v in finish.items()])
matrices=[o.matrix_world.copy()for o in meshes]
bounds=np.array([[M@Vector(p)for p in o.bound_box]for M,o in zip(matrices,meshes)],dtype=np.float32)
lo=bounds.min(axis=1);hi=bounds.max(axis=1)
logs=[]
for j,q in enumerate(plates):
 x,y,z=q['p'];w,h,t=q['size'];c=math.cos(q['angle']);s=math.sin(q['angle'])
 a=np.array([x,y,z]);r0=max(w,h)*.43+.31
 idx=np.where(np.all((lo<=a+r0)&(hi>=a-r0),axis=1))[0];target=Vector((-s,c,0))
 candidates={}
 for k in idx:
  ob=meshes[k]
  if len(ob.data.polygons)>1400000:continue
  inv=matrices[k].inverted_safe()
  ev=ob.evaluated_get(dg).data
  candidates[k]=(BVHTree.FromObject(ob,dg),ev,inv,(inv.to_3x3()@target).normalized())
 probes=[]
 for ux,uz in [(-.34,.31),(.32,.31),(0.,0.),(-.34,-.32),(.336,-.32)]:
  p=Vector((x+ux*w*c,y+ux*w*s,z+uz*h));rays=[]
  for k,(bvh,ev,iv,ray) in candidates.items():
   me=meshes[k];M=matrices[k]
   start=iv@(p-target*.03)
   for i in range(22):
    hit,normal,fi,_=bvh.ray_cast(start,ray,max(1.1,iv.to_3x3().median_scale*.97))
    if hit is None:break
    gate=(M@hit-p).dot(target)
    if gate>.912:break
    if fi>=0 and fi<len(ev.polygons):
     mi=ev.polygons[fi].material_index
     mat=ev.materials[mi]if mi<len(ev.materials)else None
     rays.append([round(gate*1000,3),mat.name if mat else '',me.name])
    start=hit+ray*.000074
  probes.append(sorted(rays))
 logs.append({'n':j+1,'name':q['material'],'position':[round(float(x),3)for x in q['p']],'t':t,'samples':probes})
 print('SIGN',j+1,q['material'],len(idx),len(probes[0]),[(p[0],p[1][:12])for p in probes[0][:7]],flush=True)
(here/(tag+'-finishes.json')).write_text(json.dumps(dict(paint=paint,metal=finish,plates=logs),ensure_ascii=False,indent=1))
