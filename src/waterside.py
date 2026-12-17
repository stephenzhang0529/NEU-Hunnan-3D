"""Linked families of actual folded leaves, trembling twigs, rushes and stratified rock.
The horizontal axis of a bank group follows its tangent. Pods are placed along the wetted side.
"""
def leafTint(n,k,c,rough=.551,trans=.17):
 m=shade(n+' %d'%k,c,rough,noise=.411,scale=.059,bump=.00014)
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 t=node(nt,'BsdfTranslucent',120,-315);t.inputs[0].default_value=rgba(c)
 mix=node(nt,'MixShader',380,-50);mix.inputs[0].default_value=trans
 nt.links.new(bs.outputs[0],mix.inputs[1]);nt.links.new(t.outputs[0],mix.inputs[2])
 out=nt.nodes.get('Material Output');out.location=(650,0);nt.links.new(mix.outputs[0],out.inputs[0])
 return m
def tints(n,cs,r=.551,t=.17):return [leafTint(n,i,c,r,t) for i,c in enumerate(cs)]
ripGreens=tints('水畔 · 叶绿',[(.104,.143,.021),(.169,.211,.037),(.069,.116,.024),(.191,.281,.058),(.103,.211,.061),(.304,.333,.066)])
ripRusset=tints('水畔 · 枯叶',[(.234,.166,.057),(.312,.231,.078)],.791,.092)
ripPurple=tints('马蔺 · 蓝紫',[(.153,.069,.412),(.312,.216,.687),(.39,.331,.709)],.473,.23)
ripGrey=shade('垂柳 · 裂皮',(.083,.054,.029),.81,noise=.826,scale=.071,bump=.013)
ripTwig=shade('垂柳 · 嫩枝',(.152,.134,.036),.714,noise=.5,scale=.036,bump=.001)
ripMineral=[rdAsphalt('水畔 · 岩脉 %02d'%j,c,tuple(t*2.867 for t in c),.672)for j,c in enumerate([(.108,.078,.059),(.176,.156,.136),(.137,.126,.103),(.064,.056,.051)])]
ripYellow=shade('水畔 · 花粉',(.912,.463,.027),.473)
def bankBoulder(f):
 # A weathered faceted block with an undulating strike, two wear bands and finer pitting.
 # Sample a displaced superellipsoid directly. There is no view-dependent subdivision.
 for j,(xx,yy,w,d,h) in enumerate([(0.,0.,U(.666,1.164),U(.496,.825),U(.389,.82)),(.792,-.153,.439,.394,.327),(-.717,.345,.375,.252,.29)]):
  sa=U(-.241,.212);sb=U(-.199,.241);k=U(.62,.841)
  ca=U(.25,2.256);pa=U(-1.517,1.937)
  def power(x,p=k):return copysign(abs(x)**p,x)
  rows=[];n=63 if j==0 else 35;levels=31 if j==0 else 21
  for g in range(levels):
   lat=-1.46+g*3.007/(levels-1)
   rr=power(cos(lat),k);zz=power(sin(lat),k*.876)
   rr*=1-.076*zz+.088*cos(zz*1.822)
   row=[]
   for i in range(n):
    a=tau*i/n;u=power(cos(a))*rr;v=power(sin(a))*rr
    sigma=zz+sa*u+sb*v
    detail=.064*sin(4.326*u+pa+2*v+3*zz)+.033*sin(9.44*u-5.122*v+2.4*zz+pa)
    detail+=.019*sin(13.956*v+5.452*u+5.813*zz)+.007*sin(32.775*u-22.466*v+10.972*zz)
    rough=.123*sin(3*a+ca)+.073*cos(5*a+pa)+.022*sin(9*a+ca)+.022*zz*cos(7*a+pa)
    loc=1+rough+.651*detail+.041*sin(zz*5.24+ca)-.045*exp(-182*(sigma-.29)**2)+U(-.007,.007)
    row.append((xx+w*(u*loc+zz*.128),yy+d*(v*loc+zz*.107),h*(.165+.758*(sigma+detail)+U(-.007,.007))))
   rows.append(row)
  loft(rows,pick(ripMineral[:3]))
def rushLeaf(x,y,z,w,h,ang,lay,m):
 c=cos(ang);a=sin(ang);vec=[]
 for t,r in ((0,.79),(.35,1.),(.707,.812),(.885,.573),(1,.055)):
  v=h*lay*(.09*t+.91*t*t)
  xx=x+v*c;yy=y+v*a;zz=z+h*(t-max(0.,lay-.216)*.51*t*t*t)
  vec.extend([(xx+w*r*a,yy-w*r*c,zz),(xx+.18*r*w*c,yy+.18*r*w*a,zz+.34*w*r),(xx-w*r*a,yy+w*r*c,zz)])
 B.add(vec,[(i,i+1,i+4,i+3)for j in range(4)for i in (3*j,3*j+1)],m)
