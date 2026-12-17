"""Export camera orientation for the standalone map without altering the file."""
import bpy, math, json
from mathutils import Vector
from pathlib import Path
out={}
scene=bpy.context.scene
for o in scene.objects:
 if o.type!='CAMERA':continue
 i=int(o.name.split(' ·')[0])
 loc=o.matrix_world.translation
 direction=(o.matrix_world.to_quaternion() @ Vector((0.,0.,-1.))).normalized()
 tilt=math.degrees(math.asin(max(-1.,min(1.,direction.z))))
 heading=(math.degrees(math.atan2(direction.x,direction.y))%360)if abs(tilt)<89.95 else None
 ortho=round(o.data.ortho_scale,4)if o.data.type=='ORTHO'else None
 out[i]={'name':o.name, 'position':[round(f,5)for f in loc],'vertical_shift':round(o.data.shift_y,5),'heading':round(heading,3)if heading is not None else None,'tilt':round(tilt,3),'lens':round(o.data.lens,3),'ortho':ortho,'sun_az_deg':round(o['az'],3),'sun_el_deg':round(o['el'],3)}
assert sorted(out)==list(range(1,427))
print('READ VIEWS',len(out),'orthos',[(i,q['ortho'])for i,q in sorted(out.items())if q['ortho']])
path=Path(__file__).resolve().parents[1]/'info'/(Path(bpy.data.filepath).stem+'-cameras.json')
path.write_text(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=1))
