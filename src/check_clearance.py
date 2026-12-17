"""Walkable-surface continuity, including paired approaches, with a rolling disc.
In plan only. Indoor corridors, stairs, bridges, detailed furniture and gate operation
are not part of this model, so this is not a routing or accessibility assessment.
"""
import json, math, gzip, sys
from pathlib import Path
import shapely as sh, numpy as np
root=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
def read(suffix):
    p=root/(tag+'-'+suffix)
    with (gzip.open if p.suffix=='.gz' else open)(p,'rt',encoding='utf8') as f:return json.load(f)
s=read('sections.json.gz')
t=read('stems.json.gz')
road=json.load(gzip.open(root/'roads7.json.gz'))
stations=read('routes.json')['crossings']['stations']
def makewalk():
    patches=[]
    for key,part in road['meshes'].items():
        if not key.startswith('walk_') or key in ('walk_retaining','walk_gate','walk_sill','walk_court'):continue
        tri=np.asarray(part['v'])[np.asarray(part['f'])]
        patches.extend(sh.polygons(tri))
    return sh.union_all(patches,grid_size=.0001)
walk=makewalk()
links=[];anchors=[];probes=[]
for (x,y,ang,width),samp in zip(road['crossings'],stations):
    for side in (-1,1):
        station=next(q for q in samp[2:] if q[0]==side and q[1]==0)
        dx=station[2]-x;dy=station[3]-y;L=math.hypot(dx,dy)
        probes.append((x+dx*(L+1.05)/L,y+dy*(L+1.05)/L))
    # Use all six points at the two real curb returns. A rectangle ending at the centre
    # of a flared crossing would strand a wedge of asphalt on the inner turn.
    apron=[]
    for sign in (-1,1):
        row=sorted([q for q in samp[2:]if q[0]==sign],key=lambda q:q[1]*sign)
        for _,offset,u,v,z in row:
            apron.append((u-sign*.87*math.sin(math.radians(ang)),v+sign*.87*math.cos(math.radians(ang))))
    links.append(sh.Polygon(apron))
    anchors.append((x,y))
surface=sh.union_all([walk,*links],grid_size=.0001)
# Each adjacent strip is triangulated independently from a 1 mm round grid. Join sub-2.2 mm
# seams before eroding. Never expand the far side of obstacles or change the actual model.
eps=.0011
surface=sh.buffer(sh.buffer(surface,eps,quad_segs=2,join_style=2),-eps,quad_segs=2,join_style=2)
sh.prepare(surface)
segments=sh.linestrings([q for lst in s['walls'].values()for q in lst])
segments=segments[sh.intersects(segments,surface)]
post=sh.points([q[:2]for q in road['roadlamps']])
bases=sh.buffer(post,.241,quad_segs=6)
trunks=[]
for species,part in t['species'].items():
    mtx=np.asarray([v[2:4]for v in t['trees'] if v[1]==species])
    pts=np.array(part['v'])
    local=np.column_stack([pts,np.ones(len(pts))])
    world=np.einsum('ndt,mt->nmd',mtx,local)
    trunks.extend(sh.convex_hull(sh.multipoints(world)))
stems=np.asarray(trunks)
limits=sh.buffer(segments,.028,quad_segs=2)
removal=[p[sh.intersects(p,surface)] for p in (limits,bases,stems)]
print('MASKS',list(map(len,removal)),len(segments),len(bases),len(stems),flush=True)
obstructions=sh.union_all(np.concatenate(removal),grid_size=.0005)
free=sh.difference(surface,obstructions,grid_size=.0001).simplify(.00009)
points=sh.points(anchors+probes)
def connected(d):
    valid=sh.buffer(free,-d*.5,quad_segs=4)
    geom=sorted([g for g in sh.get_parts(valid)if g.area>.5],key=lambda g:-g.area)
    groups=[];N=len(anchors);assigned=set()
    for g in geom:
        idx=np.nonzero(sh.contains(g,points))[0].tolist()
        if not idx:continue
        assigned.update(idx)
        groups.append(dict(area=round(g.area,2),crossings=[i+1 for i in idx if i<N],approaches=[(i-N)//2+1 if (i-N)%2 else -((i-N)//2+1)for i in idx if i>=N]))
    aside=sorted(set(range(len(points)))-assigned)
    misses=[i+1 if i<N else 'end %d %s'%((i-N)//2+1,('A','B')[(i-N)%2])for i in aside]
    print('CLEARANCE',d,'components',[(len(g['crossings']),len(g['approaches']),g['crossings']if len(g['crossings'])<12 else None) for g in groups],'outside',misses,flush=True)
    return {'diameter':d,'groups':groups,'outside':misses}
report={'joint_mm':round(2000*eps,2),'station_z':s['station'],'crossings':len(anchors),'approaches':len(probes),'walls':len(segments),'poles':len(bases),'trees':len(stems),'profiles':[connected(d)for d in (.66,.90,1.20,1.50)]}
(root/(tag+'-clearance.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1))
