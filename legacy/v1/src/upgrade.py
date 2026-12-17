"""Layer the measured stand, west entrances and lab on the published campus."""
import bpy,bmesh,os,sys,random as R,json,math
import numpy as np
from math import *
from mathutils import Vector,Matrix
from pathlib import Path
here=Path(__file__).resolve().parent
base=here
os.chdir(here)
def run(f):
 exec(compile((here/(f+'.py')).read_text(),f+'.py','exec'),globals())
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
R.seed(20731)
U=R.uniform;pick=R.choice
origin=Vector((0,0,0))
run('common')
M=bpy.data.materials
def findmat(name):
 return next(m for m in M if m.name.startswith(name))
cast=findmat('看台 · 暖灰石材');gran=findmat('芝麻灰花岗岩')
concrete=findmat('预制清水混凝土');metal=findmat('深灰金属窗框');cap=findmat('铝合金压顶');zinc=findmat('钛锌板')
road=findmat('沥青');pave=findmat('灰麻石板');redtile=findmat('广场陶砖');tile=findmat('深灰地砖')
bronze=findmat('铸铜');snow=findmat('暖白石灰石');railmat=findmat('看台 · 不锈钢栏杆')
dkbr=findmat('烧结砖 · 棕褐');rubber=findmat('看台 · 弹性胶条')
linepaint=make('冷白反光漆',(.75,.732,.65),.62)
seal=make('凹缝 · 炭黑硅酮',(.009,.011,.015),.68)
def greyglass(name,col,weight=.31,tint=(.51,.62,.68)):
 m=make(name,col,.063,.19);bs=m.node_tree.nodes.get('Principled BSDF')
 bs.inputs['IOR'].default_value=1.51;bs.inputs['Transmission Weight'].default_value=weight
 bs.inputs['Coat Weight'].default_value=.28;bs.inputs['Coat Roughness'].default_value=.052
 return m
glasses=[greyglass('灰蓝夹胶玻璃 · %02d'%i,tuple(t*p for p in (.078,.137,.181)),.54)for i,t in enumerate((.64,.83,.91,1.04))]
def remove_parts(tag,keep):
 o=s.objects.get(tag) or next(o for o in s.objects if o.type=='MESH'and o.name.startswith(tag))
 m=bmesh.new();m.from_mesh(o.data);pool=set(m.verts);kill=[];n=0
 while pool:
  g=[pool.pop()]
  for v in g:
   for e in v.link_edges:
    u=e.other_vert(v)
    if u in pool:pool.remove(u);g.append(u)
  p=np.array([v.co[:]for v in g]);a,b=p.min(0),p.max(0)
  if not keep(*((a+b)*.5),*(b-a)):kill.extend(g);n+=1
 if kill:bmesh.ops.delete(m,geom=kill,context='VERTS');m.to_mesh(o.data);o.data.update()
 m.free()
 print('REPLACE',tag,n,flush=True)
 return n
def camera(i,name,at,target,lens,az=-19,el=32,shift=0,ortho=0):
 c=obj('%02d · '%i+name,bpy.data.cameras.new(name))
 c.location=Vector(at);c.rotation_euler=(Vector(target)-Vector(at)).to_track_quat('-Z','Y').to_euler()
 c.data.lens=lens;c.data.shift_y=shift;c.data.clip_end=6000;c.data.clip_start=.035
 if ortho:c.data.type='ORTHO';c.data.ortho_scale=ortho;c.rotation_euler=(0,0,0)
 c['az']=az;c['el']=el;c['ev']=.04
 return c
def win(u,v,z,w,d,h,m):box(-395.7-v,43+u,z,d,w,h,m)
def lb(a,b,r,m,n=12):cyl((-395.7-a[1],43+a[0],a[2]),(-395.7-b[1],43+b[0],b[2]),r,m,n)
def tap(what):
 Path('edition.json').write_text(json.dumps(what,indent=2,ensure_ascii=False))
report={}
run('terrace')
run('lettering')
if Path('gates.py').is_file():run('gates')
if Path('hvac.py').is_file():run('hvac')
if Path('laboratory.py').is_file():run('laboratory')
if Path('landscape.py').is_file():run('landscape')
flush('节点收尾')
s['west_triangles']=sum(len(o.data.loops)-2*len(o.data.polygons) for c in s.collection.children if c.name.startswith('14 ·') for o in c.objects if o.type=='MESH')
bpy.context.view_layer.update()
bpy.data.orphans_purge(do_recursive=True)
report.update(objects=len(s.objects),cameras=sum(o.type=='CAMERA'for o in s.objects),west_triangles=s['west_triangles'])
tap(report)
print('NEW',report,flush=True)
if os.getenv('DRAFT'):
 exec(compile(Path('render.py').read_text(),'render.py','exec'),globals())
else:
 bpy.ops.wm.save_as_mainfile(filepath=str(here/'NEU-Hunnan.blend'),compress=True)

