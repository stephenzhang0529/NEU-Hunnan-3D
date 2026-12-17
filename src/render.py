import bpy,os,sys,time
from mathutils import Vector
from math import sin,cos,radians
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(here))
from shots import setup_views
s=bpy.context.scene
setup_views(s)
ids=list(map(int,sys.argv[sys.argv.index('--')+1:]))
gpu=int(os.getenv('GPU','0'));out=root/os.getenv('OUT','preview');out.mkdir(parents=True,exist_ok=True)
use_cpu=os.environ.get('ATLAS_CPU','0')=='1'
if not use_cpu:
    p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
    gpus=[d for d in p.devices if d.type=='OPTIX']
    d=gpus[gpu] if len(gpus)>1 else gpus[0]
    for e in p.devices:e.use=(e.id==d.id)
    print('DEVICE',gpu,d.name,d.id,flush=True)
else:print('DEVICE CPU',flush=True)
s.render.engine='CYCLES'
s.cycles.device='CPU' if use_cpu else 'GPU';s.cycles.use_auto_tile=False
s.cycles.use_denoising=True;s.cycles.denoising_use_gpu=not use_cpu;s.cycles.denoiser='OPENIMAGEDENOISE'
s.cycles.samples=int(os.getenv('SPP','16'));s.cycles.adaptive_min_samples=min(s.cycles.samples,int(os.getenv('MIN','40')))
s.cycles.adaptive_threshold=float(os.getenv('NOISE','.009'))
s.cycles.max_bounces=int(os.getenv("BOUNCE","9"))
s.cycles.transparent_max_bounces=16;s.cycles.transmission_bounces=7
s.render.use_persistent_data=True;s.render.use_stamp=False
s.render.resolution_x=int(os.getenv('PX','1152'));s.render.resolution_percentage=100
s.render.use_border=False
s.render.image_settings.file_format=os.getenv('FMT','JPEG');s.render.image_settings.quality=98;s.render.image_settings.color_mode='RGB'
from view_settings import show
if 14 in ids and not bpy.data.collections.get('48  田径场  |  夜场辅灯与窗光'):
    from floodlights import install
    install(s)
for i in ids:
    start=time.monotonic()
    if os.getenv("ATLAS"):
        s.render.resolution_x={414:5120,67:2166}.get(i,int(os.getenv('PX','3840')))
    c=show(i,s,float(os.getenv('EV','0')))
    if os.getenv("ATLAS"):
        # More path samples for artificial light, dark brass and deep glazing.
        interior=415<=i<=426 or 21<=i<=28 or i in (14,64,65,217,218,219,221,222,237,238) or any(a<=i<=b for a,b in ((72,75),(92,109),(112,151),(168,175),(184,192),(203,206),(241,248),(257,272),(284,296),(297,305)))
        s.cycles.use_adaptive_sampling=True
        detail=415<=i<=426 or 184<=i<=192 or i in (134,142,145,146,166,169,194,198,200,298,304)
        s.cycles.samples=384 if detail else (256 if interior else 192)
        s.cycles.adaptive_min_samples=112 if detail else (80 if interior else 56)
        s.cycles.adaptive_threshold=.0045 if detail else (.0058 if interior else .0065)
    s.render.filepath=str(out/('%02d'%i))
    print('OUTPUT',c.name,s.cycles.samples,s.render.resolution_x,flush=True)
    bpy.ops.render.render(write_still=True)
    print('DONE',i,round(time.monotonic()-start,2),flush=True)
