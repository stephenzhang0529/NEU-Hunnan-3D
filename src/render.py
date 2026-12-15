import bpy,os,sys,math
from mathutils import Vector
from pathlib import Path
from math import sin,cos,radians
s=bpy.context.scene
i=int(sys.argv[-1]);gpu=int(os.getenv('GPU','0'))
# Prefer OptiX where available. A CPU-only system can also render the gallery.
p=bpy.context.preferences.addons['cycles'].preferences
gpus=[]
if os.getenv('DEVICE','AUTO').upper()!='CPU':
 try:
  p.compute_device_type='OPTIX'
  p.refresh_devices()
  gpus=[d for d in p.devices if d.type=='OPTIX']
 except (TypeError,RuntimeError):
  pass
if gpus:
 if not 0 <= gpu < len(gpus):raise SystemExit('Invalid OptiX index')
 for d in p.devices:d.use=False
 gpus[gpu].use=True
 s.cycles.device='GPU'
else:
 s.cycles.device='CPU'
s.cycles.use_auto_tile=False
s.cycles.use_denoising=True;s.cycles.denoising_use_gpu=bool(gpus);s.cycles.denoiser='OPENIMAGEDENOISE'
s.cycles.samples=int(os.getenv('SPP','12'));s.cycles.adaptive_min_samples=min(s.cycles.samples,int(os.getenv('MIN','64')))
s.cycles.adaptive_threshold=float(os.getenv('NOISE','.012'))
s.render.resolution_x=int(os.getenv('PX','1024'));s.render.resolution_y=9*s.render.resolution_x//16
s.camera=c=next((o for o in s.objects if o.type=='CAMERA' and o.name.startswith('%02d'%i)),None)
if c is None:raise SystemExit('Camera not available in this build')
if i in (29,30):s.render.resolution_y=round(132*s.render.resolution_x/152)
az,el=c['az'],c['el'];sun=bpy.data.objects['九月 · 太阳']
sun.rotation_euler=(-Vector((cos(radians(az))*cos(radians(el)),sin(radians(az))*cos(radians(el)),sin(radians(el))))).to_track_quat('-Z','Y').to_euler()
s.world.node_tree.nodes['天光方位'].inputs['Rotation'].default_value[2]=radians(-34-az)
if el<26:sun.data.color=(1,.749,.524)
if i<=20:s.view_settings.exposure=.04
if i in [3,5,6,7]:s.node_tree.nodes['透视起点'].inputs[1].default_value={3:1020,5:303,6:168,7:275}[i]
if i<=20 or i>=29:
 for ob in s.objects:
  if ob.type=='LIGHT' and ob.name.startswith('馆内'):ob.data.energy*=.152
 for mt in bpy.data.materials:
  if mt.name.startswith(('暖白色筒灯','暖白线形灯','白光格栅灯','屏幕 · 暖白')):
   mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value*=.177
if i==14:exec(open('night.py').read())
s.view_settings.exposure=c.get('ev',.04)+float(os.getenv('EV','0'))
if os.getenv('DETAIL'):exec(open('detail.py').read())
mode="details" if os.getenv("DETAIL") else os.getenv("MODE","preview")
if mode not in ('preview','masters','details'):raise SystemExit('Unknown MODE')
Path(mode).mkdir(exist_ok=True)
if mode=='details':
 s.render.image_settings.file_format="JPEG";s.render.image_settings.quality=99
if mode=='preview':
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.cycles.max_bounces=7
s.render.filepath=str(Path.cwd()/mode/('%02d'%i))
s.render.stamp_note_text='Map data © OpenStreetMap contributors | CC0 materials from Poly Haven'
s.render.use_stamp_note=True
print('OUTPUT',c.name,s.cycles.samples,s.render.resolution_x,flush=True)
bpy.ops.render.render(write_still=True)
