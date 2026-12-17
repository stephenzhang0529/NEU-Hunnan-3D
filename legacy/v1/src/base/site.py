col('06  道路与景观  |  校园总图')
poly(rect(0,0,8100,8100),-.19,wild)
poly(point(580208792),0,lawn)
for i,(d,p) in ways.items():
 if d.get('landuse')=='forest':poly(p,.014,edgegrass)
def ground(x,y,w,d,m=pave,z=.033,a=0):poly(rect(x,y,w,d,a),z,m)
ground(34,200,154,181,tile,.051)
ground(34,200,125,129,pave,.063)
ground(34,108,114,76,pave,.061)
ground(34,350,89,136,pave,.029)
for side in [-1,1]:
 for u in range(7):

  ground(34+side*59,200+side*(u-3)*6,20.3,5.67,redtile,.074)

 for u in range(10):ground(34+side*59,175+u*5.48,22,.27,pave,.091)
 for u in [-1,1]:
  ground(34+side*65,200+u*55,16,46,lawn,.104)
  ground(34+side*54,200+u*70,34,16,edgegrass,.101)
 ground(34+side*37,136,23,14,lawn,.093)
 ground(34+side*52,109,18,56,lawn,.098)
ground(242,200,224,21,pave,.054)
ground(391,200,104,37,road,.046)
ground(415,200,58,10,pave,.063)
ground(34,32,116,101,pave,.019)
poly(point(1111705550),.095,lawn)
for x,y,w,d in [(-129,111,163,150),(-135,298,153,141),(199,104,159,149),(195,288,152,139),(-224,453,216,118),(-218,-112,149,96),(128,-129,134,95),(-49,-239,124,91)]:
 ground(x,y,w,d,pave,.026+U(0,.003))
 for k in [-1,1]:
  ground(x+k*(w*.5-4.6),y,5.7,d-16,lawn,.052)
  ground(x,y+k*(d*.5-6),w-16,4.7,lawn,.053)
ground(33,419,182,84,pave,.034);ground(32,494,91,78,pave,.035)
poly(point(1111705552),.044,lawn);ground(34,479,17,37,edgegrass,.043)
ground(34,-171,51,238,edgegrass,.023)

for y in [-182,-95,-245]:
 ground(31,y,37,5,wood,.149)
 for k in [-1,1]:
  box(31,y+k*2.44,.935,36,.072,.11,wood)
  for j in range(24):box(14+j*1.49,y+k*2.44,.139,.12,.14,.84,metal)
# 中央绿地外圈、步道
for side in [-1,1]:
 pts=[(34+side*(55*cos(t)),69-89*sin(t)) for t in [pi*.5*j/36 for j in range(37)]]
 path(pts,.089,7,.033,pave,.38);path(pts,.121,4,.019,tile,.17)
 for i in [0,1]:
  path([(x+side*(i-.5)*7,y) for x,y in pts],.094,.16,.102,gran,.3)
 ground(34+side*61.8,53,4.6,102,redtile,.081)
 ground(34+side*65.2,48,1.96,106,pave,.093)
ground(34,-9,24,17,pave,.12)
flush('场地 · 草坪、步道、水系')
roads=[]
def street(p,w,main=False):
 roads.extend((a,b,w/2)for a,b in zip(p,p[1:]))
 for idx,((x,y),(X,Y)) in enumerate(zip(p,p[1:])):
  a=atan2(Y-y,X-x);L=hypot(X-x,Y-y)
  f=frame(.5*(x+X),.5*(y+Y),a)
  f(0,0,.049,L+.47*w,w,.031+U(0,.004),road)
  for k in [-1,1]:
   f(0,k*(w*.5+1.57),.021,L+1,3.12,.045+U(0,.002),redtile if not main else tile)
   if L>8:
    f(0,k*(w/2+.114),.023,L-2.2,.23,.137,gran)
    f(0,k*(w/2-.37),.09,L-2.2,.099,.011,paint)
  if L>13:
   for j in range(int((L-3)/6)):f(j*6-L*.5+4,0,.092,3,.11,.007,yellow if not main else paint)
  if L>47 and not main:
   for k in [-1,1]:
    for j in range(int(w)):f((L/2-6)*k,(j-(int(w)-1)*.5)*.83,.096,3,.41,.011,paint)
for i,(d,p) in ways.items():
 if i==1115242836:continue
 if d.get('highway')=='service' and i not in [1111690293,1111690294,1115242834,1111690295]:street(p,10 if i in [1111690282,1111690298,1111690297,1111690288] else 7.4)
 if d.get('highway')=='footway' and i<1400000000:
  path(p,.044,5 if i in [1111690296,1111690300,1111690299] else 3.18,.018+U(0,.006),redtile,.47)
  if i in [1111690296,1111690300]:path(p,.068,1.7,.01,pave,.136)
 if d.get('highway') in ['primary','tertiary']:street(p,12.2,True)
