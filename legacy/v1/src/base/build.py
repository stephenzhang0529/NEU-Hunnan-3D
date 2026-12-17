import bpy, os, sys, time, math, json, random as R
import numpy as np
from math import *
from mathutils import Vector
from pathlib import Path
base=Path(__file__).resolve().parent
os.chdir(base)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.name='浑南 · 九月 | NEU Hunnan'
s.unit_settings.system='METRIC'
s.render.engine='CYCLES'
s.render.resolution_x=4096;s.render.resolution_y=2304;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.cycles.samples=1024;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_min_samples=64;s.cycles.adaptive_threshold=.006
s.cycles.use_denoising=True;s.cycles.max_bounces=10;s.cycles.diffuse_bounces=4;s.cycles.glossy_bounces=5;s.cycles.transparent_max_bounces=12;s.cycles.sample_clamp_indirect=5
s.render.use_persistent_data=False
bpy.context.preferences.filepaths.save_version=0
ways={int(i):(d,p) for i,d,p in json.load(open('ways.json'))}
point=lambda i:ways[i][1]
R.seed(1923);U=R.uniform;pick=R.choice
pi2=tau
def col(name):
 global C
 C=bpy.data.collections.new(name);s.collection.children.link(C);print('COLLECTION',name,flush=True)
def obj(n,d):
 o=bpy.data.objects.new(n,d);C.objects.link(o);return o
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
   md=o.modifiers.new('石材倒角','BEVEL');md.width=bevel;md.segments=2;md.harden_normals=True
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
    texn=node('TexImage',-920,y);texn.image=bpy.data.images.load(str(base/'assets'/k),check_existing=True)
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
brick=make('清水陶砖 · 红棕',(2.62,.86,.55),.78,0,'brick_wall_08',2.05,.016)
terra=make('陶板 · 锈色',(2.04,.62,.4),.66,0,'brick_wall_08',1.85,.011)
dkbr=make('烧结砖 · 棕褐',(1.50,.62,.47),.72,0,'brick_wall_08',2.2,.013)
oldbr=make('校门 · 深红砖',(1.68,.49,.37),.81,0,'brick_wall_08',1.94,.018)
white=make('暖白石灰石',(.69,.66,.58),.63,noise=(.8,1.15),scale=2.6,bump=.004)
stone=make('预制清水混凝土',(.41,.39,.355),.67,noise=(.65,1.3),scale=.48,bump=.004)
gran=make('芝麻灰花岗岩',(.4,.362,.324),.49,noise=(.04,1.96),scale=.028,bump=.003)
cap=make('铝合金压顶',(.25,.265,.28),.34,.55)
zinc=make('钛锌板',(.095,.116,.137),.34,.47)
metal=make('深灰金属窗框',(.039,.044,.052),.29,.7)
black=make('阴影缝',(.009,.012,.013),.68)
roof=make('屋面防水层',(.25,.255,.24),.81,noise=(.48,1.46),scale=1.6,bump=.014)
bronze=make('铸铜',(.42,.218,.097),.34,.67)
jade=make('铜绿',(.018,.07,.062),.44,.55)
wood=make('防腐木',(.33,.133,.051),.57,noise=(.6,1.4),scale=.12,bump=.004)
glass=[]
for i,c in enumerate([(.021,.046,.065),(.037,.077,.105),(.082,.126,.152),(.016,.025,.029),(.107,.144,.17),(.085,.096,.096),(.044,.063,.075)]):
 glass.append(make('中空玻璃 %02d'%i,c,.079 if i!=5 else .23,.73 if i!=5 else .42,noise=(.82,1.18),scale=3.7,bump=.026))
def pane():return pick([glass[0],glass[0],glass[1],glass[2],glass[0],glass[6],glass[1],glass[1],glass[5]])
lawn=make('细叶草坪',(.69,1.42,.77),.88,0,'grass_ground',4.3,.064)
edgegrass=make('林下地被',(.42,.88,.48),.91,0,'grass_ground',5,.057)
wild=make('秋日草地',(1.06,1.29,.73),.86,0,'grass_ground',7.5,.038)
pave=make('灰麻石板',(1.65,1.77,1.91),.56,0,'concrete_pavement',3.84,.009)
redtile=make('广场陶砖',(1.8,.77,.51),.69,0,'concrete_pavement',2.25,.019)
tile=make('深灰地砖',(.82,.99,1.07),.7,0,'concrete_pavement',3.7,.013)
road=make('沥青',(.63,.64,.68),.78,0,'asphalt_02',6.2,.024)
paint=make('地面白线',(.84,.81,.7),.54)
yellow=make('黄线',(.81,.47,.045),.65)
water=make('微风涟漪',(.016,.067,.064),.139,.47,noise=(.4,1.3),scale=.95,bump=.052)
red=make('国旗红',(.66,.014,.009),.52)
light=make('漫射灯罩',(.96,.82,.6),.31,emit=.48)
for fn in ['architecture','site','green','fine','micro','land','renew','gym','groves','photo','finish','stadium','newcams']:
 exec(compile(open(fn+'.py').read(),fn+'.py','exec'))
bpy.context.view_layer.update()
for area0 in bpy.context.screen.areas:
 if area0.type=='VIEW_3D':
  v=area0.spaces.active;v.clip_end=9000;v.clip_start=.2;v.region_3d.view_distance=850;v.region_3d.view_location=(25,75,10)
  v.shading.color_type='MATERIAL';v.shading.show_cavity=True;v.overlay.show_overlays=False
  v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=6
bpy.data.texts.load(str(base/'CREDITS.txt'))
s['geodata']='© OpenStreetMap contributors · ODbL · https://www.openstreetmap.org/copyright'
s['project']='东北大学浑南校区 / 以公开资料为依据的校园外景重建，非实测。北为 +Y，1 单位 = 1 米。'
bpy.ops.file.pack_all()
print('IMAGES',[(i.name,i.filepath) for i in bpy.data.images if i.source=='FILE' and not i.packed_file])
print('OBJECTS',len(s.objects),'FACES',sum(len(me.polygons) for me in bpy.data.meshes),flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(base/'NEU-Hunnan.blend'),compress=True)
