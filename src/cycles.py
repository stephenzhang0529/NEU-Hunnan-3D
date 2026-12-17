"""Linked hand-built campus bicycles. Dimensions are metres. Wheels touch the parking pads at z=0."""
veloColors=[shade('自行车 · '+n,c,.252,.407,noise=.112,scale=.012,bump=.000064)for n,c in [
 ('青绿',(.016,.267,.298)),('金黄',(.86,.43,.011)),('钴蓝',(.023,.129,.362)),('酒红',(.277,.027,.011)),('珠灰',(.342,.357,.34)),('黑',(.012,.019,.02))]]
rubber=shade('胎面 · 炭黑橡胶',(.012,.012,.011),.732,noise=.313,scale=.003,bump=.0003)
reflector=shade('车灯 · 尾灯红',(.479,.017,.007),.225,.309)
def wheel_ring(f,u,v,z,R,r,m,n=56,steps=9):
 vs=[];fs=[]
 for i in range(n):
  a=i*tau/n
  for j in range(steps):
   b=j*tau/steps
   vs.append(f.at(u+(R+r*cos(b))*cos(a),v-r*sin(b),z+(R+r*cos(b))*sin(a)))
   p=i*steps+j;p1=((i+1)%n)*steps+j
   fs.append((p,p1,((i+1)%n)*steps+(j+1)%steps,i*steps+(j+1)%steps))
 B.add(vs,fs,m)
def paintbike(f,m,low,basket):
 def p(a,b,r=.013,mt=m):f.pipe(a,b,r,mt,9)
 def wire(pts,r=.004,mt=iron):countour(f,pts,r,mt,6)
 for x in (-.493,.562):
  wheel_ring(f,x,0,.342,.318,.024,rubber)
  wheel_ring(f,x,0,.342,.29,.009,satin,56,6)
  wheel_ring(f,x,-.016,.342,.308,.0029,zinc,56,5)
  p((x,-.078,.342),(x,.078,.342),.025,zinc)
  for j in range(24):
   a=j*tau/24
   f.pipe((x,(-1)**j*.034,.342),(x+.292*cos(a),0,.342+.292*sin(a)),.00162,satin,4)
  f(x-.179,0,.172,.058,.009,.031,amber)
  for side in (-1,1):
   p((x,side*.061,.342),(x-.044,side*.027,.665),.008,iron)
   p((x,side*.061,.342),(x-.222,side*.031,.597),.0045,zinc)
   if x<0:
    p((x,side*.053,.342),(-.138,side*.022,.79),.0099)
    p((x,side*.053,.342),(-.023,side*.024,.316),.012)
   else:p((x,side*.053,.342),(.441,0,.709),.016)
  b=1.042 if x>0 else .303
  wire([(x+.366*cos(a),0,.342+.366*sin(a))for a in np.linspace(b,2.988 if x<0 else 2.637,17)],.016,zinc)
 p((-.023,0,.316),(-.138,0,.817),.021)
 p((-.023,0,.316),(.441,0,.724),.029)
 p((-.096 if low else -.13,0,.495 if low else .804),(.413,0,.827),.021)
 p((.433,0,.705),(.394,0,.893),.031)
 p((.394,0,.881),(.353,0,1.021),.018,zinc)
 p((.353,0,1.021),(.421,0,1.041),.017,satin)
 p((-.131,0,.788),(-.152,0,.891),.015,zinc)
 f(-.091,0,.892,.192,.064,.035,black)
 for j in range(5):
  f(-.202+.024*j,0,.883-.002*j,.041,.149-.003*j*j,.052,black)
 wheel_ring(f,-.023,-.06,.316,.083,.012,zinc,32,6)
 for sg in (-1,1):
  zz=.316+sg*.139
  p((-.023,.063*sg,.316),(-.042,.067*sg,zz),.012,zinc)
  f(-.042,sg*.128,zz,.069,.119,.034,black)
  p((.421,0,1.041),(.428,sg*.177,1.061),.014,zinc)
  p((.428,sg*.177,1.061),(.326,sg*.287,1.071),.019,rubber)
  p((.452,sg*.177,1.045),(.394,sg*.296,1.04),.007,iron)
  wire([(.428,sg*.163,1.039),(.317,sg*.113,.896),(.37,sg*.084,.797),(.462,sg*.038,.632)],.0031,black)
  p((-.496,sg*.057,.342),(-.594,sg*.077,.766),.008,iron)
  p((-.723,sg*.077,.758),(-.151,sg*.065,.757),.008,zinc)
  p((-.493,-.061,.342+sg*.031),(-.022,-.061,.316+sg*.087),.005,iron)
 for j in range(7):p((-.7+j*.058,-.077,.757),(-.7+j*.058,.077,.757),.005,zinc)
 p((-.207,0,.348),(-.263,.149,.008),.007,iron)
 f(-.712,0,.711,.037,.084,.039,reflector)
 if basket:
  f(.572,0,.779,.269,.298,.017,iron)
  for sg in [-1,1]:
   for k in range(11):
    t=k/10-.5
    p((.572+sg*.131,t*.284,.781),(.562+sg*.161,t*.353,.987),.0024,iron)
    p((.572+.266*t,sg*.149,.781),(.562+.322*t,sg*.176,.987),.0024,iron)
   p((.399,sg*.176,.986),(.725,sg*.176,.986),.006,iron)
   p((.562+sg*.162,-.176,.986),(.562+sg*.162,.176,.986),.006,iron)
   p((.563,sg*.059,.342),(.641,sg*.084,.775),.005,zinc)
bikedata=[prefab('车辆 · 车轮、挡泥片、货架和车筐',paintbike,m,j%2==0,j in (0,1,3,4))for j,m in enumerate(veloColors)]
report['bikes']=0
def rowbikes(f,n,z=.183,step=.864,ratio=.85):
 for j in range(n):
  if R.random()>ratio:continue
  x=(j-(n-1)/2)*step+U(-.047,.047);y=U(-.108,.109);sc=U(.917,1.047)
  q=f.off(x,y,pick([1,-1])*pi/2+U(-.173,.173))
  place('非机动车 · 停放',pick(bikedata),q,z,(sc,)*3);report['bikes']+=1
def rack(f,n,z,step=.842):
 w=n*step
 for t in [-1,1]:
  f(0,t*.823,z+.002,w+.19,.055,.004,paintW)
  f(t*w*.5,0,z+.002,.055,1.64,.004,paintW)
  f(0,.681+t*.26,z,.083+w,.059,.052,zinc)
 for j in range(n+1):
  u=step*(j-.5*n)
  pts=[(u,.413,z+.026),(u,.413,z+.319)]+[(u,.682-.269*cos(a),z+.315+.269*sin(a))for a in np.linspace(.0,pi,10)]+[(u,.951,z+.029)]
  countour(f,pts,.0158,zinc)
