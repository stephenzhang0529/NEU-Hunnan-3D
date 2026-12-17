"""Generate a metric plan for the campus surface model. Run in CPython with Shapely 2.1 and NumPy.
View material and geometric notes in OBSERVATIONS.md. Input geometry is measured observations,
never a photographic texture. North is +Y. Elevations given here are relative to the campus datum.
"""
from pathlib import Path
import shapely as sh
from shapely import Polygon,LineString,Point,box,unary_union
from shapely.affinity import translate,rotate
import json,math,numpy as np,gzip,collections,sys,random,time
from math import *
here=Path(__file__).resolve().parent
root=here.parent
sys.path.insert(0,str(here))
from bankline import water7
def load(n):return json.loads((root/'info'/(n+'.json')).read_text())
def run(n):exec(compile((here/(n+'.py')).read_text(),n+'.py','exec'),globals())
def qbox(x,y,ang,w,d,u=0,v=0):
 b=box(u-w/2,v-d/2,u+w/2,v+d/2)
 return translate(rotate(b,ang,origin=(0,0)),x,y)
def roundbox(x,y,w,d,r=.42):
 r=min(r,w*.497,d*.497)
 return box(x-w/2+r,y-d/2+r,x+w/2-r,y+d/2-r).buffer(r,quad_segs=9)
def bs(a,b,c):
 for i in range(1,19):
  t=i/18;yield [(1-t)**2*x+2*t*(1-t)*y+t*t*z for x,y,z in zip(a,b,c)]
def spline(pts,r=0):
 q=[pts[0]]
 for a,b,c in zip(pts,pts[1:],pts[2:]):
  if not r:q.append(b);continue
  u=min(r,dist(a,b)*.47,dist(b,c)*.47)
  def corner(a):return [x+u*(y-x)/dist(a,b)for x,y in zip(b,a)]
  p=corner(a);q.append(p);q.extend(bs(p,b,corner(c)))
 q.append(pts[-1])
 return LineString(q)
def band(pts,w,r=0,cap=2):
 return spline(pts,r).buffer(w*.5,cap_style=cap,quad_segs=8,join_style=1)
def union(items):
 return sh.union_all([g for g in items if not g.is_empty],grid_size=.0004)
def split(g):
 if not g.is_empty:
  if g.geom_type=='Polygon':
   if g.area>.00013:yield g
  elif hasattr(g,'geoms'):
   for q in g.geoms:yield from split(q)
def regular(g,t=.002):
 if g.is_empty:return Polygon()
 if not g.is_valid:g=sh.make_valid(g)
 g=sh.set_precision(g,.001)
 return sh.orient_polygons(g.simplify(t))
def pround(t):return [round(x,4)for x in t]
def rings(g):
 for p in split(regular(g)):yield p.exterior;yield from p.interiors
def export_shape(g):
 return [list(map(pround,l.coords[:-1]))for l in rings(g)]
def triangles(g):
 a=sh.constrained_delaunay_triangles(g)
 a=sh.get_parts(a);a=a[sh.area(a)>.000005]
 if len(a)==0:return np.empty((0,3,2))
 return sh.get_coordinates(a).reshape(-1,4,2)[:,:3,:]
def emit(tag,g,dense=0):
 g=regular(g,.00015)
 if g.is_empty:return
 q=triangles(sh.segmentize(g,dense)if dense else g)
 if not len(q):return
 pts,inv=np.unique(q.reshape(-1,2),axis=0,return_inverse=True)
 f=inv.reshape(-1,3)
 rev=(q[:,1,0]-q[:,0,0])*(q[:,2,1]-q[:,0,1])<(q[:,2,0]-q[:,0,0])*(q[:,1,1]-q[:,0,1])
 f[rev]=f[rev,::-1]
 pieces[tag]=dict(v=np.round(pts,4).tolist(),f=f.tolist(),area=round(g.area,3))
 return g
def boxcross(coords,w=.14):
 a,b,c,d=coords
 outside=LineString([a,b,c,d,a]).buffer(w*.5,join_style=2)
 return union([outside,band([a,c],w),band([b,d],w)])
