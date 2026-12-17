"""Open the saved project without startup scripts. Check file dependencies and the built-in light presets."""
from pathlib import Path
import bpy,math,json
root=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
tag=Path(bpy.data.filepath).stem
r={}
def foreign(item):
 return bool(getattr(item,'filepath',None))and getattr(item,'filepath','')!='<builtin>'and not getattr(item,'packed_file',None)
r['dependencies']={n:[q.name for q in getattr(bpy.data,n) if foreign(q)]for n in ['images','fonts','sounds','libraries','movieclips','volumes','cache_files']}
r['relative_output']=scene.render.filepath.startswith('//')
r['autostart']=[t.name for t in bpy.data.texts if t.use_module]
r['packed_image_count']=sum(bool(i.packed_file)for i in bpy.data.images)
r['embedded_texts']=[t.name for t in bpy.data.texts if t.name.startswith(('00','01','02'))]
r['default']=scene.camera.name
r['aspect']=[scene.render.resolution_x,scene.render.resolution_y]
cameras=sorted([int(o.name.split(' ·')[0])for o in scene.objects if o.type=='CAMERA'])
r['cameras']={'n':len(cameras),'missing':sorted(set(range(1,427))-set(cameras)),'duplicates':sorted(set(k for k in cameras if cameras.count(k)>1))}
r['compositor']=scene.use_nodes and scene.render.use_compositing
r['view_switch']=[]
code=bpy.data.texts['01 · 选择机位和光照.py'].as_string()
scope={'__name__':'view_settings'}
exec(compile(code,'embedded.py','exec'),scope)
for i in (47,14,11,24,103,146,414,309,415,421,47):
 cam=scope['show'](i,scene)
 sun=bpy.data.objects['九月 · 太阳']
 lights=bpy.data.collections.get('48  田径场  |  夜场辅灯与窗光')
 r['view_switch'].append([cam.name,scene.render.resolution_x,scene.render.resolution_y,round(scene.view_settings.exposure,4),round(sun.data.energy,5),bool(lights and not lights.hide_render),round(sum(o.data.energy for o in scene.objects if o.type=='LIGHT' and o.name.startswith('馆内')),4)])
r['round_trip']=r['view_switch'][0]==r['view_switch'][-1]
(root/'info'/(tag+'-package.json')).write_text(json.dumps(r,ensure_ascii=False,indent=1))
print('CHECK PACK',r['dependencies'],r['cameras'],r['relative_output'],r['round_trip'],flush=True)
