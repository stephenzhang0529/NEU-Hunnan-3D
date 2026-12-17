"""Inspect the saved campus, without relying on generation-time counts."""
from pathlib import Path
import bpy,json,math
from mathutils import Vector
s=bpy.context.scene
fac=json.loads(Path('fenestration.json').read_text())
actual=[];counts={}
for o in s.objects:
 if o.type!='MESH' or not any(t.name.startswith('11A ') for t in o.users_collection):continue
 d=o.data
 for poly in d.polygons:
  mt=d.materials[poly.material_index]
  if not mt.name.startswith('图书馆 · 蓝灰低辐射'):continue
  v=[o.matrix_world@d.vertices[i].co-Vector((34,200,0)) for i in poly.vertices]
  x,y,z=zip(*v)
  if max(z)-min(z)<1.9:continue
  if abs(sum(x)/4)>45.7 and max(y)-min(y)>2.8 and abs(sum(y)/4)>17:
   g=1 if sum(x)>0 else -1
   result=('EW',g,g*sum(y)/4)
  elif abs(sum(y)/4)>45.7 and max(x)-min(x)>2.8 and abs(sum(x)/4)>7:
   g=1 if sum(y)>0 else -1
   result=('NS',g,-g*sum(x)/4)
  else:continue
  if max(abs(sum(x)/4),abs(sum(y)/4))<46.:continue
  actual.append((*result,min(z),max(z)))
assert len(actual)==216,len(actual)
levels=fac['levels'];errors=[]
for a,g,j,u,lo,hi in fac['panes']:
 match=[(l,r) for tag,k,v,l,r in actual if tag==a and k==g and abs(v-u)<.004 and abs(lo-l)<.003 and abs(r-hi)<.003]
 if len(match)!=1 or not (levels[j]<lo<hi<levels[j+1]-.34):errors.append((a,g,j,u))
 counts[str(j+1)]=counts.get(str(j+1),0)+1
assert not errors,errors[:5]
fences=[o for o in s.objects if o.name.startswith('田径场围网')]
assert len(fences)==8 and all(abs(o.dimensions.z-2.)<.001 for o in fences)
g=bpy.context.evaluated_depsgraph_get()
def cast(p,v,dist):
 hit,h,n,i,o,t=s.ray_cast(g,p,v,distance=dist)
 return (o.name if hit else None,h)
bridge=[]
for j in range(81):
 x=-21.795+j*43.59/80;y=-179.62-.023*x-.68*(x/21.82)**2
 name,p=cast((31.89+x,y+.165,4.8),(0,0,-1),5)
 bridge.append((name,p.z))
assert all(k and k.startswith('单跨石拱')for k,z in bridge),[(i,k)for i,(k,z)in enumerate(bridge)if not k or not k.startswith('单跨石拱')]
clear=cast((31.89,-179.62,.072),(0,0,1),4)[1].z-.058
assert clear>1.4,clear
result=dict(checked_window_openings=len(actual),by_storey=counts,errors=errors,mesh_runs=len(fences),height_m=round(fences[0].dimensions.z,3),length_m=round(s['track_mesh_length_m'],3),fence_panels=s['track_mesh_bays'],bridge_removed=s['bridge_clearance_removed'],deck_rays=len(bridge),arch_clearance_at_centre_m=round(clear,3),deck_max_height_m=round(max(z for k,z in bridge),3),sealed_resources=not any(i for i in bpy.data.images if i.source=='FILE' and not i.packed_file))
Path('design-check.json').write_text(json.dumps(result,indent=2))
print('VERIFIED',result,flush=True)
