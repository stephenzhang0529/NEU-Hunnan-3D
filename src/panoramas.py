"""360-degree street views from the saved 07R geometry. Run in Blender, without saving changes.
Set PANO_SURVEY=1 for the floor and clearance check. Subsequent render jobs use those measured elevations.
"""
from pathlib import Path
import sys,math,os,time,json
import bpy
from mathutils import Vector
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'src'))
from view_settings import show
sc=bpy.context.scene
report=base/'info'/'lookout-floors.json'
def read(path):return json.loads(path.read_text())
items=read(base/'info'/'lookouts7.json')
assert len(items)==42 and sc.get('field_study')
def survey():
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    bounds=[]
    for o in sc.objects:
        if o.type!='MESH' or o.hide_render or not o.data.polygons:continue
        T=o.matrix_world
        v=[T@Vector(p) for p in o.bound_box]
        x,y,z=zip(*v)
        if min(z)>3.0 or max(z)<-.4:continue
        bounds.append((min(x)-1.,max(x)+1.,min(y)-1.,max(y)+1.,o))
    print('GROUND BOUNDS',len(bounds),flush=True)
    results=[]
    for row in items:
        k=row['i'];x=row['x'];y=row['y']
        nearby=[o for a,b,c,d,o in bounds if a<x<b and c<y<d]
        hits=[]
        for ob in nearby:
            T=ob.matrix_world.copy();Q=T.inverted_safe()
            p=Vector((x,y,.95));v=Q.to_3x3()@Vector((0,0,-1))
            if v.length<1e-7:continue
            ok,loc,normal,face=ob.ray_cast(Q@p,v.normalized(),distance=1.36*v.length,depsgraph=deps)
            if ok:hits.append((round((T@loc).z,6),ob.name))
        hits.sort(reverse=True)
        if not hits:raise ValueError('No surface at '+repr(row))
        floor,ground=hits[0]
        eye=Vector((x,y,floor+row['height']))
        near=[]
        for ob in nearby:
            T=ob.matrix_world.copy();Q=T.inverted_safe()
            ok,loc,normal,face=ob.closest_point_on_mesh(Q@eye,distance=max(v.length for v in Q.to_3x3().col)*1.45,depsgraph=deps)
            if not ok:continue
            dist=(T@loc-eye).length
            if dist<1.0:near.append([round(dist,4),ob.name])
        out=dict(**row,z=round(eye.z,6),floor=floor,base=ground,near=sorted(near),candidates=len(nearby))
        print('POS',k,ground,round(floor,4),len(nearby),near[:2],flush=True)
        results.append(out)
    report.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print('CLEARANCE',[(r['i'],r['near'])for r in results if r['near']],flush=True)

def render():
    src=read(report)
    assert len(src)==42
    assert all(all(q[k]==v for k,v in p.items()) for p,q in zip(items,src)), 'Resurvey the camera locations after any change'
    selected=[int(x) for x in sys.argv[sys.argv.index('--')+1:]] if '--' in sys.argv else []
    assert selected and all(1<=x<=len(src)for x in selected)
    folder=base/os.getenv('OUT','raw/panoramas');folder.mkdir(exist_ok=True,parents=True)
    C=sc.cycles;cfg=sc.render
    if os.getenv('CPU'):
        C.device='CPU';C.denoising_use_gpu=False
    else:
        p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
        gpus=[e for e in p.devices if e.type=='OPTIX']
        gpu=int(os.getenv('GPU','0'))
        d=gpus[gpu] if len(gpus)>1 else gpus[0]
        for e in p.devices:e.use=e.id==d.id
        print('DEVICE',gpu,d.name,d.id,flush=True)
        C.device='GPU';C.denoising_use_gpu=True
    cfg.engine='CYCLES'
    C.use_auto_tile=False;C.denoiser='OPENIMAGEDENOISE';C.use_denoising=True
    C.samples=int(os.getenv('SPP','256'));C.use_adaptive_sampling=True
    C.adaptive_min_samples=min(C.samples,int(os.getenv('MIN','68')))
    C.adaptive_threshold=float(os.getenv('NOISE','.006'))
    C.max_bounces=10;C.transparent_max_bounces=16;C.transmission_bounces=7
    cfg.use_border=False;cfg.use_stamp=False;cfg.use_persistent_data=True;cfg.resolution_percentage=100
    cfg.image_settings.file_format='JPEG';cfg.image_settings.quality=98;cfg.image_settings.color_mode='RGB'
    lens=bpy.data.cameras.new('街景 · 经纬全景')
    lens.type='PANO';lens.panorama_type='EQUIRECTANGULAR'
    lens.clip_start=.035;lens.clip_end=5000
    cam=bpy.data.objects.new('街景 · 临时相机',lens);sc.collection.objects.link(cam)
    # Camera looks north at u=0.5. Positive yaw runs east.
    cam.rotation_euler=(math.pi/2,0.,0.)
    width=int(os.getenv('PX','8192'))
    assert width%2==0
    for n in selected:
        start=time.monotonic();r=src[n-1]
        light=r['light'];show(light,sc)
        cfg.resolution_x=width;cfg.resolution_y=width//2
        cam.location=(r['x'],r['y'],r['z'])
        cam.name='P%02d · '%n+r['title']
        sc.camera=cam
        cfg.filepath=str(folder/('%02d'%n))
        print('OUTPUT',cam.name,width,C.samples,flush=True)
        bpy.ops.render.render(write_still=True)
        print('DONE',n,round(time.monotonic()-start,2),flush=True)
if os.getenv('PANO_SURVEY'):survey()
else:render()
