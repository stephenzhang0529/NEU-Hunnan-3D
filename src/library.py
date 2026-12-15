"""Build the library as a separate layer within a copy of the campus project."""
import bpy, os, sys, time, math, json, random as R
import numpy as np
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
origin=Vector((34,200,0));R.seed(192307);U=R.uniform;pick=R.choice
def run(fn):
 print('MODULE',fn,flush=True)
 exec(compile(Path(fn+'.py').read_text(),fn+'.py','exec'),globals())
run('common')
def unlink(o): bpy.data.objects.remove(o,do_unlink=True)
def clean(m):
 nt=m.node_tree;nt.nodes.clear()
 def n(k,x,y=0):
  v=nt.nodes.new('ShaderNode'+k);v.location=(x,y);return v
 def link(a,i,b,j):nt.links.new(a.outputs[i],b.inputs[j])
 return n,link
def glassmat(nm,tint,amount):
 m=make(nm,tint);n,L=clean(m)
 a=n('BsdfTransparent',-210,190);a.inputs[0].default_value=rgba(tint)
 b=n('BsdfAnisotropic',-210,-40);b.inputs['Roughness'].default_value=.033;b.inputs[0].default_value=(.86,.91,.98,1)
 f=n('Fresnel',-530,370);f.inputs['IOR'].default_value=amount
 mx=n('MixShader',80,70);out=n('OutputMaterial',280,70)
 back=n('NewGeometry',-820,600);front=n('Math',-415,526);front.operation='SUBTRACT';front.inputs[0].default_value=1
 mask=n('Math',-104,422);mask.operation='MULTIPLY'
 L(back,'Backfacing',front,1);L(front,0,mask,0);L(f,0,mask,1);L(mask,0,mx,0);L(a,0,mx,1);L(b,0,mx,2);L(mx,0,out,0)
 m.diffuse_color=(*tint,.15)
 return m
def facadeglass():
 m=make('图书馆 · 蓝灰低辐射中空幕墙',(.122,.2,.28),.088)
 n,L=clean(m)
 tr=n("BsdfTransparent",-220,340);tr.inputs[0].default_value=(.613,.704,.743,1)
 refl=n("BsdfAnisotropic",-211,91);refl.inputs['Roughness'].default_value=.065;refl.inputs[0].default_value=(.654,.804,.956,1)
 f=n("Fresnel",-910,455);f.inputs['IOR'].default_value=1.52
 add=n('Math',-663,455);add.operation='MULTIPLY_ADD';add.inputs[1].default_value=.616;add.inputs[2].default_value=.384;L(f,0,add,0)
 geo=n('NewGeometry',-912,737);front=n('Math',-678,690);front.operation='SUBTRACT';front.inputs[0].default_value=1;L(geo,'Backfacing',front,1)
 scale=n('Math',-465,662);scale.operation='MULTIPLY';L(add,0,scale,0);L(front,0,scale,1)
 out=n('OutputMaterial',336,122);mx=n('MixShader',88,235);L(scale,0,mx,0);L(tr,0,mx,1);L(refl,0,mx,2)
 # Keep the original interior glazing response for cameras in the library, including bounced and sky rays.
 camera=n('VectorTransform',-1190,-80);camera.vector_type='POINT';camera.convert_from='CAMERA';camera.convert_to='WORLD'
 centre=n('VectorMath',-978,-80);centre.operation='SUBTRACT';centre.name='图书馆中心';centre.inputs[1].default_value=(34,200,15.5)
 L(camera,0,centre,0)
 dist=n('VectorMath',-780,-80);dist.operation='ABSOLUTE';L(centre,0,dist,0)
 xyz=n('SeparateXYZ',-580,-80);L(dist,0,xyz,0)
 inside=None
 for j,bound in enumerate([46.5,46.5,15.7]):
  edge=n('Math',-350,-126-165*j);edge.operation='LESS_THAN';edge.inputs[1].default_value=bound;L(xyz,j,edge,0)
  if inside:
   pair=n('Math',-95,-126-165*j);pair.operation='MULTIPLY';L(inside,0,pair,0);L(edge,0,pair,1);inside=pair
  else:inside=edge
 old=n('BsdfTransparent',18,-69);old.inputs[0].default_value=(.966,.981,.99,1)
 gloss=n('BsdfAnisotropic',26,-233);gloss.inputs[0].default_value=(.86,.91,.98,1);gloss.inputs['Roughness'].default_value=.033
 fres=n('Fresnel',-684,980);fres.inputs['IOR'].default_value=1.34
 frontfactor=n('Math',-440,940);frontfactor.operation='MULTIPLY';L(fres,0,frontfactor,0);L(front,0,frontfactor,1)
 original=n('MixShader',264,-92);L(frontfactor,0,original,0);L(old,0,original,1);L(gloss,0,original,2)
 final=n('MixShader',523,200);L(inside,0,final,0);L(mx,0,final,1);L(original,0,final,2)
 out.location=(780,200);L(final,0,out,0)
 return m
