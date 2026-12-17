"""Single-storey faceted pavilions at the north head of the promenade.
Control vertices traced in the 2022 municipal plan. The perimeter turns back at the eaves.
The assignments of the two present-day programmes to the two wings remain provisional."""
col('47  北广场  |  科技成果展示中心两翼与折面叠砖')
replace('正门原有两座平顶门房',lambda o:o.name.startswith('北门 · 门房'))
region(-94.85,161.62,411.61,513.27)
region(-41.164,113.964,405.8,435.76)
nbZ=.209
nbBrick=[shade('北广场 · 风化陶土 %02d'%i,c,.736,noise=.281,scale=.064,bump=.00146)for i,c in enumerate(((.222,.061,.035),(.177,.049,.028),(.152,.046,.031),(.193,.056,.035),(.23,.074,.048),(.271,.092,.058),(.154,.06,.048),(.222,.091,.066),(.237,.147,.111),(.357,.292,.239),(.427,.393,.341)))]
def nbPatina(mat):
 # Localised mineral deposits pick out the breaks in the pitched surfaces.
 t=mat.node_tree;L=t.links.new;bs=t.nodes['Principled BSDF']
 base=bs.inputs['Base Color'].links[0].from_socket
 geo=node(t,'NewGeometry',-1450,-403)
 n=node(t,'TexNoise',-1212,-396);n.inputs['Scale'].default_value=1.304;n.inputs['Detail'].default_value=6.752;n.inputs['Roughness'].default_value=.684
 L(geo.outputs['Position'],n.inputs['Vector'])
 a=node(t,'SeparateXYZ',-1142,-833);L(geo.outputs['Normal'],a.inputs[0])
 b=node(t,'Math',-893,-612);b.operation='MULTIPLY_ADD';b.inputs[1].default_value=.39;b.inputs[2].default_value=.374;L(a.outputs['Z'],b.inputs[0])
 v=node(t,'MapRange',-901,-379);v.inputs[1].default_value=.521;v.inputs[2].default_value=.806;v.inputs[4].default_value=.843;L(n.outputs[0],v.inputs[0])
 mix=node(t,'Math',-522,-372);mix.operation='MULTIPLY';L(b.outputs[0],mix.inputs[0]);L(v.outputs[0],mix.inputs[1])
 m=node(t,'MixRGB',-211,217);L(base,m.inputs[1]);m.inputs[2].default_value=(.317,.286,.242,1)
 L(mix.outputs[0],m.inputs[0]);L(m.outputs[0],bs.inputs['Base Color'])
for mt0 in nbBrick:nbPatina(mt0)
nbFill=brick('叠砖 · 赭褐和缝',(.17,.081,.044))
nbBed=shade('叠砖 · 阴缝',(.103,.068,.055),.767,noise=.317,scale=.047,bump=.00146)
nbDark=shade('北广场 · 黑色砌缝',(.039,.034,.033),.753,noise=.266,scale=.261,bump=.0023)
nbPortal=modular('入口 · 清水混凝土',(.436,.419,.397),(.223,.191,.163),1.318,.618,.0037,0,.074,rough=.656)
nbApron=modular('入口 · 米灰面石板',(.341,.329,.294),(.094,.077,.069),.891,.4455,.0042,.5,.136,False,rough=.61,relief=.0012)
nbSlate=shade('展厅 · 氧化钢收边',(.112,.117,.119),.39,.731,.207,.151,.00038)
nbBlue=varnish(shade('展厅 · 有机玻璃字',(.006,.018,.091),.318,.189,.089,.008,.000047),.21,.141)
nbGrass=shade('正门 · 草坡',(.131,.153,.041),.898,noise=.426,scale=1.413,bump=.004)
nbRim=shade('展厅 · 覆土边缘',(.124,.103,.057),.836,noise=.41,scale=.87,bump=.0013)
nbMetal=shade('空调 · 暖白粉末钢板',(.537,.508,.448),.369,.324,.11,.034,.00037)
nbBase=modular('展厅 · 地面灰瓷',(.444,.426,.396),(.182,.169,.157),.727,.727,.0026,0,.046,False,rough=.345)
nbShadow=pane('展厅 · 中性双层玻璃',(.843,.876,.913),.067,.057)
nbSill=shade('展厅 · 耐候红钢',(.134,.035,.024),.411,.387,.19,.204,.00077)
nbPiers=[]
report['north_pavilions']={'source':'2022 campus plan, two 1F wings, 2026 university photos','programme_assignment':'西实训、东计算为推测。入口和后侧草坡尚无测量。','controls':[],'portals':[],'courses_bricks':0}
def nbMap(side,x,y,h=nbZ):
 # Local coordinates pending the common registration with both interiors.
 return Vector((33.96+side*(x-909.1)*.1344,341.2+(1195.2-y)*.1344,h))
