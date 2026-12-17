col('12  摄影机与日照')
s.world=bpy.data.worlds.new('秋日卷积云 · 实景环境')
s.world.use_nodes=True;nt=s.world.node_tree
bg=nt.nodes.get('Background');bg.inputs[1].default_value=.64
def node(k,x):
 n=nt.nodes.new('ShaderNode'+k);n.location=(x,220);return n
geo=node('TexCoord',-1170);mapping=node('Mapping',-970);mapping.name='天光方位'
hdr=node('TexEnvironment',-710);hdr.image=bpy.data.images.load(str(base/'assets'/'sky.hdr'))
lim=node('VectorMath',-375);lim.operation='MINIMUM';lim.inputs[1].default_value=(7,7,7)
for A,ao,Q,qi in [(geo,'Generated',mapping,0),(mapping,0,hdr,0),(hdr,0,lim,0),(lim,0,bg,0)]:nt.links.new(A.outputs[ao],Q.inputs[qi])
sun=obj('九月 · 太阳',bpy.data.lights.new('夕照','SUN'));sun.data.energy=4.65;sun.data.color=(1,.801,.591);sun.data.angle=radians(1.12)
def sunangle(az,el):
 sun.rotation_euler=(-Vector((cos(radians(az))*cos(radians(el)),sin(radians(az))*cos(radians(el)),sin(radians(el))))).to_track_quat('-Z','Y').to_euler()
 mapping.inputs['Rotation'].default_value[2]=radians(-34-az)
sunangle(-37,29)
s.view_settings.exposure=.04
s.use_nodes=True;s.view_layers[0].use_pass_z=True
nt=s.node_tree;nt.nodes.clear()
def comp(k,x,y):
 n=nt.nodes.new('CompositorNode'+k);n.location=(x,y);return n
def op(a,k,v,x,y):
 n=comp('Math',x,y);n.operation=k;nt.links.new(a,n.inputs[0])
 if type(v) in (int,float):n.inputs[1].default_value=v
 else:nt.links.new(v,n.inputs[1])
 return n.outputs[0]
r=comp('RLayers',-1000,340);z=r.outputs['Depth']
d=op(op(z,'SUBTRACT',48,-790,40),'MAXIMUM',0,-585,40)
next(n for n in nt.nodes if n.type=='MATH' and n.operation=='SUBTRACT').name='透视起点'
f=op(d,'MULTIPLY',-.000111,-385,40);f.node.name='空气透视'
e=comp('Math',-195,40);e.operation='POWER';e.inputs[0].default_value=math.e;nt.links.new(f,e.inputs[1])
g=op(e.outputs[0],'MULTIPLY',-1,1,40);g=op(g,'ADD',1,183,40)
k=op(z,'LESS_THAN',8000,-128,-140);atten=op(g,'MULTIPLY',k,365,40)
mx=comp('MixRGB',595,340);mx.inputs[2].default_value=(.571,.666,.761,1);mx.name='薄霭';nt.links.new(r.outputs[0],mx.inputs[1]);nt.links.new(atten,mx.inputs[0])
out=comp('Composite',843,340);nt.links.new(mx.outputs[0],out.inputs[0])
def cam(i,n,eye,target,lens,az=-37,el=29,shift=0):
 c=obj('%02d · '%i+n,bpy.data.cameras.new(n));c.location=eye;c.data.lens=lens;c.data.shift_y=shift;c.data.clip_end=8500;c.data.clip_start=.17
 c.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler();c['az']=az;c['el']=el
 if i==1:s.camera=c
cam(1,'图书馆 · 南广场',(57,48,3.1),(34,180,3.1),33,-36,21,.079)
cam(2,'东门 · 白塔一街',(447,199.1,1.6),(416,200,1.62),27,-31,24,.079)
cam(3,'全景 · 东南俯瞰',(751,-1119,1395),(6,-150,0),29,-135,25)
cam(4,'中庭 · 东立面',(179,200,3.4),(34,200,3.4),30,-30,27,.059)
cam(5,'学馆 · 中轴',(315,-227,211),(26,176,16),52,-35,25)
cam(6,'田径场 · 西看台',(-460,-153,176),(-314,63,4),31,-144,23)
cam(7,'生活区 · 校园南部',(-455,-552,254),(-18,-158,3),43,-133,30)
cam(8,'文管学馆 · 陶板',(-48,-2,12),(-152,96,12),41,-48,23,.042)
cam(9,'页岩砖 · 深窗洞',(76.78,151.78,11.08),(75.16,153.5,11.32),45,-24,31)
cam(10,'回望 · 赤陶竖肋',(-111.7,45,5.8),(-122,63,7.6),47,-48,28)
for c0 in [o for o in C.objects if o.type=='CAMERA' and int(o.name[:2])>8]:
 c0.data.dof.use_dof=True;c0.data.dof.aperture_fstop=7.1 if c0.name.startswith('09') else 4
 c0.data.dof.focus_distance=2.397 if c0.name.startswith('09') else 10.5
 c0.data.dof.aperture_blades=9
