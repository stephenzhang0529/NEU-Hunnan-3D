"""Verify the saved geometry, independently of the code that modelled it."""
import bpy,json,time,math,os,collections
import numpy as np
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
root=Path(__file__).resolve().parents[1]/'info'
scene=bpy.context.scene
f=Path(bpy.data.filepath).stem
cfg=json.loads((root/(f+'-build.json')).read_text())
dg=bpy.context.evaluated_depsgraph_get()
on=set(o for c in [scene.collection]+list(scene.collection.children_recursive) if not c.hide_render for o in c.objects)
forest=set(o for c in scene.collection.children if c.name.startswith('10 ') for o in c.objects)
obs=[o for o in scene.objects if o.type=='MESH' and not o.hide_render and o in on]
result={}
def put(k,obj):
 (root/(f+'-'+k+'.json')).write_text(json.dumps(obj,separators=(',',':'),ensure_ascii=False))
def meshdata(o,p):
 m=o.evaluated_get(dg).data
 if not hasattr(m,'polygons'):return o.active_material.name if o.active_material else ''
 return m.materials[m.polygons[p].material_index].name if 0<=p<len(m.polygons)and m.materials else ''
def isglass(m):
 return m and m.use_nodes and any(x.type in ('BSDF_TRANSPARENT','BSDF_GLASS')for x in m.node_tree.nodes)
def tray(p,d,maxlen,screen):
 p=Vector(p);d=Vector(d).normalized();steps=0
 while steps<40 and maxlen>1.e-5:
  ok,w,n,i,o,_=scene.ray_cast(dg,p,d,distance=maxlen)
  if not ok:return
  if not o.hide_render and o in on and screen(o,i,n,w):return w,o,meshdata(o,i)
  steps+=1
  maxlen-=(w-p).length+.0007
  p=w+d*.0007
# Isolate structural decks. The grouped meshes also contain shafts, cable trays and rail feet.
decks=[]
for o in obs:
 if not o.name.startswith(('卫生所 ·','生命学馆 ·')):continue
 me=o.evaluated_get(dg).data
 mats={i for i,t in enumerate(me.materials)if t and t.name.startswith('灰粒防水面层')}
 if not mats:continue
 faces=[tuple(p.vertices)for p in me.polygons if p.material_index in mats and p.normal.z>.999 and p.area>.06]
 if faces:decks.append((o,BVHTree.FromPolygons([o.matrix_world@v.co for v in me.vertices],faces)))
def support(n,x,y,z,low,high):
 # Start within the foot. Skip its underside, look for a near-horizontal roof below it.
 if n.startswith('新设备'):
  choices=[]
  for ob,bvh in decks:
   pt=bvh.ray_cast(Vector((x,y,z+.164)),Vector((0,0,-1)),3.193)[0]
   if pt:choices.append((pt,ob,'灰粒防水面层'))
  q=max(choices,key=lambda a:a[0].z)if choices else None
 else:
  q=tray((x,y,z+.164),(0,0,-1),3.193,lambda o,i,no,w:no.z>.77 and '风冷机组' not in o.name and w.z<z+.131)
 err=round((z-q[0].z)*1000,3) if q else None
 val=result['machines'].setdefault(n,{'checks':0,'min_mm':1e6,'max_mm':-1e6,'bad':[]})
 val['checks']+=1
 if q:
  val['min_mm']=min(val['min_mm'],err);val['max_mm']=max(val['max_mm'],err)
 if not q or not low<=err<=high:
  val['bad'].append([round(x,4),round(y,4),round(z,4),err,q[1].name if q else '',q[2]if q else ''])
result['machines']={}
for o in obs:
 if ' · 风冷机组 'not in o.name:continue
 m=o.data
 polys=[p for p in m.polygons if p.normal.z<-.999 and m.materials[p.material_index].name.startswith('凹缝 · 炭黑硅酮')]
 assert len(polys)==4,(o.name,len(polys))
 for p in polys:
  for q in [p.center]+[m.vertices[j].co for j in p.vertices]:support(o.name,*(o.matrix_world@q),-12.,4.01)
