# Rigid exclusion of walkways in ground plan, and a second test against the actual surface
# meshes. Tree canopies can shade the pedestrian path, but tree bases stay outside it.
from collections import defaultdict
cellmap=defaultdict(list)
def reserve(p,r):
 for (x,y),(u,v) in zip(p,p[1:]):
  dx=u-x;dy=v-y
  for i in range(floor((min(x,u)-r-2)/10),1+floor((max(x,u)+r+2)/10)):
   for j in range(floor((min(y,v)-r-2)/10),1+floor((max(y,v)+r+2)/10)):
    cellmap[(i,j)].append((x,y,dx,dy,max(1e-6,dx*dx+dy*dy),r))
for route,w0 in extra_walks:reserve(route,w0/2)
for wi,(tags,p) in ways.items():
 if tags.get('highway')=='footway' and wi<1400000000:reserve(p,2.54 if wi in [1111690296,1111690300,1111690299] else 1.65)
for a,b,r0 in roads:
 if max(abs(a[0]),abs(b[0]),abs(a[1]),abs(b[1]))<1350:reserve([a,b],r0+3.11)
for side in [1,-1]:
 reserve([(34+side*(55*cos(t)),69-89*sin(t))for t in [pi*.5*j/36 for j in range(37)]],3.71)
 reserve([(34+side*63,1),(34+side*63,106)],3.65)
for y in [-95,-182,-245]:reserve([(12,y),(50,y)],2.61)
reserve([(119,200),(419,200)],5.02)
reserve([(-278,199),(-50,201)],2.71)
reserve([(-189,425),(-126,425)],2.3)
def blocked(x,y,r=.56):
 for u,v,dx,dy,ll,w in cellmap[(floor(x/10),floor(y/10))]:
  q=min(1.,max(0.,((x-u)*dx+(y-v)*dy)/ll))
  if (x-u-q*dx)**2+(y-v-q*dy)**2<(w+r)**2:return True
 return False
walkmeshes=[]
for o in list(s.objects):
 if o.type=='MESH' and o.name.startswith(('场地 ·','路网、停车场','南广场 ·','街景花床','风雨操场 · 入口','标准跑道')):
  m=o.data;bv=BVHTree.FromPolygons([v.co for v in m.vertices],[p.vertices[:]for p in m.polygons])
  walkmeshes.append((m,bv))
treeAllowed={wild,lawn,edgegrass}
def onpaving(x,y):
 high=-5;found=None
 for me,bv in walkmeshes:
  point3,nrm,idx,dist=bv.ray_cast((x,y,.209),(0,0,-1),.464)
  if idx is not None and point3.z>high:
   found=me.materials[me.polygons[idx].material_index];high=point3.z
 if found is None:return False
 return found not in treeAllowed and not found.name.startswith('草叶')
def obstruction(x,y,h):
 if abs(x)>449 or abs(y)>545:return False
 if any(abs(x-a)<35 and abs(y-b)<11 for a in (214,315)for b in (-422,-468,-514)):return True
 if any(abs(x-a)<w/2+1 and abs(y-b)<d/2+1 and (abs(x-a)>w/2-18 or abs(y-b)>d/2-18)for a,b,w,d in dorms):return True
 if blocked(x,y,.68 if h>3.1 else .43):return True
 if (-400.6<x<-289.6 and 219<y<389.3)or (-414<x<-392 and -6<y<92):return True
 if -47<x<112 and 73<y<146 and ((-9<x<77 and 76<y<149 and not (129<y<143 and abs(x-34)>25.75)) or (73<y<78 and not inside(x,y,point(1111705550)))):return True
 if (20<x<45 and -272<y<-54 and inside(x,y,riverwater))or (1<x<95 and -461<y<-308 and inside(x,y,pondwater)):return True
 if h>1.45 and any(onpaving(x+dx,y+dy)for dx,dy in [(0,0),(.51,0),(-.51,0),(0,.51),(0,-.51)]):return True
 return False
