"""Refresh requested saved views in a separate file. Leaves the input and every mesh untouched."""
from pathlib import Path
import bpy,sys,os,math
from mathutils import Vector
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from shots import setup_views
s=bpy.context.scene
assert s.get('field_study')
path=Path(bpy.data.filepath)
dest=Path(os.environ['SAVE']).resolve()
assert dest!=path and not dest.exists()
only=set(map(int,os.environ['UPDATE_VIEWS'].split()))
def state():
    return {int(o.name.split(' ·')[0]):(tuple(o.location),tuple(o.rotation_euler),o.data.lens,o.data.shift_y,o.get('az'),o.get('el'),o.get('fog'),o.get('ev'))for o in s.objects if o.type=='CAMERA'}
original=state()
setup_views(s,only=only)
bpy.context.view_layer.update()
new=state()
diff={i for i,q in new.items()if q!=original[i]}
assert diff and diff<=only and len(new)==len(original)==426
view=next(o for o in s.objects if o.name.startswith('311 · ')and o.type=='CAMERA')
r=view.matrix_world.to_quaternion()@Vector((0,0,-1))
pick=view.matrix_world.translation+r*((.121-view.location.z)/r.z)
d=min(math.hypot(o.location.x-pick.x,o.location.y-pick.y) for o in s.objects if o.name.startswith('道路 · 雨水篦'))
assert d<.0002,d
print('FRAMING',diff,'DRAIN_MM',round(d*1000,5),new[311],flush=True)
dest.parent.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.save_as_mainfile(filepath=str(dest),relative_remap=False,compress=True)
