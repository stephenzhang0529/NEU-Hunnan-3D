"""Road edges and planting. Whitewash bound to scanned trunk surfaces instead of adding cylinders."""
def rdWashTrunks():
 whitecoat={}
 for key in ('island_tree_02','tree_small_02_trunk'):
  old=bpy.data.materials.get(key)
  if not old:continue
  m=old.copy();m.name='秋季白灰刷干 · '+key
  nt=m.node_tree;L=nt.links.new
  geo=node(nt,'NewGeometry',-1640,-1386);objinfo=node(nt,'ObjectInfo',-1640,-1621)
  d=node(nt,'VectorMath',-1370,-1247);d.operation='SUBTRACT'
  L(geo.outputs['Position'],d.inputs[0]);L(objinfo.outputs['Location'],d.inputs[1])
  z=node(nt,'SeparateXYZ',-1098,-1338);L(d.outputs[0],z.inputs[0])
  noise=node(nt,'TexNoise',-1104,-1681);L(geo.outputs['Position'],noise.inputs[0])
  noise.inputs['Detail'].default_value=5;noise.inputs['Scale'].default_value=11.7
  edge=node(nt,'Math',-878,-1453);edge.operation='MULTIPLY_ADD';edge.inputs[1].default_value=.287;edge.inputs[2].default_value=1.014
  L(objinfo.outputs['Random'],edge.inputs[0])
  lip=node(nt,'Math',-669,-1506);lip.operation='MULTIPLY_ADD';lip.inputs[1].default_value=.122
  L(noise.outputs[0],lip.inputs[0]);L(edge.outputs[0],lip.inputs[2])
  test=node(nt,'Math',-471,-1421);test.operation='LESS_THAN'
  L(z.outputs['Z'],test.inputs[0]);L(lip.outputs[0],test.inputs[1])
  ramp=node(nt,'ValToRGB',-514,-1764)
  ramp.color_ramp.elements[0].position=.258;ramp.color_ramp.elements[0].color=(.166,.164,.139,1)
  ramp.color_ramp.elements[1].position=.768;ramp.color_ramp.elements[1].color=(.757,.758,.712,1)
  L(noise.outputs[0],ramp.inputs[0])
  for bs in list(nt.nodes):
   if bs.type!='BSDF_PRINCIPLED':continue
   inp=bs.inputs['Base Color']
   mix=node(nt,'MixRGB',-133,-1282)
   L(test.outputs[0],mix.inputs[0])
   if inp.links:L(inp.links[0].from_socket,mix.inputs[1])
   else:mix.inputs[1].default_value=inp.default_value
   L(ramp.outputs[0],mix.inputs[2]);L(mix.outputs[0],inp)
  whitecoat[old]=m
 grid=collections.defaultdict(list)
 for nm,w,seq in R7['axes'][:24]:
  for (x,y),(u,v)in zip(seq,seq[1:]):
   dx,dy=u-x,v-y;a=dx*dx+dy*dy
   if a<1.e-10:continue
   r=(.5*w+5.746)
   for i in range(floor((min(x,u)-r)/12),floor((max(x,u)+r)/12)+1):
    for j in range(floor((min(y,v)-r)/12),floor((max(y,v)+r)/12)+1):
     grid[i,j].append((x,y,dx,dy,1/a,r*r))
 def near(x,y):
  if 192.<y<216 and abs(x)<414. or -192.<y<-176.22 and -107.<x<187.:return True
  for a,b,u,v,d,r in grid.get((floor(x/12),floor(y/12)),()):
   dx=x-a;dy=y-b;t=min(1,max(0,(u*dx+v*dy)*d))
   if (dx-t*u)**2+(dy-t*v)**2<r:return True
  return False
 count=0
 # Keep Cycles instancing intact: make just two shared bark variants. Per-object material slots
 # on thousands of scanned tree meshes would force distinct geometry uploads in the renderer.
 tintMesh={}
 for data in samples[:2]:
  twin=data.copy()
  twin.name=data.name+' · 石灰树干'
  for j,m in enumerate(twin.materials):
   if m in whitecoat:twin.materials[j]=whitecoat[m]
  tintMesh[data]=twin
 for o in forest.objects:
  if o.data not in tintMesh or not near(o.location.x,o.location.y):continue
  if o.scale.z*sizes[samples.index(o.data)][0]<3.21:continue
  o.data=tintMesh[o.data]
  count+=1
 report['routes']['whitewash']=count
