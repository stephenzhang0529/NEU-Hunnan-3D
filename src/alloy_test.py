"""A vertical sheet with horizontal brushing under a small central light. No project input."""
import bpy, os, sys, json
import numpy as np
from pathlib import Path
from mathutils import Vector
from math import pi
base=Path(__file__).resolve().parents[1];cache=base/'info'
scene=bpy.context.scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.world=bpy.data.worlds.new('Black');scene.world.color=(0.,0.,0.)
scene.render.engine='CYCLES';scene.cycles.samples=20;scene.cycles.max_bounces=2
scene.cycles.use_denoising=False;scene.render.resolution_x=240;scene.render.resolution_y=240;scene.render.resolution_percentage=100
scene.view_settings.view_transform='Standard'
bpy.ops.object.camera_add(location=(0.,-1.45,0.),rotation=(pi/2,0.,0.))
scene.camera=bpy.context.object;scene.camera.data.lens=50
bpy.ops.object.light_add(type='POINT',location=(0,-1.749,0))
bpy.context.object.data.energy=6.45;bpy.context.object.data.shadow_soft_size=.018
def make(name,c,r,m):
 obj=bpy.data.materials.new(name);obj.use_nodes=True
 bs=obj.node_tree.nodes.get('Principled BSDF')
 bs.inputs['Metallic'].default_value=m;bs.inputs['Roughness'].default_value=r
 return obj
def rgba(x):return (*x,1.)
def node(nt,k,x,y):return nt.nodes.new('ShaderNode'+k)
code=(base/'src'/'signmetal.py').read_text().split('steelSheet=')[0]
exec(code)
m=plaque_alloy('样板',(.584,.601,.614),.29,.671,.044)
bpy.ops.mesh.primitive_plane_add(size=1.1,rotation=(pi/2,0.,0.));o=bpy.context.object
bpy.ops.object.transform_apply(rotation=True,scale=True,location=True);o.data.materials.append(m)
bs=m.node_tree.nodes['Principled BSDF']
report=[]
for idx,(anis,angle)in enumerate(((.0,0.),(.671,0.),(.671,.25))):
 bs.inputs['Anisotropic'].default_value=anis;bs.inputs['Anisotropic Rotation'].default_value=angle
 scene.render.image_settings.file_format='OPEN_EXR';scene.render.image_settings.color_depth='32'
 src=cache/('alloy_%d.exr'%idx)
 scene.render.filepath=str(src)
 bpy.ops.render.render(write_still=True)
 im=bpy.data.images.load(str(src),check_existing=False)
 v=np.empty(240*240*4,dtype=np.float32);im.pixels.foreach_get(v)
 y,x=np.mgrid[-119.5:120.,-119.5:120.]
 v=v.reshape(240,240,4)[:,:,:3].mean(axis=-1)
 p=np.maximum(v-v.max()*.09,0.);p/=p.sum()
 a,b=np.sqrt((p*x*x).sum()),np.sqrt((p*y*y).sum())
 report.append([anis,angle,round(float(a),3),round(float(b),3),round(float(b/a),3)])
 print('COUPON',report[-1],flush=True)
(cache/'alloy.json').write_text(json.dumps(report,indent=1))