def nbClip(p,v,n,below):
 r=[]
 for a,b in zip(p,p[1:]+p[:1]):
  l=a.dot(n)-v;t=b.dot(n)-v
  if (l<=0)==below:r.append(a)
  if l*t<0:r.append(a.lerp(b,l/(l-t)))
 return r
def nbFace(pp,mat,depth,normal=None):
 if len(pp)<3:return
 n=(pp[1]-pp[0]).cross(pp[2]-pp[0])
 if n.length<1.e-7:return
 n.normalize()
 if normal is not None and normal.dot(n)<0:n=-n;pp=pp[::-1]
 N=len(pp)
 if not depth:B.add(pp,[tuple(range(N))],mat);return
 if depth>0:vs=[v+n*depth for v in pp]+[v-n*.0041 for v in pp]
 else:vs=pp+[v+n*depth for v in pp]
 B.add(vs,[tuple(range(N)),tuple(reversed(range(N,N*2)))]+[(i,i+N,(i+1)%N+N,(i+1)%N)for i in range(N)],mat)
def nbCourse(pp,normal,method=1):
 # Intersect horizontal cuts with the actual triangle. At a corner both panels end on the same fold line.
 n=(pp[1]-pp[0]).cross(pp[2]-pp[0])
 if n.length<.00001:return
 n.normalize()
 if n.dot(normal)<0:n=-n;pp=pp[::-1]
 nbFace(pp,nbBed if method else nbFill,-.174,n)
 if not method:return
 hor=Vector((-n.y,n.x,0));up=Vector((0,0,1))
 if hor.length<.053:return
 hor.normalize()
 start=min(t.z for t in pp);top=max(t.z for t in pp)
 p0=.078
 for j in range(floor((start-nbZ)/p0),ceil((top-nbZ)/p0)):
  h=nbZ+j*p0
  z0,z1=h+.0035,h+p0-.0037
  if z1<start or z0>top:continue
  row=nbClip(nbClip(pp,z0,up,False),z1,up,True)
  if len(row)<3:continue
  ox=(j%2)*.124
  whitewash=.017+.053*max(0.,n.z)+.251*(abs(h-1.84)<.07)
  if j%11==0:whitewash+=.037
  for k in range(floor((min(t.dot(hor)for t in row)-ox)/.248),ceil((max(t.dot(hor)for t in row)-ox)/.248)):
   x0=k*.248+ox
   q=nbClip(nbClip(row,x0+.0044,hor,False),x0+.2436,hor,True)
   if len(q)<3:continue
   mt=pick(nbBrick[1:5]+[nbBrick[6]]if U(0,1)>whitewash else nbBrick[7:9]if U(0,1)>.078 else nbBrick[9:])
   up0=(.026 if j%7==0 else .011)+U(.001,.005)
   if method==2:up0+=.014
   nbFace(q,mt,up0,n)
   report['bricks']+=1;report['north_pavilions']['courses_bricks']+=1
def nbFrame(a,b,side):
 if side<0:a,b=b,a
 return Face(a.x,a.y,atan2(b.y-a.y,b.x-a.x)),(b-a).length
