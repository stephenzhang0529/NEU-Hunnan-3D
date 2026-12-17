"""Use the saved model in Blender, never the layout polygons, for the acceptance tests.
Run with -P src/verify_routes.py. The survey only supplies the crossing stations to be tested.
"""
from pathlib import Path
import bpy,math,json,gzip,collections,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
here=Path(__file__).resolve().parents[1]/'info'
route_network=json.loads(gzip.decompress((here/'roads7.json.gz').read_bytes()))
sc=bpy.context.scene
bpy.context.view_layer.update()
tag=Path(bpy.data.filepath).stem
meshes=[o for o in sc.objects if o.type=='MESH' and not o.hide_render]
layers={o['network_part']:o for o in meshes if 'network_part'in o}
qc={}
def index(obs,tops=False):
 verts=[];tri=[];spans=[]
 for obj in obs:
  T=obj.matrix_world;m=obj.data;ofs=len(verts);n=int(obj['top_faces']) if tops else len(m.polygons)
  verts.extend(T@p.co for p in m.vertices)
  for j in range(n):tri.append(tuple(ofs+k for k in m.polygons[j].vertices))
  spans.append((len(tri),obj.get('network_part',obj.name)))
 bvh=BVHTree.FromPolygons(verts,tri,all_triangles=tops) if tri else None
 def probe(x,y,start=1.72):
  if bvh:
   co,norm,i,d=bvh.ray_cast((x,y,start),(0,0,-1),start+.6)
   if co:return (round(float(co.z),5),next(t for n,t in spans if n>i))
  return (None,'')
 return probe
drive=index([layers[k]for k in ('road','park','gravel')],True)
walk=index([o for k,o in layers.items() if k.startswith('walk_') and k not in ('walk_gate','walk_retaining')],True)
paint=index([layers['cross']],True)
curb=index([o for o in meshes if o.name.startswith('道路节点 · 路缘分块')])
stone=index([o for o in meshes if o.name.startswith(('单跨石拱','北侧小桥','西门 · 三孔墙体','道路节点 · 西门接坡','小西门 · 铺','小西门 · 人行','中轴 · 广场','通道 · 接坡'))])
creek=index([o for o in meshes if o.name.endswith(' · 曲面水岸与浅滩')])
def shoot(x,y):
 z,k=drive(x,y)
 if z is not None:return z,k
 return walk(x,y)
def pathheight(x,y):
 pk=[shoot(x,y),curb(x,y),stone(x,y,1.2)]
 return max((t for t in pk if t[0] is not None),default=(None,''))
def brief(t):return [round(float(x),4)for x in t]
def planting():
 col=next(c for c in sc.collection.children if c.name.startswith('10 '))
 total=0;tall=0;hits=[];contact=[];edges=[];data_heights={}
 for o in list(col.objects)+[m for m in meshes if m.get('plant_family')=='willow']:
  if o.type!='MESH' or o.hide_render:continue
  total+=1
  x,y,z=o.location if o.parent is None else o.matrix_world.translation
  if o.data not in data_heights:
   lo,hi=min(p.co.z for p in o.data.vertices),max(p.co.z for p in o.data.vertices)
   data_heights[o.data]=hi-lo
  h=data_heights[o.data]*abs(o.scale.z)
  if h>2.37:tall+=1
  t,k=shoot(x,y)
  if k:hits.append([o.name,k,*brief((x,y,z,h,t))])
  elif h>2.37:
   for i in range(8):
    a=i*math.pi*.25
    if shoot(x+.121*math.cos(a),y+.121*math.sin(a))[1]:
     edges.append([o.name,*brief((x,y,z,h))]);break
  if h>2.37 and curb(x,y)[1]:contact.append([o.name,*brief((x,y,z,h))])
 qc['planting']=dict(origins=total,trees=tall,hits=hits,kerbs=contact,tree_edges=edges)
 print('ROUTES trunks',total,tall,'origin in road/walk',len(hits),'kerbs',len(contact),'12cm',len(edges),hits[:2],flush=True)