def rdIronGrille(f,w):
 h=w*.5
 f(0,0,.002,w+.072,w+.072,.133,earth)
 for a in (0,pi*.5,pi,pi*1.5):
  g=f.off(0,0,a)
  g(0,h,.094,w+.106,.078,.069,pick(rdKerb))
  g(0,h-.069,.12,w-.051,.056,.037,rdCast)
  g(0,.205,.129,.425,.044,.036,rdCast)
  for j in range(10):
   x=(j-4.5)*(w-.119)/10
   v0=max(.219,abs(x))
   g(x,(v0+h-.082)/2,.128,(w-.44)*.068,h-.082-v0,.029,rdCast)
  for a0 in [-1,1]:g.pipe((a0*.197,.197,.145),(a0*(h-.068),h-.068,.145),.013,rdCast,6)
for x,y,wd,ht,kind in R7['trees']:
 rdIronGrille(Face(x,y),wd)
 plant(x,y,ht,.133,.722,kind)
for x,y,ht,k in R7['groves']:plant(x,y,ht,.021,.71,k)
for x,y,w,d,r,kind in R7['beds']:
 f=Face(x,y)
 mt=green if kind in ('front','hedge','shade')else earth
 bed(f,0,0,w,d,.197,mt,r,gran)
 if kind=='shade':
  plant(x,y,5.974,.201,.718,0)
  for k in range(16):
   a=tau*k/16
   plant(x+1.05*cos(a),y+1.18*sin(a),U(.373,.692),.201,1.06,3)
 elif kind!='front':
  vert=d>w;side=max(w,d);n=max(1,round(side/5.04))
  for j in range(n if kind!='hedge' else 0):
   q=side*((j+.5)/n-.5)
   plant(x+(0 if vert else q),y+(q if vert else 0),U(3.684,6.271),.201,.738,j%2)
  for i in [-1,1]:
   sc=round(side/.687)
   for j in range(sc):
    q=(side-1.063)*((j+.5)/sc-.5);u=i*(min(w,d)/2-.576)
    plant(x+(u if vert else q),y+(q if vert else u),U(.493,.823) if kind!='hedge' else U(.533,.692),.195,U(.9,1.163),3)
for x,y,w,d in R7['parking']['isles']:
 # The road itself was cut around each island. Top dressing follows those rounded bounds.
 bed(Face(x,y),0,0,w-.461,d-.461,.185,green,min(min(w,d)*.344,1.176),rdKerb[1])
 for j in range(round(max(w,d)/.828)):
  t=(j+.5)/round(max(w,d)/.828)-.5;r=U(-.431,.431)
  plant(x+((w-1.57)*t if w>d else r),y+((d-1.57)*t if d>w else r),U(.312,.612),.183,.94,3)
for x,y,h,k in R7['parking']['trees']:plant(x,y,h,.186,.737,k)
for u in (-1,1):
 for j in range(41):
  plant(354.671+.676*j,200+u*(7.519+U(-.141,.134)),U(.481,.851),.191,1.083,3)
 for j in range(25):
  plant(367.85+u*(13.226+U(-.247,.309)),200+U(-.26,.26)+12.944*((j+.5)/25-.5),U(.654,.904),.191,1.32,3)
for y in (-210.741,-233.627,-255.139):
 bench(Face(-114.109,y,-pi/2),.158,2.257)
 bin2(Face(-114.012,y-2.129,-pi/2),.158)
for x in (-106.378,-77.379,-39.833,-11.732):bench(Face(x,-188.318,pi),.158,2.286)
for x in [-109.21,-85.03,-64.612,-43.288,-21.761,-4.352]:
 f=Face(x,-282.045)
 tube(x,-282.045,.138,.132,.754,rdKerb[4],28,.117)
 tube(x,-282.045,.851,.117,.071,zinc,32,.109)
 tube(x,-282.045,.923,.101,.091,rdLamp,32,.101)
 tube(x,-282.045,1.014,.116,.054,rdCast,32,.041)
for x in (-256.144,-218.446,-186.728,-127.52,-97.891,-68.285,147.229,189.331,264.663,312.448):
 for j in (-1,1):
  y=203.562+j*8.282
  if x in (147.229,189.331) and j>0:continue
  if not any(hypot(x-u,y-v)<2.51 for u,v,*r in R7['trees']):bench(Face(x,y,0 if j==1 else pi),.158,2.097)
flush('道路节点 · 铁艺树池、绿岛、路座及车场分隔',.00104)