def nbAC(f,z=.271):
 # Wall-mounted outdoor condenser bank, matching the exposed side in the exit photo.
 h=.864
 for x in [-.347,.347]:
  f(x,0,z-.094,.105,.526,.096,dkgran)
  f(x,.019,z-.007,.088,.518,.035,iron)
 soft_rect(f,0,0,z+.021,1.093,.44,h,.045,.027,nbMetal,5)
 f(0,.0,z+.885,1.099,.449,.021,nbMetal)
 f(.31,-.218,z+.044,.412,.029,.817,nbMetal)
 f(.386,-.235,z+.727,.233,.017,.082,white)
 f(.386,-.247,z+.747,.197,.009,.031,nbBlue)
 f.pipe((-.112,-.201,z+.459),(-.112,-.244,z+.459),.361,black,40)
 for j in range(6):
  g=f.off(-.112,0);a=tau*j/6
  g.pipe((0,-.249,z+.459),(.268*cos(a),-.249,z+.459+.268*sin(a)),.046,nbSlate,11)
 for j in range(14):
  # Wire guard in the plane of the round fan.
  r=.053+.0233*j
  p=[(-.112+r*cos(a),-.289,z+.459+r*sin(a))for a in np.linspace(0,tau,37)]
  path3(f,p,.0041 if j<13 else .009,nbMetal,5)
 for j in range(8):
  a=j*pi/4
  f.pipe((-.112,-.289,z+.459),(-.112+.351*cos(a),-.289,z+.459+.351*sin(a)),.0048,nbMetal,6)
 roundel(f,-.112,-.298,z+.459,.059,nbMetal,21,.015)
 for k in range(18):f(.546,.011,z+.098+k*.039,.017,.29,.009,nbSlate)
 path3(f,[(.53,.177,z+.466),(.609,.174,z+.433),(.629,.273,z+.411),(.624,.414,z+.389)],.016,white)
nbAir=prefab('展馆 · 室外冷凝机',nbAC)

def nbPortalDoor(f,w,tag,front):
 z=nbZ
 # A continuous concrete reveal follows both offsets of the surrounding wall.
 v=2.516
 f(0,.744,z-.074,w+.43,4.64,.074,nbApron)
 f(0,v+.826,z-.061,w+.452,1.877,.061,nbBase)
 for sg in (-1,1):
  x=sg*(w/2-.169)
  for (a,b),(c,d) in zip(front,front[1:]):
   v0=a-.421;v1=c-.421
   vs=[f.at(x+dx,m,h0)for dx in (-.201,.201)for m,h0 in [(v0,b),(v+.311,b),(v+.311,d),(v1,d)]]
   B.add(vs,cube,nbPortal)
   f.pipe((x+sg*.156,v0-.016,b),(x+sg*.156,v1-.016,d),.022,nbSlate,9)
 f(0,1.633,3.107,w+.211,2.476,.55,nbPortal)
 f(0,.397,3.134,w+.25,.123,.558,nbPortal)
 f(0,1.491,3.093,w-.713,2.315,.027,nbSlate)
 f(0,.347,3.687,w+.271,.102,.068,nbSlate)
 f.label(tag,0,.319,3.394,.307,nbBlue,.009,'北广场 · 凹门标志')
 for dx in [-1.4,-.47,.47,1.4]:ceiling_disc(f,dx,1.153,3.081,.063)
 entry(f,0,v,z,w-.721,2.911,iron,nbShadow,2.375)
 f(0,v-.127,z+2.497,w-.834,.142,.108,nbSlate)
 for i in [-1,1]:f(i*(w/2-.564),v-.12,z+.919,.111,.103,.441,nbSlate)
 grate(f.off(0,-.347,pi*.5),0,0,z+.001,.127,w-.741)
 f(0,-1.923,.087,w+.883,.926,z-.087,nbApron)
 f(0,-2.736,.05,w+.889,.782,z-.082,nbApron)
 f(0,-2.799,.16,w+.793,.159,.021,gran)
 fit_lamp('展馆 · 门廊',f,0,1.896,3.042,67,w*.63,.651,(1.,.931,.826))
 o=[round(x,3)for x in f.at(0,v,z)]
 report['north_pavilions']['portals'].append([tag,*o,round(f.a,6),round(w,3)])
 nbPiers.append(f)
