"""Red brick face, three recessed vaulted doorways and broad stone stair.
This version replaces the rectangular openings in the east face only."""
col('42  建筑学馆  |  三券正门、门厅、庭院及灰砖花墙')
run('jangho')
aW=1.825
aCement=shade('江河建筑楼 · 浅灰砂浆',(.277,.258,.231),.881,.008,.427,.012,.00127)
aBurnt=[shade('江河建筑楼 · 窑砖 %d'%j,(.263*h,.075*h,.043*h),.726,.0,.52,.045,.00336)for j,h in enumerate([.784,.878,.931,1.,1.071,1.112,1.194])]
for _fired in aBurnt:
 nt=_fired.node_tree;bs=nt.nodes['Principled BSDF']
 geo=node(nt,'NewGeometry',-1030,-567);n=node(nt,'TexNoise',-811,-531);n.inputs['Scale'].default_value=317.
 n.inputs['Detail'].default_value=3.5
 nt.links.new(geo.outputs['Position'],n.inputs[0])
 bump=node(nt,'Bump',-243,-462);bump.inputs['Strength'].default_value=.43;bump.inputs['Distance'].default_value=.00151
 nt.links.new(n.outputs[0],bump.inputs['Height'])
 nt.links.new(bs.inputs['Normal'].links[0].from_socket,bump.inputs['Normal'])
 nt.links.new(bump.outputs[0],bs.inputs['Normal'])
aZ=lsZ
def aTrigraph(f,x,z,W,h,D,mat):
 # Top and corner solids surround a triangular aperture.
 for k in [-1,1]:
  shape(f,[(x,z+h),(x+k*W*.5,z),(x+k*W*.5,z+h)],D,D,mat)
  path3(f,[(x,z*0-.005,z+h),(x+k*W*.5,-.005,z)],.018,redCool)
def aArch(f,x,w,rise,tall,d,top):
 r=w*.5;h=tall-rise
 X=[(x+r*cos(t),h+rise*sin(t))for t in np.linspace(pi,0,98)]
 shape(f,X+[(x+r,top),(x-r,top)],d,d,aAmber)
 # Individual radial bricks along both the front ring and the complete barrel.
 n=round((r+rise)*pi/2/.087)
 for j in range(n):
  p=pi*(j+.042)/n;q=pi*(j+.954)/n
  P=[(x+(r+dr)*cos(a),h+(rise+dr)*sin(a))for a,dr in [(p,-.007),(p,.217),(q,.217),(q,-.007)]]
  shape(f,P,.014,.026,pick(aBurnt))
  for k in range(8):
   u=k*d/8+.004
   v=(k+1)*d/8-.004
   loop=[f.at(x+(r-.009)*cos(t),a,h+(rise-.009)*sin(t))for t,a in [(p,u),(p,v),(q,v),(q,u)]]
   B.add(loop,[(3,2,1,0)],pick(brickColors))
 for side in [-1,1]:
  g=f.off(x+side*r,0,-side*pi/2)
  a,b=sorted([.0,-side*d])
  physical_skin(g,a,b,aZ,h,-.009)
 # Stone soffit and glazed doors on the rear plane of each recess.
 doorW=min(1.479,w-.124);H=2.418
 cleanPrism(f,x-r,x-doorW/2,aZ,top,.322,aIvory,d)
 cleanPrism(f,x+doorW/2,x+r,aZ,top,.322,aIvory,d)
 cleanPrism(f,x-doorW/2,x+doorW/2,aZ+H,top,.321,aIvory,d)
 entry(f,x,d+.113,aZ,doorW,H,iron,smoke if x else skyGlass,2.338)
 for sg in [-1,1]:
  f(x+sg*(doorW*.5+.024),d+.069,aZ,.047,.171,H,pewter)
  f(x+sg*doorW*.251,d+.044,aZ+.956,doorW*.435,.008,.033,steelTurn)
 f(x,d-.198,aZ-.016,w-.073,.566,.023,dkgran)
 f(x,d-.405,aZ+.005,w-.112,.124,.006,zinc)
