"""Trace the view corridor through the saved doors. Traverses actual mesh faces at eye height."""
import bpy,json,os,math,sys
from mathutils import Vector
from pathlib import Path
sc=bpy.context.scene
scene=Path(bpy.data.filepath).stem
out=Path(__file__).resolve().parents[1]/'info'
config=json.loads((out/(scene+'-build.json')).read_text());parts=config['stage']
dep=bpy.context.evaluated_depsgraph_get()
rooms={}
def trace(p,v,d,thru=True):
 p=Vector(p);v=Vector(v).normalized();D=d;hits=[]
 for _ in range(45):
  ok,f,n,i,obj,T=sc.ray_cast(dep,p,v,distance=d)
  if not ok:break
  d-=(f-p).length+.0013;p=f+v*.0013
  if d<-.005:break
  me=obj.evaluated_get(dep).data
  mat=None
  if obj.hide_render or all(c.hide_render for c in obj.users_collection):continue
  if i<len(me.polygons):
   idx=me.polygons[i].material_index
   if idx<len(me.materials):mat=me.materials[idx]
  glass=bool(mat and mat.use_nodes and any(n.type in ('BSDF_TRANSPARENT','BSDF_GLASS')for n in mat.node_tree.nodes))
  hits.append([round(D-d-.0013,4),obj.name[:24],mat.name if mat else '',glass,round(f.z,4)])
  if not thru or not glass:break
 return hits
def test(tag,floor,path,width=.343):
 res=[]
 print(tag,flush=True)
 for j,((a,b),(x,y))in enumerate(zip(path,path[1:])):
  v=Vector((x-a,y-b,0));length=v.length;v.normalize()
  obstacles=[]
  for step in [-1,0,1]:
   p=(a-step*v.y*width,b+step*v.x*width,floor+1.515)
   h=trace(p,v,length)
   obstacles.append(h)
  profiles=[]
  for i in range(round(length/.05)+1):
   q=min(length,.05*i)
   h=trace((a+v.x*q,b+v.y*q,floor+.595),(0,0,-1),2.,False)
   val=h[0][-1] if h else None
   if not profiles or val is None or profiles[-1][1] is None or abs(val-profiles[-1][1])>.031:
    profiles.append([round(q,2),val,h[0][1] if h else ''])
  res.append(dict(start=[a,b],end=[x,y],hits=obstacles,grade=profiles))
  print(j,'RAYS',[[h[0],h[1][:8],h[2],h[3]]for l in obstacles for h in l if not h[3]],'GRADE',profiles[:9],flush=True)
 rooms[tag]=res
if 'living'in parts:
 for side in (-1,1):
  y=-94.012+side*.564
  test('生活中心首跨东门 %d'%side,.278,[(-179.124,y),(-184.728,y)],.272)
if 'wenguan'in parts:
 test('文管学馆 A 座南门',.734,[(-101.678,94.871),(-101.678,106.511)],.217)
 test('文管学馆 B 座入口',.728,[(-116.04,79.441),(-134.145,79.441)],.231)
if 'museum'in parts:
 for j in (-1,0,1):
  y=273.482+j*3.858+.357
  test('江河建筑楼 · 三券门 %d'%j,.941,[(-65.65,y),(-74.12,y)],.088)
 test('展厅入口',.941,[(-74.12,273.76),(-74.12,288.97),(-82.745,288.97),(-82.745,293.09)],.291)
 # Centre the probe on the second clear door leaf, keeping the 52 mm mullion outside its width.
 test('中庭',.941,[(-73.165,273.286),(-86.16,273.286)],.341)
if 'huatian'in parts:
 test('华天馆',.235,[(168.14,229.87),(168.14,236.351),(168.794,236.351),(168.794,241.755)])
if 'life'in parts:test('生命学馆B',.486,[(201.286,45.217),(201.286,54.662)])
if 'teaching'in parts:
 test('一教北厅',.222,[(143.844,-92.66),(143.844,-108.562)])
 test('一教西门厅',.245,[(72.133,-105.982),(84.247,-105.982)],.171)
 test('一教东北副门',.224,[(158.435,-90.247),(158.435,-97.623)])
(out/(scene+'-entries.json')).write_text(json.dumps(rooms,ensure_ascii=False,indent=1))
