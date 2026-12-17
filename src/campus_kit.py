"""Shared work at the two eastern buildings, expressed in metres."""
bkPale=modular('东区 · 暖灰干挂板',(.539,.533,.502),(.133,.113,.083),1.043,.626,.0045,0,.068,rough=.452,relief=.00135)
bkGlass=pane('东区 · 蓝灰中空玻璃',(.647,.748,.811),.112,.048,1.211)
bkTint=pane('东区 · 浅灰窗玻璃',(.896,.939,.96),.068,.046,1.078)
bkWarm=modular('东区 · 桥面浅灰亚光石',(.393,.37,.342),(.13,.122,.103),.889,.427,.0047,.5,.142,False,rough=.563)
bkMaroon=brick('东区 · 红陶条砖',(.237,.065,.041))
bkSoffit=shade('东区 · 暖灰檐板',(.539,.534,.507),.56,0,.112,.065,.00043)
bkDrip=shade('东区 · 铝合金披水',(.176,.183,.187),.343,.627,.087,.012,.00013)
bkInfill=shade('东区 · 暗褐接缝',(.086,.061,.047),.731,0,.175,.098,.00051)
bkSand=shade('东区 · 荔面台阶',(.364,.349,.319),.692,0,.442,.081,.00215)
bkBlue=shade('东区 · 靛青蓝字',(.012,.064,.114),.375,.08)
bkStrip=modular('东区 · 竖纹金属面',(.562,.578,.579),(.103,.119,.121),.487,2.093,.0032,0,.039,vertical=True,metal=.337,rough=.369,relief=.0012)
bkFinish=varnish(shade('屋面 · 设备喷涂板',(.375,.398,.405),.411,.42,.122,.033,.00024),.12,.273)
def bkShades(f,u,v,z,w,h,roll):
 f(u,v+.924,z,w+.057,.079,h+.145,pick(behind))
 if roll<.337:
  q=.279+.55*R.random()
  f(u,v+.341,z+h*(1-q),w+.016,.023,q*h,pick(curtain))
  f(u,v+.323,z+h*(1-q),w+.017,.029,.031,zinc)
  for j in [-1,1]:
   f(u+j*w/2,v+.376,z,.068,.629,h,cement)
  f(u,v+.336,z-.012,w,.641,.029,dkgran)
 elif roll<.627:
  for k in (-1,1):
   a=U(.081,.332)*w
   m=pick(curtain);u0=u+k*(w-a)*.5
   f(u0,v+.347,z,a,.018,h,m)
   for j in range(4):
    f(u0+(j-1.5)*a*.242,v+.327+U(-.015,.016),z,a*.139,.041,h,m)
 else:
  f(u,v+.57,z,w+.014,.939,.044,dkgran)
def bkStripWindow(f,u,v,z,w,h,N=3,glass=bkGlass,shadow=True,hi=.521,m=iron,trim=True):
 f.sheet(u,v,z+.014,w-.01,h-.028,glass)
 pitch=w/N
 for k in range(N+1):
  x=u+k*pitch-w*.5
  f(x,v,z,.078,.154,h,m)
  f(x,v-.085,z+.012,.053,.017,h-.024,m)
  if k<N and shadow:bkShades(f,x+pitch/2,v,z,pitch,h,R.random())
 for t in ([.0,h-.076,h-hi]if .079<hi<h else [0.,h-.076]):
  f(u,v,z+t,w,.147,.071,m)
  f(u,v-.081,z+t+.019,w-.031,.019,.039,m)
 if trim:
  f(u,v-.055,z-.058,w+.102,.456,.061,bkDrip)
  f(u,v-.278,z-.079,w+.119,.021,.041,iron)
def bkDoor(f,u,v,z,w=1.062,h=2.292):
 f(u,v,z,w,.137,h,iron)
 f(u,v-.068,z+.026,w-.103,.071,h-.096,bkSoffit)
 f(u-.144,v-.113,z+1.332,w*.312,.043,.626,bkGlass)
 f(u+w*.339,v-.116,z+.915,.058,.037,.196,nickel)
 f(u+w*.29,v-.155,z+1.049,.138,.047,.023,bkDrip)
def bkRail(f,u,v,z,w,h=1.057,m=iron,capm=iron):
 n=ceil(w/1.229);L=w/n
 for j in range(n+1):
  x=u-w*.5+j*L
  f(x,v,z,.059,.057,h,m);f(x,v,z,.119,.118,.047,m)
  if j<n:
   for k in range(1,10):f(x+k*L/10,v,z+.099,.021,.021,h-.141,m)
 f(u,v,z+.078,w,.036,.046,m);f(u,v,z+h-.048,w+.079,.088,.067,capm)
def bkSlab(l,r,b,t,z,h,mt):
 if r-l>.0005 and t-b>.0005:box((l+r)/2,(b+t)/2,z,r-l,t-b,h,mt)
