col('08  配景  |  树池、庭院灯、座椅')
def lamp(x,y,a=0,h=6):
 f=frame(x,y,a)
 tube(x,y,.08,.22,.46,zinc,12,.14);tube(x,y,.51,.091,h-.48,metal,12,.052)
 f(.65,0,h-.05,1.38,.098,.092,metal);f(1.15,0,h-.086,1.02,.34,.129,zinc);f(1.19,0,h-.114,.86,.25,.032,light)
def bench(x,y,a):
 f=frame(x,y,a)
 for t in [-1,1]:
  f(t*.82,0,.06,.11,.5,.419,zinc);f(t*.82,.21,.425,.065,.09,.49,zinc)
 for j in range(5):f(0,j*.122-.244,.476,2.18,.106,.05,wood)
 for j in range(3):f(0,.22,.606+j*.136,2.18,.058,.12,wood)
for side in [-1,1]:
 for y in range(-10,385,24):
  lamp(34+side*76,y,pi if side<0 else 0,6.6)
 for x in range(-263,341,29):lamp(x,-28+side*6.7,-pi*side/2,7.5)
 for x in range(134,399,26):lamp(x,200+side*8.34,-pi*side/2,5.7)
 for y in [-24,85,107,129,261,299]:bench(34+side*42.45,y,-side*pi/2)
 for y in range(88,143,8):
  tube(34+side*10.25,y,.094,.16,.69,gran,24,.154)
  tube(34+side*10.25,y,.78,.14,.06,light,24);tube(34+side*10.25,y,.84,.155,.12,cap,24)
 for x in range(135,340,17):
  bench(x,200+side*6.9,0 if side>0 else pi)
 for x in range(-420,430,24):
  lamp(x,-554,pi,8)
 for y in range(-529,480,25):lamp(447.1,y,0,8)
 for y in range(-268,-42,21):lamp(34+side*23,y,0,4.6)
 for y in range(-400,398,25):lamp(-445,y,pi,8)
for i in range(13):
 for k in [-1,1]:tube(34+(-6+i)*3.61,200+k*61.55,.1,.31,.573,gran,24,.24)
for i in range(2):
 for k in [-1,1]:
  for j in range(5):
   x=424.5+i*4.6;y=200+k*(15+j*.9)
   tube(x,y,.094,.102,.8,white)
   tube(x,y,.73,.109,.11,red)
flush('路灯、长椅与挡车柱')
col('09  城市远景  |  推测性体量')
town=[make('远景米白',(.52,.484,.406)),make('远景暖灰',(.385,.339,.292)),make('远景冷灰',(.321,.365,.38)),make('城市玻璃',(.16,.25,.33),.29,.48)]
def tower(x,y,w,d,h,near=False):
 m=pick(town[:3]);n=round(h/3.1)
 box(x,y,-.29,w,d,h,m);box(x,y,h-.3,w+.63,d+.61,1.08,stone)
 box(x,y,h+.7,w*.43,d*.67,3.64,m)
 if near:
  for a in [0,pi]:
   f=frame(*localpt(x,y,a,0,-d/2),a)
   for u in [-w*.355,0,w*.355]:
    f(u,-.69,0,w*.21,1.51,h+1,m);f(u,-1.29,h-.55,w*.24,2.3,1.43,stone)
   for k in range(n):
    f(0,-.18,k*h/n+.83,w,.38,1.56,glass[6])
    for u in [-w*.355,0,w*.355]:f(u,-1.43,k*h/n+.53,w*.165,.17,1.87,glass[2])
   for j in range(1,int(w/3)):f(j*3-w/2,-.46,.1,.72,.94,h,m)
 else:
  for k in range(0,n,2):box(x,y,k*h/n,w+.06,d+.06,2.85,town[3])
for x in [-533,-597,-657]:
 for i in range(7):tower(x+U(-12,12),i*83+U(-3,18),36,22,U(71,98)*(.24 if i==0 else (.46 if i==1 else 1)),True)
