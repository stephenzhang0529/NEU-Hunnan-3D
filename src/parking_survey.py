"""Lot edges, trees and row groups traced in the campus grid. Positions of parked vehicles are illustrative."""
stops=[];standRects=[];fleet=[];parkOrder=[]
def curbIsland(x,y,w,h,r=1,kind=1):
 q=roundbox(x,y,w,h,r)
 isles.append(q)
 if kind:
  dx=max(0,w-h);dy=max(0,h-w)
  n=max(1,round(max(w,h)/5.8))
  for i in range(n):
   a=x+dx*((i+.5)/n-.5);b=y+dy*((i+.5)/n-.5)
   parkTrees.append([a,b,rand.uniform(4.17,7.841),kind-1])
  hedges.append([x,y,w,h])
def parkingrow(x,y,num,angle=90,pitch=2.661,skip=(),empty=.38,marked=True,bump=True):
 # Angle is perpendicular to the aisle, the order of the bays remains west-east or south-north.
 def value(i):return (x+i*pitch,y)if angle%180 else(x,y+i*pitch)
 for i in range(num):
  if i in skip:continue
  u,v=value(i)
  stalls.append([u,v,angle,pitch,markZone])
  standRects.append(qbox(u,v,angle,5.02,pitch-.046))
  if marked:
   for j in [-1,1]:
    a,b=value(i+j*.5)
    stallMarkers.append(qbox(a,b,angle,5.091,.089))
    stallMarkers.append(qbox(a,b,angle,.082,.447,-2.475,0))
   stallMarkers.append(qbox(u,v,angle,.086,pitch,2.485))
   if bump:stops.append([u,v,angle])
  if rand.random()>=empty:
   draw=rand.random()
   car=0 if draw<.49 else 1 if draw<.72 else 2
   colour=rand.choices(range(9),weights=(39,15,12,16,6,4,5,2,1))[0]
   offset_a,offset_b,da=rand.uniform(-.068,.071),rand.uniform(-.107,.097),rand.uniform(-1.77,1.77)
   a=angle+(180 if rand.random()<.655 else 0)
   fleet.append([round(u+offset_a,3),round(v+offset_b,3),a+da,car,colour,markZone])
def access(p,w,r=0):
 q=band(p,w,r,1)
 entries.append(q)
 rampCuts.append(q.buffer(.51))
 return q
markZone='文管学馆'
# Meters in the west lot. The inner rows run north-south, outer edge bays at right angles.
wgLot=roundbox(-233.411,36.954,65.095,98.119,5.245)
# Clip the south-west edge to the boulevard turn.
wgLot=wgLot.difference(Polygon([(-270.,6.),(-266.334,5.281),(-262.374,-4.584),(-256.738,-10.381),(-248.681,-12.398),(-249.,-17.),(-270.,-17.)]))
lots.append(wgLot)
access([(-276.22,75.431),(-254.181,75.142)],6.117)
access([(-276.39,4.114),(-255.583,3.987)],5.52)
p=[(-276.6,95.99),(-202.67,95.99)]
axes[26]=[axes[26][0],6.16,p];access(p,6.16)
parkingrow(-260.769,81.906,20,90,2.684,skip=[3,4,10,16],empty=.293)
parkingrow(-247.812,-8.469,16,-90,2.669,skip=[4,9,14],empty=.39)
for j in range(4):
 y=67.771-j*20.173
 for x in (-245.967,-217.211):curbIsland(x,y,4.511,13.63,2.36,1+j%2)
 curbIsland(-231.618,y,2.064,12.778,.521,1)
 for x in (-242.027,-229.104):
  parkingrow(x,y+3.146,4,-90,2.516,empty=.477)
  parkingrow(x,y-3.146,4,90,2.516,empty=.54)
 for x in (-262.351,-204.882):curbIsland(x,y+8.18,5.891,2.435,.882,rand.choice((1,2)))
 for x in (-262.351,-204.882):
  if j==3 and x< -220:continue
  parkingrow(x,y-5.59,5,180 if x< -210 else 0,2.607,empty=.41 if x>-210 else .61)
# Small pockets serving the lab and the gym are intentionally offset from the stop box.
markZone='建筑学馆西北'
nwLot=roundbox(-242.364,345.548,45.69,55.061,3.119)
lots.append(nwLot)
axes[27]=['西北停车支路',5.3,[[-276.21,321.639],[-249.883,321.639]]]
access(axes[27][2],5.3)
access([(-276.212,368.06),(-250.224,368.06)],5.577)
for x in (-260.678,-242.921,-223.841):
 for y in (333.577,352.442):curbIsland(x,y,2.933,13.82,1.226,1)