def bkParapet(f,a,b,z,h=.626,thick=.247,material=bkMaroon):
 if b-a<.01:return
 strip(f,a,b,thick/2,z-.046,thick,h+.045,material)
 strip(f,a-.084,b+.084,thick*.54,z+h-.044,thick+.132,.068,bkDrip)
 strip(f,a-.023,b+.021,thick+.01,z-.082,.056,.247,dkgran)
 for i in range(1,max(1,round((b-a)/2.07))):
  u=a+i*(b-a)/max(1,round((b-a)/2.07))
  f(u,thick*.54,z+h+.024,.021,thick+.132,.009,zinc)
def bkVent(f,z,r):
 tube(f.x,f.y,z-.009,r*1.549,.118,dkgran,16)
 tube(f.x,f.y,z+.109,r,.974,zinc,24)
 for h in (.169,.901,.982):tube(f.x,f.y,z+h,r*1.099,.041,bkFinish,24)
 for j in range(5):tube(f.x,f.y,z+1.06+j*.074,r*1.315,.036,bkDrip,24,r*1.06)
 tube(f.x,f.y,z+1.065,r*.891,.346,black,24)
 tube(f.x,f.y,z+1.407,r*1.497,.143,bkFinish,32,r*.25)
def bkHVAC(f,z,sz=1.):
 # Anchor rail feet on roof elevation z. Visible lateral slots, cap seams, fan rings and top grilles.
 w,d,h=2.738*sz,1.478*sz,1.163*sz
 for k in (-1,1):
  f(k*.331*w,0,z-.009,.227,d+.311,.217,gran)
  f(k*.331*w,0,z+.2,.117,d+.178,.085,iron)
 f(0,0,z+.283,w,d,h,bkFinish)
 for k in (0,1):
  q=f.off(0,0,pi*k)
  q(0,-d*.5-.013,z+.358,w-.118,.029,h-.129,iron)
  for j in range(14):q(0,-d*.5-.032,z+.383+j*(h-.191)/13,w-.126,.041,.019,bkDrip)
  for t in (-1,0,1):q((w*.5-.034)*t,-d*.5-.052,z+.349,.061,.063,h-.083,bkFinish)
  q(0,0,z+h+.282,w+.081,d+.086,.05,cap)if k==0 else None
  g=q.off(w*.251,0)
  tube(g.x,g.y,z+.331+h,.561*sz,.048,iron,40)
  tube(g.x,g.y,z+.366+h,.499*sz,.018,black,44)
  tube(g.x,g.y,z+.377+h,.13*sz,.038,bkFinish,20)
  for t in range(8):
   a=t*pi/4;gx=g.off(0,0,a)
   gx(.321*sz,0,z+.391+h,.37*sz,.114,.014,zinc)
   gx(.311*sz,0,z+.423+h,.423*sz,.017,.019,iron)
  for j in range(4):wire_ring(g,0,0,z+.432+h,(.19+j*.112)*sz,.009,iron,37,5)
 report.setdefault('roof_supports',[]).extend([list(f.at(k*.331*w,0,z))for k in (-1,1)])
def bkPortico(f,z,w,run,n,grade=.156):
 for j in range(n):
  front=-run+j*run/n;zs=grade+(z-grade)*(j+1)/n
  f(0,front+run/n/2,grade-.06,w,run/n+.003,zs-grade+.023,bkSand)
  ct=ceil(w/1.614)
  for i in range(ct):
   x=(i-(ct-1)/2)*w/ct
   f(x,front+run/n/2,zs-.044,w/ct-.004,run/n-.002,.044,bkSand)
   for r in range(3):f(x,front+.019+r*.014,zs,w/ct-.007,.004,.001,dkgran)
 for i in [-1,1]:
  a=i*(w/2+.106)
  for j in range(n):
   f(a,-run+(j+.5)*run/n,grade-.123,.214,run/n+.002,.186+(z-grade)*(j+1)/n,cap)

def bkSoftNormals(me,faces,degree=52):
 # Limit smooth shading to the soft surfaces. Preserve real corners and material seams.
 if type(me)==bpy.types.Object:me=me.data
 m=bmesh.new();m.from_mesh(me);m.normal_update()
 ids={i for i,v in enumerate(me.materials)if v in faces}
 for p in m.faces:
  if p.material_index in ids:p.smooth=True
 for e in m.edges:
  if not e.is_manifold:continue
  a,b=e.link_faces
  if a.material_index in ids or b.material_index in ids:
   if a.material_index!=b.material_index or e.calc_face_angle(0)>radians(degree):e.smooth=False
 m.to_mesh(me);m.free()
def bkSleeveCut(me,x,y,r,z,top,mat):
 # Cut a functional recess, leaving both the upholstery and the liner in the same linked mesh.
 ob=obj('切口 · 临时装配',me)
 t=bmesh.new()
 bmesh.ops.create_cone(t,cap_ends=True,cap_tris=False,segments=64,radius1=r*.943,radius2=r,depth=top-z,matrix=Matrix.Translation((x,y,(z+top)/2)))
 cut=bpy.data.meshes.new('内杯');cut.materials.append(mat);t.to_mesh(cut);t.free()
 tool=obj('切口 · 临时轮廓',cut)
 mod=ob.modifiers.new('凹口','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.material_mode='TRANSFER';mod.object=tool
 new=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
 bpy.data.objects.remove(tool,do_unlink=True);bpy.data.objects.remove(ob,do_unlink=True)
 return new
