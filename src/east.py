"""East entrance. Wall piers and the inscription return independently editable sub-assemblies.
Follow the campus approach photographs for the recessed brick panels, stone capital and wall fins."""
import mathutils
col('44  东门  |  题名石、砖柱石雕与门扇')
replace('东门旧门柱、内嵌砖块与题字',lambda o:o.name.startswith(('东门 · 校名石与砖柱','门柱 · 内凹砖面','校门铭文 ·')))
report['replaced']['东门旧路灯和重叠车挡']=filter_parts('路灯、长椅与挡车柱',lambda x,y,z,w,d,h:not(350.0<x<452.0 and 179.501<y<220.481))
epStone=[shade('东门 · 浅暖石柱 %d'%i,tuple(c*t for c in (.58,.494,.399)),.63,.016,.291,.031,.00169)for i,t in enumerate([.93,.98,1.,1.038,1.072])]
epBrick=[shade('东门 · 暗红墙砖 %d'%i,tuple(c*t for c in (.167,.049,.035)),.766,0,.49,.058,.00179)for i,t in enumerate([.721,.851,.937,1,1.077,1.142,1.264])]
epSeam=shade('东门 · 墙内阴角',(.109,.091,.078),.794,0,.343,.025,.0013)
epCold=shade('东门 · 水渍缝',(.171,.157,.149),.754,0,.274,.088,.0013)
epBase=brick('东门 · 两侧砖脚',(.186,.049,.033))
def eCapitalBlock(f,z,r):return [f.at(u,v,z)for u,v in rect(0,0,r,r)]
def epBand(f,r,z,h,steps,mt):
 rows=[eCapitalBlock(f,z+a*h,r+2*b)for a,b in steps]
 loft(rows,mt)
def epCourses(f,side,n,z,ht,d,scatter):
 # Long seams are cut into individual blocks. Corner returns are half mitred in plan.
 f(0,0,z,side-.078,side-.078,ht,epCold)
 for k in range(4):
  g=f.off(0,0,k*pi/2)
  for j in range(n):
   start=-side/2+side*j/n;end=start+side/n
   l=start+.002;r=end-.002
   pts=[(l,-side/2),(r,-side/2),(r-(d if j==n-1 else 0),d-side/2),(l+(d if j==0 else 0),d-side/2)]
   g.plate(pts,z,ht,pick(scatter))
def epCrow(f,z,main):
 # One bracket is made of a tapered socket, a carved transverse arm and two upper bearing blocks.
 for j in [-1,1]:
  x=j*.634
  f(x,-1.21,z+.013,.314,.229,.093,pick(epStone))
  epBand(f.off(x,-1.191),.218,z+.097,.116,[(0.,0.),(1.,.078)],pick(epStone))
  if main:
   elbow=[(-.483,.525),(-.472,.421),(-.413,.335),(-.299,.299),(.281,.299),(.375,.328),(.492,.449),(.51,.553),(.437,.54),(.407,.439),(.317,.411),(.166,.406),(.1,.462),(.045,.452),(.001,.337),(-.044,.452),(-.124,.483),(-.227,.443),(-.332,.46),(-.383,.504)]
   shape(f,[(x+a,z+b-.131)for a,b in elbow],-1.096,.205,pick(epStone))
   for a in [-.268,.268]:
    epBand(f.off(x+a,-1.296),.129,z+.279,.19,[(0,0),(.31,.012),(.799,.029),(1,.03)],pick(epStone))
   Y=[(x,-.931,z+.156),(x,-1.338,z+.151),(x,-1.448,z+.197),(x,-1.476,z+.29),(x,-1.389,z+.304),(x,-1.379,z+.247),(x,-.945,z+.252)]
   g=f.off(x+.083,-1.207,pi/2)
   shape(g,[(p+1.207,a)for _,p,a in Y],.169,.169,cap)
   shape(f,[(a*j,z+b)for a,b in [(0,.248),(.123,.111),(.258,.0),(.358,.0),(.186,.145),(.097,.268),(.069,.452),(0,.453)]],-1.093,.181,pick(epStone))
  else:
   for n in range(3):
    u=x+(n-1)*.369
    epBand(f.off(u,-1.251),.112,z+.046,.284,[(0,0),(.281,.015),(.53,.035),(1.,.042)],pick(epStone))
