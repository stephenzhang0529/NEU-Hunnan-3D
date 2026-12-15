# Keep the full-detail trees in final rendering; use a separate lighter canopy in the interactive solid view.
import bmesh
from mathutils.bvhtree import BVHTree
col('13  树冠预览  |  仅视口')
b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=1,radius=1.0);b.verts.index_update()
ico=[v.co.copy() for v in b.verts];ifs=[tuple(v.index for v in f.verts)for f in b.faces];b.free()
proxy=[make('预览树冠%d'%j,c)for j,c in enumerate([(.085,.178,.053),(.14,.236,.063),(.124,.171,.036),(.057,.12,.069)])]
exec(compile(open('clearance.py').read(),'clearance.py','exec'))
skipped=[];plants=0;cleared=0
for o in list(vegcoll.objects):
 x,y,z=o.location;h=o.scale.z*max(t[2]for t in o.bound_box);r=o.scale.x*(o.bound_box[6][0]-o.bound_box[0][0])*.476
 if hypot(x+345,max(0,abs(y-43)-42.2))<49.8 or (-398<x<-292 and 225<y<389) or (65<x<90 and 152<y<248 and x<81) or (147<x<185 and 197<y<203) or (abs(x-34)<12 and 74<y<147):
  skipped.append(o);continue
 if obstruction(x,y,h):
  skipped.append(o);cleared+=1;continue
 plants+=1
 B.add([(x+p.x*r,y+p.y*r,z+h*(.65+p.z*.35))for p in ico],ifs,pick(proxy))
 if h>2.4:box(x,y,z,.177,.177,h*.55,wood)
 if plants%3000==0:flush('轻量树冠')
if skipped:bpy.data.batch_remove(ids=skipped)
flush('轻量树冠')
print('CLEARANCE',cleared,flush=True)
s['plants_removed_for_clearance']=cleared
s['path_conflicts']=sum(blocked(o.location.x,o.location.y,.42)for o in vegcoll.objects if abs(o.location.x)<449 and abs(o.location.y)<545)
print('PATH CONFLICTS',s['path_conflicts'],flush=True)
vegcoll.hide_viewport=True;C.hide_render=True
s['tree_instances']=plants
s['brick_count']=total_bricks+extra+wrap
print('TREES',plants,'BRICKS',s['brick_count'],flush=True)
# Match hero lighting in the saved scene
sunangle(-36,21);sun.data.color=(1,.749,.524)
s.render.resolution_x=7680;s.render.resolution_y=4320
s.cycles.samples=2048;s.cycles.adaptive_threshold=.004;s.cycles.adaptive_min_samples=96
s.render.image_settings.compression=32
s.render.stamp_note_text='Map data © OpenStreetMap contributors | CC0 materials from Poly Haven'
s.render.use_stamp_note=True
s.render.filepath='//renders/NEU'
