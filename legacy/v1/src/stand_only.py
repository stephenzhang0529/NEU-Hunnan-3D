import bpy,os
from mathutils import Vector,Matrix
from pathlib import Path
s=bpy.context.scene
# Work on a fresh in-memory copy of the open project and save under a new path.
keep=[c for c in s.collection.children if c.name.startswith('14 · 西看台') and '05　场灯' not in c.name]
light=bpy.data.objects['九月 · 太阳'];keep[0].objects.link(light)
for col in list(s.collection.children):
 if col not in keep:s.collection.children.unlink(col)
s.name='浑南校区 · 西看台独立构件'
del s['brick_count'],s['tree_instances'],s['plants_removed_for_clearance'],s['path_conflicts']
s['project']='西看台独立构件。以建筑中部为原点，+X 朝场内。依据现场视频重建外观，实际尺寸与构造未测量。'
for o in list(s.objects):
 if o.type=='MESH':
  o.data.transform(Matrix.Translation(Vector((402,-43,0))))
 elif o.type=='CAMERA':
  if o.name.startswith('14'):bpy.data.objects.remove(o,do_unlink=True)
  else:o.location+=Vector((402,-43,0))
s.camera=c=bpy.data.objects.new('00 · 西看台全貌',bpy.data.cameras.new('西看台全貌'));keep[-1].objects.link(c)
c.data.type='ORTHO';c.data.ortho_scale=106
c.location=(72,-37,33);c.rotation_euler=(Vector((0,0,7))-c.location).to_track_quat('-Z','Y').to_euler()
c.data.clip_start=.1;c.data.clip_end=700
s.render.resolution_x=5120;s.render.resolution_y=2880;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.filepath='//WestStand.png';s.use_nodes=False
s.cycles.samples=512;s.cycles.adaptive_threshold=.008
s.render.stamp_note_text='Northeastern University, Hunnan Campus - West Stand | Model reconstruction'
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  v=ar.spaces.active;v.region_3d.view_distance=75;v.region_3d.view_location=(0,0,7)
  v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=8;v.clip_start=.01;v.clip_end=900
bpy.context.view_layer.update()
for col in list(bpy.data.collections):
 if col not in keep and col.users==0:bpy.data.collections.remove(col)
bpy.data.orphans_purge(do_recursive=True)
s['west_triangles']=sum(len(o.data.loops)-2*len(o.data.polygons) for o in s.objects if o.type=='MESH')
print('ISOLATED',len(s.objects),s['west_triangles'],[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.packed_file])
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'WestStand.blend'),compress=True)