for j in range(3):
 y=322.825+20.252*j
 parkingrow(-252.123,y,11,90 if j==2 else -90,2.654,skip=(3,4,10) if j else (4,),empty=.414 if not j else .671)
 if j==1:parkingrow(-252.123,y-5.337,11,90,2.654,skip=(3,4,10),empty=.689)
markZone='生命学馆'
lfLot=roundbox(268.982,10.21,125.111,43.247,5.909)
lots.append(lfLot)
p=[(340.813,3.842),(332.402,3.842),(325.292,.243)]
axes[25]=['生命学馆车场',6.368,p]
access(p,6.368,4.33)
access([(201.482,-26.223),(201.567,19.879),(226.994,19.879)],6.376,7.14)
parkingrow(210.414,-1.761,7,180,2.616,skip=(3,),empty=.454)
for i in range(4):
 x=224.147+25.363*i
 for y in (27.296,-7.144):parkingrow(x,y,8,90 if y>0 else -90,2.693,empty=.247 if y>0 else .549)
 if i: 
  for y in (28.336,-7.156):curbIsland(x-3.032,y,3.559,5.815,.408,1)
 for y in (14.782,5.081):parkingrow(x+.091,y,8,-90 if y>10 else 90,2.527,empty=.596 if i<3 else .47)
for x0 in [219.536,270.442,321.251]:
 curbIsland(x0,9.328,4.177,15.521,2.041,2)
for x0 in [244.93,295.806]:
 curbIsland(x0,9.61,45.171,3.664,1.762,1)
 curbIsland(x0,17.19,2.928,5.06,.411,1)
 curbIsland(x0,2.017,2.912,4.535,.411,1)
markZone='生活服务中心对面'
# The central temporary parking court looks lighter and unstriped in the aerial. Openings face the food hall.
tmpLot=regular(Polygon([(-114.917,-87.587),(-110.303,-83.871),(-80.212,-83.874),(-66.111,-88.13),(-62.861,-98.268),(-61.329,-127.021),(-69.291,-140.558),(-109.82,-140.839),(-114.988,-136.522)]).buffer(2.331,quad_segs=8))
lots.append(tmpLot)
for y in [-90.934,-129.463]:access([(-126.422,y),(-105.637,y)],5.696)
parkingrow(-107.287,-86.929,12,90,2.823,empty=.229,marked=False)
parkingrow(-106.553,-137.089,13,-90,2.798,empty=.284,marked=False)
parkingrow(-110.985,-117.841,7,180,2.884,empty=.74,marked=False)
parkingrow(-66.321,-128.602,5,0,2.845,empty=.52,marked=False)
for yy in [-98.834,-114.594,-122.30]:parkingrow(-103.421,yy,13,90 if yy!= -114.594 else -90,2.727,skip=(5,6),empty=.598,marked=False)
markZone='一号教学楼南侧'
ntLot=roundbox(142.624,-212.735,55.702,39.218,3.266)
lots.append(ntLot)
access([(191.41,-221.053),(179.68,-221.429),(166.96,-222.903)],6.711,3.336)
access([(131.992,-204.334),(131.922,-183.083)],4.322)
parkingrow(119.289,-219.717,8,180,2.63,skip=(3,),empty=.26)
parkingrow(136.412,-197.046,11,90,2.826,empty=.232)
parkingrow(128.814,-228.261,14,-90,2.746,empty=.34)
for yy in (-208.119,-214.332):parkingrow(130.285,yy,13,90 if yy<-211 else -90,2.763,empty=.36)
# Position check uses a slightly larger footprint than the body of a saloon. Reject a bay where
# a planter, a corner or an open aisle would touch it. The omission is recorded for later audit.
lotOutline=regular(union(lots).difference(union(isles)))
sh.prepare(lotOutline)
omitted=[];cars=[]
for xx,yy,aa,car,colour,zone in fleet:
 box0=qbox(xx,yy,aa,4.796,2.107)
 if lotOutline.contains(box0):cars.append([xx,yy,round(aa,3),car,colour,zone])
 else:omitted.append([xx,yy,zone])
# Wheel stop pads clear the kerbs. Omit them in the unmarked gravel area.
stops=[(xx,yy,a)for xx,yy,a in stops if lotOutline.contains(qbox(xx,yy,a,.21,1.933,1.971,0))]
out['parking']=dict(cars=cars,trees=parkTrees,isles=hedges,controls=stops,omitted=omitted,spaces=stalls)
