import bpy, json
from mathutils import Vector
import numpy as np
s=bpy.context.scene
assert s['library_interior_library_only']
deps=bpy.context.evaluated_depsgraph_get()
tests={}
def route(name,pts):
 issues=[];tests[name]=dict(probes=len(pts),issues=issues)
 for x,y,z in pts:
  p=Vector((x,y,z+1.84))
  hit,pos,n,idx,o,m=s.ray_cast(deps,p,(0,0,-1),distance=2.05)
  if not hit or abs(pos.z-z)>.17:
   issues.append([round(float(x),3),round(float(y),3),round(float(z),3),o.name if hit else 'no floor',round(pos.z,3) if hit else None])
 print('CHECK',name,len(pts),len(issues),issues[:1],flush=True)
for k in [-1,1]:
 for j in [-1,1]:
  t=[(5.112*j,k*y,1.)for y in np.arange(45.8,25.52,-.25)]
  t.extend((5.112*j,k*(25.48-(i+.5)*5.16/16),1+(i+1)*2.425/16)for i in range(16))
  t.extend((5.112*j,k*y,3.425)for y in np.arange(20.3,18.74,-.15))
  t.extend((5.112*j,k*(18.71-(i+.5)*5.16/16),3.425+(i+1)*2.425/16)for i in range(16))
  t.extend((5.112*j,k*y,5.85)for y in np.arange(13.49,4.55,-.16))
  route('entry %d %d'%(k,j),t)
 for u,z in [(2,10.94),(3,15.53)]:
  x=25.83
  route('bridge %d %d'%(k,u),[(x*k,y,z)for y in np.arange(-14.72,14.72,.18)])
 for j,(z,nz) in enumerate([(5.85,10.94),(10.94,15.53),(15.53,20.12)]):
  x=-k*10.72
  route('reading stairs %d %d'%(k,j+2),[(x,k*(33.4-(q+.5)*4.95/15),z+(q+1)*(nz-z)/30)for q in range(15)]+[(x,k*(26.65-(q+.5)*4.95/15),(z+nz)/2+(q+1)*(nz-z)/30)for q in range(15)])
route('lobby aisle',[(x,5.81,5.85)for x in np.arange(-17,17,.216)])
route('north south lobby',[(5.82,y,5.85)for y in np.arange(-13,13,.21)])
json.dump(tests,open('routes.json','w'),ensure_ascii=False,indent=2)
print('WALK',sum(d['probes']for d in tests.values()),sum(len(d['issues'])for d in tests.values()))