def nbBuild(side):
 M=lambda x,y,z=nbZ:nbMap(side,x,y,z)
 nm='西翼' if side<0 else '东翼'
 # Plan perimeter from the inward return to the outer flank. The middle ring is the projecting nose.
 base=[M(x,y)for x,y in [(1102,382),(1102,420),(1346,505),(1411,439),(1531,477),(1555,418),(1598,364)]]
 nose=[M(x,y,1.761)for x,y in [(1097,382),(1097,427),(1349,514),(1413,448),(1536,486),(1563,422),(1606,363)]]
 c=[M(x,y,3.609)for x,y in [(1102,382),(1102,415),(1340,488),(1409,431),(1518,461),(1545,413),(1598,364)]]
 # Two parallel access planes at the south. Sides project into the grass, small cutouts meet the entry turn.
 for j in range(6):
  f,L=nbFrame(base[j],base[j+1],side)
  exterior=Vector((f.t,-f.c,0))
  has=j in (1,3)
  doorW=4.483 if j==1 else 3.973
  mid=(.67 if j==1 else .339)
  if side<0:mid=1-mid
  ld,rd=mid*L-doorW/2,mid*L+doorW/2
  fs=f.off(mid*L,0)
  offsets=[]
  def direct(p):return ((p.x-f.x)*f.c+(p.y-f.y)*f.t,-(p.x-f.x)*f.t+(p.y-f.y)*f.c,p.z)
  def edges(row):
   a,b=row[j:j+2]
   if side<0:a,b=b,a
   l,v,z=direct(a);r,t,z=direct(b)
   at=lambda u: f.at(u,v+(t-v)*(u-l)/(r-l),z)
   if has:
    off=v+(t-v)*(mid*L-l)/(r-l)
    offsets.append((off,z))
    return [(a,Vector(at(ld))),(Vector(at(rd)),b)]
   return [(a,b)]
  lower=edges(base);cut=edges(nose);upper=edges(c)
  for row1,row2 in [(lower,cut),(cut,upper)]:
   for (a,b),(d,e) in zip(row1,row2):
    nbCourse([a,b,e],exterior)
    nbCourse([a,e,d],exterior)
  for a,b in cut:cyl(a,b,.033,nbSlate,12)
  for a,b in lower:
   lo=[Vector((p.x,p.y,.016))for p in (a,b)]
   nbFace([*lo,b,a],dkgran,-.176,exterior)
  if has:
   nbPortalDoor(fs,doorW,'出 口' if j==1 else '入 口',offsets)
  if j==2 and side<0:
    g=f.off(L*.687,-1.489)
    for i in range(4):place('北广场 · 室外机',nbAir,g.off(-1.376*i,0))
    g(-2.064,.0,.018,5.568,.853,.16,dkgran)
    g(-2.064,.36,.604,5.102,.049,.092,nbSlate)
  flush('北广场 · '+nm+'第%d段叠砖与进深'%(j+1))
 # Crown and folded roof facets. Positions in plan, datum heights 3.60, 5.58 and 7.50 m.
 a,b,c2,d,e,h,i=c
 u=M(1213,384,5.58);v=M(1356,366,6.48);w=M(1435,408,7.5)
 r=M(1225,415,4.48);q=M(1337,463,5.58);t=M(1373,422,6.319)
 y=M(1516,428,5.432);k=M(1458,367,5.672)
 up=Vector((0,0,1))
 surfaces=[[a,b,u],[u,b,r],[u,r,v],[v,r,q],[q,r,c2],[b,c2,r],[q,c2,d],[q,d,t],[v,q,t],[t,d,w],[w,v,t],[e,w,d],[w,e,y],[y,e,h],[y,h,i],[w,y,i],[v,w,k],[w,i,k]]
 for p in surfaces:nbCourse(p,up,2)
 rear=[a,u,v,k,i]
 for p0,p1 in zip(rear,rear[1:]):
  p2=Vector((p1.x,p1.y,.04));p3=Vector((p0.x,p0.y,.04))
  nbFace([p0,p1,p2,p3],nbPortal,-.399,Vector((0,1,0)))
  cyl(p0,p1,.073,nbSlate,12)
 # Interior floor is behind the plinth and ends on the same trace as the outer leaf.
 pp=[(x.x,x.y)for x in base+rear[-2:0:-1]]
 poly(pp,.035,nbBase,nbZ-.035)
 report['north_pavilions']['controls'].append([nm,[[round(x,4)for x in a]for a in base]])
 flush('北广场 · '+nm+'折角屋盖、女儿墙和内侧楼板')
 return rear
nbRear=[nbBuild(t)for t in (-1,1)]