def cornerbox(x,y,w,d,ang=0,t=.14):
 return boxcross(qbox(x,y,ang,w,d).exterior.coords[:-1],t)
def ease(g,d):
 return regular(g.buffer(d,quad_segs=18,join_style=1).buffer(-d,quad_segs=18,join_style=1),.008)
ref=load('roads')
out={'version':7,'datum':.105}
pieces=out['meshes']={}
rand=random.Random(12652)
cross=[r[:]for r in ref['crosswalks']];reduce=[r[:]for r in ref['reduction']]
# Orthophoto local tiles 'se' and 'mid'. At the asymmetric turn the zebra spans the fan,
# not its 11 m throat. The six short bands up the slope are a separate marking.
cross=[r for r in cross if not (144<r[0]<185 and r[1]<-222)]
cross.extend([[155.91,-274.83,69.41,19.04],[116.157,-288.91,0.,10.77]])
reduce.append([164.89,-262.83,41.57,11.06])
# Neck between the gate throat and the internal road.
axes=[[n,w,p]for n,w,p in ref['axes']]
roads=[]
def addaxis(name,width,points,r=0):
 s=spline(points,r)
 axes.append([name,width,list(s.coords)])
 return s.buffer(width/2,cap_style=2,quad_segs=8)
for idx,(name,w,points) in enumerate(axes):
 p=points
 if idx==5:p=[(-391.36,204.04),(-276.1,204.04)]
 if idx in (6,7):p=[p[0],[414.12,p[0][1]]]
 if idx==8:
  # Clip the side lane to the fork at the clinic, without widening the main ring.
  p=points
 if idx==9:p=[p[0],(377.018,427.65)]
 if idx==20:p=[p[0],(396.143,-320.75)]
 if idx==24:p=[(342.081,-156.111),(354.381,-152.369),(368.714,-145.364)]
 if idx==16:p=[[-449.25,-286.31],*p[1:]]
 if idx==23:p=[p[0],[140.441,-523.8],[140.618,-551.88]]
 if idx in (25,26,27):continue
 axes[idx]=[name,w,p]
 roads.append(band(p,w))
# Actual road aprons. Keep through-sight lines on the gate axis.
gate0=box(342.,180.97,415.03,219.07)
island=roundbox(367.92,200.02,30.24,18.612,3.83)
flare=Polygon([(406.,181.02),(412.44,181.02),(416.49,177.91),(416.667,170.041),(457.912,169.906),(457.99,230.01),(416.664,229.61),(416.664,221.64),(413.96,219.018),(406.,219.018)])
stone=box(437.989,192.115,442.491,207.885)
gateFootings=union([box(410.876,y-1.484,413.844,y+1.484)for y in (181.25,191.8,208.2,218.75)])
roads.extend([gate0,flare])
# Two straight pieces abutting the covered sports building. The grade below the sports courts
# is redrawn separately, leaving the access to the low north-west building continuous.
roads.append(addaxis('风雨操场西南支路',5.53,[(-273.89,389.846),(-298.8,394.93),(-338.49,394.93),(-344.016,400.274),(-346.888,423.821)],4.533))
# Widen the last reach at the south entrance. Both sides of the head are visible on the aerial,
# but no counted parking bays can be established from the line of cars.
apronSouth=Polygon([(121.1,-548.866),(121.451,-531.563),(124.671,-527.078),(134.51,-526.311),(146.331,-526.311),(156.81,-527.021),(159.419,-531.534),(159.867,-548.487),(161.341,-551.872),(119.319,-551.872)])
outerSouth=Polygon([(124.324,-478.754),(129.967,-474.524),(134.179,-479.42),(146.83,-479.41),(152.234,-473.926),(156.937,-478.751),(156.828,-497.283),(154.192,-503.901),(149.056,-509.421),(145.565,-513.927),(145.648,-517.376),(135.185,-517.376),(135.191,-513.875),(128.411,-507.679),(124.297,-501.607)])
roads.extend([apronSouth,outerSouth])
# Southern distributor. Tangencies are independent of the upper-floor outlines of the residences.
south=Polygon([(117.186,-294.067),(159.591,-294.102),(160.982,-282.645),(168.697,-270.251),(178.78,-257.25),(172.112,-250.16),(151.25,-265.631),(143.18,-270.296),(129.01,-279.47),(114.62,-283.4)])
roads.append(south)
# Small southerly flares at the T-shaped junctions.
roads.extend([Point(-426.2,-56.12).buffer(3.187),Point(340.7,-25.95).buffer(5.607),Point(342.519,-289.52).buffer(5.42)])
base=ease(union(roads),6.38).difference(union([island,stone]))
# Keep the 10.42 m clear throat between the two duty rooms. Limit the returns adjacent to their jambs.
span=box(115.992,-526.289,165.822,-516.016)
base=regular(base.difference(span).union(union([apronSouth,outerSouth,band(axes[23][2],10.42)]).intersection(span)))
# Two short forecourts at the north of Laboratory B. Their slopes tie into two different existing plates.
labAprons=[]
for x,w,nm in [(366.999,8.179,'B 座北侧车库口'),(405.9015,15.583,'B 座北侧货运口')]:
 g=addaxis(nm,w,[(x,391.398),(x,376.57)])
 u,v=x-w*.5,x+w*.5
 labAprons.append(g.union(Polygon([(u-3.9,390.76),(u-3.9,388.201),(u-1.817,387.63),(u-.55,386.447),(u,384.433),(v,384.433),(v+.55,386.447),(v+1.817,387.63),(v+3.9,388.201),(v+3.9,390.76)])))