street([(343,212),(458,212)],10);street([(343,187),(458,187)],10)
street([(342,-337),(342,-538)],8)
for k in [-1,1]:street([(-1600,-565+k*8),(1800,-565+k*8)],13,True)
for x,y,w,d in [(-233,38,67,99),(268,1,121,43),(-86,-117,56,55),(144,-213,53,33),(-241,346,49,57),(300,326,68,89)]:
 ground(x,y,w,d,road,.086)
 for j in range(int(d/16)):
  yy=y-d/2+8+j*16
  for k in [-1,1]:
   for r0 in range(int((w-3)/2.78)):
    xx=x-w/2+2.4+2.78*r0
    ground(xx-1.37,yy+k*5.1,.08,5,paint,.104)
    if R.random()<(.248 if y>300 else .58):
     m=pick([cap,white,white,white,zinc,metal,red]);f=frame(xx,yy+k*5.1,pi/2+U(-.027,.027))
     f(0,0,.31,4.51,1.83,.59,m);f(.04,0,.9,2.87,1.67,.55,glass[3]);f(.04,0,1.45,2.46,1.64,.093,m)
     for q in [-1,1]:
      f(q*1.46,0,.149,.64,1.88,.64,black)
      for r in [-1,1]:f(2.26*q,r*.633,.58,.06,.4,.16,red if q==1 else white)
flush('路网、停车场与路缘')
col('07  西区体育场地')
track=make('塑胶跑道',(.394,.075,.045),.83,noise=(.72,1.27),scale=.37,bump=.005)
sport=make('体育场地 · 青绿',(.037,.195,.161),.67)
sport2=make('体育场地 · 靛蓝',(.027,.081,.202),.68)
field=make('天然草 · 深',(.42,1.37,.63),.74,0,'grass_ground',4.4,.04)
field2=make('天然草 · 浅',(.53,1.61,.79),.74,0,'grass_ground',4.4,.04)
x,y=-345,43
def oval(r):
 p=arc(x,y+42.2,r,0,pi,74)+arc(x,y-42.2,r,pi,tau,74)
 return p+[p[0]]
ground(x,y,117,195,tile)
poly(oval(48.5),.087,track);poly(oval(36.25),.098,sport)
for i in range(9):path(oval(36.5+i*1.22),.09,.062,.018,paint,.015)
for j in range(14):ground(x,y+(j-6.5)*7.5,68,7.5,field if j%2 else field2,.119)
def mark(p):path(p,.12,.14,.016,paint)
q=rect(x,y,68,105);mark(q+[q[0]]);mark([(x-34,y),(x+34,y)]);mark(arc(x,y,9.15))
for k in [-1,1]:
 for w,d in [(40.32,16.5),(18.32,5.5)]:
  mark([(x+u,y+k*(52.5-v)) for u,v in [(-w/2,0),(-w/2,d),(w/2,d),(w/2,0)]])
 mark(arc(x,y+k*41.5,9.15,(-pi*.78 if k==1 else .22*pi),(-pi*.22 if k==1 else .78*pi),30))
 box(x,y+k*52.5,2.57,7.42,.1,.11,white)
 for j in [-1,1]:
  box(x+j*3.65,y+k*52.5,.12,.11,.11,2.46,white)
ground(-345,309,108,173,track,.072)
for i,(d,p) in ways.items():
 if d.get('sport') not in ['basketball','tennis','volleyball']:continue
 X,Y=zip(*p);x,y=(min(X)+max(X))/2,(min(Y)+max(Y))/2;w=max(X)-min(X);l=max(Y)-min(Y);ba=d['sport']=='basketball'
 ground(x,y,w,l,sport2 if d['sport']=='tennis' else sport,.093)
 pts=rect(x,y,w,l);path(pts+[pts[0]],.105,.078,.016,paint)
 ground(x,y,w,.081,paint,.124)
 if ba:
  path(arc(x,y,1.85,n=24),.109,.084,.015,paint)
  for k in [-1,1]:
   ground(x,y+k*(l/2-2.89),5,5.78,track,.1)
   path(arc(x,y+k*(l/2-1.6),6.72,-pi if k==1 else 0,0 if k==1 else pi,28),.116,.076,.016,paint)
   tube(x,y+k*(l/2+.63),.08,.084,3.2,zinc)
   box(x,y+k*(l/2-.81),3.09,1.8,.09,1,white);box(x,y+k*l*.5,3.12,.1,1.8,.14,cap)
   path(arc(x,y+k*(l/2-1.15),.24,n=16),3.09,.032,.035,red)
 else:
  box(x,y,.19,w,.05,.85,cap)
  for k in [-1,1]:ground(x+k*w*.36,y,.086,l,paint,.126)
flush('标准跑道 · 足球场与球场群')
