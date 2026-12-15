"""From the saved campus copy, extract a standalone at the local building centre."""
import json,bpy,os
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
def audit(path):
 meshes={o.data for o in s.objects if o.type=='MESH' and not o.hide_render}
 data=dict(project=s.name,library_bricks=s['library_bricks'],library_volumes=s['library_volumes'],library_lights=s['library_lights'],
 objects=len(s.objects),collections=len(s.collection.children),cameras=sorted(o.name for o in s.objects if o.type=='CAMERA'),images=sum(i.source=='FILE' for i in bpy.data.images),
 unpacked=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file],external_libraries=len(bpy.data.libraries),
 triangles_before_modifiers=sum(len(m.loops)-2*len(m.polygons)for m in meshes),
 chairs=sum(o.name.startswith('橡木阅览椅')for o in s.objects),shelves=sum(o.name.startswith('双面书架')for o in s.objects),
 hall_seats=sum(o.name.startswith('报告厅 · 软包')for o in s.objects),materials=len(bpy.data.materials))
 assert not data['external_libraries']and not data['unpacked']
 Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2))
 print(path,data['objects'],data['triangles_before_modifiers'],data['hall_seats'],flush=True)
audit('campus.json')
keep=[c for c in s.collection.children if c.name.startswith(('01  ','11A  ','11E  ','16','17','18','19'))]
sun=bpy.data.objects['九月 · 太阳'];keep[-1].objects.link(sun)
for col in list(s.collection.children):
 if col not in keep:s.collection.children.unlink(col)
bpy.data.orphans_purge(do_recursive=True)
for o in list(s.objects):
 if o.name.startswith('校门铭文'):bpy.data.objects.remove(o,do_unlink=True)
 else:o.location-=Vector((34,200,0))
for key in ['brick_count','plants_removed_for_clearance','tree_instances','west_triangles','path_conflicts']:
 if key in s:del s[key]
s['library_interior_library_only']=True
s.name='浑南校区 · 图书馆独立工程'
s['project']='建筑中心为原点，+Y 朝北。并入原校园时平移 (34, 200, 0) 米。'
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  ar.spaces.active.region_3d.view_location=(0,0,11)
for mat in bpy.data.materials:
 if mat.use_nodes and mat.node_tree.nodes.get('图书馆中心'):
  mat.node_tree.nodes['图书馆中心'].inputs[1].default_value=(0,0,15.5)
bpy.context.view_layer.update();bpy.data.orphans_purge(do_recursive=True)
audit('library.json')
assert len([o for o in s.objects if o.type=='CAMERA'])==8
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'Library.blend'),compress=True)