for i,(x,y,z)in enumerate(cfg.get('roof_supports',[])):
 # Recover the long dimension and angle from the paired foot centres.
 b,c,_=cfg['roof_supports'][i^1]
 half=math.hypot(x-b,y-c)/(2*.331*2.738)*.739+.148
 a=math.atan2(y-c,x-b)
 for u,v in [(0,0)]+[(u*.109,v*half)for u in [-1,1]for v in [-1,1]]:
  support('新设备 %03d'%(i//2+1),x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a),z-.009,-19.,.71)
for k,r in result['machines'].items():
 if r['bad']:print('BAD',k,len(r['bad']),r['bad'][0],flush=True)
print('PADS',len(result['machines']),sum(z['checks'] for z in result['machines'].values()),flush=True)
p=cfg['student_structure']['rooflight']
r=[]
for a in [-1.5,-.5,.5,1.5]:
 for b in [-1.5,-.5,.5,1.5]:
  h=tray((p[0]+a*2.113,p[1]+b*2.113,3.754),(0,0,1),64,lambda o,i,n,w:not isglass(bpy.data.materials.get(meshdata(o,i))))
  r.append([a,b,round(h[0].z,4),h[1].name,h[2]]if h else [a,b,None])
result['rooflight']=r
print('SKY',sum(x[2] is None for x in r),flush=True)
cams=sorted([o for o in scene.objects if o.type=='CAMERA'],key=lambda o:o.name)
result['views']={}
for o in cams:
 p=o.location;v=o.matrix_world.to_quaternion()@Vector((0,0,-1))
 hit=tray(p,v,1.015,lambda o,i,n,w:not isglass(bpy.data.materials.get(meshdata(o,i))))
 result['views'][int(o.name.split(' ·')[0])]={'name':o.name,'eye':[round(x,3)for x in p],'lens_mm':o.data.lens,'fog_m':o.get('fog'),'ev':o.get('ev'),'close_object': [hit[1].name,hit[2],round((hit[0]-p).length,3)]if hit else []}
light=collections.Counter(o.name.split('.')[0]for o in scene.objects if o.type=='LIGHT')
result['lights']=dict(light)
result['geometry']={'visible_meshes':len(obs),'visible_linked_triangles':sum(len(o.data.loops)-2*len(o.data.polygons)for o in obs),'base_triangle_count':sum(len(m.loops)-2*len(m.polygons)for m in set(o.data for o in obs)),'cameras':len(cams),'unpacked':[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file]}
print('GEOMETRY',result['geometry'],flush=True)
put('checks',result)
site={'forest':[],'surfaces':{},'water':{},'furniture':{}}
for o in obs:
 if o in forest:
  site['forest'].append([round(k,4)for k in (*o.location,o.scale.x,o.scale.z,o.dimensions.x,o.dimensions.z)]+[o.name])
  continue
 if o.name.endswith('曲面水岸与浅滩'):
  p=max(o.data.polygons,key=lambda p:p.area)
  site['water'][o.name]=[[round(x,5)for x in (o.matrix_world@o.data.vertices[i].co)]for i in p.vertices]
 if not o.name.startswith(('场地 ·','路网、停车','路灯、长椅','中轴 · 雨篦','创新路 ·','校内路网 ·','西门车道','门前通道','自行车 · 停车点','东门 · 草','南广场 · 细缝','西门 · 门前','文管 · 分','宿舍街 ·','小西门 · 铺地','南区 ·')):continue
 m=o.data
 surf=[];cn=collections.Counter()
 for p in m.polygons:
  if p.normal.z<.6 or p.center.z>2.6:continue
  a=p.area;z=round(p.center.z,4)
  mat=m.materials[p.material_index].name
  cn[mat,z]+=a
  if a<.167 and o.name.startswith(('校内路网','路灯、','自行车','南广场 · 细缝')):continue
  if a<.003 or p.center.z<-.05:continue
  surf.append([mat,z,[[round(x,4) for x in (o.matrix_world@m.vertices[j].co)[:2]]for j in p.vertices]])
 site['surfaces'][o.name]=surf
 site['furniture'][o.name]=[[k,z,round(a,2)]for (k,z),a in cn.most_common(26)]
print('SITE',len(site['forest']),len(site['surfaces']),flush=True)
put('site',site)
