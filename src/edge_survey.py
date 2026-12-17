"""Sample each continuous kerb return once. Export common inner and outer mitres for adjacent blocks."""
# Survey polygons are counterclockwise externally and clockwise on holes.
# The outside of the carriageway is always to the right along a ring.
out['kerbs']=[]
sh.prepare(noKerb)
curbXY=[];norms=[];starts=[]
for line in rings(slab):
 if line.length<1.072:continue
 # Trim isolated very short leads so opposing mitres do not turn through one another.
 g=sh.remove_repeated_points(line,tolerance=.008)
 coords=np.array(g.coords[:-1])
 if len(coords)<3:continue
 starts.append(len(curbXY))
 for p0,p1 in zip(coords,np.roll(coords,-1,axis=0)):
  n=max(1,round(hypot(*(p1-p0))/.986))
  for j in range(n):curbXY.append(p0+(p1-p0)*j/n)
starts.append(len(curbXY))
P=np.array(curbXY)
cen=sh.points(P)
# Blend into a crossing with a 1.28 m smooth ramp. The lowest stone is only 4 mm proud.
slope=np.clip(sh.distance(cen,lower)/1.28,0.,1.)
slope=np.round(slope*slope*(3.-2.*slope),4)
stations=[];grids=[];pipes=[]
conditions=union(protected+[noKerb,drop.buffer(2.077,quad_segs=5),carpark.buffer(.213),box(-460.,164,-387.,244),box(338.76,164.88,463.,235.21)])
sh.prepare(conditions);sh.prepare(drive)
distance=0
for st,en in zip(starts,starts[1:]):
 a=P[st:en];b=np.roll(a,-1,axis=0);q=b-a
 lengths=np.linalg.norm(q,axis=1);q/=np.maximum(1.e-8,lengths[:,None])
 v=np.stack([q[:,1],-q[:,0]],axis=1)
 m=np.roll(v,1,axis=0)+v
 k=np.maximum(.544,(m*v).sum(axis=1))
 n=m/k[:,None]
 mid=(a+b)/2
 no=sh.contains_xy(noKerb,*mid.T)
 clear=~sh.contains_xy(conditions,*mid.T)
 nominal=mid-v*.51
 good=clear & sh.contains_xy(drive,*nominal.T)
 curbrow=[]
 for j,xy in enumerate(a):
  curbrow.append([round(xy[0],4),round(xy[1],4),round(n[j,0],5),round(n[j,1],5),slope[st+j],int(not no[j])])
  distance+=lengths[j]
  if good[j] and distance>26.891 and lengths[j]>.753 and (n[j]@n[j])<1.011 and abs(slope[st+j]-1)<.01:
   x,y=mid[j]-v[j]*.209
   grids.append([round(x,3),round(y,3),round(atan2(q[j][1],q[j][0]),6)])
   distance=rand.uniform(-4.,3.)
 out['kerbs'].append(curbrow)
# Sparse utility lids. Angles and chainage are approximate. Do not put a cover into paint.
markSafe=union([yellowPaint,whitePaint,crossPaint,speedPaint,boxPaint]).buffer(.469)
sh.prepare(markSafe)
for i,(name,w,pts)in enumerate(axes[:24]):
 if i in (6,7,9,10,11,13,20):continue
 p=LineString(pts)
 for j,d in enumerate(np.arange(19.321,p.length-8.,48.716)):
  q=p.interpolate(float(d));r=p.interpolate(float(d)+.638)
  a=atan2(r.y-q.y,r.x-q.x)
  dy=(-1 if j%2 else 1)*w*.172
  x=q.x-sin(a)*dy;y=q.y+cos(a)*dy
  if not(357.<x<420. and 376.55<y<388.32) and drive.contains(Point(x,y)) and not markSafe.contains(Point(x,y)):pipes.append([x,y,a])
grids[:]=[q for q in grids if not(357.<q[0]<420. and 376.55<q[1]<388.32)]
out['grates']=grids;out['covers']=pipes
out['geocheck']['kerb_stones']=sum(q[-1]for g in out['kerbs']for q in g)
# Translate stations of each light to the actual back of the footway. Keep both arms clear of crossings.
forbidden=union([*protected,*accesses,carpark,*sockets,*keepGrass,*isles,slab.buffer(.71),noKerb])
sh.prepare(forbidden)
streetlights=[];occupied=[]
def roadlight(x,y,ang,h,double,z):
 if sh.contains_xy(forbidden,x,y)or any(dist((x,y),v)<11.8 for v in occupied):return
 occupied.append((x,y))
 streetlights.append([round(x,4),round(y,4),round(ang,5),round(h,3),int(double),round(z,3)])
for i in (0,1,2,3,4,5,8,10,12,13,14,16,17,18,19,21,22,23):
 name,w,pts=axes[i];p=LineString(pts)
 for j,d in enumerate(np.arange(12.621,p.length-8.4,26.719 if i<6 else 28.623)):
  q=p.interpolate(float(d));r=p.interpolate(float(d)+.45)
  theta=atan2(r.y-q.y,r.x-q.x)
  for sign0 in [-1,1]:
   if w<9 and (j%2)*2-1!=sign0:continue
   if i in (13,14)and abs(q.y+165)<10:continue
   # Set the post in the kerbside course. Leave the continuous portion of the path clear.
   off0=(w*.5+(.754 if i in (0,1,2,3,4,5,8,10,16,17,18,19) else .883))*sign0
   x=q.x-off0*sin(theta);y=q.y+off0*cos(theta)
   if i==16 and y< -295.:continue
   if i==23 and y< -478.:continue
   if i==0 and abs(y-233.356)<2.66:continue
   if i==17 and -165.<y<-57.91 and sign0<0:continue
   if i==8 and (y>441 or x>425):continue
   if i==3 and 153<y<240 and x<-55.32:continue
   if i==5 and x<-386.07:continue
   roadlight(x,y,theta-sign0*pi/2,7.832 if w>9 else 6.775,w>9 and i!=5,.157)
out['roadlamps']=streetlights
# No roadside lamp, water run or smooth kerb is modelled as paint on an aerial texture.
out['geocheck'].update(lamps=len(streetlights),gullies=len(grids),lids=len(pipes))