def aMainEntry(f,z):
 l=-7.788;r=7.788;top=6.279;d=2.159
 f(0,1.065,.121,r-l,2.169,z-.121,gran)
 spans=[(-3.858,1.728,1.173,5.421),(0,3.014,1.549,5.735),(3.858,1.728,1.173,5.421)]
 start=l
 for x,w,rise,tall in spans:
  a=x-w/2;b=x+w/2
  cleanPrism(f,start,a,z,top,d,aAmber)
  aArch(f,x,w,rise,tall,d,top)
  start=b
 cleanPrism(f,start,r,z,top,d,aAmber)
 aPortalBond(f,l,r,z,8.442,spans)
 for a,b in [(-7.789,-4.723),(-2.991,-1.507),(1.507,2.994),(4.722,7.789)]:
  cleanPrism(f,a,b,z,top,.392,lsLight,d)
 # The steps are separate rows with irregular joints and chisel strips, matching the six risers in the tour.
 start=.167
 stair=modular('建筑馆 · 台阶石板',(.392,.374,.347),(.098,.087,.076),1.352,1.21,.0024,.5,.099,False,rough=.613,relief=.0019)
 for j in range(6):
  near=.051 if j==5 else -3.86+.376*(j+1)
  far=-3.86+.376*j
  topz=start+(j+1)*(z-start)/6
  N=9
  X=15.77/N
  f(0,(near+far)/2,.058,15.762,near-far,topz-.115,gran)
  for k in range(N):
   u=(k-(N-1)/2)*X
   f(u,(near+far)/2-.006,topz-.057,X-.005,near-far+.009,.057,stair)
   for off in [.041,.054,.067]:f(u,far+off,topz,X-.013,.004,.001,dkgran)
 for i in [-1,1]:
  f(7.94*i,-1.903,.092,.146,3.892,.41,gran)
 flush('建筑学馆 · 三座半圆券、石阶分缝和玻璃双扇',.0013)
 # Sizes / relative layout from the 720yun entrance viewpoint. Far two boards are illegible.
 v=-.049;zc=z+2.621
 for k,x in enumerate((-2.252,2.25,5.429,6.567)):
  w,h=(1.019,.701) if k<2 else (.987,.682)
  plate_trim(f,x,v,zc,w,h,steelSheet,steelTurn,.002,.021,.0,0,False,.0043)
  if k>1:continue
  if k==0:
   plate_art(f,4,x,v,zc+.18,.000717,jText,.00118,'江河建筑楼 · 校徽')
   jMark(f,x,v,zc,w,h,jText)
   plate_label(f,'Jangho   Architecture   Building',x,v,zc-.205,.811,.054,jText,.00136,'江河建筑楼 · 英文铭牌',plateSerif)
  else:
   plate_neu(f,x,v,zc+.149,.457,jText,.00124,'江河建筑学院 · 校名')
   plate_label(f,'江河建筑学院',x,v,zc-.052,.782,.103,jText,.00196,'江河建筑学院 · 学院牌')
   plate_label(f,'Jangho Architecture College',x,v,zc-.198,.821,.043,jText,.001,'江河建筑学院 · 英文铭牌',plateSerif)
 flush('江河建筑楼 · 拉丝银色铭牌、折边与背挂垫片')
def aPortalBond(f,l,r,base,top,portals):
 pitch=.247;dz=.0672
 def openings(z):
  ranges=[]
  for x,w,rise,tall in portals:
   q=max(0.,z-tall+rise)/(rise+.217)
   rad=w*.5
   span=rad if z<tall-rise else (rad+.217)*sqrt(max(0,1-q*q))
   ranges.append((x-span,x+span))
  return [(l,ranges[0][0]),(ranges[0][1],ranges[1][0]),(ranges[1][1],ranges[2][0]),(ranges[2][1],r)]
 for j in range(ceil((top-base)/dz)):
  za=base+j*dz;zb=min(top,za+dz-.0083)
  if zb-za<.002:continue
  low=openings(za);high=openings(zb)
  x=l-.5*pitch*(j%2)
  for (a,b),(aa,bb) in zip(low,high):
   mn=min(a,aa);mx=max(b,bb)
   if mx<=mn:continue
   p=[(a,za-.003),(b,za-.003),(bb,zb+.003),(aa,zb+.003)]
   shape(f,p,.001,.007,aCement)
   for k in range(floor((mn-x)/pitch),ceil((mx-x)/pitch)):
    u=x+k*pitch+.0047;v=u+pitch-.0094
    x0=max(a,u);x1=min(b,v);x2=min(bb,v);x3=max(aa,u)
    if x1<x0+.003 and x2<x3+.003:continue
    if x1<x0:x0=x1=max(u,min(v,(x1+x0)*.5))
    if x2<x3:x2=x3=max(u,min(v,(x2+x3)*.5))
    shape(f,[(x0,za),(x1,za),(x2,zb),(x3,zb)],-.004,.0049+U(.0005,.0022),pick(aBurnt))
    report['bricks']+=1