def epCloud(f,x,z,sz,mt):
 pts=[(-.384,-.171),(.124,-.171),(.173,-.156),(.187,-.103),(.186,.091),(.172,.138),(.124,.156),(-.171,.156),(-.213,.141),(-.214,-.036),(-.198,-.077),(-.176,-.092),(.094,-.092),(.113,-.078),(.113,.041),(.086,.067),(-.122,.067),(-.132,.037),(-.13,.006),(-.108,-.011),(.047,-.011)]
 path3(f,[(x+a*sz,-1.291,z+b*sz)for a,b in pts],.014*sz,mt,9)
def epPillar(y,main):
 f=Face(412.36,y,pi/2)
 # The photo has a deep inner recess and a second stepped reveal, repeated on the four faces.
 base=1.537 if main else 1.363
 ht=.067*69 if main else .067*55
 top=base+ht
 epCourses(f,2.954,4,.085,.196,.295,[gran,dkgran])
 epCourses(f,2.916,4,.281,base-.527,.321,epStone)
 epBand(f,2.946,base-.246,.246,[(0,0),(.083,0),(.167,-.041),(.445,-.142),(.685,-.151),(.738,-.128),(.899,-.133),(1.,-.218)],pick(epStone))
 flush('东门 · 柱础与起线 %s'%y,.0034)
 f(0,0,base,1.934,1.934,ht,epSeam)
 for k in range(4):
  g=f.off(0,0,k*pi/2)
  for row in range(69 if main else 55):
   lo=base+row*.067;hi=lo+.059
   inset=4<=row<(62 if main else 50)
   second=6<=row<(59 if main else 48)
   zones=[(-1.252,1.252,-1.239)] if not inset else [(-1.252,-.781,-1.239),(.781,1.252,-1.239)]
   if inset:
    zones+=[(-.781,.781,-1.105)]if not second else [(-.781,-.595,-1.105),(.595,.781,-1.105),(-.595,.595,-.991)]
   for a,b,v in zones:
    strip(g,a,b,v+.037,lo-.005,.074,.067,epSeam)
    start=-1.25-.124*(row%2)
    for j in range(floor((a-start)/.25),ceil((b-start)/.25)):
     l=max(a,start+j*.25)+.0038;r=min(b,start+(j+1)*.25)-.0038
     if r-l<.008:continue
     brickmesh(g.x,g.y,g.a,l,r,lo,hi-lo,v,.0086+U(-.001,.002),pick(epBrick))
     report['bricks']+=1
   if inset:
    for d,q in [(-1.239,-1.105)]+([(-1.105,-.991)] if second else []):
     w=.781 if d<-1.225 else .595
     for sig in (-1,1):
      g(w*sig+sig*.017,(q+d)/2,lo,.034,q-d+.012,.059,pick(epBrick))
      g(w*sig+sig*.022,(q+d)/2,lo-.005,.033,q-d,.067,epSeam)
      if row in (4,6,58,61,47,49):
       if w==.781 and row not in (4,62-1 if main else 50-1):continue
       if w==.595 and row not in (6,59-1 if main else 48-1):continue
       if sig==1:g(0,(q+d)/2,lo-(.015 if row<10 else -.055),2*w,q-d+.002,.014,pick(epBrick))
 flush('东门 · 双层退进砌砖凹龛 %s'%y)
 epBand(f,2.501,top-.003,.066,[(0,0),(.69,.033),(1.,.056)],epStone[2])
 epCourses(f,2.659,3,top+.062,.179,.274,epStone)
 ht=.462 if main else .337
 f(0,0,top+.237,2.205,2.205,ht,epStone[1])
 for k in range(4):
  epCrow(f.off(0,0,k*pi/2),top+.233,main)
 z=top+.223+ht
 epCourses(f,2.743,3,z,.061,.238,epStone)
 epBand(f,2.767,z+.054,.255,[(0,.0),(.171,.017),(.337,.076),(.583,.084),(.81,.132),(.867,.144),(1.,.146)],epStone[3])
 epCourses(f,3.074,4,z+.308,.061,.287,epStone)
 f(0,0,z+.369,2.531,2.531,.292,epStone[2])
 for k in range(4):
  g=f.off(0,0,k*pi/2)
  for t in [-1,1]:
   g(.796*t,-1.121,z+.406,.583,.321,.429,pick(epStone))
   epCloud(g,.796*t,z+.655,.934,epStone[1])
   epCloud(g,.207*t,z+.607,.558,epStone[3])
  g(0,-1.239,z+.372,.033,.058,.278,epStone[4])
 flush('东门 · 承托、卷云回纹与分段石檐 %s'%y,.0033)
 report.setdefault('gate_piers',[]).append([412.36,y,round(z+.835,3),69 if main else 55])
