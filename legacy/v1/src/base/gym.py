col('04  风雨操场  |  折板外墙与金属屋顶')
R.seed(1931)
gms=[make('深色氟碳板 · '+str(i),(.038*k,.049*k,.059*k),.388,.42,noise=(.8,1.18),scale=.4,bump=.0006) for i,k in enumerate([.79,.87,.91,1,1.11])]
alu=make('立边咬合屋面 · 铝镁锰',(.376,.433,.493),.38,.57,noise=(.83,1.12),scale=1.2,bump=.0011)
shade=make('风雨操场 · 外遮阳',(.113,.136,.153),.312,.63)
plan=[(-332,436),(-307,435),(-271,489),(-252,488),(-249,435),(-120,435),(-121,508),(-279,523)]
eaves=[(-333.9,434.2,13.2),(-306,433.2,13.6),(-270.2,487.6,15.4),(-253.7,486.1,17.6),(-251.45,433,20.8),(-118.17,433.43,15.2),(-119.6,509.22,20.2),(-279.8,524.58,17.9)]
poly(plan,.065,zinc,4.4)
# Folded, tapered roof sheets. Each facet has continuous raised seams.
def roofs(A,Bb,Cc,axis=0):
 a,b,c=map(Vector,(A,Bb,Cc));n=(b-a).cross(c-a)
 if n.z<0:b,c=c,b
 B.add([tuple(a),tuple(b),tuple(c)],[(0,1,2)],alu)
 for q in range(ceil(min(i[axis] for i in (a,b,c))/.64),ceil(max(i[axis]for i in (a,b,c))/.64)):
  r=q*.64;hits=[]
  for i,j in [(a,b),(b,c),(c,a)]:
   if min(i[axis],j[axis])<=r<max(i[axis],j[axis]):hits.append(tuple(i+(j-i)*((r-i[axis])/(j[axis]-i[axis]))+Vector((0,0,.018))))
  if len(hits)==2 and math.dist(*hits)>.1:cyl(*hits,.035,cap,6)
for a,b,c in [(0,1,2),(0,2,7),(7,2,3),(7,3,6),(3,4,5),(3,5,6)]:
 roofs(eaves[a],eaves[b],eaves[c])
 for j,k in [(a,b),(b,c),(c,a)]:cyl(eaves[j],eaves[k],.122,alu,8)
for j in range(8):
 k=(j+1)%8
 A,D=Vector((*plan[j],0)),Vector((*plan[k],0))
 U0,V0=Vector(eaves[j]),Vector(eaves[k])
 w=(D-A).length;t=(D-A).normalized();out=Vector((t.y,-t.x,0));a=atan2(t.y,t.x)
 def pt(u,v,off=0):
  bottom=A.lerp(D,u);top=U0.lerp(V0,u)
  return tuple(bottom.lerp(top,v)+out*off)
 def slab(l,r,lo,hi,off,m):
  B.add([pt(l,lo,off),pt(r,lo,off),pt(r,hi,off),pt(l,hi,off)],[(0,1,2,3)],m)
 def stick(p,q,r,m,offset=.02):
  cyl(pt(*p,offset),pt(*q,offset),r,m,8)
 for z in range(4):
  slab(0,1,1-z*.014,1.013-z*.014,.29-z*.066,alu if z<2 else shade)
 cyl(U0,V0,.15,alu)
 for u in [0,1]:stick((u,.02),(u,.993),.157,gms[3])
 # Faceted glazing and metallic reveals at ground level
 f=frame(A.x,A.y,a)
 n=ceil(w/1.56)
 for u in range(n):
  l,r=u/n,(u+1)/n
  slab(l,r,0,.235,.09,pick([glass[0],glass[1],glass[3],glass[6]]))
  stick((l,0),(l,.238),.052,metal,.159)
 for z in [.012,.159,.231]:stick((0,z),(1,z),.058,zinc,.146)
 for i in range(1,n,4):stick((i/n,.001),(i/n,.232),.171,zinc,.292)
 # Triangular cuts follow the rake of the front folded wing
 cut={3:(.111,.875,.418,.838,.192,.111),4:(.058,.843,.378,.802,.148,.154),5:(.055,.931,.34,.8,.276,.085),1:(.092,.91,.352,.787,.17,.054),6:(.142,.813,.317,.729,.154,.153)}
 zdiv=round((U0.z+V0.z)/.62)
 def cutrange(z):
  if j not in cut:return None
  l,r,lo,hi,dl,dr=cut[j]
  if lo<z<hi:
   v=(z-lo)/(hi-lo)
   return l+dl*v,r-dr*v
 def pan(l,r,lo,hi):
  if r-l<=.0001:return
  count=ceil((r-l)*w/5.77);du=(r-l)/count
  for q in range(count):slab(l+q*du+.006/w,l+(q+1)*du-.006/w,lo,hi,.173,pick(gms[1:]))
 for z in range(zdiv):
  lo=.226+.752*z/zdiv;hi=.226+.752*(z+1)/zdiv
  rr=cutrange((lo+hi)/2)
  slab(0,1,lo,hi+.0002,.006,black)
  if not rr:pan(0,1,lo,hi-.00088)
  else:
   l,r=rr
   pan(0,l,lo,hi-.00081);pan(r,1,lo,hi-.00081)
   slab(l,r,lo,hi+.0003,.056,glass[2] if z%6==2 else glass[1])
   stick((l,lo),(r,lo),.032,shade,.215)
   stick((l,lo+.006),(r,lo+.006),.019,metal,.25)
 if j in cut:
  l,r,lo,hi,dl,dr=cut[j]
  for p,q in [((l,lo),(l+dl,hi)),((r,lo),(r-dr,hi)),((l,lo),(r,lo)),((l+dl,hi),(r-dr,hi))]:stick(p,q,.19,gms[0],.25)
  for k0 in range(1,5):
   a0=l+(r-l)*k0/5;b0=l+dl+(r-l-dr-dl)*k0/5
   stick((a0,lo),(b0,hi),.201,gms[0],.281)
   stick((a0+.005,lo),(b0+.005,hi),.133,gms[1],.297)
  for k0 in range(1,int(w*.36)):
   v=k0/(int(w*.36));stick((l+v*(r-l),lo),(l+dl+v*(r-dr-l-dl),hi),.035,zinc,.084)
 if j in [3,4,5]:
  for k0 in [1,2,3,4,5]:
   u=k0/6;stick((u,.002),(u,.195),.162,gms[0],.349)
 flush('风雨操场 · 金属折面 %02d'%j)