for y in [-637,-741]:
 for i in range(-5,6):tower(i*83+U(0,15),y,47,24,U(36,79),True)
for i in range(212):
 a=U(0,tau);r=U(1270,2700);tower(r*cos(a),r*sin(a),U(32,81),U(16,36),U(28,114))
for j in range(6):tower(656,235-j*124,87,61,U(18,28),True)
for j in range(6):tower(-312+j*142,708,98,59,U(22,38),True)
for j in range(4):
 for k in [-1,1]:ground(-295+109*j,-407,107,209,wild,.017)
flush('沈阳浑南远景 · 示意')
col('10  植被  |  按点实例化')
vegcoll=C
# Single shared mesh per species. Object instances render at full density. Bounds only in the default viewport.
def import_tree(k,part,height):
 with bpy.data.libraries.load(str(base/'assets'/(k+'.blend'))) as (src,dst):dst.objects=[k+part]
 o=dst.objects[0]
 me=o.data;me.name=k+' · 共享枝叶'+part
 srcmesh.append((me,height))
 bpy.data.objects.remove(o,do_unlink=True)
srcmesh=[]
import_tree('tree_small_02','_LOD1',4.55)
import_tree('island_tree_02','_LOD1',3.41)
import_tree('fir_sapling_medium','_a_LOD1',8.86)
import_tree('shrub_01','_h_LOD0',.39)
import_tree('shrub_03','_a_LOD0',.4)
# seasonal tint, retaining scanned foliage
for m in list(bpy.data.materials):
 if m.name.startswith(('tree_small_02_leaves','island_tree_02_leaves')):
  nt=m.node_tree
  for n in list(nt.nodes):
   if n.type!='BSDF_PRINCIPLED' or not n.inputs[0].links:continue
   src=n.inputs[0].links[0].from_socket
   objinfo=nt.nodes.new('ShaderNodeObjectInfo');mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY'
   ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.interpolation='EASE'
   ramp.color_ramp.elements[0].color=(.62,.99,.82,1);ramp.color_ramp.elements[1].color=(3.7,.8,.26,1)
   ramp.color_ramp.elements.new(.78).color=(1.22,1.21,.79,1)
   nt.links.new(objinfo.outputs['Random'],ramp.inputs[0]);mix.inputs[0].default_value=.8
   nt.links.new(src,mix.inputs[1]);nt.links.new(ramp.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],n.inputs[0])
counts=[0]*5
def tree(x,y,h,t=0,z=.026,sl=1):
 me,baseh=srcmesh[t];o=bpy.data.objects.new(['乔木','阔叶','云杉','地被','花境'][t],me)
 vegcoll.objects.link(o);o.location=(x,y,z);o.rotation_euler=(U(-.048,.048),U(-.045,.045),U(0,tau))
 sc=h/baseh;w=sc*sl*U(.82,1.05);o.scale=(w,w,sc)
 o.display_type='BOUNDS';counts[t]+=1
def inside(x,y,p):
 c=False
 for (u,v),(a,b) in zip(p,p[1:]+[p[0]]):
  if (v>y)!=(b>y) and x<(a-u)*(y-v)/(b-v)+u:c=not c
 return c
def strip(x,y,X,Y,step,h,t,noise=.4,sl=.79):
 n=ceil(hypot(x-X,y-Y)/step)
 for j in range(n):
  a=(j+.5)/n;tree(x+(X-x)*a+U(-noise,noise),y+(Y-y)*a+U(-noise,noise),h*U(.83,1.23),pick(t) if isinstance(t,list) else t,sl=sl)
