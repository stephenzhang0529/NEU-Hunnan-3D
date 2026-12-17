"""Validate each virtual plate in the model as reloaded, in the frame of its own car."""
import bpy, json, numpy as np
from pathlib import Path
s=bpy.context.scene
tag=Path(bpy.data.filepath).stem
here=Path(__file__).resolve().parents[1]/'info'
cars={int(c['bay_number']):c for c in s.objects if 'bay_number' in c}
plates=[o for o in s.objects if 'mock_plate' in o]
issues=[];rows=[];seen=set()
if len(plates)!=len(cars):issues.append(['count',len(plates),len(cars)])
for o in plates:
    i=int(o['mock_plate'])
    parent=o.parent
    if parent!=cars.get(i) or i in seen or o.hide_render or parent is None:
        issues.append(['parent',i]);continue
    seen.add(i)
    tm=np.array(parent.matrix_world.inverted_safe()@o.matrix_world,dtype=float)
    vv=np.empty(len(o.data.vertices)*3,dtype=np.float32)
    o.data.vertices.foreach_get('co',vv)
    pts=vv.reshape(-1,3)@tm[:3,:3].T+tm[:3,3]
    me=parent.data
    slots={k for k,m in enumerate(me.materials) if m and m.name.startswith(('车辆 · 蓝色号牌底','车辆 · 渐绿底板'))}
    panels=[p for p in me.polygons if p.material_index in slots and abs(p.normal.x)>.99 and p.center.x*p.normal.x>0]
    if len(panels)!=2:issues.append(['panels',i]);continue
    for p in panels:
        sign=1 if p.center.x>0 else -1
        q=pts[pts[:,0]*sign>0]
        if not len(q):issues.append(['side',i,sign]);continue
        offset=(q-np.array(p.center))*1000
        depth=sign*offset[:,0]
        yz=offset[:,1:]
        center=float(np.max(abs((yz.max(axis=0)+yz.min(axis=0))*.5)))
        clearance=float((np.array([217.5,68.5])-abs(yz).max(axis=0)).min())
        nearest,farthest=float(depth.min()),float(depth.max())
        row=[i,sign,*[round(v,4)for v in (center,clearance,nearest,farthest)]]
        rows.append(row)
        if center>.2 or clearance<2. or nearest>.12 or nearest<-.4 or farthest>2.2 or farthest<.85:
            issues.append(['bounds',row])
if len(seen)!=len(cars):issues.append(['missing',sorted(set(cars)-seen)])
checks={'vehicles':len(cars),'sides':len(rows),'max_offset_mm':max((v[2] for v in rows),default=None),'min_margin_mm':min((v[3] for v in rows),default=None),'max_relief_mm':max((v[5] for v in rows),default=None)}
print('CAR PLATES',checks,len(issues),issues[:3],flush=True)
(here/(tag+'-cars.json')).write_text(json.dumps(dict(checks,issues=issues,rows=rows),separators=(',',':')))
