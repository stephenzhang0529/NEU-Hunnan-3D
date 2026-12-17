"""Extract the two southern buildings with separate editable architectural units."""
import bpy,json,hashlib,struct,os,sys
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
path=Path.cwd()/'SouthBuildings.blend'
meta=Path.cwd()/'south.json'
def signature(objs):
 h=hashlib.sha256();n=0
 for o in objs:
  me=o.data
  for p in me.polygons:
   h.update(me.materials[p.material_index].name.encode()+b'\0')
   h.update(struct.pack('<I',len(p.vertices)))
   for v in p.vertices:h.update(struct.pack('<3f',*me.vertices[v].co))
   n+=1
 return n,h.hexdigest()
C=[next(c for c in s.collection.children if c.name.startswith(n))for n in ('03B','03C')]
def verify(data):
 for k,c in enumerate(C):
  row=data[k]
  meshes=[bpy.data.objects[n]for n in row['objects']]
  assert set(meshes)==set(c.objects)
  for o in meshes:assert o.matrix_world.is_identity
  count,h=signature(meshes)
  assert h==row['sha256']and count==row['faces']
  print('MATCH',row['name'],len(meshes),count,h,flush=True)
 assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
 assert not bpy.data.libraries
 assert len([o for o in s.objects if o.type=='CAMERA'])==4
if Path(bpy.data.filepath).name==path.name:
 verify(json.loads(meta.read_text()))
else:
 data=[]
 for k,c in enumerate(C):
  for o in list(c.objects):
   if not o.name.startswith(('一号教学楼 · 切角教室','学生中心 · 分级屋面')):c.objects.unlink(o)
  assert len(c.objects)==1,[o.name for o in c.objects]
  original=c.objects[0];me=original.data
  count,h=signature([original])
  row=dict(name=c.name,faces=count,sha256=h,objects=[]);data.append(row)
  def zrange(p):
   zs=[me.vertices[i].co.z for i in p.vertices]
   return min(zs),max(zs)
  if k==0:
   starts=[p.index for p in me.polygons if len(p.vertices)==8 and all(abs(z-6.26)<.001 for z in zrange(p))]
   print('TEACH',starts,flush=True);assert len(starts)==10
   e=next(p.index for p in me.polygons if p.index>starts[-1]and zrange(p)[0]<6.24)
   starts=[0]+starts+[e]
   names=['00  南东教学翼与底座']+['%02d  阶梯教室 · '%(i+1)+n for i,n in enumerate(['西北单元','北排第二组','北排第三组','北排第四组','中排西组','中排中组','中排东组','西排北组','西排南组','西南短屋脊'])]+['11  通风构件与内院']
  else:
   starts=[p.index for p in me.polygons if len(p.vertices)>=4 and all(abs(z-.01)<.0001 for z in zrange(p))]
   print('CENTER',starts,flush=True);assert len(starts)==4
   e=next(p.index for p in me.polygons if p.index>starts[-1]and zrange(p)[0]>27.)
   starts.append(e)
   names=['A  南侧主楼 · 五层','B  东侧大厅 · 四层','C  北翼 · 三层','D  平台与底座','E  天窗、桁架与细部']
  for a,b,nm in zip(starts,starts[1:]+[len(me.polygons)],names):
   verts=[];faces=[];mats=[];indices={}
   for pi in range(a,b):
    p=me.polygons[pi];f=[];mats.append(p.material_index)
    for v in p.vertices:
     if v not in indices:indices[v]=len(verts);verts.append(me.vertices[v].co[:])
     f.append(indices[v])
    faces.append(f)
   m=bpy.data.meshes.new(nm);m.from_pydata(verts,[],faces)
   for mat in me.materials:m.materials.append(mat)
   m.polygons.foreach_set('material_index',mats);m.update()
   o=bpy.data.objects.new(nm,m);c.objects.link(o);row['objects'].append(o.name)
  bpy.data.objects.remove(original,do_unlink=True)
 rig=bpy.data.collections.new('摄影机 29 至 32 与太阳');s.collection.children.link(rig)
 rig.objects.link(s.objects['南区双楼 · 机电检修带与风管'])
 for o in list(s.objects):
  if (o.type=='CAMERA' and o.name[:2] in ('29','30','31','32'))or o.name=='九月 · 太阳':
   rig.objects.link(o)
   if o.type=='CAMERA'and o.name.startswith('29'):s.camera=o
 for c in list(s.collection.children):
  if c not in C+[rig]:s.collection.children.unlink(c)
 bpy.data.orphans_purge(do_recursive=True)
 for key in list(s.keys()):
  if key not in ['geodata']:del s[key]
 s['说明']='一号教学楼与学生活动中心。保留校园坐标，+Y 向北。相机 29/30 正上方，31/32 西北俯瞰。'+ '地面、植被、相邻楼宇在完整校园工程中。'
 s.name='浑南 · 南区双楼'
 s.render.resolution_x=3800;s.render.resolution_y=3300;s.render.filepath='//South-Render'
 s.view_settings.exposure=.04
 for ar in bpy.context.screen.areas:
  if ar.type=='VIEW_3D':
   v=ar.spaces.active;v.region_3d.view_location=(128,-129,10);v.region_3d.view_distance=155;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=5
 bpy.context.view_layer.update()
 verify(data);meta.write_text(json.dumps(data,ensure_ascii=False,indent=2))
 bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True)