# The recessed entrance sits in the notch between the lower foyer and the playing hall
box(-261.6,483.24,.044,19.4,6.56,11.3,zinc)
curtain(-261.69,479.7,0,19,.074,10.91,12,3)
for u in [-8.1,-4,0,4,8.1]:
 box(-261.64+u,476.8,.128,.221,.221,5.014,cap)
 for k in [-1,1]:
  box(-261.64+u+k*.324,479.43,.892,.043,.089,.96,cap)
box(-261.6,477.9,5.12,20.67,6.72,.274,cap);box(-261.6,474.52,5.11,20.94,.157,.31,zinc)
for i in range(18):box(-271+i*1.074,477.78,5.067,.065,5.97,.076,metal)
for x in [-271.3,-255.3]:
 for y in [456,467]:bench(x,y,pi*.5)
# North roof monitor follows the slope of the eastern plane
def rz(x,y):
 p,q,r=[Vector(eaves[j]) for j in (3,5,6)];n=(q-p).cross(r-p);return p.z-((x-p.x)*n.x+(y-p.y)*n.y)/n.z
for x in [-213,-170]:
 p=rect(x,488,27,7)
 B.add([(u,v,rz(u,v)+.38) for u,v in p],[(0,1,2,3)],glass[2])
 for a,b in zip(p,p[1:]+p[:1]):
  cyl((*a,rz(*a)+.38),(*b,rz(*b)+.38),.178,cap,8)
 for i in range(18):
  u=x-12.75+i*1.5
  cyl((u,484.5,rz(u,484.5)+.415),(u,491.5,rz(u,491.5)+.415),.046,alu,8)
ground(-260,453,31,53,pave,.072)
ground(-277,428,77,29,pgray[4],.078)
ground(-184,415,133,26,edgegrass,.083)
ground(-184,425,115,4.4,pave,.089)
for i in range(19):
 x=-308+3.16*i;y=420+.35*cos(i*.34)
 n=56;nr=32
 pts=[(x+.57*cos(j*tau/n)*sin(v*pi/nr),y+.57*sin(j*tau/n)*sin(v*pi/nr),.618-.57*cos(v*pi/nr))for v in range(nr+1)for j in range(n)]
 B.add(pts,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)for j in range(nr)for i in range(n)],white)
for x in [-243,-222,-189,-156,-136]:
 for i in range(6):bike(x+i*.71,424.13+U(-.42,.32),U(1.08,1.61))
strip(-235,412,-123,412,7.49,6.44,[1,0],.47,.79)
strip(-320,408,-293,408,7.27,6.07,[1,0],.27,.81)
ground(-192,430.8,102,5.6,edgegrass,.123)
for j in range(16):
 x=-236+j*6.06;tree(x,431.12+U(-.37,.47),U(5.71,8.9),pick([0,0,1]),.136,.76)
 for k in range(3):tree(x+U(-2.41,2.41),432.01+U(-.32,.27),U(.89,1.24),1,.13,.84)
gball=flush('风雨操场 · 入口、白色球墩、雨篷与采光带')
for p in gball.data.polygons:
 if gball.data.materials[p.material_index]==white:p.use_smooth=True

