def col(name):
 global C
 C=bpy.data.collections.new(name);s.collection.children.link(C);print('COLLECTION',name,flush=True)
def obj(n,d):
 o=bpy.data.objects.new(n,d);C.objects.link(o);o.location=origin;return o
class Batch:
 def __init__(b):
  b.v=[];b.f=[];b.mi=[];b.mat={}
 def add(b,v,f,m):
  j=len(b.v);b.v.extend(v);b.f.extend(tuple(i+j for i in q) for q in f);b.mi.extend([b.mat.setdefault(m,len(b.mat))]*len(f))
 def flush(b,n,bevel=0):
  if not b.v:return
  me=bpy.data.meshes.new(n);me.from_pydata(b.v,[],b.f)
  for m in b.mat:me.materials.append(m)
  me.polygons.foreach_set('material_index',np.array(b.mi,dtype=np.int32));me.update()
  o=obj(n,me)
  if bevel:
   md=o.modifiers.new('边缘微倒角','BEVEL');md.width=bevel;md.segments=2;md.harden_normals=True
  b.__init__();return o
B=Batch();flush=B.flush
cube=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
def rect(x,y,w,d,a=0):
 c,sn=cos(a)*.5,sin(a)*.5
 u,v=w*c,w*sn;p,q=-d*sn,d*c
 return [(x-u-p,y-v-q),(x+u-p,y+v-q),(x+u+p,y+v+q),(x-u+p,y-v+q)]
def box(x,y,z,w,d,h,m,a=0):
 p=rect(x,y,w,d,a);B.add([(u,v,z) for u,v in p]+[(u,v,z+h) for u,v in p],cube,m)
def area(p):return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))*.5
def poly(p,z,m,h=0):
 if p[0]==p[-1]:p=p[:-1]
 if len(p)<3:return
 if area(p)<0:p=p[::-1]
 n=len(p);v=[(x,y,z) for x,y in p]
 if not h:B.add(v,[tuple(range(n))],m);return
 B.add(v+[(x,y,z+h) for x,y in p],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
def tube(x,y,z,r,h,m,n=12,r2=None):
 p=[(cos(tau*i/n),sin(tau*i/n)) for i in range(n)]
 r2=r if r2 is None else r2
 B.add([(x+u*rr,y+v*rr,t) for rr,t in [(r,z),(r2,z+h)] for u,v in p],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m)
def segment(p,q,z,w,h,m,ext=0):
 x,y=p;u,v=q;d=hypot(x-u,y-v)
 if d>.005:box((x+u)*.5,(y+v)*.5,z,d+ext,w,h,m,atan2(v-y,u-x))
def path(p,z,w,h,m,ext=.015):
 for u,v in zip(p,p[1:]):segment(u,v,z,w,h,m,ext)
def arc(x,y,r,a=0,b=tau,n=64,ry=None):return [(x+r*cos(a+(b-a)*i/n),y+(ry or r)*sin(a+(b-a)*i/n)) for i in range(n+1)]
def frame(x,y,a=0):
 c,t=cos(a),sin(a)
 def f(u,v,z,w,d,h,m):box(x+c*u-t*v,y+t*u+c*v,z,w,d,h,m,a)
 return f
def localpt(x,y,a,u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
def rgba(c):return (*c,1)
def make(name,c,rough=.6,metal=0,tex=None,scale=1,bump=.0,emit=0,noise=None):
 m=bpy.data.materials.new(name);m.diffuse_color=rgba({'grass_ground':(.132,.239,.045),'brick_wall_08':(.34,.109,.057),'concrete_pavement':(.382,.36,.35),'asphalt_02':(.106,.105,.095)}.get(tex,c));m.use_nodes=True
 nt=m.node_tree;L=nt.links.new
 def node(k,x,y):
  o=nt.nodes.new('ShaderNode'+k);o.location=(x,y);return o
 bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgba(c);bs.inputs['Roughness'].default_value=rough;bs.inputs['Metallic'].default_value=metal
 if emit:
  bs.inputs['Emission Color'].default_value=rgba(c);bs.inputs['Emission Strength'].default_value=emit
 if tex or noise:
  geo=node('NewGeometry',-1350,30)
  v=node('VectorMath',-1140,30);v.operation='SCALE';v.inputs['Scale'].default_value=1/scale;L(geo.outputs['Position'],v.inputs[0])
  if tex:
   def image(k,h,y):
    texn=node('TexImage',-920,y);texn.image=bpy.data.images.load(str(base/'base'/'assets'/k),check_existing=True)
    if h:texn.image.colorspace_settings.name='Non-Color'
    texn.projection='BOX';L(v.outputs[0],texn.inputs[0]);return texn.outputs[0]
   fac=image(tex+'.jpg',False,200);bh=image(tex+'_h.jpg',True,-170)
  else:
   a=node('TexNoise',-870,140);L(v.outputs[0],a.inputs[0]);a.inputs['Scale'].default_value=1;a.inputs['Detail'].default_value=5
   fac=bh=a.outputs[0]
  mix=node('MixRGB',-520,240)
  if noise:
   mix.inputs[1].default_value=rgba(tuple(i*noise[0] for i in c));mix.inputs[2].default_value=rgba(tuple(i*noise[1] for i in c));L(fac,mix.inputs[0])
  else:
   mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.;mix.inputs[2].default_value=rgba(c);L(fac,mix.inputs[1])
  src=mix.outputs[0]
  if tex=='grass_ground':
   nn=node('TexNoise',-900,-580);L(geo.outputs['Position'],nn.inputs[0]);nn.inputs['Scale'].default_value=.06;nn.inputs['Detail'].default_value=6
   tint=node('MixRGB',-620,-510);L(nn.outputs[0],tint.inputs[0]);tint.inputs[1].default_value=(.22,.55,.4,1);tint.inputs[2].default_value=(2.15,1.6,.65,1)
   mm=node('MixRGB',-330,280);mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1.;L(src,mm.inputs[1]);L(tint.outputs[0],mm.inputs[2]);src=mm.outputs[0]
  L(src,bs.inputs['Base Color'])
  if bump:
   bp=node('Bump',-310,-80);bp.inputs['Distance'].default_value=bump;bp.inputs['Strength'].default_value=.68;L(bh,bp.inputs['Height']);L(bp.outputs[0],bs.inputs['Normal'])
 return m
def cyl(p,q,r,m,n=7):
 d=(Vector(q)-Vector(p)).normalized();v=d.orthogonal().normalized();w=d.cross(v).normalized()
 pts=[tuple(Vector(t)+r*(cos(j*tau/n)*v+sin(j*tau/n)*w))for t in [p,q] for j in range(n)]
 B.add(pts,[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)],m)
def brickmesh(x,y,ang,u0,u1,z,h,v,dep,m):
 c,t=cos(ang),sin(ang)
 def ring(u0,u1,b,t0,d):
  return [(x+u*c-d*t,y+t*u+c*d,g) for u,g in [(u0,b),(u1,b),(u1,t0),(u0,t0)]]
 q=U(.0011,.00292)
 p=ring(u0,u1,z,z+h,v+.001)+ring(u0,u1,z,z+h,v-dep+q)+ring(u0+q,u1-q,z+q,z+h-q,v-dep)
 B.add(p,[(3,2,1,0),(8,9,10,11),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11)],m)
