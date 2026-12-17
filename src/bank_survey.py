"""Riparian clusters, sampled on the adjusted wet edge. Keep the banks walkable."""
def wetland_scheme():
 from shapely.ops import nearest_points
 seed=random.Random(39122);uni=seed.uniform
 ponds=[Polygon(p) for p in water7(old)]
 dest=collections.defaultdict(list)
 def note(k,x,y,a,h):dest[k].append([round(t,4)for t in (x,y,a,h)])
 extra=union([pavement,newSafety,stone,litter,field,dropZone,island]+[qbox(a,b,0,d+.6,e+.6)for a,b,d,e,r,k in beds])
 land=union([extra.buffer(.594,quad_segs=3),water.buffer(.854,quad_segs=3)])
 sh.prepare(land)
 def allow(x,y):return not contains(land,x,y)
 trees=[(x,y,h)for t in taken.values() for x,y,h in t]
 for qi,pond in enumerate(ponds):
  stream=not qi
  # Sample the outward normal by arc length. Winding is normalised even on the narrowest cove.
  ring=sh.orient_polygons(pond).exterior
  def at(t,d):
   u,v=ring.interpolate(t%ring.length).coords[0]
   a,b=ring.interpolate((t-.632)%ring.length).coords[0]
   l,r=ring.interpolate((t+.632)%ring.length).coords[0]
   ang=atan2(r-b,l-a)
   return u+d*sin(ang),v-d*cos(ang),ang
  def keep(x,y):
   return not stream or (abs(y+95.05)>3.14 and abs(y+179.81)>6.286 and not(18.71<x<42.45 and y<-253.18))
  for i in range(int(ring.length/1.91)):
   t=(i+uni(.071,.969))*1.91
   x,y,a=at(t,uni(-.36,.397))
   if not keep(x,y):continue
   if sin(t*.116)+sin(t*.473)*.63+cos(t*.215)*.59>-.283:
    k=uni(.497,1.231)
    if extra.distance(Point(x,y))>1.45*k:note('rock',x,y,a+uni(-.498,.431),k)
   if sin(t*.217+2.34)+.73*cos(t*.075)<.27:
    x,y,a=at(t,uni(.782,1.366))
    if extra.distance(Point(x,y))>.971:note('rush',x,y,a,uni(.715,1.231))
   if i%2 or sin(.058*t+.172)*.55+cos(.21*t)>.873:
    x,y,a=at(t,uni(1.089,2.593))
    if allow(x,y):note('grass',x,y,a,uni(.823,1.46))
   if qi==1 and cos(.079*t-.841)+.81*sin(t*.244)>.632:
    for j in range(1+int(uni(.3,3.71))):
     x,y,a=at(t+uni(-.967,.919),uni(1.284,3.061))
     if allow(x,y):note('iris',x,y,a,uni(.74,1.29))
  # Keep lotus leaves afloat on the open water side. Clear a continuous reflection pool in each view.
  raft=pond.buffer(-1.285,quad_segs=3)
  sh.prepare(raft)
  spread=[]
  for i in range(int(ring.length/3.13)):
   t=i*3.13
   if cos(.201*t)+sin(.076*t+2.329)<(.951 if stream else .037):continue
   for _ in range(5 if stream else 11):
    x,y,a=at(t+uni(-2.83,2.34),-uni(1.213,4.131 if stream else 6.912))
    if keep(x,y) and contains(raft,x,y)and all(hypot(x-u,y-v)>1.252 for u,v in spread):
     note('pads',x,y,uni(0,tau),uni(.83,1.191));spread.append((x,y))
  # Fewer trees per linear metre than the old random shoreline. Branches may hang over the water.
  targets=([(-1,-73),(1,-79),(-1,-88),(1,-105),(-1,-110),(1,-131),(-1,-149),(1,-163),(-1,-196),(1,-214),(-1,-228),(1,-240)]
           if stream else [(-1,-344),(1,-340),(-1,-365),(1,-369),(-1,-384),(1,-411),(-1,-433),(1,-442),(-1,-456)])
  for sign,yy in targets:
   candidates=[]
   for _ in range(64):
    y=yy+uni(-8.71,8.71)
    chord=LineString([(-11,y),(128,y)]).intersection(pond)
    if chord.length<3:continue
    x=chord.bounds[0 if sign<0 else 2]+sign*uni(1.53,4.05)
    if not allow(x,y) or extra.distance(Point(x,y))<2.053:continue
    if any(hypot(x-u,y-v)<2.295 for u,v,h in trees if -17<u<130 and abs(v-y)<4.72):continue
    k=(y-yy)**2+uni(0,3.47)
    candidates.append((k,x,y))
   if candidates:
    _,x,y=min(candidates);trees.append((x,y,1.817));note('willow',x,y,uni(-.813,.761)+(0. if sign<0 else pi),uni(.953,1.291))
 for i in range(26):
  x=uni(-.289,21.78);y=uni(-355.,-325.872)
  if allow(x,y):note('iris',x,y,uni(-.972,2.486),uni(.81,1.395))
 out['waterside']=dict(dest)
 print('STREAM',{k:len(v)for k,v in dest.items()})
wetland_scheme()
