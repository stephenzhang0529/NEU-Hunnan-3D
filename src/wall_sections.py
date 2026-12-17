"""Extra saved-geometry audit. Measure wall sections at walking height and large overhead faces.
Run in Blender after reopening, never inside build.py. No source plan or route coordinates are used.
"""
import bpy,collections,gzip,json,math
from mathutils import Vector
import numpy as np
from pathlib import Path
s=bpy.context.scene
root=Path(__file__).resolve().parents[1]/'info'
tag=Path(bpy.data.filepath).stem
inuse={o for c in [s.collection]+list(s.collection.children_recursive)if not c.hide_render for o in c.objects}
exclude={o for c in s.collection.children if c.name.startswith(('10 ','13 ')) for o in c.objects}
obs=[o for o in inuse-exclude if o.type=='MESH'and not o.hide_render]
walls={};panels={};stamped={};doors={}
station=1.275
def km(co):return [[round(float(x),4),round(float(y),4)]for x,y,*_ in co]
for o in sorted(obs,key=lambda t:t.name):
 if 'site_footprint'in o:stamped[o.name]=json.loads(o['site_footprint'])
 if 'network_part'in o or 'bay_number'in o or 'plant_family'in o or o.name.startswith(('田径场围网','道路 ·','室外球场围网','网球分场隔网','模拟车','停放示意','校外示意','沈阳浑南远景','道路节点 ·','河道 ·','溪畔 ·','荷叶','白桦 ·','预览','林缘','车场 ·','杉树 ·','地被 ·','草花 ·','树冠','体育场灯杆')):continue
 T=o.matrix_world
 a,b,c=zip(*[T@Vector(v)for v in o.bound_box])
 if min(a)>452 or max(a)<-451 or min(b)>540 or max(b)<-553 or max(c)<.186 or min(c)>62.:continue
 m=o.data;fs=m.polygons
 if len(fs)<1 or (max(a)-min(a))+(max(b)-min(b))<.26:continue
 scales=[abs(t)for t in o.scale]
 area=np.empty(len(fs),np.float32)
 fs.foreach_get('area',area)
 if area.max()*max(scales)**2<.12:continue
 w=[];g=[]
 # Subdivide by world rather than object height. The two pavilions are parented to a scaled origin.
 for j in np.where(area*max(scales)**2>=.121)[0]:
  q=fs[int(j)]
  if area[j]<.99 and abs(q.normal.z)>.83 and abs(T[2][0])+abs(T[2][1])<.001:continue
  verts=[T@m.vertices[i].co for i in q.vertices]
  lo=min(v.z for v in verts);hi=max(v.z for v in verts)
  if hi<.187 or lo>60:continue
  if lo<station<=hi and hi-lo>.125:
   crossing=[]
   for p,r in zip(verts,verts[1:]+verts[:1]):
    if (p.z<station)!=(r.z<station):
     crossing.append(p.lerp(r,(station-p.z)/(r.z-p.z)))
   if len(crossing)==2 and (crossing[0]-crossing[1]).length>.071:w.append(km(crossing))
  if area[j]*max(scales)**2>1. and hi>.181 and hi-lo<12.:
   N=T.to_3x3()@q.normal
   if not N.length or N.normalized().z<.613:continue
   name=m.materials[q.material_index].name if q.material_index<len(m.materials)and m.materials[q.material_index]else ''
   g.append([name,round((lo+hi)*.5,4),km(verts)])
 if w:walls[o.name]=w
 if g:panels[o.name]=g
with gzip.open(root/(tag+'-sections.json.gz'),'wt',compresslevel=4)as out:
 json.dump(dict(station=station,walls=walls,panels=panels,footprints=stamped),out,ensure_ascii=False,separators=(',',':'))
print('SECTIONS',len(obs),len(stamped),len(walls),sum(map(len,walls.values())),len(panels),sum(map(len,panels.values())),flush=True)