for side in (-1,1):
 epPillar(200+8.2*side,True)
 epPillar(200+18.75*side,False)

eRock=shade('东门 · 粉灰色粗凿花岗岩',(.438,.364,.333),.735,.008,.613,.151,.033)
def eastMineral(m):
 nt=m.node_tree;ln=nt.links.new;bs=nt.nodes['Principled BSDF'];geo=node(nt,'NewGeometry',-1274,-497)
 for j,frq,k in [(0,69.,.0116),(1,372.,.00274)]:
  n=node(nt,'TexNoise',-911,-551-j*387);ln(geo.outputs['Position'],n.inputs[0]);n.inputs['Scale'].default_value=frq;n.inputs['Detail'].default_value=3.1
  b=node(nt,'Bump',24+j*233,-328-j*166);b.inputs['Distance'].default_value=k;b.inputs['Strength'].default_value=.411;ln(n.outputs['Fac'],b.inputs['Height'])
  ln(bs.inputs['Normal'].links[0].from_socket,b.inputs['Normal']);ln(b.outputs[0],bs.inputs['Normal'])
  r=node(nt,'ValToRGB',-642,-476-j*372)
  r.color_ramp.elements[0].position=.26;r.color_ramp.elements[1].position=.68
  r.color_ramp.elements[0].color=(.047,.033,.032,1.)
  r.color_ramp.elements[1].color=(1.56,1.49,1.514,1.)
  ln(n.outputs[0],r.inputs[0])
  mix=node(nt,'MixRGB',10+j*209,367-j*113);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.41-.19*j
  ln(r.outputs[0],mix.inputs[2]);ln(bs.inputs[0].links[0].from_socket,mix.inputs[1]);ln(mix.outputs[0],bs.inputs[0])
 bs.location=(612,298);nt.nodes['Material Output'].location=(968,313)
eastMineral(eRock)
epInk=varnish(shade('校名 · 石刻内填藏青色漆',(.011,.057,.076),.43,.074,.264,.057,.004),.181,.241)
def epGranite(f):
 # Closed warped hexahedron with a shared vertex on each chipped edge. No texture displacement.
 I,J,K=234,29,42
 vv=[];fs=[];index={}
 def coord(i,j,k):
  address=i,j,k
  if address in index:return index[address]
  a,b,c=i/I,j/J,k/K
  x=(a-.5)*(10.86-.386*c);v=(b-.5)*(1.519-.117*c)
  h=.305+c*1.786
  mag=sum(1 for p in (a,b,c)if p<.001 or p>.999)
  def weather(jj):
   q=Vector((x*2.571+jj*21.45,v*2.873+9.89*jj,h*3.339))
   return .0262*mathutils.noise.noise(q)+.0112*mathutils.noise.noise(q*2.946)+U(-.0043,.0043)
  x+=weather(1) if a==0 or a==1 else U(-.007,.007)
  v+=weather(2) if b==0 or b==1 else U(-.007,.007)
  h+=weather(3) if c==0 or c==1 else U(-.007,.007)
  if mag>1:
   if a==0 or a==1:x+=(.5-a)*U(.024,.075)
   if b==0 or b==1:v+=(.5-b)*U(.024,.076)
   if c==0 or c==1:h+=(.5-c)*U(.024,.073)
  index[address]=len(vv);vv.append(f.at(x,v,h))
  return len(vv)-1
 def side(n,m,callback,reverse):
  for i in range(n):
   for j in range(m):
    a,b,c,d=[coord(*callback(*pair))for pair in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]]
    if reverse:a,b,c,d=d,c,b,a
    fs.extend([(a,b,c),(c,d,a)] if R.random()<.5 else [(b,c,d),(d,a,b)])
 for t in (0,1):
  side(I,K,lambda a,b:(a,t*J,b),t)
  side(J,K,lambda a,b:(t*I,a,b),not t)
  side(I,J,lambda a,b:(a,b,t*K),not t)
 B.add(vv,fs,eRock)
 ob=flush('东门 · 粗凿题名石')
 bm=bmesh.new();bm.from_mesh(ob.data)
 for e in bm.edges:
  if e.is_manifold and e.calc_face_angle()>.85:e.smooth=False
 for p in bm.faces:p.smooth=True
 bm.to_mesh(ob.data);bm.free()
 # Change the cutter's back profile with elevation so that the carving has even depth across the battered face.
 for j,letter in enumerate('东北大学'):
  tag='东门 · 题字 '+letter
  tmp=plate_art(f,j,(j-1.5)*2.005-.413,-.681,1.221,.01543,epInk,.195,tag)
  tmp.data.bevel_depth=0
  dg=bpy.context.evaluated_depsgraph_get()
  me=bpy.data.meshes.new_from_object(tmp.evaluated_get(dg));cutter=obj(tag+' · 刻槽',me)
  cutter.matrix_world=tmp.matrix_world.copy();bpy.data.objects.remove(tmp,do_unlink=True)
  bm=bmesh.new();bm.from_mesh(me)
  for a in bm.verts:a.co.z-=a.co.y*.03275
  bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.000014)
  bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
  md=ob.modifiers.new('阴刻 · '+letter,'BOOLEAN');md.operation='DIFFERENCE';md.object=cutter;md.solver='EXACT'
  md.material_mode='TRANSFER'
  dg=bpy.context.evaluated_depsgraph_get()
  cutmesh=bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
  nf=len(ob.data.polygons)
  ob.modifiers.remove(md);ob.data=cutmesh
  bpy.data.objects.remove(cutter,do_unlink=True)
  print('GRANITE',letter,nf,len(ob.data.polygons),flush=True)
  if len(ob.data.polygons)<nf*.96:raise ValueError('invalid carving '+letter)
 inkCount=sum(1 for p in ob.data.polygons if p.material_index==1)
 assert inkCount>850,inkCount
 report['east_inscription']={'shape':'closed carved mesh','engraving_faces':inkCount,'triangles':len(ob.data.loops)-2*len(ob.data.polygons),'letters':'东北大学','orientation':pi/2}
