# South campus. All coordinates local metric, +Y north. The university's design
# photographs constrain the brick recesses. The map's two bounding boxes alone
# do not describe the roofs. See README.md for the survey limits.
col('03B  一号教学楼  |  阶梯教室群、教学翼与内院')
chalk=make('浅灰砂浆 · 屋面',(.58,.551,.462),.83,noise=(.83,1.13),scale=2.8,bump=.006)
copper=make('陶土色金属瓦',(.354,.109,.064),.55,.21,noise=(.8,1.18),scale=.55,bump=.006)
weld=make('咬边 · 氧化铜',(.218,.064,.036),.56,.29)
bluegray=make('玻璃天光',(.15,.208,.204),.17,.81)
def wingshell(p,h,levels,base0=0,klass=0,blind=(),entries=(),rooftop=chalk):
 if area(p)<0:p=p[::-1]
 poly(p,base0+.01,brick if klass else dkbr,h-base0-.25)
 poly(p,h-.236,rooftop,.237)
 rim(p,h-.355,.34,dkbr if not klass else brick,.185)
 path(p+[p[0]],h+.004,.214,.04,cap,.133)
 for e,((x,y),(u,v))in enumerate(zip(p,p[1:]+p[:1])):
  a=atan2(v-y,u-x);l=hypot(u-x,v-y);f=frame((x+u)/2,(y+v)/2,a)
  n=max(1,round(l/(3.47 if klass else 3.86)));d=l/n;dz=(h-base0-.726)/levels
  f(0,-.073,base0+.021,l,.146,.619,gran)
  if e in blind or l<3.75:continue
  for j in range(n):
   b=(j+.5)*d-l/2
   if klass==2:f(b-d*.5,-.51,base0+.04,.63,1.086,h-base0-.046,brick)
   for k in range(levels):
    z=base0+dz*k
    if not k and j in range(n//2-1,n//2+1)and e in entries:
     f(b,-.155,z+.31,d,.311,dz-.31,glass[0])
     f(b,-1.04,z+dz-.412,d,2.318,.342,white)
     for i in range(3):
      f(b+(i-1)*d/2,-.339,z+.31,.074,.09,dz-.31,metal)
      f(b,-1.423+i*.201,z+.035+i*.087,d,2.875-i*.41,.106,gran)
     continue
    w=(.56 if klass else .416)*d;zh=dz-(1.82 if klass else 1.06)
    t=z+(.981 if klass else .68)
    f(b,-.051,t,w,.096,zh,pane())
    f(b,-.126,t-.107,w+.368,.376,.112,cap)
    for k0 in [-1,1]:f(b+k0*(w/2+.096),-.153,t-.016,.199,.31,zh+.052,brick if klass else dkbr)
    f(b,-.117,t,.058,.104,zh,zinc)
    f(b,-.123,t+zh-.63,w,.106,.085,zinc)
    if klass:f(b,-.11,t+zh,w+.416,.22,.15,brick)
  for j in range(1,levels):f(0,-.023,base0+dz*j,l,.067,.072,metal)
def roofgrid(x,y,w,d,z):
 for i in range(1,int(w/3)):box(x-w/2+i*3,y,z+.007,.021,d-.42,.009,cap)
 for i in range(1,int(d/3)):box(x,y-d/2+i*3,z+.007,w-.42,.022,.009,cap)
def crown(x,y,w,d,h,ax=0):
 box(x,y,h,w,d,1.29,stone,ax);box(x,y,h+1.29,w+.156,d+.156,.127,cap,ax)
 box(x,y,h+1.422,w-.45,d-.45,.063,chalk,ax)
 for s0 in [-1,1]:
  f=frame(x,y,ax)
  for j in range(8):f(0,s0*(d/2+.03),h+.21+.092*j,w*.81,.06,.047,zinc)
# Continuous L with the small recesses visible at the west and north ends
tp=[(74,-170.5),(177.6,-170.5),(177.6,-87),(165.1,-87),(165.1,-96.6),(159.7,-96.6),(159.7,-111.5),(156,-111.5),(156,-151.6),(90,-151.6),(90,-156.3),(80,-156.3),(80,-160.6),(74,-160.6)]
wingshell(tp,25.4,6,blind=(2,12,13),entries=(0,1,8))
roofgrid(121,-161.1,58.6,18.8,25.4);roofgrid(166.82,-131.5,21,39.8,25.4)
for x,y,w,d in [(105,-155,8,2.5),(137,-155,7,2),(162,-117,7.1,2.7),(165,-125.47,6.11,2.68),(141,-168,6.7,2.03),(169,-167,10,3.66),(85,-158.4,10,3.17)]:
 crown(x,y,w,d,25.4)
for x,y in [(99,-156),(121,-156),(165,-134),(171,-92)]:plant(x,y,25.47,7,3,3)
# sheltered lower circulation zone joining the lecture units
podium=[(76,-143),(93,-143),(93,-153),(156,-153),(156,-111),(151,-111),(151,-100),(131,-100),(131,-87),(80,-87),(80,-111),(76,-111)]
wingshell(podium,6.28,1,klass=0,entries=(6,8))
for X,Y,W,D,H in [(119,-106,58,5,14.06),(97,-128,6,39,15.73),(111,-137,24,4,13.24),(146,-112,6.6,25,16.53)]:
 box(X,Y,6.26,W,D,H-6.26,glass[1]);box(X,Y,H,W+.171,D+.171,.184,roof)
 for j in range(3):box(X,Y,6.4+j*3.63,W+.36,D+.36,.194,zinc)
for y0 in [-99.78,-113.65]:
 box(76.54,y0,.081,2.48,.48,16.52,dkbr)
box(76.995,-106.736,5.06,4.986,14.326,.498,brick)
box(78.451,-106.736,.16,.266,13.73,4.95,glass[0])
for j in range(14):
 box(78.272,-100.34-j*.987,.145,.142,.092,4.98,zinc)
box(76.724,-106.72,4.78,5.96,14.33,.441,stone)
box(76.61,-106.72,.06,5.79,14.32,.171,gran)
box(76.272,-106.733,16.394,1.774,14.291,.225,cap)
for j in range(27):
 for i in range(44):
  box(75.563,-100.03-i*.312,5.5+j*.407,.63,.214,.32,brick)
  if i%2==0:box(75.57,-100.03-i*.312,5.39+j*.407,.58,.624,.093,dkbr)
# Clipped corners, inclined folded metal panels, raised ridge skylights
def hall(x,y,w,d,h,rot=0):
 a=rot*pi/2;g=frame(x,y,a);T=lambda u,v:localpt(x,y,a,u,v)
 r=w*.5;l=d*.5;cut=min(r*.727,d*.256)
 outline=[(-r+cut,-l),(r-cut,-l),(r,-l+cut),(r,l-cut),(r-cut,l),(-r+cut,l),(-r,l-cut),(-r,-l+cut)]
 ring=[T(*p)for p in outline];poly(ring,6.26,dkbr,h-6.26)
 for i,(p,q)in enumerate(zip(ring,ring[1:]+ring[:1])):
  ang=atan2(q[1]-p[1],q[0]-p[0]);length=math.dist(p,q);f=frame((p[0]+q[0])/2,(p[1]+q[1])/2,ang)
  if i%2==0:
   for j in range(3):
    u=length*.269*(j-1)
    for k in range(3):
     z=6.49+(h-6.7)*k/3;dz=(h-6.7)/3
     f(u,-.085,z+.67,length*.134,.17,dz-1.54,pane())
     f(u,-.218,z+.6,length*.162,.34,.088,gran)
     f(u,-.226,z+dz-1.456,length*.134,.138,.046,zinc)
  f(-length*.5,-.06,6.26,.269,.39,h-6.26,brick)
 # height varies only across the ridge; divide end faces at the centreline
 slope=3.12/r
 for side in [-1,1]:
  coords=[(0,-l),(side*(r-cut),-l),(side*r,-l+cut),(side*r,l-cut),(side*(r-cut),l),(0,l)]
  pts=[(*T(u,v),h+3.12-slope*abs(u))for u,v in coords]
  if side<0:pts.reverse()
  B.add(pts,[tuple(range(6))],copper)
  for k in [0,1,3,4]:
   p,q=pts[k:k+2];B.add([p,(*p[:2],h),(*q[:2],h),q],[(0,1,2,3)],dkbr)
  for u in np.arange(.27,r,.413):
   g(side*u,0,h+3.106-slope*u,.027,2*(l-max(0,u-r+cut)),.036,weld)
  g(side*1.591,0,h+2.31,.142,d-.95,.974,cap)
 g(0,0,h+2.704,3.17,d-.91,.497,stone);g(0,0,h+3.217,2.88,d-1.27,.032,chalk)
for args in [(82.87,-94.87,12.1,16.1,20.51),(96.81,-98.37,15.61,20.76,17.62),(111.24,-97.46,10.87,14.87,18.81),(122.94,-96.42,12.24,15.89,19.56),(113.65,-116.47,13.893,16.25,17.67),(127.95,-116.47,14.417,16.25,17.67),(143.12,-114.96,11.5,13.57,16.91),(83.41,-115.4,14.71,16.89,20.17,1),(83.41,-131.32,15.43,17.84,21.56,1),(99.72,-139.31,9.73,13.36,16.9,1)]:
 hall(*args)
for x,y,w,d in [(98.3,-119,4,16),(145,-103,9,4),(161,-102,3.9,10),(93.4,-112.3,3.9,3.55)]:
 box(x,y,6.15,w,d,12.723,brick);crown(x,y,w,d,18.873)
# Squared parapet flashings, service ducts and the shaded quad
for ring in (tp,):
 path(ring+[ring[0]],25.405,.35,.226,stone,.264);path(ring+[ring[0]],25.632,.403,.052,zinc,.301)
for x,y,w,d in [(165,-134,2.98,14.8),(117,-155,16.74,1.14),(161,-103,1.4,7),(160,-145,6,2)]:
 box(x,y,25.482,w,d,.71,cap)
 for q in range(1,13):
  if d>w:box(x,y-d/2+d*q/13,25.47,w+.04,.054,.79,zinc)
  else:box(x-w/2+w*q/13,y,25.47,.054,d+.04,.79,zinc)
for u in [117.34,125.38,133.42]:
 box(u,-138.78,6.283,7.61,13.229,.164,tile)
 for q in range(7):box(u,-143.24+q*1.211,6.447,6.82,.955,.031,gran)
for i in range(9):box(149+i*.639,-146.3,6.27,.19,9,.1,cap)
flush('一号教学楼 · 切角教室、十组折板屋脊和六层教学翼')