# The orthophoto shows a long hatched spur running north to the cross-path,
# offset west from the end of the dormitory street and parallel to the stone walk.
wing=addaxis('文管南侧短支路',8.314,[(-133.495,-25.958),(-133.392,18.735)])
wing=wing.union(Polygon([(-142.512,-20.481),(-138.815,-18.271),(-137.59,-14.446),(-129.318,-14.446),(-127.891,-18.162),(-124.818,-20.481)]))
wing=ease(union([wing,box(-152.,-26.,-112.,-20.286)]),2.34)
base=regular(union([base,wing]+labAprons).difference(gateFootings))
# Recessed service roads and measured parking aisles are separate asphalt courses.
lots=[];isles=[];entries=[];stalls=[];stallMarkers=[];hedges=[];parkTrees=[];rampCuts=[]
run('parking_survey')
# Openings at both ends of an aisle have no hidden kerb.
carpark=regular(union(lots).difference(union(isles)))
entries=regular(union(entries))
slab=regular(base.union(carpark).union(entries).difference(union(isles)),.004)
drive=regular(base.intersection(slab))
parkArea=regular(slab.difference(drive))
emit('road',drive,4.215)
def approachHeight(x,y):
 if 357.5<x<418.32 and 376.561<y<388.207:
  return round(.105+(.061 if x<386 else .079)*(388.205-y)/11.635,6)
 return .105
pieces['road']['z']=[approachHeight(x,y) for x,y in pieces['road']['v']]
emit('park',parkArea.difference(tmpLot))
emit('gravel',parkArea.intersection(tmpLot))
# Separate six-bar marking on the short branch to the southwest of the sports hall.
reduce.append([-284.034,391.916,-11.54,5.53])
out.update(axes=axes,crossings=cross,reduction=reduce)
# Surveyed traffic paint. All markings are clipped to the actual road, including the oblique stop lines.
zebras=[];rumble=[];stop=[];white=[];yellow=[];boxes=[];avoid=[];protected=[];arrow=[]
for u0,v0 in [(362.169,371.828),(397.194,414.601)]:
 rampCuts.append(box(u0,375.8,v0,377.082))