def nbTerrace(side,rear):
 M=lambda x,y,z=nbZ:nbMap(side,x,y,z)
 up=Vector((0,0,1))
 # A shallow battered northern parapet follows the kink of the original terrace.
 back=[M(x,y,z)for x,y,z in [(1102,323,3.561),(1213,323,4.923),(1356,294,4.96),(1458,294,4.964),(1636,294,4.92)]]
 start=[M(x,y,z)for x,y,z in [(1098,302,3.513),(1213,302,4.886),(1356,271,4.911),(1458,271,4.915),(1629,271,4.877)]]
 foot=[M(x,y,.129)for x,y in [(1134,117),(1221,77),(1356,101),(1458,113),(1738,166)]]
 lev=[.285,.514,.679,.853,1.]
 for j,(p,q) in enumerate(zip(rear,rear[1:])):
  a,b=back[j],back[j+1]
  c,d=start[j],start[j+1]
  for tri in [[p,a,b],[p,b,q]]:nbFace(tri,nbSill,-.193,up)
  for tri in [[a,c,d],[a,d,b]]:nbFace(tri,nbRim,-.236,up)
  cyl(c,d,.103,gran,10)
  cyl(a,b,.077,nbSlate,9)
  a1=c;b1=d
  for l,h in enumerate(lev):
   a2=c.lerp(foot[j],h);b2=d.lerp(foot[j+1],h)
   a2.z=.129+(c.z-.129)*(.5+.5*cos(pi*h));b2.z=.129+(d.z-.129)*(.5+.5*cos(pi*h))
   for tri in [[a1,b1,a2],[b1,b2,a2]]:nbFace(tri,nbGrass,-.212,up)
   if j in (0,3):
    l0,l1=(a1,a2)if not j else (b1,b2)
    nbFace([l0,l1,Vector((l1.x,l1.y,.033)),Vector((l0.x,l0.y,.033))],nbFill,-.446,Vector((side*(-1 if not j else 1),0,0)))
   a1,b1=a2,b2
 for i in (0,-1):
  n0=Vector((side*(-1 if not i else 1),0,0))
  for p,q in [(rear[i],back[i]),(back[i],start[i])]:
   nbFace([p,q,Vector((q.x,q.y,.037)),Vector((p.x,p.y,.037))],nbFill,-.304,n0)
   cyl(p,q,.117,gran,12)
 # Stone approaches use the outer entry datum. The two lozenge lawns stay clear of the actual door thresholds.
 f0=nbPiers[0 if side<0 else 2]
 f1=nbPiers[1 if side<0 else 3]
 for f,w,d in [(f0,11.885,4.047),(f1,9.592,4.641)]:
  f(0,-4.011,.039,w,6.611,.119,nbApron)
  f(0,-6.949,.156,w,.311,.012,gran)
  for sg in [-1,1]:
   f(w*.5*sg,-4.409,.141,.149,5.469,.029,gran)
   f(w*.5*sg,-4.409,.168,.131,5.391,.006,dkgran)
 for pts in [[(1108,435),(1174,456),(1174,487),(1121,468)],[(1296,501),(1349,524),(1427,455),(1504,484),(1462,593),(1394,577)]]:
  pp=[M(x,y)for x,y in pts]
  vs=[tuple(v[:2])for v in pp]
  poly(vs,.033,nbGrass,.137)
  path(vs+vs[:1],.114,.133,.067,gran,.008)
 for k in range(4):
  from registration import north_point
  x,y,z=north_point(M(1556+29*k,461+U(26,56)))
  groupStart=len(plantings)
  plant(x,y,U(4.267,7.781),.073,.716,k%2)
  for l in range(5):plant(x+U(-1.884,1.477),y+U(-1.045,1.684),U(.314,.649),.083,1.118,3)
  # The first cluster occupied the existing stone court. Preserve the seeded distribution of all later groups.
  if not k:del plantings[groupStart:]
 # The eastern and western forecourts are independent of the campus road mesh.
 pts=[(1102,360),(1595,350),(1662,415),(1467,603),(1060,477),(1060,367)]
 poly([tuple(M(*a)[:2])for a in pts],.021,nbApron,.115)
 flush('北广场 · '+('西' if side<0 else '东')+'翼后侧覆土、边墙和两处入口庭院')
for sd0,rr0 in zip([-1,1],nbRear):nbTerrace(sd0,rr0)