efRock=Face(440.24,200,pi/2)
epGranite(efRock)
egrass=shade('题名石 · 短草',(.076,.148,.041),.87,.0,.644,.139,.016)
def epLawn(g):
 g(0,0,.014,15.547,4.159,.293,egrass)
 for q in [-1,1]:
  for j in range(16):
   g((j-7.5)*.989,q*2.164,.071,.985,.188,.26,pick(epStone))
  for j in range(5):
   g(q*7.817,(j-2)*.847,.068,.171,.841,.261,pick(epStone))
 flush('东门 · 题名石草坪与白色缘石',.007)
 for i in range(20630):
  u=U(-7.715,7.715);v=U(-2.067,2.067)
  if abs(u)<5.366 and abs(v)<.735:continue
  a=U(0,tau);w=U(.002,.007)
  h=.304+U(.018,.086)*(.792+.338*sin(3*u+v*4)*cos(2*v+u*7))
  B.add([g.at(u-w*cos(a),v-w*sin(a),.299),g.at(u+w*cos(a),v+w*sin(a),.299),g.at(u+U(-.018,.018),v+U(-.018,.018),h)],[(0,1,2)],pick([egrass,green,egrass]))
 flush('东门 · 草地边缘')
epLawn(efRock)

def epLeaf(f,slope,lo,hi,n,h,badge=False):
 # Expandable black gate in the photos. A bay has two sets of crossed links with round pivot heads.
 g=f.off(0,0);base=.112
 for j in range(n+1):
  u=slope*(lo+(hi-lo)*j/n);m=slope*(lo+(hi-lo)*(j+.5)/n)
  w=(hi-lo)/n
  for q in (-1,1):
   g(u,q*.163,base+.146,.073,.065,h-.164,lacquer)
   g(u,q*.164,base+h-.049,.093,.084,.057,iron)
   g(u,q*.164,base+.132,.099,.088,.119,iron)
   if j%2==0:
    roundel(g,u,q*.169+.031,base+.085,.084,black,23,.064)
    roundel(g,u,q*.167-.033,base+.085,.023,steelTurn,18,.0041)
  g(u,0,base+h-.087,.083,.364,.075,lacquer)
  if j>=n:continue
  for e in (0,1):
   z=base+.288+(h-.454)*.498*e
   for sig in (-1,1):
    a0=atan2((h-.471)/2,w);dx=.021*sin(a0);dy=.021*cos(a0)
    xx=m+sig*w/2;bb=m-sig*w/2;b=z+(h-.471)*.5
    points=[(xx-dx,z-sig*dy),(xx+dx,z+sig*dy),(bb+dx,b+sig*dy),(bb-dx,b-sig*dy)]
    for side in (-1,1):shape(g,points,.097*side+sig*.019,.031,lacquer)
   roundel(g,m,-.135,(z+b)/2,.0311,iron,20,.012)
   roundel(g,m,-.148,(z+b)/2,.0128,steelTurn,16,.005)
  for q in (-1,1):g(m,q*.051,base+h-.113,w+.016,.046,.039,lacquer)
 if badge:
  crest(g,slope*4.477,-.224,base+.866,.352)
  g(4.477*slope,-.181,base+.64,.175,.139,.431,iron)
 u=lo*slope
 g(u,-.01,base+.034,.396,.503,h+.019,lacquer)
 g(u,-.241,base+.071,.326,.08,h*.542,nickel)
 g(u,-.284,base+h*.631,.322,.051,.322,glassblack)
 for i in (0,1):
  g(u-.051+.11*i,-.317,base+h*.709,.061,.019,.071,metalRed)
 g(u,-.036,base+h+.031,.446,.58,.051,iron)
 g(u,-.285,base+.156,.137,.032,.026,metalRed)
