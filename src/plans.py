import os,bpy,sys
from pathlib import Path
s=bpy.context.scene
i=int(sys.argv[-1])
prefs=bpy.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
for d in prefs.devices:d.use=False
d=next(x for x in prefs.devices if x.type=='OPTIX');d.use=True
s.cycles.device='GPU';s.cycles.use_auto_tile=False;s.cycles.use_denoising=True;s.cycles.denoising_use_gpu=True
s.cycles.samples=int(os.getenv('SPP','48'));s.cycles.adaptive_min_samples=min(12,s.cycles.samples);s.cycles.adaptive_threshold=.035
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
s.render.resolution_x=s.render.resolution_y=int(os.getenv('PX','2400'))
s.view_settings.exposure=.38
z=[1,5.85,10.94,15.53,20.12][i-1]
s.use_nodes=False
c=s.camera;c.data.type='ORTHO';c.data.ortho_scale=97;c.location=(0,0,60);c.rotation_euler=(0,0,0)
c.data.shift_x=0;c.data.shift_y=0;c.data.clip_start=60-z-2.337
s.render.film_transparent=True
s.render.filepath=str(Path.cwd()/os.getenv('MODE','views')/('floor%d.jpg'%i))
print('FLOOR',i,c.data.clip_start,flush=True)
bpy.ops.render.render(write_still=True)
