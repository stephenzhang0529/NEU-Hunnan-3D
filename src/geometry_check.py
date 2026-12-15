"""Reopen the campus, probe walkable strips in its actual coordinates and locate roof levels."""
import bpy, json, math
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
graph=bpy.context.evaluated_depsgraph_get()
def cast(x,y,z,d):
 hit,p,n,ind,o,m=s.ray_cast(graph,(x,y,z),(0,0,-1),distance=d)
 return (round(p.z,3),o.name) if hit else (None,None)
stats={}
def test(n,pts):
 misses=[]
 for x,y,z in pts:
  h,ob=cast(x+34,y+200,z+1.89,2.02)
  if h==None or abs(z-h)>.13:misses.append([x,y,z,h,ob])
 stats[n]=dict(tests=len(pts),issues=len(misses),examples=misses[:2])
 print(n,len(pts),len(misses),misses[:1],flush=True)
for k in [-1,1]:
 for z in [10.94,15.53]:
  test(f'bridge {z} {k}',[(k*(25.83+q*.108),-14.55+.123*i,z)for q in range(-3,4)for i in range(238)])
 test(f'2F opening {k}',[(.181*q,k*(13.5+i*.15),5.85)for q in range(-12,13)for i in range(20)])
 for j in [-1,1]:
  test(f'first landing {k},{j}',[(5*j+q*.189,k*(20.26-t*.147),3.425) for q in range(-10,11)for t in range(10)])
 test(f'2F stairs {k}',[(k*10.72+q*.143,-k*(21.9+t*.218),5.85)for q in range(-6,7)for t in range(18)])
# Fifty centimetres inward from the upper stair railing is intentionally void
rail={}
for k in [-1,1]:
 for nm,p,q,z in [('2F',(-2.34,k*16.55),(2.34,k*16.55),5.85),('5F',(-k*10.72-1.24,k*33.4),(-k*10.72+1.24,k*33.4),20.12)]:
  heights=[cast(34+p[0]+(q[0]-p[0])*i/50,200+p[1],z+1.16,1.19)[0] for i in range(51)]
  rail[nm+' '+str(k)]=sum(v!=None and v>z+.85 for v in heights)
print('RAILS',rail,flush=True)
# Roof ridge centre and major roof planes as seen in the 608x528 north-up reference crops.
feature={}
for name,ox,oy,xy in [('29',52,-63,[(124,126),(179,140),(240,137),(281,132),(247,210),(303,211),(364,206),(123,208),(125,272),(190,306),(470,227),(256,388)]),('30',-125,-173,[(248,132),(433,200),(277,379),(204,215),(102,138)])]:
 vals=[]
 for u,v in xy:
  x=ox+u*.25;y=oy-v*.25
  z,part=cast(x,y,55,58)
  vals.append(dict(pixel=[u,v],xy=[x,y],height=z,object=part))
 feature[name]=vals
 print(name,[q['height'] for q in vals],flush=True)
data=dict(tests=stats,handrail_hits_out_of_51=rail,roof_probes=feature,path_conflicts=s.get('path_conflicts'),clearance_removed=s.get('plants_removed_for_clearance'),tree_instances=s.get('tree_instances'))
Path('geometry.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
print('DONE',sum(q['tests'] for q in stats.values()),sum(q['issues'] for q in stats.values()),flush=True)
