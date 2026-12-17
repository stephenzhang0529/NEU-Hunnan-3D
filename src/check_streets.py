"""Reopened .blend only. Street-side tree origins, lighting footings and continuous ground.
Run after src/verify_routes.py in the same Blender invocation or stand-alone with -P.
"""
import bpy,math,json
from mathutils.bvhtree import BVHTree
from pathlib import Path
import numpy as np
sc=bpy.context.scene
bpy.context.view_layer.update()
meshes=[o for o in sc.objects if o.type=='MESH' and not o.hide_render]
roadLayers={o['outside_part']:o for o in meshes if 'outside_part' in o}
current={o['network_part']:o for o in meshes if 'network_part' in o}
def surface(items):
 verts=[];polys=[]
 for o in items:
  offset=len(verts);T=o.matrix_world;mm=o.data
  verts.extend(T@v.co for v in mm.vertices)
  for j in range(int(o.get('top_faces',len(mm.polygons)))):
   q=mm.polygons[j]
   if q.normal.z<.413:continue
   polys.append(tuple(offset+a for a in q.vertices))
 return BVHTree.FromPolygons(verts,polys)
asph=surface([roadLayers['asphalt']]);foot=surface([roadLayers['walk']]);wall=surface([roadLayers['kerbs']])
fine=surface([o for o in meshes if o.name.startswith(('沈营大街 · 西门缓坡','小西门 · 露天闸机','西门 · 三孔墙体','道路节点 · 西门接坡','沈营大街 · 公交候车位','白塔一街 · 南北两道','地面复核 · 主路','地面复核 · 横道接坡','道路节点 · 路缘分块','地面复核 · 车行','地面复核 · 人行道','地面复核 · 灰麻步道'))])
def h(t,x,y):
 p=t.ray_cast((x,y,.256),(0,0,-1),.255)[0]
 return p.z if p is not None else None
logs={'trees':0,'lamps':0,'edge_intrusions':[],'pole_issues':[],'profiles':[],'steps':[],'bollards':0,'unseated':[]}
forest=next(c for c in sc.collection.children if c.name.startswith('10 '))
for o in forest.objects:
 x,y,z=o.location if o.parent is None else o.matrix_world.translation
 if abs(x)<395 and -504.<y<485. or not(-686<x<686 and -678<y<680):continue
 logs['trees']+=1
 if any(h(t,x,y)for t in (asph,foot)):logs['edge_intrusions'].append([o.name,round(x,3),round(y,3)])
assert logs['trees']>50, 'Tree coordinates unavailable in this file'
paving=surface([current[k]for k in ('walk_gym','walk_gymedge')])
for o in meshes:
 if o.name.startswith('市政照明 · 弯臂双头路灯'):
  x,y,z=o.matrix_world.translation
  logs['lamps']+=1
  if h(asph,x,y)or h(wall,x,y)or h(foot,x,y)is None or abs(z-h(foot,x,y))>.004:
   logs['pole_issues'].append([o.name,round(x,4),round(y,4),h(foot,x,y),h(asph,x,y),h(wall,x,y)])
 if o.name.startswith('风雨操场 · 花岗石球墩'):
  x,y,z=o.matrix_world.translation;logs['bollards']+=1
  if h(paving,x,y)is None or abs(h(paving,x,y)-z)>.0015:logs['unseated'].append(o.name)
for name,p,q,offset in [('东门北通道',(452.,213.1),(469.,213.1),1.53),('东门南通道',(450.,185.223),(470.,185.223),1.361),
 ('西门外',(-459.,204.04),(-414.5,204.04),1.13),('小西门到站台',(-460.831,-165.716),(-443.,-165.715),1.411),
 ('南门',(140.32,-560.23),(140.32,-540.36),3.017),('宿舍区西南',(-466.361,-286.22),(-438.011,-286.342),2.467),
 ('西南角南向',(-464.891,-516.218),(-464.117,-576.421),2.833),('白塔一街北横道',(450.08,233.09),(479.04,233.09),1.923),
 ('白塔一街南横道',(449.698,165.477),(477.76,165.477),1.923)]:
 L=math.dist(p,q)
 for u in (-offset,0.,offset):
  base=(p[0]-u*(q[1]-p[1])/L,p[1]+u*(q[0]-p[0])/L)
  heights=[];st=[]
  for i in np.linspace(0.,1.,round(L/.033)+1):
   x=base[0]+(q[0]-p[0])*i;y=base[1]+(q[1]-p[1])*i
   z=max(h(t,x,y)or 0 for t in (asph,wall,foot,fine))
   if z<.035 or heights and abs(z-heights[-1])>.033:
    st.append([round(x,4),round(y,4),round(heights[-1],4)if heights else None,round(z,4)])
   heights.append(z)
  if st:logs['steps'].append([name,u,len(st),st[:4]])
  logs['profiles'].append([name,u,len(heights),round(min(heights),4),round(max(heights),4),round(max(abs(a-b)for a,b in zip(heights,heights[1:])),5)])
out=Path(__file__).resolve().parents[1]/'info'/(Path(bpy.data.filepath).stem+'-streets.json')
out.write_text(json.dumps(logs,ensure_ascii=False,indent=1))
print('STREET TEST',[(k,len(v) if isinstance(v,list) else v)for k,v in logs.items()],logs['steps'][:1],flush=True)
