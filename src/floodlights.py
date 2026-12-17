# Install a hidden light rig and a scattering of illuminated windows, using the original v6 night pass.
# Camera 14 selects it through view_settings.show. All other views are daylight.
import bpy,random
from mathutils import Vector
def install(s):
 target_group=bpy.data.collections.new('48  田径场  |  夜场辅灯与窗光')
 s.collection.children.link(target_group)
 target_group.hide_render=True;target_group.hide_viewport=True
 R=random.Random(1923)
 def aim(name,loc,target,power,size,col):
  light=bpy.data.lights.new(name,'AREA');light.energy=power;light.color=col;light.shape='DISK';light.size=size
  l=bpy.data.objects.new(name,light);target_group.objects.link(l);l.location=loc;l.rotation_euler=(Vector(target)-l.location).to_track_quat('-Z','Y').to_euler()
 for sy in [-1,1]:
  for sx in [-1,1]:
   aim('球场主灯',(-345+sx*49,43+70*sy,22.63),(-350,43+sy*14,.5),19300,3.5,(.86,.914,1))
  aim('看台高杆灯',(-307,43+59*sy,24),(-399,43+sy*15,6.5),26300,3.68,(1,.917,.8))
 for u in range(-4,5):
  aim('膜下洗墙灯',(-406.76,43+3.38*u,9.36),(-402,43+u*3.47,14.38),24,1.43,(1,.876,.717))
 for u in [-31,-14,0,14,31]:
  aim('外廊灯',(-394.7,43+u,3.51),(-396.23,43+u,.1),34,1,(.96,.761,.394))
 # A restrained scattering of warm windows on the block facades behind the field
 v=[];f=[];mi=[]
 any_street=any(o.name.startswith('沈营大街西侧住宅')for o in s.objects)
 city=next(o for o in s.objects if o.name.startswith('沈阳浑南远景'))
 for j in range(0,len(city.data.vertices)-7,8):
  p=city.data.vertices[j].co;q=city.data.vertices[j+6].co
  if (-705<p.x<-470 and -35<p.y<544 and any_street):continue
  if p.z>0 or q.z<33 or p.x>-485 or p.x<-846 or not -340<p.y<510:continue
  for r in range(2,int(q.z/3.1)):
   for k in range(1,int((q.y-p.y)/3)):
    if R.random()>.236:continue
    x=q.x+.092;y=p.y+k*3.04;z=r*3.1+.45
    a=len(v);v.extend([(x,y-.89,z),(x,y+.89,z),(x,y+.89,z+1.54),(x,y-.89,z+1.54)])
    f.append((a,a+1,a+2,a+3));mi.append(R.randint(0,3))
 me=bpy.data.meshes.new('场外灯光');me.from_pydata(v,[],f);me.update()
 for color,power in [((1,.487,.163),.435),((.52,.74,1),.295),((1,.71,.46),.19),((.99,.84,.635),1.25)]:
  m=bpy.data.materials.new('暖窗');m.use_nodes=True;n=m.node_tree.nodes['Principled BSDF'];n.inputs['Emission Color'].default_value=(*color,1);n.inputs['Emission Strength'].default_value=power;me.materials.append(m)
 for p,j in zip(me.polygons,mi):p.material_index=j
 target_group.objects.link(bpy.data.objects.new('住宅窗光',me))
