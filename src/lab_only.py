import bpy
from pathlib import Path
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
keep=next(k for k in s.collection.children if k.name.startswith('03D'))
keep.objects.link(s.objects['九月 · 太阳'])
s.camera=next(o for o in keep.objects if o.type=='CAMERA'and o.name.startswith('36'))
for c in list(s.collection.children):
 if c!=keep:s.collection.children.unlink(c)
bpy.data.orphans_purge(do_recursive=True)
for t in list(s.keys()):del s[t]
s.name='浑南 · 1号综合实验楼 B 座'
s['说明']='按 2025 年 8 月批前公示和基建处鸟瞰重建设计外观。原校园坐标。机位 36 至 38。'
s.render.filepath='//LabB';s.view_settings.exposure=.04
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  v=ar.spaces.active;v.region_3d.view_location=(395,331,17);v.region_3d.view_distance=152;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=7
bpy.context.view_layer.update()
assert len([o for o in s.objects if o.type=='CAMERA'])==3
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
bpy.ops.wm.save_as_mainfile(filepath=str(Path.cwd()/'LabB.blend'),compress=True)