def epFence(f,x1,x2):
 n=ceil((x2-x1)/3.019)
 for j in range(n):
  a=x1+j*(x2-x1)/n;b=x1+(j+1)*(x2-x1)/n
  strip(f,a,b,0,.001,.392,.256,epBase)
  strip(f,a,b,0,.257,.456,.089,gran)
  for t in (.417,.568,2.129,2.286):strip(f,a,b,0,t,.052,.043,lacquer)
  for k in range(18):
   x=a+(b-a)*(k+.5)/18
   f(x,0,.341,.026,.026,2.088,lacquer)
   tube(*f.xy(x,0),2.393,.031,.129,lacquer,5,.001)
   if k%3==1:
    path3(f,[(x+.139*cos(a),-.022,2.201+.089*sin(a))for a in np.linspace(0,tau,26)],.009,iron,7)
  f(a,0,.296,.107,.109,2.179,lacquer)
  f(a,0,2.469,.126,.129,.057,iron)
def epRail(f,z=0.112,w=3.281):
 for i in [-1,1]:
  u=i*(w/2-.04)
  f(u,0,z,.221,.486,.063,darkfoot)
  f(u,0,z+.062,.132,.283,.094,darkfoot)
  f(u,0,z+.15,.076,.076,.738,hoopMat)
  f(u,0,z+.881,.114,.118,.043,hoopMat)
 for y in [.149,.766]:f(0,0,z+y,w-.102,.065,.07,hoopMat)
 for j in range(22):f((j-10.5)*(w-.257)/22,0,z+.19,.029,.034,.602,hoopMat)
def epLight(x,y,h,sign):
 g=Face(x,y,pi/2)
 tube(x,y,.09,.214,.362,dkgran,14);tube(x,y,.43,.131,.225,iron,20,.086)
 tube(x,y,.644,.081,h-.642,zinc,16,.054)
 for xdir,r,z in [(sign,1.847,h),(-sign,1.145,h-3.022)]:
  p=[(xdir*r*(1.-cos(t)),0,z+r*sin(t))for t in np.linspace(0,pi/2,25)]
  path3(g,p,.046,zinc,12)
  soft_rect(g,xdir*(r+.241),0,z+r-.073,.721,.263,.118,.112,.022,iron,6)
  soft_rect(g,xdir*(r+.274),0,z+r-.089,.559,.231,.019,.106,.006,pvc,6)
