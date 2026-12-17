"""Saved-mesh checks for the computer and language rooms, in metres. Blender -b model.blend -P src/check_labs.py"""
from pathlib import Path
import json, bpy, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
tag=Path(bpy.data.filepath).stem
dest=Path(__file__).resolve().parents[1]/'info'
stat=json.loads((dest/(tag+'-build.json')).read_text())
room=[o for c in s.collection.children if c.name.startswith('34.2 ') for o in c.objects if o.type=='MESH']
def parts(code):return [o for o in room if o.name.startswith(code)]
def cast_geo(objects):
    result=[]
    for o in objects:
        if o.type!='MESH':continue
        ev=o.evaluated_get(dg)
        result.append((BVHTree.FromObject(o,dg),ev.data,o.matrix_world.copy(),o.matrix_world.inverted_safe()))
    return result
def probe(items,origin,d,limit=1.65):
    hits=[]
    for geom,ev,m,im in items:
        pt,normal,idx,_=geom.ray_cast(im@origin,(im.to_3x3()@d).normalized(),limit*im.to_3x3().median_scale)
        if pt is None:continue
        mat=ev.materials[ev.polygons[idx].material_index].name
        hits.append([round((m@pt-origin).dot(d),5),mat])
    return min(hits) if hits else None
names=('一教 · 语音室照明','一教 · 计算机室线盒','一号教学楼 · 切角教室','一教 · 教学翼','一教 · 南向落地窗厅','一教 · 普通教室')
env=cast_geo([o for o in s.objects if o.name.startswith(names)])
issue=[];rooms={}
for pc,key,levels in ((True,'computer_classroom',range(15,21)),(False,'language_classroom',range(6,9))):
    q=stat[key];z=q['floor'];a,b,y0,y1=q['bounds']
    result={'bay_checks':[],'counts':{},'floor':z}
    pane='建筑薄玻 · 门厅'
    d=Vector((0,-1,0))
    aw=(177.6-74)/27
    for j in levels:
        center=74+(j+.5)*aw+(.123 if j==15 else 0.)
        rays=[]
        for h in (1.184,2.103,3.116):
            for side in (-.357,.357):
                p=Vector((center+side,-169.731,z+h))
                first=probe(env,p,d);free=probe(env,p+.761*d,d,.426)
                if first is None or first[1]!=pane or free is not None:issue.append(['light',key,j,h,side,first,free])
                rays.append([round(p.x,3),h,first,free])
        result['bay_checks'].append({'number':j,'detail':rays})
    desks=parts('计算机 · 浅橙木纹' if pc else '语音 · 胡桃色')
    chairs=parts('机房 · 管架' if pc else '语音 · 软包')
    screen=parts('计算机 · 终端' if pc else '语音 · 液晶')
    low=lambda o:min((o.matrix_world@Vector(c)).z for c in o.bound_box)
    # Ray downward from each centre or actual lower cap. Check the supporting geometry.
    support=cast_geo(desks)
    def inside(o):
        x,y,_=o.location
        return a<x<b and y0<y<y1
    down=Vector((0,0,-1));max_mm={}
    for kind,items,base in (('chairs',chairs,0),('desks',desks,0 if pc else .029),('monitors',screen,.75),('keyboards',list(filter(inside,parts('工作位 · 分立'))),.75),('mice',list(filter(inside,parts('工作位 · 有线'))),.75),('towers' if pc else 'headphones',parts('计算机 · 机箱散热') if pc else parts('语音 · 话筒与'),.092 if pc else None)):
        result['counts'][kind]=len(items)
        if len(items)!=q['desks']:issue.append([key,kind,'count',len(items)])
        distances=[]
        for o in items:
            if not inside(o):issue.append(['outside',o.name])
            if kind in ('chairs','desks','headphones'):continue
            # The towers rest on the steel shelf. The port boxes reach above the wood.
            p=Vector((o.location.x,o.location.y,low(o)+.006))
            first=probe(support,p,down,.014)
            if first is None or abs(first[0]-.006)>.00015:issue.append(['contact',o.name,first])
            if first:distances.append(abs(first[0]-.006))
        if distances:max_mm[kind]=round(max(distances)*1000,3)
    floor=[]
    for o in chairs:
        # Two glides on each side. One ray per glide.
        for u in (-.183,.183):
            for v in ((-.188,.175) if pc else (-.168,.168)):
                point=o.matrix_world@Vector((u,v,.006))
                top=probe(env,point,down,.021)
                if top is None or abs(top[0]-.006)>.00015:issue.append(['feet',o.name,top])
                else:floor.append(abs(top[0]-.006))
    result['max_mm']=max_mm
    result['chair_floor_samples']=len(floor)
    result['chair_floor_max_mm']=round(max(floor,default=0)*1000,3)
    if not pc:
        panels=cast_geo(parts('语音 · 折圆边'))
        deltas=[]
        for o in parts('语音 · 话筒与'):
            # Compare headband underside to the nearest section of the divider.
            p=o.matrix_world@Vector((0,.002,1.221))
            hit=probe(panels,p,down,.032)
            if not hit or abs(hit[0]-.024)>.0003:issue.append(['headband',o.name,hit])
            else:deltas.append(abs(hit[0]-.024))
        result['headset_supports']=len(deltas)
    rooms[key]=result
equipment={}
for p in ['力量区 · 罗马椅','力量区 · 双层包胶哑铃架','器械区 · 负重架','器械区 · 带仪表盘','乒乓球练习室 · 蓝色折叠','力量区 · 软垫训练凳','力量区 · 倾角辅助凳','力量区 · 可调训练凳','器械区 · 皮革训练凳','器械区 · 动感单车']:
    obs=[o for o in s.objects if o.type=='MESH'and o.name.startswith(p)]
    floor=cast_geo([o for o in s.objects if o.type=='MESH' and o.name.startswith(('风雨操场 · 健身器械长廊','风雨操场 · 乒乓球室'))])
    checks=[]
    for ob in obs:
        # Bottommost vertices of each distinct equipment instance above the saved floor.
        mi=low(ob)
        points=[ob.matrix_world@v.co for v in ob.data.vertices if abs(v.co.z*ob.scale.z+ob.location.z-mi)<.00007]
        for vertex in points[::max(1,len(points)//6)][:6]:
            hit=probe(floor,vertex-down*.012,down,.084)
            if not hit or abs(hit[0]-.012)>.00029:issue.append(['equipment_support',ob.name,hit])
            elif hit:checks.append((hit[0]-.012)*1000)
    equipment[p]={'count':len(obs),'min_z':min((round(low(o),5)for o in obs),default=None),'tested':len(checks),'max_gap_mm':round(max(map(abs,checks),default=0),3)}
report={'rooms':rooms,'issues':issue,'sports':equipment}
print('LABS',len(issue),issue[:5],equipment,flush=True)
(dest/(tag+'-labs.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1))