planting()
def markers():
 wheels=0;cars=0;dn=[];touched=[];stats=collections.Counter()
 fixtures=[o for o in meshes if o.name.startswith(('道路 · 弯臂路灯','道路 · 雨水篦','道路 · 检修井盖'))]
 for o in fixtures:
  x,y,z=o.matrix_world.translation;t,k=drive(x,y)
  if '弯臂'in o.name:
   stats['lamps']+=1
   if k:touched.append([o.name,k,*brief((x,y,z,t))])
  else:
   stats['gully' if '雨水' in o.name else 'lid']+=1
   if not k or abs(t-z)>.003:touched.append([o.name,k,*brief((x,y,z,t or 0.))])
 # Find actual flat tyre patches in the bottom of each wheel, in four local quadrants.
 bymesh={}
 for o in meshes:
  if 'bay_number'not in o:continue
  cars+=1;d=o.data;T=o.matrix_world
  if d not in bymesh:
   allpts=np.empty(len(d.vertices)*3,np.float32);d.vertices.foreach_get('co',allpts)
   allpts=allpts.reshape((-1,3))
   pts=allpts[(allpts[:,2]<.00025)&(allpts[:,2]>-.00025)&(np.abs(allpts[:,1])>.59)]
   bymesh[d]=[p.mean(axis=0)for sx in [-1,1]for sy in [-1,1]if len(p:=pts[(pts[:,0]*sx>.95)&(pts[:,1]*sy>.5)])]
  corners=bymesh[d]
  if len(corners)!=4:dn.append([int(o['bay_number']),len(corners)])
  for corner in corners:
   x,y,z=T@Vector(corner);t,k=drive(x,y)
   if not k or abs(z-t)>.001:dn.append([int(o['bay_number']),k,*brief((x,y,z,t or 0.))])
   wheels+=1
 qc['fixtures']=dict(stats,misplaced=touched,vehicle_count=cars,wheels=wheels,wheel_gaps=dn)
 print('ROUTES hardware',dict(stats),len(touched),touched[:3],'wheels',wheels,len(dn),dn[:2],flush=True)
markers()

def crosswalks():
 tests=[];total=0;faults=[];profiles=[]
 for j,(x,y,a,w) in enumerate(route_network['crossings']):
  A=math.radians(a);dx,dy=math.cos(A),math.sin(A)
  def at(t,u=0.):return x+dx*u-dy*t,y+dx*t+dy*u
  # Cast through the actual white paint. The last visible stripe is a better guide than
  # any precomputed line when the far edge of a crossing touches a flared corner.
  n=0;on=False
  for t in np.arange(-w*.563,w*.563,.087):
   new=bool(paint(*at(t))[1])
   if new and not on:n+=1
   on=new
  tests.append([j,n]);total+=n;profiles.append([])
  if not n:faults.append([j,x,y,'paint missing'])
  for side in (-1,1):
   for off in (-1.51,0.,1.51):
    up_to=w*.5+6.481
    t=w*.193;edge=None
    while t<up_to and drive(*at(side*t,off))[1]:t+=.048
    if t>=up_to:faults.append([j,side,off,'edge beyond flare',*brief(at(side*t,off))]);continue
    samples=[pathheight(*at(side*(t+u),off))for u in np.arange(-.144,1.538,.033)]
    heights=[p[0]for p in samples]
    profiles[-1].append([None if h is None else round((h-.105)*1000,2)for h in heights])
    tests[-1].append([side,off,*brief(at(side*t,off)),round(max(h or 0 for h in heights),4)])
    if any(h is None for h in heights):faults.append([j,side,off,'break',*brief(at(side*t,off)),heights.count(None)])
    elif max(heights)>.163 or max(abs(a1-a2)for a1,a2 in zip(heights[1:],heights))>.023:
     faults.append([j,side,off,'step',*brief(at(side*t,off)),max(heights),max(abs(a1-a2)for a1,a2 in zip(heights[1:],heights))])
 qc['profiles']=dict(zero_m=.105,start_mm=-144,step_mm=33,heights_mm=profiles)
 qc['crossings']=dict(sites=len(tests),bars=total,profiles=sum(len(r)-2 for r in tests),stations=tests,issues=faults)
 print('ROUTES crossings',len(tests),total,'issues',len(faults),faults[:3],flush=True)
crosswalks()
def stream():
 points=[];bad=[];checks=0
 for ob in meshes:
  if ob.get('plant_family')!='pads':continue
  x,y,z=ob.matrix_world.translation;v,k=creek(x,y)
  checks+=1
  if v is None or abs(z-v)>.003:bad.append(brief((x,y,z,v or 0)))
 for k,(p,q) in enumerate([((15.,-95.052),(48.996,-95.052)),((2.,-181.191),(62.,-181.888))]):
  count=0;dz=0.;last=None;missing=[];steps=[]
  for i in range(901):
   x,y=[v+(w-v)*i/900. for v,w in zip(p,q)]
   v=max(t if t is not None else -1. for t in (stone(x,y,2.961)[0],walk(x,y)[0]))
   count+=1
   if v<.042:missing.append(brief((x,y,v)));last=None;continue
   if last is not None:
    diff=abs(v-last)
    if diff>.023:steps.append(brief((x,y,diff)))
    dz=max(dz,diff)
   last=v
  points.append(dict(bridge=k,samples=count,max_dz=round(dz,4),missing=missing,steps=steps))
 qc['hydrology']=dict(pad_groups=checks,shore_failures=bad,bridges=points)
 print('ROUTES stream',checks,len(bad),'approaches',[(r['max_dz'],len(r['missing']),len(r['steps'])) for r in points],flush=True)
