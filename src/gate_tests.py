"""Ray tests of real gate openings in the saved scene. Use after verify_routes.py."""
from pathlib import Path
import json,math,bpy,os
from mathutils import Vector
import numpy as np
sc=bpy.context.scene
deps=bpy.context.evaluated_depsgraph_get()
rt=Path(__file__).resolve().parents[1]/'info'
tag=Path(bpy.data.filepath).stem
build=json.loads((rt/(tag+'-build.json')).read_text())
def ray(q,d,length):
 q=Vector(q);d=Vector(d);rest=length
 for _ in range(60):
  if rest<.0001:return None
  ok,p,n,i,o,t=sc.ray_cast(deps,q,d,distance=rest)
  if not ok:return None
  if not o.hide_render and not all(c.hide_render for c in o.users_collection):
   m=o.evaluated_get(deps).data
   mat=''
   if hasattr(m,'polygons') and i<len(m.polygons):
    mi=m.polygons[i].material_index
    if mi<len(m.materials) and m.materials[mi]:mat=m.materials[mi].name
   return [o.name,mat,*[round(v,5)for v in p]]
  rest-=(p-q).length+.0005;q=p+d*.0005
 return ['too many layers','',*q]
stats={'gates':[],'obstacles':[],'grade_issues':[],'aprons':[],'lab':[],'road':[]}
for i,(x,y,angle,kind)in enumerate(build['field_gates']):
 c=math.cos(angle);s=math.sin(angle)
 def pos(u,v,z):return (x+c*u-s*v,y+s*u+c*v,z)
 gate={'station':[x,y,angle,kind],'rays':0,'levels':[]}
 # Within the clear pedestrian lane. The 0.94 m side bollards are outside this sample.
 for z in [.223,.617,1.04,1.62,2.022]:
  for dx in [-.68,-.34,0,.34,.68]:
   hit=ray(pos(dx,-1.33,z),(-s,c,0),2.681);gate['rays']+=1
   if hit:stats['obstacles'].append([i,dx,z,hit])
 for dx in [-.601,0,.601]:
  v0=None;profile=[];jump=0.;last=''
  for t in np.linspace(-1.6,1.622,105):
   hit=ray(pos(dx,t,.413),(0,0,-1),.771)
   if hit:
    name=hit[0];z=hit[-1]
    if name!=last:profile.append([round(float(t),4),z,name]);last=name
    if v0 is not None:jump=max(jump,abs(z-v0))
    v0=z
    if z<.004:stats['grade_issues'].append([i,dx,round(float(t),4),'soil',hit])
   else:stats['grade_issues'].append([i,dx,round(float(t),4),'missing'])
  gate['levels'].append([dx,round(jump,5),profile])
  if jump>.025:stats['grade_issues'].append([i,dx,round(jump,4),'step'])
 stats['gates'].append(gate)
print('FIELD GATES',len(stats['gates']),'BLOCK',len(stats['obstacles']),stats['obstacles'][:2],'GRADE',len(stats['grade_issues']),stats['grade_issues'][:2],flush=True)
# Longitudinal profiles through the garage, loading, clinic, eastern courtyards and the south throat.
for n,a,b,delta in [('车库入口',(366.999,391.37),(366.999,369.18),2.43),('货运口',(405.9,391.4),(405.9,362.26),3.04),
 ('东侧蓝顶院',(342.712,-156.107),(354.381,-152.369),1.382),('东侧蓝顶院折点',(354.381,-152.369),(376.773,-141.421),1.381),
 ('东侧灰顶院',(343.91,-320.75),(399.73,-320.75),1.886),('卫生所侧巷',(345.,427.65),(377.51,427.65),1.381),
 ('南门',(140.486,-550.67),(140.415,-484.791),3.241),('能源动力中心小路',(-300.002,394.93),(-336.677,394.93),1.414)]:
 L=math.dist(a,b);dx=(b[0]-a[0])/L;dy=(b[1]-a[1])/L
 key='lab' if n in ('车库入口','货运口')else 'road'
 for ofs in [-delta,0.,delta]:
  p=(a[0]-ofs*dy,a[1]+ofs*dx)
  zprev=None;mx=0;missing=0;soil=0;hits=[];first=[];last=''
  for alt in (.56,1.592,2.501):
   h=ray((*p,alt),(dx,dy,0),L)
   if h:hits.append([alt,h])
  for t in np.linspace(0,L,int(L/.076)+2):
   h=ray((p[0]+dx*t,p[1]+dy*t,.441),(0,0,-1),.615)
   if not h:missing+=1;continue
   z=h[-1]
   if z<.01:soil+=1
   if last!=h[0]:first.append([round(t,3),h[0],h[1],z]);last=h[0]
   if zprev is not None:mx=max(mx,abs(zprev-z))
   zprev=z
  rec=dict(name=n,offset=ofs,max_step=round(mx,5),missing=missing,soil=soil,hits=hits,materials=first)
  stats[key].append(rec)
  if missing or soil or hits or mx>.034:stats['aprons'].append([n,ofs,round(mx,4),missing,soil,hits[:1]])
print('APRON ISSUES',len(stats['aprons']),stats['aprons'][:3],flush=True)
(rt/(tag+'-gates.json')).write_text(json.dumps(stats,ensure_ascii=False,indent=1))