def rushGroup(f,pattern):
 iris=pattern=='iris';rust=pattern=='rush'
 for _ in range(13 if iris else 19):
  x,y=U(-.724,.724),U(-.398,.398)
  h=U(.366,.581)if iris else U(.639,.913) if rust else U(.198,.365)
  for j in range(12 if iris else 9):
   rushLeaf(x+U(-.043,.043),y+U(-.043,.043),-.015,U(.008,.016)if rust or iris else U(.004,.008),
    h*U(.68,1.15),j*2.4,U(.097,.9),pick(ripGreens if R.random()>.151 else ripRusset))
  if iris and R.random()<.732:
   t=U(0,tau);ex=x+.056*cos(t);ey=y+.056*sin(t)
   cyl((x,y,-.035),(ex,ey,h),.0029,ripGreens[1],6)
   for j in range(6):
    a=t+j*tau/6
    power=(.65 if j%2 else 1.)
    v=[]
    for d,g,w in [(0,0,.005),(.022,.026,.016),(.047,.031,.021),(.071,.008,.007)]:
     for k in [-1,0,1]:
      v.append((ex+d*power*cos(a)-w*k*sin(a),ey+d*power*sin(a)+w*k*cos(a),h+g+.003*abs(k)+d*(.97 if j%2 else -.226)))
    B.add(v,[(i,i+1,i+4,i+3)for l in range(3)for i in (3*l,3*l+1)],pick(ripPurple[:2] if j%2 else ripPurple[1:]))
   tube(ex,ey,h,.007,.029,ripYellow,8,.002)
  elif rust and R.random()<.255:
   h+=U(.048,.291)
   tube(x,y,-.034,.0043,h,ripGreens[1],6,.0031)
   tube(x,y,h-.079,.0125,.132,ripRusset[0],8,.009)
def willowSpray(p,q,ln,phase):
 # Individual narrow, folded and slightly pendulous blades. Each spray has independent curvature.
 tip=U(-.42,.42)
 def at(t):
  return (p[0]+.24*sin(t*3+phase)*t+.11*t+q[0]*sin(t*1.77),
          p[1]+.19*cos(t*2.82+phase)*t+q[1]*sin(t*1.77)+tip*t,
          p[2]+.148*sin(t*3.4)-ln*t**1.137)
 for a,b in zip(range(6),range(1,7)):cyl(at(a/6),at(b/6),.0044*(1-a/8),ripTwig,4)
 n=ceil(ln*21.19)
 m=pick(ripGreens)
 for i in range(n):
  t=(i+U(.125,.864))/n;x,y,z=at(t);a=phase+i*2.399963+U(-.479,.483)
  c,d=cos(a),sin(a);w=U(.009,.018);l=U(.074,.159);h=U(.063,.157)
  v=[(x,y,z),(x+.383*l*c-w*d,y+.383*l*d+w*c,z-.241*h),(x+.429*l*c,y+.429*l*d,z-.241*h-.0038),
     (x+.383*l*c+w*d,y+.383*l*d-w*c,z-.273*h),(x+l*c,y+l*d,z-h)]
  B.add(v,[(0,1,2),(2,3,0),(1,4,2),(4,3,2)],m if i%4 else pick(ripGreens))
def willow(f):
 def stem(points,radii,ma,n=9):
  skin=[]
  for k,(p,r)in enumerate(zip(points,radii)):
   tangent=(Vector(points[min(k+1,len(points)-1)])-Vector(points[max(0,k-1)])).normalized()
   if not k:u=tangent.orthogonal().normalized()
   v=tangent.cross(u).normalized();u=v.cross(tangent).normalized()
   skin.append([tuple(Vector(p)+r*(1.039+.09*sin(3*t+.12*k)+.03*cos(9*t))*(u*cos(t)+v*sin(t)))for t in [tau*j/n for j in range(n)]])
  loft(skin,ma)
 pts=[(0,0,-.17),(.018,.029,.197),(.067,.051,.74),(.161,.064,1.49),(.238,.037,1.919),(.443,-.033,2.597),(.538,-.114,3.149)]
 stem(pts,[.341,.308,.264,.237,.226,.171,.083],ripGrey,23)
 for j in range(11):
  t=tau*(j+.235)/11
  stem([pts[1],(.371*cos(t),.371*sin(t),.034),(.763*cos(t),.763*sin(t),-.023)],[.129,.078,.016],ripGrey,8)
 for j in range(11):
  p=pts[3+j%4];a=j*2.4+U(-.467,.431)
  c=cos(a);d=sin(a)
  width=U(1.26,2.626)
  target=U(4.377,5.342)+.235*(j%4)
  q=(p[0]+width*c+.364,p[1]+width*d,target)
  def interp(u):return tuple(k+(l-k)*u for k,l in zip(p,q))
  middle=tuple(k+m for k,m in zip(interp(.526),(-.259*c,.228*c,.324)))
  stem([p,interp(.174),middle,interp(.83),q],[.109,.097,.059,.035,.021],ripGrey,10)
  for k in range(5):
   base=q if k<3 else interp(.828)
   ang=a+(k-2)*.772+U(-.41,.42)
   le=U(.75,1.61);h=U(.46,1.31)
   x,y,z=base
   mid=(x+le*.451*cos(ang),y+le*.451*sin(ang),z+h*.88)
   end=(x+le*cos(ang),y+le*sin(ang),z+h)
   stem([base,mid,end],[.029,.017,.009],ripGrey,7)
   for u in range(9):
    start=mid if u%3==0 else end
    t=ang+U(-1.23,1.253)
    willowSpray(start,(U(.355,.911)*cos(t),U(.341,.981)*sin(t)),min(start[2]-1.31,U(1.726,4.664)),t)
run('waterflower')