stream()
def detailed_bend():
 # Three tracks on each side of the south turn. Heights come from the reopened scene.
 lanes=[[(119.5637,-280.2449),(127.5631,-278.0606),(128.5877,-277.6518),(142.1669,-268.8785),(150.5445,-263.9863),(158.8813,-257.7807),(175.7672,-242.6707),(177.487,-240.8875),(178.6062,-239.5072)],
 [(179.4099,-282.0116),(171.4912,-281.9669),(170.6438,-281.8127),(169.8387,-281.5126),(169.0975,-281.0745),(168.4458,-280.512),(167.9021,-279.8439),(167.4857,-279.091),(167.1242,-277.8541),(167.07,-276.9949),(167.1685,-276.1403),(167.5929,-274.9223),(170.1165,-270.8854),(179.7894,-258.4145),(180.4328,-257.7235),(184.8017,-253.8072)]]
 checks=[];issues=[]
 for j,arr in enumerate(lanes):
  v=np.array(arr);d=np.diff(v,axis=0);d=d/np.linalg.norm(d,axis=1,keepdims=True)
  normals=np.c_[-d[:,1],d[:,0]]
  n=np.vstack([normals[0],(normals[:-1]+normals[1:])*.5,normals[-1]])
  n=n/(n*n).sum(axis=1,keepdims=True)
  for offset in (-.55,0.,.55):
   chain=v+offset*n;prev=None;gap=0.;ct=0;seams=0;parts=collections.Counter()
   for p,q in zip(chain,chain[1:]):
    for xy in np.linspace(p,q,max(1,int(np.ceil(np.linalg.norm(q-p)/.024))),endpoint=False):
     z,label=walk(*xy)
     if z is None:
      # A tolerance limited to the paved joint. Both sides must be present.
      for axis in [(0,.0011),(.0011,0)]:
       l,r=walk(*(xy-axis)),walk(*(xy+axis))
       if l[0] is not None and r[0] is not None:
        z,label=(l[0]+r[0])*.5,'joint';seams+=1;break
     ct+=1;parts[label]+=1
     if z is None:issues.append([j,offset,'absent',brief(xy)])
     if prev is not None and z is not None:
      gap=max(gap,abs(prev-z))
      if abs(prev-z)>.012:issues.append([j,offset,'step',brief(xy),round(abs(prev-z),6)])
     prev=z
   checks.append(dict(bend=j,offset=offset,samples=ct,parts=dict(parts),joints=seams,max_mm=round(gap*1000,3)))
 qc['south_turn']=dict(paths=checks,issues=issues)
 print('BEND',sum(t['samples'] for t in checks),max(t['max_mm'] for t in checks),len(issues),issues[:3],flush=True)
detailed_bend()
def verify_speed_markings():
 comb=index([layers['reduce']],True);yellow=index([layers[k]for k in ('yellow','box')],True)
 errors=[];bars=[];tests=0
 for kind,items in (('reduce',route_network['reduction']),('cross',route_network['crossings'])):
  for i,(x,y,a,w) in enumerate(items):
   c=math.cos(math.radians(a));s=math.sin(math.radians(a))
   if kind=='reduce':
    count=0;prev=False
    for du in np.arange(-1.92,1.922,.022):
     now=bool(comb(x+c*du,y+s*du)[1])
     if now and not prev:count+=1
     prev=now
    bars.append(count)
    if count!=6:errors.append([i,'count',count])
   half=1.79 if kind=='reduce'else (2.22 if w>12 else 2.493)
   for dv in np.arange(.187-w*.5,w*.5-.18,.052):
    for du in np.linspace(-half,half,11):
     tests+=1
     if yellow(x+c*du-s*dv,y+s*du+c*dv)[1]:
      errors.append([kind,i,round(float(dv),4),round(float(du),4)]);break
 qc['markings']={'bands':bars,'tested':tests,'errors':errors}
 print('COMBS',len(bars),sum(bars),tests,len(errors),errors[:4],flush=True)
verify_speed_markings()
(here/(tag+'-routes.json')).write_text(json.dumps(qc,ensure_ascii=False,indent=1))
