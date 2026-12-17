"""Regenerate only the replacement beds. Rendering and viewport trees share the same plan."""
forest=next(c for c in s.collection.children if c.name.startswith('10 '))
proxies=next(c for c in s.collection.children if c.name.startswith('13 '))
samples=[next(o for o in forest.objects if o.name.startswith(a)).data for a in ('乔木','阔叶','云杉','地被','花境')]
sizes=[]
for m in samples:
 o=next(ob for ob in forest.objects if ob.data==m)
 sizes.append((max(v[2]for v in o.bound_box), max(v[0]for v in o.bound_box)-min(v[0]for v in o.bound_box)))
treeB=Batch();proxy=[findmat('预览树冠%d'%j)for j in range(4)]
tempmesh=bmesh.new();bmesh.ops.create_icosphere(tempmesh,subdivisions=1,radius=1.0);tempmesh.verts.index_update()
ico=[v.co.copy()for v in tempmesh.verts];ifs=[tuple(v.index for v in f.verts)for f in tempmesh.faces];tempmesh.free()
plantings=[];regions=[]
def region(l,r,b,t):regions.append((l,r,b,t))
def plant(x,y,h,z=.18,sl=.83,kind=None):
 if kind is None:kind=pick([0,1,0])if h>2.4 else pick([3,4])
 data=samples[kind]
 sc=h/sizes[kind][0];w=sc*sl*U(.882,1.04);r=w*sizes[kind][1]*.453
 plantings.append((x,y,z,h,r,kind,w,sc,U(0,tau),U(-.025,.025)))
 treeB.add([(x+p.x*r,y+p.y*r,z+h*(.641+p.z*.35))for p in ico],ifs,pick(proxy))
 if h>2.4:
  p=rect(x,y,.167,.167)
  treeB.add([(*t,z) for t in p]+[(*t,z+.64*h)for t in p],cube,dkgran)
def gap(x,y):return any(l<x<r and b<y<t for l,r,b,t in regions)
def bed(f,u,v,w,d,z=.2,mt=green,r=.5,m=gran):
 p=[]
 r=min(r,min(w,d)*.44)
 for j,(i,k) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
  p.extend(arc(u+i*(w/2-r),v+k*(d/2-r),r,j*pi/2,(j+1)*pi/2,5))
 p=[f.xy(*q)for q in p]
 poly(p,-.026,mt,z+.026);path(p+p[:1],z-.044,.116,.113,m,.012)
def adjust_gardens():
 # Apply the survey to both render trees and proxies. A half-millimetre quantisation near cell edges
 # is resolved by including the directly adjacent bins when matching the stored scene.
 mr={};zones=collections.Counter()
 for x,y,flag0,why,dest in R7['transplant']:mr.setdefault((round(x,2),round(y,2),flag0),[]).append([x,y,why,dest])
 def check(x,y,f):
  tx,ty=round(x,2),round(y,2)
  for a in [tx,round(tx+.01,2),round(tx-.01,2)]:
   for b in [ty,round(ty+.01,2),round(ty-.01,2)]:
    for xx,yy,d,t in mr.get((a,b,f),()):
     if abs(xx-x)<.00071 and abs(yy-y)<.00071:return d,t
  return '',None
 retire=[]
 for o in forest.objects:
  d,t=check(o.location.x,o.location.y,0)
  if not d:continue
  zones[d]+=1
  if t:o.location=t
  else:retire.append(o)
 if retire:bpy.data.batch_remove(ids=retire)
 keep=[]
 for i,p in enumerate(plantings):
  d,t=check(p[0],p[1],1) if i<rdPlantsAtStart else ('',None)
  if d:zones[d]+=1
  if t:keep.append(tuple(t)+p[3:])
  elif not d:keep.append(p)
 plantings[:]=keep
 report['moved_vegetation']=dict(zones)
def refresh_proxies():
 global C
 C=proxies
 remove=[o for o in proxies.objects if o.type=='MESH'and o.name.startswith('轻量树冠')]
 if remove:bpy.data.batch_remove(ids=remove)
 batch=Batch();rng=R.Random(112051)
 dims={}
 for o in forest.objects:
  if o.data not in dims:
   a=o.bound_box
   dims[o.data]=(max(p[2]for p in a),max(p[0]for p in a)-min(p[0]for p in a))
  h,d=dims[o.data];h*=o.scale.z;r=.454*d*o.scale.x
  x,y,z=o.location
  batch.add([(x+p.x*r,y+p.y*r,z+h*(.641+p.z*.35))for p in ico],ifs,rng.choice(proxy))
  if h>2.4:
   q=rect(x,y,.167,.167)
   batch.add([(*t,z)for t in q]+[(*t,z+.641*h)for t in q],cube,dkgran)
  if len(batch.v)>35252:batch.flush('轻量树冠 · 道路复核')
 batch.flush('轻量树冠 · 道路复核')
def finish_gardens():
 global C
 retire=[o for o in forest.objects if gap(o.location.x,o.location.y)]
 if retire:bpy.data.batch_remove(ids=retire)
 if 'roads'in modules:
  adjust_gardens()
  clear_city_pavement()
 else:
  for o in list(proxies.objects):
   if o.type=='MESH' and regions:
    filter_parts(o,lambda x,y,*_:not gap(x,y))
 for x,y,z,h,r,k,w,sc,a,t in plantings:
  o=bpy.data.objects.new(('乔木','阔叶','云杉','地被','花境')[k]+' · 复核区',samples[k])
  forest.objects.link(o);o.location=(x,y,z);o.rotation_euler=(0,t,a);o.scale=(w,w,sc);o.display_type='BOUNDS'
 if 'roads'in modules:
  # Measured on the combined model at three heights. Apply before the proxy rebuild.
  plan={(round(x,3),round(y,3)):(x,y,u,v)for x,y,u,v in getdata('replant7')}
  moved=0
  for o in forest.objects:
   x,y=o.location.xy
   xx,yy=round(x,3),round(y,3)
   target=None
   for dx,dy in ((0,0),(-.001,0),(.001,0),(0,-.001),(0,.001)):
    t=plan.get((round(xx+dx,3),round(yy+dy,3)))
    if t and abs(x-t[0])<.0003 and abs(y-t[1])<.0003:
     target=t[2:];break
   if target:
    o.location.x,o.location.y=target
    moved+=1
  report['stem_replanting']={'pairs':len(plan),'matched':moved}
  if 'center'in modules and 'gym'in modules and 'landscape'in modules:
   assert moved==len(plan),(moved,len(plan))
  if 'rdWashTrunks' in globals():rdWashTrunks()
  refresh_proxies()
 else:C=proxies;treeB.flush('轻量树冠 · 生活区与校园西侧')
 report['vegetation']={'retired':len(retire),'planted':len(plantings),'regions':regions}
 (root/'info'/'plants.json').write_text(json.dumps([list(map(lambda v:round(v,3),p[:6])) for p in plantings]))
