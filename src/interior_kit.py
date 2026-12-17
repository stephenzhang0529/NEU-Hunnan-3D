"""Room components in a right-handed metric frame. Modular for all non-library interiors."""
def path3(f,pts,r,mat,n=9):
 for p,q in zip(pts,pts[1:]):
  if math.dist(p,q)<.00003:continue
  d=(Vector(q)-Vector(p)).normalized()
  f.pipe(tuple(Vector(p)-r*.072*d),tuple(Vector(q)+r*.072*d),r,mat,n)
def ringbox(w,d,r,n=5):
 r=min(r,w*.49,d*.49)
 return [(i*(.5*w-r)+r*cos(a),j*(.5*d-r)+r*sin(a))for k,(i,j)in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))for a in np.linspace(k*pi/2,(k+1)*pi/2,n+1)]
def loft(rows,m,closed=True):
 n=len(rows[0]);N=len(rows);fs=[]
 if closed:fs=[tuple(range(n-1,-1,-1)),tuple(range(n*(N-1),n*N))]
 for j in range(N-1):
  for i in range(n):
   a=j*n+i;b=j*n+(i+1)%n
   fs.append((a,b,b+n,a+n))
 B.add([pt for row in rows for pt in row],fs,m)
def soft_rect(f,u,v,z,w,d,h,corner,r,mt,n=4,dx=0,dy=0,dw=0,dd=0):
 # Six perimeter loops retain rounded seams when seen at eye level.
 rr=min(r,h*.48,min(w,d)*.434)
 rows=[]
 for t,sub in [(0,rr),(.293*rr,.293*rr),(rr,0),(h-rr,0),(h-.293*rr,.293*rr),(h,rr)]:
  q=t/h
  rows.append([f.at(u+du+q*dx,v+dv+q*dy,z+t)for du,dv in ringbox(w+dw*q-2*sub,d+dd*q-2*sub,max(.001,corner-sub),n)])
 loft(rows,mt)
def tapered(f,u,v,z,w,d,h,dx,dy,m,fac=.8):
 rows=[[f.at(x,y,z1)for x,y in loop]for z1,loop in [(z,rect(u,v,w,d)),(z+h,rect(u+dx,v+dy,w*fac,d*fac))]]
 loft(rows,m)
def lathe(f,u,v,z,profile,mt,n=24,caps=True):
 loft([[f.at(u+r*cos(a*tau/n),v+r*sin(a*tau/n),z+h)for a in range(n)] for r,h in profile],mt,caps)
