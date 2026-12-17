"""Library landscape. Use the executed paths, not the original two placeholder rectangles.
The library floor plate, southern plaza and its tile joints are separate collections.
"""
def library_axis():
 # Tangent along the sides of the lawn, broadening into the light stone flare by the street.
 xx=33.98
 west=[(-18.611,81.677),(-18.819,66.023),(-19.385,55.441),(-17.321,39.998),(-13.399,28.572),(-7.414,18.224),
       (1.016,7.44),(7.737,-3.211),(11.386,-11.384),(11.782,-20.865)]
 east=[(2*xx-x,y)for x,y in west]
 for ii,pts in enumerate((west,east)):
  left=1-2*ii
  axis=spline(pts,8.392)
  flag('axis',axis.buffer(4.171,cap_style=2,join_style=1))
  for off,width in [(3.929,.194),(-3.774,.257),(-3.106,.118)]:
   flag('edge',axis.offset_curve(off*left).buffer(width*.5,cap_style=2))
  # Continue the east and west crosspaths flush to the previous stone joints at the plaza itself.
  p=[(-36.111,92.716),(-31.512,92.784),(-24.31,93.24),(-8.711,93.086)]
  path('stone',[(xx+(x-xx)*left,y)for x,y in p],4.241)
  path('stone',[(xx+(x-xx)*left,y)for x,y in [(-20.111,8.891),(-7.759,8.916),(-.166,9.173)]],3.752)
  path('axis',[(xx+(x-xx)*left,y)for x,y in [(-16.981,80.672),(-12.317,79.218),(-6.124,78.779)]],7.216,4.84)
  join([(xx+(x-xx)*left,y)for x,y in [(-25.012,-26.113),(-25.028,-12.393),(-18.031,7.03),(-12.105,12.884)]],3.86,'stone',6.491)
 # The tapered southern grass tip blends into a wider stone walk. No flagpole or plinth.
 shoulder=[(7.717,-3.088),(12.654,-5.635),(20.043,-7.977),(28.371,-10.738),(33.967,-11.197),
           (39.867,-10.838),(46.934,-8.609),(56.542,-3.177),(61.572,2.98)]
 path('edge',shoulder,.48,4.677)
 apron=Polygon(list(spline(shoulder,4.677).coords)+[(65.038,2.412),(62.164,-22.281),(5.934,-22.288),(6.614,-5.183)])
 flag('axis',apron)
 rampCuts.append(box(6.229,-25.762,62.817,-18.218))
 flag('axis',box(8.836,-21.721,59.41,-12.891))
 for x in [12.688,20.218,27.773,35.446,43.119,50.812,57.631]:
  line=LineString([(x,-20.631),(x,2.)])
  flag('edge',line.buffer(.0572,cap_style=2).intersection(apron))
 for y in [-18.469,-17.826]:path('edge',[(7.54,y),(60.346,y)],.153)
 # An arc south of the carriageway, visible where the two riverside paths divide.
 q1=[(10.631,-32.198),(18.362,-37.234),(26.054,-40.156),(33.38,-41.145),(41.324,-40.263),(49.37,-37.625),(56.194,-32.467)]
 q2=[(56.13,-32.043),(51.961,-40.109),(45.569,-45.9),(37.946,-48.163),(30.172,-48.995),(21.794,-46.416),(15.069,-41.7),(10.461,-34.186)]
 a=list(spline(q1,5.11).coords);b=list(spline(q2,5.411).coords)
 flag('shelf',sh.make_valid(Polygon(a+b)))
 path('shelf',[(8.082,-37.72),(10.502,-34.086),(14.217,-37.122)],4.973,2.73)
 path('shelf',[(60.46,-37.793),(55.736,-34.063),(51.891,-37.673)],4.418,2.651)
 out['library_curve']=[a,b]
 for p in [(-4.997,57.037),(-.24,62.03),(6.473,59.011),(8.488,52.145),(10.376,51.247),(61.253,62.948),(65.074,64.009),(56.39,58.98),(67.959,55.837),(61.038,52.087),(62.319,49.894),(57.838,43.797),(5.051,39.016),(32.93,5.641),(38.239,13.256)]:
  groves.append([*p,rand.uniform(5.721,9.341),0])
 # The avenue along the north side of the crescent, and tree groups at its two raised shoulders.
 tree_row(-19.573,353.339,89.157,353.362,21,4.443,6.792)
 for sp in [-1,1]:
  tree_row(33.97+sp*59.718,365.121,33.97+sp*71.818,384.661,4,6.765,10.18,1)
  for i in range(4):
   for l in range(3):
    groves.append([33.97+sp*(43.113+l*5.644+i*3.118),417.628-i*5.316-l*2.516,rand.uniform(6.141,9.618),i%2])
library_axis()