for x,y,a,w in cross:
 n=round((w-.33)/.924)
 length=4.986 if w<12. else 4.44
 gap=(w-.334)/n
 for i in range(n):zebras.append(qbox(x,y,a,length,gap*.53,0,(i-(n-1)/2)*gap))
 avoid.append(qbox(x,y,a,5.653,w+3.81))
 protected.append(qbox(x,y,a,6.49,w+8.82))
 rampCuts.append(qbox(x,y,a,5.417,w+6.43))
 for k in [-1,1]:
  # Right-hand traffic. Do not paint a stop line in the middle of the intersecting lane.
  if w>12 and k<0:continue
  e=qbox(x,y,a,.298,w*.408,(length/2+.987)*k,w*.232*k)
  if drive.contains(e.centroid) and e.centroid.distance(drive.boundary)<w*.415:stop.append(e)
for x,y,a,w in reduce:
 for j in range(6):rumble.append(qbox(x,y,a,.207,w-.533,(j-2.5)*.648))
 protected.append(qbox(x,y,a,4.14,w+1.6))
# Western and eastern boxes, then the smaller marking just west of the new comb.
# Reserve entire boxes and speed strips, including the unpainted spaces.
reserved=[qbox(x,y,a,3.718,w+.052)for x,y,a,w in reduce]
for rect in [(-133.443,-22.997,7.773,4.488,0),(201.471,-22.89,7.775,4.39,0),(-272.865,305.541,12.121,4.437,90),(-293.153,393.808,5.343,3.825,-11.54)]:
 boxes.append(cornerbox(*rect,.142))
 x,y,w,d,a=rect;reserved.append(qbox(x,y,a,w+.289,d+.289))
wingX=-133.433
# A single perimeter and continuous diagonal hatch. Do not lay coincident edges across the middle.
envelope=qbox(wingX,1.606,0,7.252,29.772)
hatch=[envelope.boundary.buffer(.069,join_style=2)]
for j in range(4):
 y0=-13.28+7.443*j
 for side in (-1,1):
  hatch.append(band([(wingX+side*3.626,y0),(wingX-side*3.626,y0+7.443)],.123))
boxes.append(union(hatch))
reserved.append(envelope.buffer(.135))
# East forecourt. The crossing-free boxes at the stone and the two service strips flank the portal.
for bounds in [(417.456,437.053,187.574,213.28),(444.28,452.793,187.531,213.33),(417.212,437.013,220.572,229.218),(437.131,452.811,220.561,229.216),(417.323,437.083,170.973,179.719),(437.168,452.87,170.983,179.726)]:
 a,b,c,d=bounds
 boxes.append(cornerbox((a+b)/2,(c+d)/2,b-a,d-c,t=.169 if d-c>20 else .139))
# Little raised arrows in both lanes of the apron.
def arrowshape(x,y,a):
 p=[(2.417,0),(.341,.559),(.671,.121),(-2.417,.121),(-2.417,-.121),(.671,-.121),(.341,-.559)]
 return translate(rotate(Polygon(p),a,origin=(0,0)),x,y)
for sg in [-1,1]:
 for j in [-1,1]:
  for x in [361.66,381.819]:arrow.append(arrowshape(x,200+sg*14.356+j*2.13,180 if sg>0 else 0))
  white.append(band([(356,200+sg*14.267),(364,200+sg*14.267)],.114))
  white.append(band([(374.,200+sg*14.267),(381.,200+sg*14.267)],.114))
for y0 in [189.981,210.058]:
 white.append(band([(353.73,y0),(385.58,y0)],.139))
white.append(band([(397.251,181.468),(397.251,190.031)],.227))
white.append(band([(397.251,209.979),(397.251,218.444)],.227))
# A pair of small white bars before the west portal, plus the return close to the side path.
for y0 in [201.397,206.69]:
 white.append(band([(-368.82,y0),(-365.12,y0)],.427))
# Centre lines are broken at junctions and all observed white markings. Match the yellow edge in walking views.
for idx,windows in {
 0:[(0,32),(45,165),(206,305),(338,355)],3:[(10,199),(243,372)],4:[(11,204),(244,374)],
 5:[(10,93)],17:[(17,121),(160,244)],18:[(16,189),(218,257)],19:[(12,115),(147,245)],23:[(27,36)]}.items():
 from shapely.ops import substring
 l=LineString(axes[idx][2])
 for a,b in windows:
  seg=substring(l,a,min(l.length,b))
  if seg.geom_type=='LineString':yellow.append(seg.buffer(.06,cap_style=2))