lowe=facadeglass()
window=glassmat('门厅 · 通透双玻',(.966,.981,.99),1.34)
crystal=glassmat('栏板 · 超白玻璃',(.986,.997,.998),1.32)
# The previous exterior used disconnected six-face solids for interior filler and window backing.
# Filter them by their actual dimensions, preserving all brickwork, glazing bars and copings.
def edit_outer(o):
 me=o.data
 import bmesh
 bm=bmesh.new();bm.from_mesh(me)
 pool=set(bm.verts);remove=[];holes=0
 while pool:
  start=pool.pop();g=[start]
  for v in g:
   for e in v.link_edges:
    w=e.other_vert(v)
    if w in pool:pool.remove(w);g.append(w)
  if len(g)!=8:continue
  it=g[0].link_faces[0].material_index
  m=me.materials[it];p=np.array([v.co[:]for v in g]);dx,dy,dz=p.max(0)-p.min(0);x,y,z=p.mean(0)-np.asarray(origin)
  delete=(dx>90 and dy>28 and dz>20)or(abs(dx-36)<.1 and abs(abs(y)-15.91)<.1 and dz>29)or(m.name=='阴影缝'and(dx>10 or dy>10))
  if m.name.startswith('中空玻璃'):
   delete |= abs(y)>45.6 and z<7 and abs(x)<2.6 and z<3
   delete |= abs(x)>46 and abs(y)<2
  if abs(y)>45.65 and abs(x)<2.6 and z<4.5 and dz>1 and dx<.12:delete=True
  # Remove the old intersecting window modules, their infill and frame components.
  x1,y1,z1=p.min(0)-np.asarray(origin)
  if o.name.startswith('南北'):
   if abs(y)>45.38 and 7.36<abs(x)<41.52 and z1>7.86:delete=True
   if abs(y)>45.38 and abs(x)<.1 and abs(dx-13)<.04 and dz>16:delete=True
   if m.name.startswith('中空玻璃') and abs(y)>45.8 and z<7:delete=True
   if abs(y)>45.4 and z1>6.64 and dx>80:delete=True
   if abs(y)>45.4 and abs(abs(x)-26.86)<.05 and 6.89<z1<7.1:delete=True
   if abs(y)>45.8 and dx>23 and abs(z1-6.79)<.1:delete=True
  elif o.name.startswith('东西'):
   if abs(x)>45.48 and 18.17<abs(y)<43.05 and z1>2.31:delete=True
   if abs(x)>45.48 and abs(abs(y)-31)<.04 and 2.3<dz<2.4:delete=True
  if delete:remove.extend(g)
 bmesh.ops.delete(bm,geom=remove,context='VERTS')
 bm.to_mesh(me);bm.free()
 for j,m in enumerate(me.materials):
  if m.name.startswith('中空玻璃'):me.materials[j]=lowe
 print('OPENINGS',o.name,len(remove)//8,flush=True)
C=next(c for c in s.collection.children if c.name.startswith('01  '))
for o in list(C.objects):
 if o.name.startswith('Y 型'):unlink(o)
 else:edit_outer(o)
C=next(c for c in s.collection.children if c.name.startswith('11A '))
for o in list(C.objects):
 unlink(o)
C.name='11A  图书馆  |  外墙逐块砌体'
run('palette')
run('envelope')
run('kit')
run('structure')
run('atrium')
run('rooms')
run('wings')
run('finishes')
run('cameras')
run('landmarks')
run('crossing')
flush('收尾')
bpy.context.view_layer.update()
# Keep the original exterior lighting and 20 cameras accessible. New camera poses carry their own exposure.
s.name='东北大学 · 浑南校区 | 图书馆'
s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('21 '))
s.view_settings.exposure=s.camera['ev']
s.cycles.samples=1024;s.cycles.adaptive_min_samples=48;s.cycles.adaptive_threshold=.009;s.cycles.max_bounces=12;s.cycles.diffuse_bounces=6
s.cycles.transparent_max_bounces=24;s.cycles.sample_clamp_indirect=12
s.render.image_settings.compression=25
s.render.filepath='//Library-Render'
s['library_bricks']=bricks
s['library_levels']='1F +1.00 / 2F +5.85 / 3F +10.94 / 4F +15.53 / 5F +20.12 m'
s['library_note']='中国建筑设计研究院本土设计研究中心公开剖面与摄影、东北大学图书馆分区图。地上五层艺术重建，非测绘。'
s['library_interior_library_only']=False
s['library_lights']=len([o for o in s.objects if o.type=='LIGHT' and o.name.startswith('馆内')])
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  v=ar.spaces.active;v.clip_start=.025;v.clip_end=9500;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=9
  v.region_3d.view_location=origin+Vector((0,0,11));v.region_3d.view_distance=25;v.overlay.show_overlays=False
deps=bpy.context.evaluated_depsgraph_get()
for t in list(bpy.data.objects):
 if t.type=='FONT' and t.name.startswith('导视'):
  data=bpy.data.meshes.new_from_object(t.evaluated_get(deps))
  a=bpy.data.objects.new(t.name,data);t.users_collection[0].objects.link(a);a.matrix_world=t.matrix_world.copy();unlink(t)
bpy.data.orphans_purge(do_recursive=True)
bpy.data.texts.load(str(base/'SOURCES.txt'))
bpy.ops.file.pack_all()
print('RESULT',bricks,len(s.objects),s['library_lights'],flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(base/'NEU-Hunnan.blend'),compress=True)

