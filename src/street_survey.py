"""Street edges immediately visible through the gates and along the photographed campus boundary.
Separate from the internal-road length, parking and crossing counts. Further roads are a backdrop.
"""
def outside():
 from shapely.ops import substring
 # The median in front of the three arches is the west datum. The stop island lies just to the east.
 axes0=[
   ('west',25.541,[(-472.147,-785.),(-471.138,-565.),(-471.388,-509.87),(-473.961,-286.24),(-473.914,-165.7),(-473.85,-32.39),(-471.227,73.726),(-469.439,104.932),(-461.202,204.04),(-445.86,390.393),(-434.873,525.526),(-428.345,600.896),(-425.73,689.96)]),
   ('east',23.468,[(452.012,-1218.1),(463.31,-565.),(463.124,-140.69),(463.79,196.68),(466.479,518.727),(464.84,692.382)]),
   ('south',29.31,[(-1600.,-565.),(-471.138,-565.),(140.093,-565.),(463.31,-565.),(1800.,-565.)]),
   ('northA',15.514,[(-735.,613.793),(-428.345,588.381),(-248.267,570.197),(164.692,527.056),(221.139,520.926),(466.479,510.131),(743.34,506.836)]),
   ('northB',15.16,[(-735.,644.44),(-428.345,615.832),(-237.248,594.701),(214.17,545.401),(466.479,532.579),(743.34,521.12)])]
 routes={k:(spline(p,27.221).simplify(.004),w)for k,w,p in axes0}
 points={k:LineString(p)for k,w,p in axes0}
 xings=[(-471.138,-565.),(463.31,-565.),(-428.345,601.84),(466.38,521.33)]
 trunks=[line.buffer(w/2,cap_style=2,quad_segs=7)for line,w in routes.values()]
 # At the NE and NW crossings the turn lane passes through the median of Chuangxin Road.
 trunks+= [qbox(-428.92,601.,5.31,51.62,34.442),qbox(466.01,520.96,2.627,50.74,32.18)]
 turns=union(trunks).buffer(13.336,quad_segs=19).buffer(-13.336,quad_segs=19)
 # Ties to the external shoulders. The median gap at the north central axis is intentional.
 entries=[box(-461.3,185.109,-446.517,222.967),box(450.631,169.967,465.161,229.879),box(120.211,-558.746,160.625,-547.91),
           band([(-478.52,-286.233),(-448.651,-286.302)],10.24),
           qbox(32.923,551.827,-5.9,27.437,30.21),band([(32.661,556.82),(40.797,686.918)],14.83)]
 city=regular(ease(union([turns]+entries),4.871),.034)
 # Preserve the broad strip between the divided northern carriageways through the corner fillets.
 left=routes['northA'][0].offset_curve(7.758)
 right=routes['northB'][0].offset_curve(-7.582)
 def linecoords(ln):return [p for geom in sh.get_parts(ln) for p in geom.coords]
 strip=sh.make_valid(Polygon(linecoords(left)+linecoords(right)[::-1]))
 island0=union([v for v in split(strip)if v.area>1]).difference(union([box(-456.,570.,-401.,665.),box(440.,492.,493.,555.),box(16.32,521.,52.45,584.)]))
 island0=island0.buffer(-1.61,quad_segs=6).buffer(1.61,quad_segs=6)
 city=regular(city.difference(island0),.01)
 # Cover only up to the measured campus apron, with a small lap below the transition to its higher grade.
 westLand=box(-454.34,185.126,-415.831,222.956)
 joinCap=union([slab.buffer(-.025),westLand,box(121.168,-548.311,159.068,-536.132)])
 film=city.difference(joinCap)
 sidewalkZone=city.buffer(3.523,quad_segs=8).difference(city).difference(union([slab,walk,westLand,
    box(-459.925,-184.19,-451.854,-173.56),box(-457.577,-169.815,-444.172,-161.61),box(-446.918,176.504,-400.,233.13)]))
 # Double centre lines on undivided segments and lane dashes on each side.
 b0=[];w0=[];bands=[];arrows0=[]
 noMark=[box(-464.22,159.116,-448.129,251.263),box(-446.728,153.,-384.92,249.65),
         box(444.4,161.312,481.234,238.515),box(111.9,-566.817,168.924,-541.321),
         box(-481.146,-298.622,-446.429,-276.771),box(7.,517.,52.,580.)]
 for x,y in xings:noMark.append(qbox(x,y,0.,62.38,79.1 if y>0 else 61.139))
 for key,(ln,w) in routes.items():
  if key.startswith('north'):
   offsets=[-3.891,0.,3.891]
  else:
   offsets=[-w*.323,-w*.164,w*.164,w*.323]
   for sgn in [-1,1]:
    q=ln.offset_curve(.252*sgn).buffer(.073,cap_style=2)
    if key=='west':q=q.difference(box(-486.,158.243,-431.,250.103))
    b0.append(q)
  for i in offsets:
   for lane in sh.get_parts(ln.offset_curve(i)):
    for j in range(int(lane.length/10.86)):
     if j*10.86+6.18>lane.length:continue
     p=substring(lane,j*10.86+1.142,j*10.86+5.621)
     w0.append(p.buffer(.072,cap_style=2,quad_segs=2))
 # Stripe boxes in the source image. Positions use the shared junction datum, pitches are estimated.
 zebra=[];returns=[]
 for k,(x,y) in enumerate(xings):
  for sgn in [-1,1]:
   if y>0:
    a=4.761 if x<0 else -.485
    zebra.append((x-sgn*(3.132 if x<0 else 0.),y+sgn*31.308,a,24.024))
    for name in ['northA','northB']:
     l0=routes[name][0]
     x0=x+sgn*23.594;t=l0.project(Point(x0,y))
     u,v=l0.interpolate(t).coords[0]
     zebra.append((u,v,84.061 if x<0 else 87.632,14.752))
   else:
    x0=x-sgn*.207
    zebra.append((x0,y+sgn*22.615,.338,24.271 if x<0 else 22.547))
    zebra.append((x+sgn*22.097,y,90.,28.431))
 # An existing campus study already models the two crossings opposite the east gate.
 for x,y,a,w in zebra:
  n=math.floor(w/.943)
  bands.extend([qbox(x,y,a,.44,4.683,(i-(n-1)/2)*.943) for i in range(n)])
  for sgn in [-1,1]:bands.append(qbox(x,y,a,w*.455,.304,-sgn*w*.252,sgn*3.437))
  returns.append(qbox(x,y,a,w+11.4,6.317))
 returns.extend([box(448.32,162.005,478.67,168.8),box(448.417,229.77,479.113,236.553),
                 box(-464.5,-184.919,-451.77,-160.517),box(-475.47,182.81,-420.,225.378),
                 box(-472.03,-294.441,-440.,-277.65),box(421.511,169.122,479.,230.011),box(114.317,-555.637,165.738,-540.011)])
 exempt=union(returns)
 clip=film.buffer(-.112,quad_segs=5)
 thin=union(bands).intersection(clip)
 keep=clip.difference(union(noMark).buffer(.178)).difference(thin.buffer(.111))
 w0.append(city.buffer(-.364,quad_segs=6).boundary.buffer(.062,quad_segs=4))
 w0=union(w0).intersection(keep)
 b0=union(b0).intersection(keep).difference(w0.buffer(.04))
 # A shallow stone ribbon around the back of the kerb. Drop the edge at every recorded crossing.
 sidewalkZone=sidewalkZone.difference(island0.buffer(-.416))
 kerb=sidewalkZone.intersection(city.buffer(.221,quad_segs=7)).difference(exempt)
 near=box(-692.,-687.,690.,674.)
 rings0=(('island',island0.buffer(-.386)),('asphalt',film),('walk',sidewalkZone),('band',thin),('dashes',w0),('spine',b0),('kerbs',kerb))
 mats={}
 for tag,g in rings0:
  emit('_'+tag,regular(g,.008),1.313 if tag=='walk'else 0)
  mats[tag]=pieces.pop('_'+tag)
 # Offset lamp arms over the street. Limit tree checks to the four streets at the campus.
 # In Blender the street-tree exclusion is made against the emitted faces, including both sidewalks.
 lampEx=union([exempt.buffer(5.932),pavement.buffer(1.918),westLand.buffer(3.687),
               box(-464.,-195.665,-448.,-143.98),box(407.82,163.59,477.91,238.242),box(-473.7,164.441,-397.13,244.962)])
 lamps=[]
 for key,(ln,w)in routes.items():
  for sg in ([-1]if key=='northA'else[1]if key=='northB'else[-1,1]):
   path0=ln.offset_curve((w/2+.884)*sg)
   for i in range(0,int(path0.length)-5,33):
    x,y=path0.interpolate(i+1.7).coords[0]
    if abs(x)>541.631 or abs(y)>642.487 or not sidewalkZone.contains(Point(x,y))or lampEx.contains(Point(x,y)):continue
    x0,y0=ln.interpolate(ln.project(Point(x,y))).coords[0]
    lamps.append([round(x,4),round(y,4),round(atan2(y0-y,x0-x),6)])
 out['outside']=dict(parts=mats,crossings=zebra,lamps=lamps,near=list(near.bounds))
 print('FOUR STREETS',len(lamps),len(zebra),sum(len(v['f'])for v in mats.values()))
outside()