def timber_finish(name,c,scale=(1.77,18,11),rough=.303,gloss=.248):
 m=shade(name,c,rough)
 t=m.node_tree;L=t.links.new;b=t.nodes['Principled BSDF']
 b.inputs['Coat Weight'].default_value=gloss;b.inputs['Coat Roughness'].default_value=rough*.582
 g=node(t,'NewGeometry',-1191,276)
 tex=node(t,'VectorMath',-978,276);tex.operation='MULTIPLY';tex.inputs[1].default_value=scale;L(g.outputs['Position'],tex.inputs[0])
 n=node(t,'TexNoise',-701,281);n.inputs['Scale'].default_value=2.81;n.inputs['Detail'].default_value=5.176;n.inputs['Roughness'].default_value=.629;n.inputs['Distortion'].default_value=.432;L(tex.outputs[0],n.inputs[0])
 ramp=node(t,'ValToRGB',-455,295);r=ramp.color_ramp;r.elements[0].position=.142;r.elements[0].color=rgba(tuple(.361*v for v in c));r.elements[1].position=.863;r.elements[1].color=rgba(tuple(min(1.42*v,1)for v in c))
 for pos,gm in ((.322,.756),(.476,.971),(.493,.791),(.545,1.11),(.646,1.212)):
  a=r.elements.new(pos);a.color=rgba(tuple(e*gm for e in c))
 L(n.outputs[0],ramp.inputs[0]);L(ramp.outputs[0],b.inputs['Base Color'])
 bp=node(t,'Bump',-372,-68);bp.inputs['Strength'].default_value=.191;bp.inputs['Distance'].default_value=.00031;L(n.outputs['Fac'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
 return m
def varnish(m,g=.289,r=.161):
 b=m.node_tree.nodes['Principled BSDF']
 b.inputs['Coat Weight'].default_value=g;b.inputs['Coat Roughness'].default_value=r
 return m
opalm=shade('室内 · 乳白陶瓷',(.806,.781,.721),.201,.061)
nickel=shade('不锈钢 · 拉丝浅银',(.476,.468,.452),.219,.794,.05,.008,.000037)
apron=shade('展柜 · 淡灰金属',(.286,.29,.292),.345,.465,.102,.043,.000086)
roofBlack=shade('室内 · 消光黑棚',(.012,.012,.012),.716,noise=.142,scale=.427,bump=.000351)
oak=timber_finish('家具 · 淡橡木',(.516,.342,.156))
elm=timber_finish('家具 · 榉木细纹',(.381,.153,.057))
teak=timber_finish('家具 · 柚木贴皮',(.171,.057,.022))
piano=varnish(shade('黑色钢琴漆',(.008,.009,.011),.249,.138),.332,.132)
reflect=varnish(shade('哑光深色触控屏',(.009,.014,.016),.378,.522),.262,.117)
swingWhite=make('室内 · 正白色灯盘',(.897,.951,.997),.434,emit=6.87)
warmSpot=make('室内 · 暖色灯珠',(.985,.763,.563),.336,emit=11.69)
opalGlass=pane('玻璃 · 室内低铁玻璃',(.957,.984,.971),.025,.024)
guardGlass=pane('玻璃 · 栏板',(.731,.879,.871),.036,.051)
def railing(f,u,v,z,width,h=1.163,metal=nickel,glass=guardGlass):
 n=ceil(width/1.438);w=width/n
 for k in range(n+1):
  x=u-w*n*.5+w*k
  f(x,v,z,.051,.058,h-.063,metal)
  f(x,v,z,.123,.113,.059,metal)
  for b in (.173,h-.263):
   f(x,v-.037,z+b,.093,.039,.055,metal)
  if k<n:
   f.sheet(x+.5*w,v-.014,z+.096,w-.039,h-.194,glass)
   f(x+.5*w,v-.012,z+h-.112,w-.032,.017,.013,guardGlass)
 f(u,v,z+.081,width,.03,.043,metal)
 f.pipe((u-width*.5-.027,v,z+h-.048),(u+width*.5+.027,v,z+h-.048),.036,metal,16)
def vent(f,u,v,z,w=.535,d=.514):
 f(u,v,z-.021,w,d,.027,pvc)
 f(u,v,z-.022,w-.032,d-.032,.018,iron)
 for i in range(5):
  slab_edges(f,u,v,z-.039,w-.058-i*.076,d-.058-i*.076,apron,.017)
def airgrid(f,u,v,z,w,d):
 f(u,v,z-.018,w,d,.023,white)
 f(u,v,z-.026,w-.036,d-.031,.021,roofBlack)
 for i in range(11):f(u,v+(i-5)*(d-.07)/10,z-.032,w-.061,.013,.011,apron)
 for k in (-1,0,1):f(u+k*w*.285,v,z-.039,.016,d-.045,.017,white)
def boxgrid(f,x1,x2,y1,y2,z,pitch=.609,mt=cap,back=gran):
 plank(f,x1,x2,y1,y2,z+.019,.083,back)
 nw=max(1,round((x2-x1)/pitch));nd=max(1,round((y2-y1)/pitch))
 w=(x2-x1)/nw;d=(y2-y1)/nd
 for i in range(nw):
  for j in range(nd):
   f(x1+(i+.5)*w,y1+(j+.5)*d,z,w-.0036,d-.0036,.022,mt)
def security_door(f,u,v,z,w=1.619,h=2.37,mt=iron,stripwindow=True):
 # Standard interior service doors, two leaves with a tall narrow vision panel.
 f(u,v,z,w,.139,h,black)
 for k in (-1,1):
  x=u+k*(w*.25-.021)
  f(x,v-.082,z+.023,w*.5-.057,.066,h-.047,mt)
  f(x,v-.111,z+.027,w*.5-.092,.025,.083,apron)
  f(u+k*w*.5,v-.037,z,.063,.237,h+.104,mt)
  if stripwindow:
   f(x,v-.118,z+1.141,.264,.037,.881,black)
   f.sheet(x,v-.142,z+1.148,.243,.857,skyGlass)
  f(u+k*.113,v-.128,z+.726,.063,.057,.293,nickel)
  f(u+k*.168,v-.181,z+.973,.161,.048,.041,nickel)
 f(u,v-.031,z+h,w+.056,.202,.103,mt)
leafMat=[shade('会客区绿植 · %d'%i,c,.483)for i,c in enumerate([(.029,.113,.014),(.074,.198,.034),(.011,.068,.006),(.115,.216,.032)])]
def pot_palm(f,z,H=3.732,fan=16,span=.568):
 # Grouped Areca culms, individual flexible fronds and alternating leaflets.
 for j in range(fan):
  a=U(0,tau);d=U(.02,span);q=f.off(cos(a)*d,sin(a)*d,a)
  h=H*U(.441,.931);tilt=U(.025,.44)
  for i in range(6):
   q.pipe((tilt*i/6,0,z+h*i/6),(tilt*(i+1)/6,0,z+h*(i+1)/6),.0162,leafMat[1],7)
   tube(*q.xy(tilt*i/6,0),z+h*i/6,.019,.017,leafMat[2],7)
  for i in range(3):
   g=q.off(tilt,0,i*2.087+U(-.35,.35))
   L=U(.598,1.208)*H/3.1;r=U(.661,1.122)
   P=[(t*L,.1*t*t,z+h+r*L*t*(1.29-t*1.35))for t in np.linspace(0,1,18)]
   path3(g,P,.0052,leafMat[0],5)
   for k,(x,y,zz)in enumerate(P[2:-1]):
    for sg in (-1,1):
     ell=U(.166,.286)*(sin((k+3)*pi/20)**.8)*H/3.1
     vs=[(x,y,zz),(x+.116,y+sg*ell*.54,zz+.018),(x+.18,y+sg*ell*.876,zz-.029),(x+.212,y+sg*ell*1.157,zz-.157),(x+.129,y+sg*ell*.752,zz-.021),(x+.068,y+sg*.39*ell,zz+.038)]
     B.add([g.at(*p)for p in vs],[(0,1,5),(1,2,4,5),(2,3,4)],pick(leafMat))
def view_mask(p):
 return next((o for o in s.objects if o.name.startswith(p)),None)

def edgeframes(points):
 pts=points if area(points)>0 else points[::-1]
 for j,(p,q)in enumerate(zip(pts,pts[1:]+pts[:1])):
  x,y=p;dx,dy=q[0]-x,q[1]-y
  yield j,Face(x+dx/2,y+dy/2,atan2(dy,dx)),hypot(dx,dy)
def perimeter_shell(p,z,h,m,d=.368,skip=()):
 for j,f,w in edgeframes(p):
  if j in skip:continue
  f(0,d/2,z,w,d,h,m)
def trimmed_wall(f,l,r,z0,z1,holes,mat,d=.369,v=0):
 # Rectangular reveals with no internal ghost faces across a window.
 xs=sorted(set([l,r]+[max(l,min(r,v1))for h in holes for v1 in h[:2]]))
 for a,b in zip(xs,xs[1:]):
  zz=z0;u=(a+b)/2
  for ll,rr,base,top in sorted(holes,key=lambda e:e[2]):
   if not(ll<u<rr)or base>=z1 or top<=z0:continue
   wall(f,a,b,zz,base-zz,mat,d,v)
   zz=max(zz,top)
  wall(f,a,b,zz,z1-zz,mat,d,v)
def window_grille(f,u,v,z,w,h,mt=iron,glass=skyGlass,ns=2,offset=.568,face_in=False):
 f.sheet(u,v,z+.018,w-.039,h-.026,glass)
 for i in range(ns+1):
  x=u+w*(i/ns-.5)
  f(x,v,z,.078,.141,h,mt)
  f(x,v-.061,z,.052,.045,h,mt)
  f(x,v+.064,z,.041,.02,h,zinc)
 for dz in (0,h-.061,h-offset):f(u,v,z+dz,w+.012,.136,.061,mt)
 for i in range(ns):
  a=u+w*((i+.5)/ns-.5);sp=w/ns
  for sg in [-1,1]:
   f(a+sg*(sp-.129)/2,v+.043,z+.051,.029,.088,h-offset-.054,mt)
  x=a+(sp/2-.119)*(-1 if i*2>=ns else 1)
  f(x,v+.097,z+.974,.03,.041,.072,zinc)
  f(x,v+.136,z+.869,.024,.037,.154,mt)
 f(u,v+.174,z-.065,w+.063,.615,.072,cap)
def wire_ring(f,u,v,z,r,q,m,n=48,n2=8):
 vs=[];fs=[]
 for i in range(n):
  a=i*tau/n
  for j in range(n2):
   t=tau*j/n2
   vs.append(f.at(u+(r+q*cos(t))*cos(a),v+(r+q*cos(t))*sin(a),z+q*sin(t)))
   k=i*n2+j;l=((i+1)%n)*n2+j
   fs.append((k,l,l-j+(j+1)%n2,k-j+(j+1)%n2))
 B.add(vs,fs,m)
def ceiling_light(f,u,v,z,w=.529,d=.526,mt=swingWhite):
 f(u,v,z-.029,w+.037,d+.037,.047,apron)
 f(u,v,z-.032,w,d,.044,pvc)
 f(u,v,z-.037,w-.052,d-.052,.032,mt)
def fit_lamp(name,f,u,v,z,pwr,w,d,rgb=(1.,.972,.909)):
 o=area_light(name,f.at(u,v,z),pwr,w,d,rgb);o.rotation_euler.z=f.a
 return o

pMatch=Face(0,0)
