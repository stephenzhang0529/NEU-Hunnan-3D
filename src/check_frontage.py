"""Read painted road surfaces handled by local building/gate batches, outside the core road mesh."""
import bpy, math, json, numpy as np, collections
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=bpy.context.scene
here=Path(__file__).resolve().parents[1]/'info';tag=Path(bpy.data.filepath).stem
obj=[o for o in s.objects if o.type=='MESH'and not o.hide_render]
layers=collections.defaultdict(list);detail=collections.defaultdict(list)
prefixes={
 '西门 · 三孔墙体':{'沥青':'asphalt','地面暖黄':'yellow','冷白反光漆':'white','灰麻石板':'paving'},
 '西门 · 网状禁停线':{'地面暖黄':'hatch'},
 '西门 · 候行带':{'道路黄线':'divider'},
 '沈营大街 · 西门缓坡':{'路面 · 白色热熔':'ramp_line','街面 · 浅灰粗集料':'apron'},
 '白塔一街 · 南北两道':{'室外球场 · 白色条带':'east_walk','路面 · 芝麻灰步石':'east_floor'},
 '道路节点 · 西门接坡':{'路面 · 白色热熔':'west_walk','校内 · 粗集料':'slope'},
 '宿舍街 · 车位':{'道路黄线':'dorm_line','道路白线':'cycle','路面 · 暖红透水砖':'dorm_foot'}
}
verts=[];faces=[];boards=[]
def store(k,coords):
    offset=len(verts)
    verts.extend([v.copy()for v in coords]);faces.append(tuple(range(offset,len(verts))));boards.append(k)
for o in obj:
    M=o.matrix_world
    key=next((k for k in prefixes if o.name.startswith(k)),None)
    road=o.get('network_part')=='road'or o.get('outside_part')=='asphalt'
    if not (road or key):continue
    data=o.data
    if road:
        for p in data.polygons[:o['top_faces']]:store('road'if 'network_part'in o else 'street',[M@data.vertices[i].co for i in p.vertices])
        continue
    choose={i:next((group for name,group in prefixes[key].items() if m.name.startswith(name)),None) for i,m in enumerate(data.materials)if m}
    for p in data.polygons:
        label=choose.get(p.material_index)
        if not label or p.normal.z<.975 or p.area<.015:continue
        vv=[M@data.vertices[i].co for i in p.vertices]
        cx,cy,cz=(M@p.center)[:]
        if cz<.048 or cz>.209:continue
        if label in ('white','yellow') and not 199.23<cy<208.85:continue
        if label=='west_walk'and p.area<1:label='slope_line'
        if label in ('asphalt','apron','slope','paving','east_floor','dorm_foot'):store(label,vv)
        elif label=='cycle' and cz<.108:continue
        layers[label].append([[round(float(x),5)for x in pt[:2]]for pt in vv])
        detail[label].append((M@p.center,vv))
# Report the distance to asphalt at the centre and near the corners.
index=BVHTree.FromPolygons(verts,faces)
measured={};warnings=[];d=Vector((0,0,-1))
for label,sections in detail.items():
    if label in ('paving','asphalt','apron','slope','east_floor','dorm_foot','cycle'):continue
    gap=[];found=collections.Counter()
    for j,(center,vs) in enumerate(sections):
        for k,start in enumerate([center]+[center.lerp(pt,.983) for pt in vs]):
            hit,no,i,dist=index.ray_cast(start-d*.169,d,.323)
            dz=round(1000*(dist-.169),3)if hit else None
            if dz is not None:gap.append(dz);found[boards[i]]+=1
            if dz is None or dz>11.3 or dz<.3:warnings.append([label,j,k,[round(x,5)for x in start],dz,boards[i] if hit else None])
    measured[label]={'panels':len(sections),'samples':len(gap),'range':[min(gap),max(gap)]if gap else [],'surface':dict(found)}
# Check the gate's other uses of the paint, above the paving.
gate=bpy.data.objects['西门 · 三孔墙体与洞内石材'].data
strips={}
for color,h in (('地面暖黄',.863),('冷白反光漆',.842)):
    elev=[round(p.center.z,4)for p in gate.polygons if gate.materials[p.material_index].name==color and p.center.z>.4 and p.normal.z>.99]
    strips[color]=[len(elev),min(elev,default=None),max(elev,default=None)]
    if len(elev)!=8 or any(abs(z-h)>.001 for z in elev):warnings.append(['reflectors',color,strips[color]])
print('REFLECTORS',strips,flush=True)
print('FRONTAGE',dict((k,len(v)) for k,v in layers.items()),flush=True)
print('PAINT CHECK',measured,flush=True)
print('REVIEW',len(warnings),warnings[:3],flush=True)
(here/(tag+'-frontage.json')).write_text(json.dumps({'layers':layers,'measurements':measured,'reflectors':strips,'issues':warnings},ensure_ascii=False,separators=(',',':')))