for i,(d,p) in ways.items():
 if d.get('landuse')!='forest' or i in [1111705529,1111705530,1111690311]:continue
 X,Y=zip(*p)
 for _ in range(int((max(X)-min(X))*(max(Y)-min(Y))/44)):
  x=U(min(X),max(X));y=U(min(Y),max(Y))
  if not inside(x,y,p) or inside(x,y,point(1111690281)) or (i==1111690307 and y>-320):continue
  if i==1111705533 and x<250 and y<353:continue
  tree(x,y,U(4.3,10.83),pick([0,0,1,0,2]),sl=U(.69,1.04))
for k in [-1,1]:
 for side in [-1,1]:
  x=34+k*(85+side*8.1)
  for p,q in [(-16,182),(217,362)]:strip(x,p,x,q,8.7,7,[0,0,1],.45,.68)
 for y in [-38,-18.6]:
  for x,X in [(-245,-147),(-114,-66),(77,188),(209,328)]:strip(x,y,X,y,8.6,6.7,[0,1],.32,.68)
 for y in [200+k*13,200+k*19]:
  for x,X in [(134,223),(232,334),(354,394)]:strip(x,y,X,y,8.1,6.51,[0,0,1],.36,.72)
 strip(34+k*52,81,34+k*52,135,9,5.98,[0,1],1,.8)
 strip(34+k*37,131,34+k*44,134,5,4.46,2)
 for dy in [-1,1]:
  strip(34+k*65,200+dy*38,34+k*65,200+dy*70,7,6.8,[0,1])
  strip(34+k*39,200+dy*68,34+k*61,200+dy*68,7,6,[2,0])
 strip(34+k*34,52,34+k*44,68,6.81,6.37,[0,1],1)
 strip(34+k*57,13,34+k*56,71,8.1,7.7,[0,0,2],1.4)
 for yy in [-52,-201,-242]:strip(34+k*16,yy,34+k*16,yy-30,6.52,6,[0,1,2])
 for y in [200+k*23,200+k*29]:strip(381,y,428,y,6,5.71,[0,2])
 for x in [341+k*9,-278+k*8]:
  for p,q in [(-16,181),(218,381)]:strip(x,p,x,q,8.5,7,[0,1],.47,.73)
 for y in [-185,-281,-156]:
  for a,b in [(-426,-312),(-275,-147),(226,325)]:strip(a,y,b,y,9,5.73,[0,1],.52,.68)
 for y in [200+k*10.8,200+k*14.7]:strip(-262,y,-65,y,8.93,7.3,[0,1],1.06,.67)
 for y in [200+k*4.2]:
  strip(357,y,411,y,3,1.9,1,.4)
 for x in [427]:
  for j in range(38):tree(x+U(-1.57,1.57),200+k*U(5.6,7.08),U(.29,.6),pick([3,4]),.32)
 for x in [-416,-303,-145,214]:
  strip(x,18,x,84,7.5,6.7,0)
 for y in [-529+k*3, -543+k*4]:strip(-426,y,422,y,8.61,8,[0,1,2],1.1)
 strip(-439+k*2,-499,-439+k*4,86,7.6,7.83,[0,1],1.6)
 strip(-423+k*2,111,-394+k*4,434,8.16,9.12,[0,1,2],1.7)
 strip(-302,515+k*6,425,464+k*6,8.87,8.8,[0,1,2],1.4)
 for y,Y in [(-505,170),(229,467)]:strip(439+k*3,y,439+k*3,Y,7.5,8.69,[0,1,2],1.33)
for x,y in [(94,56),(-27,27),(-36,109),(100,85),(96,119),(-17,80),(-9,6),(83,22)]:
 for j in range(19):tree(x+U(-4,4),y+U(-4,4),U(.8,2.4),1,sl=1.14)
for x in [425.73,428.28]:
 for i in range(97):tree(x+U(-.23,.23),200+U(-5.64,5.64),U(.15,.413),pick([3,4]),.33)
for j in range(540):
 x=U(-1320,1340);y=U(-1170,1160)
 if abs(x)>522 or abs(y)>613:tree(x,y,U(7,17),pick([0,1]))
print('VEGETATION',counts,flush=True)
