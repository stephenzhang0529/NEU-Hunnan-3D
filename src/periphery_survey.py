"""Peripheral planting, grass parcels and desire lines. Kept separate from the paved network.
The southwest parcel, still open in aerial.jpg, is NOT a hard-surfaced courtyard or a future building.
"""
def fringes():
 rng=random.Random(24437)
 def noiseedge(pts,r=1.,steps=2.07):
  # Use asymmetric sideways variation in the verge, tapering to zero at each surveyed corner.
  rows=[]
  for p,q in zip(pts,pts[1:]+pts[:1]):
   dx,dy=q[0]-p[0],q[1]-p[1]
   n=ceil(hypot(dx,dy)/steps)
   for j in range(n):
    t=j/n
    d=(.55*sin(j*.656)+rng.uniform(-.43,.43))*min(1.,j/3,(n-j)/3)*r/max(.01,hypot(dx,dy))
    rows.append([p[0]+dx*t+dy*d,p[1]+dy*t-dx*d])
  return regular(Polygon(rows),.04)
 def rim(points,r=1.22):
  return noiseedge(points,r)
 def path0(pts,w,rad):
  return band(pts,w,rad,1)
 fallow=rim([(-378.1,-306.43),(-311.47,-304.372),(-218.52,-305.9),(-108.2,-306.71),(-112.31,-350.4),(-108.34,-373.62),(-112.43,-398.71),(-109.64,-483.22),(-120.0,-502.76),(-216.07,-501.0),(-302.23,-503.5),(-342.758,-501.65),(-352.34,-499.22),(-354.84,-405.15),(-358.191,-356.182),(-362.12,-322.51),(-379.72,-322.06)],2.14)
 e=rim([(-233.14,-324.3),(-224.32,-316.36),(-121.13,-318.72),(-113.16,-331.42),(-114.21,-357.36),(-108.3,-386.44),(-114.3,-413.98),(-107.53,-493.21),(-149.85,-506.82),(-206.0,-504.02),(-218.63,-455.99),(-201.86,-423.7),(-204.77,-396.2),(-229.18,-367.14)],3.61)
 b=rim([(-372.62,-425.51),(-296.62,-421.42),(-238.6,-421.93),(-214.01,-420.6),(-181.31,-417.34),(-176.07,-479.54),(-202.,-506.18),(-373.34,-509.86)],.993)
 fieldLines=[
 ([(-350.76,-414.8),(-306.13,-417.32),(-248.31,-416.05),(-198.51,-410.57),(-112.72,-411.32),(-106.84,-396.6),(-116.09,-365.41),(-114.34,-335.62),(-108.2,-300.001)],3.7,13.1),
 ([(-229.28,-383.2),(-237.44,-354.89),(-232.07,-321.83),(-225.82,-314.8),(-180.1,-314.12),(-111.11,-318.37)],2.372,9.9),
 ([(-241.21,-417.817),(-231.32,-386.5),(-215.77,-360.31),(-211.578,-346.462)],1.98,7.2)]
 # A pale diagonal from the southern auxiliary roof at the east gate, two fainter shortcuts
 # below it and curved trails on the north grass. Stop at the perimeter of each yard.
 northG=rim([(354.912,345.121),(379.32,347.4),(422.64,342.53),(425.211,249.15),(406.811,241.163),(361.24,239.61),(354.735,253.5)],2.35)
 eastG=rim([(354.559,163.052),(402.31,158.122),(419.11,144.438),(424.22,21.193),(422.512,-61.836),(378.54,-67.75),(358.28,-49.677),(357.35,17.997)],2.132)
 eastLines=[
 ([(348.513,189.486),(364.627,174.33),(390.03,152.507),(407.33,142.221)],2.99,6.23),
 ([(347.717,12.144),(367.01,6.311),(389.171,9.557),(408.741,4.591),(419.314,-4.691)],1.47,8.449),
 ([(347.61,-21.521),(362.773,-22.725),(377.08,-19.153),(394.883,-21.449)],1.161,12.269),
 ([(353.29,233.083),(351.589,258.224),(376.429,268.248),(397.223,287.228),(398.182,298.422),(389.353,306.17),(379.957,305.622),(367.889,278.522),(350.514,266.264)],1.97,6.981),
 ([(354.325,266.25),(365.78,293.397),(381.688,312.898),(390.361,319.18),(392.471,330.491),(384.4,343.591)],1.627,6.22),
 ([(330.7,428.7),(313.51,419.911),(298.474,416.07),(291.771,437.396),(273.421,457.498),(257.297,451.317),(246.13,436.136),(231.6,433.689),(217.971,418.122)],2.32,8.77)]
 sideAvoid=union([pavement.buffer(.078),immobile,groundLimits,oldBeds,pad,water.buffer(3.36),additions,box(396.166,162.151,424.164,183.37)])
 dust=union([path0(*q) for q in fieldLines+eastLines]).difference(sideAvoid)
 patches={'ridge':fallow.intersection(b),'loam':fallow.intersection(e).difference(b),'dry':fallow.difference(union([b,e])),
          'east':union([eastG,northG]),'earth':dust}
 fresh={}
 for k,g in patches.items():
  parcel=regular(g.difference(sideAvoid),.044) if k=='earth' else regular(g.difference(union([sideAvoid,dust])),.055)
  emit('_'+k,parcel)
  if '_'+k in out['meshes']:fresh[k]=out['meshes'].pop('_'+k)
 # Distinct lines of trees rather than a uniform scatter over the edge of the field.
 marginTrees=[]
 woodmask=union([reserve,dust.buffer(1.521),fallow.buffer(.817),box(359.77,-528.441,429.129,-393.626),box(-430.348,422.577,-348.763,431.681)])
 sh.prepare(woodmask)
 def put(x,y,h,ever=.03):
  if contains(woodmask,x,y)or not clear(x,y,4.26,h):return
  k=2 if rng.random()<ever else int(rng.random()>.392)
  marginTrees.append([round(x,4),round(y,4),round(h,4),k]);occupy(x,y,4.67,h)
 def nursery(x0,y0,x1,y1,gap,wiggle,hi,low=4.34,ever=.03):
  count=round(dist((x0,y0),(x1,y1))/gap)
  for i in range(count):
   t=(i+.5)/count
   put(x0+(x1-x0)*t+rng.uniform(-wiggle,wiggle),y0+(y1-y0)*t+rng.uniform(-wiggle,wiggle),rng.uniform(low,hi),ever)
 for j in range(13):
  nursery(-431.61+j*5.943,-313.514,-429.11+j*6.04,-509.789,5.854,1.47,10.83,5.942,.13)
 for j in range(10):
  nursery(-102.531+j*5.863,-309.647,-106.75+j*5.599,-506.193,6.75,1.817,11.27,4.131,.055)
 for j in range(5):
  nursery(-433.45,-509.47-j*5.64,112.911,-506.729-j*6.342,6.171,1.756,10.181,5.41,.121)
 nursery(-420.33,-299.585,-17.73,-298.986,5.991,.698,7.866,4.926)
 for j in range(2):
  nursery(-399.44,-305.473-j*4.727,-111.98,-301.227-j*4.613,7.39,1.614,7.241,3.738)
 # Western windbreak, set back from crossings, gates and the outdoor fence.
 for j in range(3):
  nursery(-434.29+j*4.6,234.679,-418.487+j*4.793,388.336,6.084,1.116,10.7)
  nursery(-437.074+j*5.029,-42.631,-420.54+j*5.691,172.376,6.801,1.48,10.84,5.728)
  nursery(-410.312+j*4.99,398.913,-371.413+j*4.291,471.441,6.034,1.145,10.93,5.396)
  nursery(-366.155+j*3.14,477.153,-296.662+j*4.178,531.163,6.703,1.254,11.107,5.193)
  nursery(-365.41+j*4.921,446.312,-306.649+j*3.63,513.402,5.84,1.589,8.794,4.803)
 for j in range(2):
  nursery(-301.195,-143.147,-298.134,-76.325,8.031,1.37,7.811)
  nursery(-421.36,-156.94+j*5.087,-297.778,-155.135+j*5.385,6.482,.881,8.12)
 # East street screen thins near the gates. Keep the long plot deliberately open.
 for j in range(3):
  for ya,yb in [(-528.859,-40.13),(-38.95,161.242),(241.183,364.292),(366.775,472.018)]:
   nursery(426.085+j*6.52,ya,428.681+j*6.31,yb,6.036,1.608,10.745,5.726,.107)
 for ya,yb in [(-500.,-328.838),(-308.995,-213.184),(-182.8,-40.609),(-11.93,143.769),(249.312,339.374)]:
  nursery(355.1,ya,355.416,yb,7.9,.86,7.21,3.96)
 for i in range(48):
  x=rng.uniform(360.5,421.696);y=rng.uniform(245.91,336.46)
  if (x-379.)**2+(y-292.)**2>380:put(x,y,rng.uniform(2.961,6.252))
 out['margins']=dict(meshes=fresh,trees=marginTrees)
 print('PERIMETER',len(marginTrees),{k:v['area']for k,v in fresh.items()})
fringes()