aMainEntry(aAx,aZ)
def aEasternFace(f):
 # Southern segment is a porous, two-storey high freestanding wall, as seen from the southwest.
 L=230.96-f.y;R0=301.83-f.y
 lg=L+17.803
 openings=[(L+2.208,L+8.486,.091,10.266),(L+9.721,L+10.611,.091,10.266),(L+11.794,L+17.006,.091,10.266)]
 lsVoidWall(f,L,lg,.104,11.343,openings,aAmber,aW)
 for a,b in [(L,L+2.208),(L+8.486,L+9.721),(L+10.611,L+11.794),(L+17.006,lg)]:
  physical_skin(f,a,b,.171,5.947,-.004)
 for a,b in [(L+11.794,L+17.006)]:
  glazed(f,(a+b)/2,aW-.103,.183,b-a,10.048,iGlass if 'iGlass'in globals()else smoke,iron,1.038,1.819)
  f((a+b)*.5,aW-.161,3.521,b-a,.144,.096,iron)
  f((a+b)*.5,aW-.16,6.799,b-a,.146,.104,iron)
 # Upper spandrel and four flanking groups of narrow tall windows.
 for q in [-1,1]:
  a,b=(lg,-7.788)if q<0 else (7.788,R0)
  n=5 if q<0 else 6
  step=(b-a)/n
  holes=[]
  for j in range(n):
   c=a+(j+.5)*step;w=step*(.639 if j!=1 else .525)
   for level in range(3):
    down,up=[(.931,3.573),(4.965,7.193),(8.444,10.792)][level]
    holes.append((c-w/2,c+w/2,down,up))
    glazed(f,c,aW-.151,down,w,up-down,skyGlass,iron,1.183,.675)
    f(c,aW*.51,down-.045,w+.038,aW+.046,.063,dkgran)
    if level>0 or q>0:f(c,aW+.469,down,w+.093,.057,up-down,pick(behind))
  lsVoidWall(f,a,b,.103,11.343,holes,aAmber,aW)
  for j in range(n+1):
   x=a+j*step;w=step*.171
   physical_skin(f,max(a,x-w),min(b,x+w),.201,4.771,-.012)
 # Three windows over the arched entrance and the high pediment void.
 opening=[]
 for q in range(-2,3):
  x=q*2.862;w=1.879
  opening.append((x-w/2,x+w/2,8.444,10.792))
  glazed(f,x,aW-.194,8.45,w,2.318,skyGlass,iron,1.002,.668)
  f(x,aW+.35,8.43,w+.06,.097,2.468,pick(behind))
 lsVoidWall(f,-7.788,7.788,6.279,11.343,opening,aAmber,aW)
 for x0,x1,holes in [(L,lg,[(L+5.988,4.341,1.04),(L+14.762,4.38,1.04)]),(lg,-13.6,[(-20.331,4.51,1.263)]),(-13.6,13.6,[(0,16.89,4.223)]),(13.6,R0,[(18.44,4.872,1.235),(24.44,4.862,1.176)])]:
  a=x0
  for x,w,h in holes:
   z0=11.913 if abs(x)>.314 else 11.569
   cleanPrism(f,a,x-w/2,11.343,13.539 if x1<-5 else 17.568,aW)
   cleanPrism(f,x-w/2,x+w/2,11.343,z0,aW)
   aTrigraph(f,x,z0,w,h,aW,aAmber)
   cleanPrism(f,x-w/2,x+w/2,z0+h,13.539 if x1<-5 else 17.568,aW)
   if x==0:
    p=[(x-w/2,z0),(x+w/2,z0),(x,z0+h)]
    shape(f,p,aW+.075,.022,aBay)
    f(x,aW-.102,z0+.331,w-1.629,.137,.104,iron)
    for j in range(-5,6):
     u=1.391*j
     f(u,aW-.121,z0,.096,.174,h*(1.-abs(2*u/w)),iron)
   a=x+w/2
  cleanPrism(f,a,x1,11.343,13.539 if x1<-5 else 17.568,aW)
 a=L
 for j in range(7):
  x=L+3.642+j*3.764;bt=14.479+.594*(j%2);wid=1.717
  cleanPrism(f,a,x-wid/2,13.539,17.568,aW)
  cleanPrism(f,x-wid/2,x+wid/2,13.539,bt,aW)
  aTrigraph(f,x,bt,wid,.581,aW,aAmber)
  cleanPrism(f,x-wid/2,x+wid/2,bt+.581,17.568,aW)
  a=x+wid/2
 cleanPrism(f,a,-13.6,13.539,17.568,aW)
 f((L+R0)/2,.903,17.568,R0-L+.068,1.922,.122,zinc)
 f((L+R0)/2,.903,17.684,R0-L-.151,1.791,.05,gran)
 for y in [253.648,260.416,285.21,296.94]:
  x=-63.781
  bed(Face(x,y),0,0,3.229,5.631,.189,green,.246,gran)
  plant(x,y,U(5.261,7.973),.196,.578,0)
  for j in range(3):
   a=j*tau/3
   cyl((x+.737*cos(a),y+.737*sin(a),.181),(x+.107*cos(a),y+.107*sin(a),1.704),.028,walnut)
  for k in range(3):plant(x+.884,y+(k-1)*1.26,U(.511,.793),.199,.86,3)
 flush('建筑学馆 · 朝中心广场的砖屏与三角深洞')
aEasternFace(aAx)
