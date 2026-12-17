import bpy, json, os
from pathlib import Path
s=bpy.context.scene
trees=next(c for c in s.collection.children if c.name.startswith('10 '))
proxies=next(c for c in s.collection.children if c.name.startswith('13 '))
base=[o for o in s.objects if o.type=='MESH' and not o.hide_render and not o.name.startswith('轻量树冠')]
meshes={o.data for o in base}
d=dict(west_triangles=s['west_triangles'],clearance_removed=s['plants_removed_for_clearance'],remaining_path_conflicts=s['path_conflicts'],blender=bpy.app.version_string,project=s.name,objects=len(s.objects),collections=len(s.collection.children),cameras=sorted(o.name for o in s.objects if o.type=='CAMERA'),images=sum(i.source=='FILE' for i in bpy.data.images),unpacked=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file],external_libraries=len(bpy.data.libraries),trees=len(trees.objects),bricks=s['brick_count'],materials=len(bpy.data.materials),mesh_polygons_before_modifiers=sum(len(m.polygons) for m in meshes),mesh_triangles_before_modifiers=sum(len(m.loops)-2*len(m.polygons)for m in meshes),planar_scale=s.unit_settings.scale_length,viewport_only_proxies=proxies.hide_render,render_full_trees=not trees.hide_render,proxies_dims=[[round(c,2)for c in o.dimensions] for o in proxies.objects],renders=[s.render.resolution_x,s.render.resolution_y],samples=s.cycles.samples)
d.update(library_bricks=s['library_bricks'],library_volumes=s['library_volumes'],library_lights=s['library_lights'],default_camera=s.camera.name,default_samples=s.cycles.samples)
print(json.dumps(d,indent=2,ensure_ascii=False))
Path('model.json').write_text(json.dumps(d,indent=2,ensure_ascii=False))
assert not d['unpacked'] and not d['external_libraries'] and d['render_full_trees'] and len(d["cameras"])==38 and d['remaining_path_conflicts']==0 and d['bricks']>400000