def epBuilding(f,z,side):
 # Low red facing brick and wrap-around glazing by the side lane. Depth follows the pale roof slab.
 w=25.375;d=7.532;ht=3.938
 f(0,d/2,z-.136,w+.183,d+.17,.207,dkgran)
 f(0,d/2,z+ht-.131,w,d,.184,cap)
 # Outer face, and side and rear faces. The rooms behind are intentionally not fitted out.
 for k in range(4):
  g=f.off(0,d/2,k*pi/2)
  wide=(w,d,w,d)[k]
  dep=(d,w,d,w)[k]
  g=g.off(0,-dep/2)
  a=-wide/2;b=wide/2
  if k==2:
   wall(g,a,b,z+.03,ht-.091,epBase,.36,0)
   continue
  spans=[(-10.362,-5.19,False),(-3.716,-1.876,True),(.482,4.234,False),(5.417,11.876,False)]if k==0 else [(-2.889,2.592,False)]
  if k==0 and side>0:spans=[(-b,-a0,door) for a0,b,door in spans[::-1]]
  j=a
  for l,r,door in spans:
   wall(g,j,l,z+.028,ht-.062,epSeam,.338,.006)
   physical_skin(g,j,l,z+.061,z+ht-.064,-.004,epBrick)
   wall(g,l,r,z+3.062,.781,epBase,.338,.0)
   if not door:
    wall(g,l,r,z+.043,.695,epBase,.338,.0)
    g((l+r)*.5,.088,z+.708,r-l+.042,.445,.078,gran)
    glazed(g,(l+r)*.5,.173,z+.786,r-l,2.276,skyGlass,iron,1.296,.456)
    g((l+r)*.5,.827,z+.756,r-l,.025,2.31,pick(behind))
   else:
    entry(g,(l+r)/2,.127,z+.074,r-l,2.994,iron,skyGlass,2.318)
    g((l+r)*.5,-.47,z-.035,r-l+.867,1.566,.12,gran)
   g((l+r)*.5,-.056,z+3.06,r-l+.089,.173,.037,cap)
   j=r
  wall(g,j,b,z+.038,ht-.067,epBase,.337,.0)
  physical_skin(g,j,b,z+.047,z+ht-.083,-.003,epBrick)
 for k in (-1,1):
  f(0,d*(k+1)*.5,z+ht-.113,w+.294,.336,.212,cap)
  f(w*k/2,d*.5,z+ht-.113,.309,d+.317,.211,cap)
  for dy in (0.,d):
   f(k*(w/2-.724),dy,z+.142,.095,.113,ht-.19,white)
 f(0,d/2,z+ht+.049,w-.233,d-.284,.036,roofSkin)
 for j in [-1,1]:
  u=j*(w/2-.441)
  f.pipe((u,-.059,z+.089),(u,-.059,z+ht-.113),.052,hoopMat,16)
  for i in range(3):tube(*f.xy(u,-.059),z+.817+i*1.201,.063,.028,iron,18)
 flush('东门 · 车道旁砖面平房 %d'%side,.0014)
def epGate():
 f=Face(412.36,200,pi/2)
 region(358.364,425.683,162.233,180.816);region(358.332,425.683,219.135,236.539)
 for side in (-1,1):
  epLeaf(f,side,2.246,6.673,9,1.563,True)
  epLeaf(f,side,10.295,13.268,17,1.531)
  u=16.596*side
  f(u,0,.093,.471,.537,1.144,steelSheet)
  f(u,-.286,.701,.341,.166,.534,iron)
  f(side*14.867,-.059,.948,3.41,.081,.088,pvc)
  for j in range(5):f(side*(13.493+j*.677),-.109,.952,.261,.038,.081,metalRed)
  epFence(f,*sorted([20.121*side,45.693*side]))
  epRail(f.off(side*19.477,-2.411,-side*1.232))
  f(side*20.979,-.71,.016,1.332,2.214,.207,gran)
  f(side*20.979,-.71,.221,1.185,2.056,.063,earth)
  for delta in (-1,1):
   f(side*20.979+delta*.628,-.71,.208,.085,2.218,.101,gran)
   f(side*20.979,-.71+delta*1.071,.207,1.328,.081,.101,gran)
  for k in (-1,1):plant(*f.xy(side*21.018,-.71+.461*k),.632,.281,.811,3)
  for j in range(2):
   a=f.off(side*(18.853+j*.517),-3.151-j*.464)
   a(0,0,.103,.361,.361,.054,black)
   tube(*a.xy(0,0),.154,.169,.493,hoopMat,21,.074)
   tube(*a.xy(0,0),.522,.111,.086,black,21,.096)
   tube(*a.xy(0,0),.644,.075,.221,iron,21,.024)
  epLight(395.35,200+side*9.968,6.938,-side)
  flush('东门 · 伸缩扇、白栏、蓝色校徽与铰接轮',.0025)
  g=Face(381.211,200+side*23.118,0 if side>0 else pi)
  epBuilding(g,.146,side)
  g(0,-.932,.012,27.116,2.668,.134,tread)
  for j in range(5):
   x=396.593+j*3.24
   plant(x,200+side*23.323,U(4.368,7.588),.029,.644,j%2)
   for i in range(5):plant(x+.596*i,200+side*(22.477-.075*i),U(.376,.846),.031,.97,3)
  for y in (31.804,35.26):
   for j in range(10):
    plant(361.428+j*5.173,200+side*(y+U(-.321,.321)),U(5.319,9.316),.024,.746,j%2)
 flush('东门 · 两翼入口步道和绿篱')
epGate()