for x1,x2 in [(-253,-145.32),(-108.56,-65.93),(-39.27,107.11),(129.611,178.62),(212.202,327.29)]:
 yellow.append(band([(x1,-25.96),(x2,-25.96)],.136))
for a,b,y0 in [(-254,-100,392.01),(-17.38,85.44,341.23),(153.87,304.04,391.41)]:
 yellow.append(band([(a,y0),(b,y0)],.115))
yellow.append(band([(340.85,-8.371),(343.12,167.93)],.128))
yellow.append(band([(343.64,240.76),(345.01,356.53)],.128))
yellow.append(band([(-109.453,-288.192),(100.82,-288.682)],.118))
yellow.append(band([(183.218,-289.13),(330.521,-289.41)],.118))
for pathS in [[(122.836,-531.894),(157.625,-531.828)],[(122.86,-531.911),(135.017,-539.199)],[(157.638,-531.879),(146.077,-539.505)]]:
 yellow.append(band(pathS,.206))
edges=slab.buffer(-.4849,quad_segs=14).boundary.buffer(.06,quad_segs=5)
which=union([band(axes[j][2],axes[j][1]+.13) for j in (0,1,2,3,4,5,17,18,19,23)])
yellow.append(edges.intersection(which).difference(union(avoid+[box(-409.481,188.,-386.214,221.),box(344.,179.,470,221.),box(109.,-554.,169.,-525.347)])))
white.append(edges.intersection(box(349.82,180.24,413.338,219.888)))
paintBase=drive.buffer(-.169)
crossPaint=union(zebras).intersection(paintBase)
speedPaint=union(rumble).intersection(paintBase).difference(crossPaint)
whitePaint=union(white+stop+arrow).intersection(paintBase).difference(union(avoid+[speedPaint.buffer(.026)]))
boxPaint=union(boxes).intersection(paintBase).difference(union(avoid)).difference(union([whitePaint,crossPaint,speedPaint]).buffer(.037))
# The entire pedestrian band is reserved, including gaps between neighbouring bars.
yellowPaint=union(yellow).intersection(paintBase).difference(union(avoid+reserved)).difference(union([whitePaint,crossPaint,speedPaint,boxPaint]).buffer(.04))
for name,geom in [('cross',crossPaint),('reduce',speedPaint),('white',whitePaint),('yellow',yellowPaint),('box',boxPaint),('parkline',union(stallMarkers).intersection(carpark.buffer(-.103)))]:
 emit(name,geom)
out['paint_stats']=[len(cross),len(reduce),len(boxes),len(arrow)]
run('walk_survey')
# Keep the planting sequence matched to the reviewed survey even when a new
# kerb return changes the number of candidate iron grates (474 in the survey).
plantState=rand.getstate()
run('edge_survey')
rand.setstate(plantState)
for _ in range(474):rand.random()
run('orchard')
run('bank_survey')
run('periphery_survey')
run('street_survey')
out['summary']={k:[len(v['f']),v['area']]for k,v in pieces.items()}
out['surface_m2']=round(slab.area,2)
out['connected']=[round(t.area,2)for t in split(slab)]
out['daylight']=dict(gate=[list(island.bounds),list(stone.bounds)],datum=.105)
for tag,v in out['meshes'].items():assert len(v['f'])>0 and len(v['v'])>=3,tag
with (root/'info'/'roads7.json.gz').open('wb') as fp:
 with gzip.GzipFile(fileobj=fp,mode='wb',compresslevel=6,mtime=0) as z:z.write(json.dumps(out,ensure_ascii=False,separators=(',',':')).encode())
print('ISLANDS',out['connected'][:9], 'PARKING',len(stalls),'sum',out['surface_m2'])
print(out['summary'])
