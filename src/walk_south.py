"""The occupied site south of the glazed library has changed since the 2022 drawing.
Prioritise the built wings, the actual U-shaped corridors, stream, and completed parking courts.
"""
# The canopy in older imagery conceals most of the paths. Retain the checked public traces but
# connect their endpoints to the as-modelled landings, rather than crossing a lawn or the new bridge.
ways7=load('paths7')['ways']
def getwalk(num):return [tuple(a)for a in ways7['11130487'+num]]
extA=getwalk('11');extB=getwalk('12');extC=getwalk('09')
def footSmooth(points,r,width):
 q=spline(points,r).simplify(.135)
 return list(q.coords)
extA=footSmooth(extA,3.682,3.16)
extB=footSmooth(extB,3.682,3.16)
# The old OSM trace cut through the west edge at the wetland narrows. Keep the path above the bank.
extC=[(x-delta,y)for x,y in extC for delta in [float(np.interp(y,[-420.,-414.35,-411.21,-407.62,-404.02,-400.84,-393.09,-387.99],[0.,1.738,4.467,4.99,5.643,5.368,1.984,0.])) if x<42. else 0.]]
extC=footSmooth(extC,3.161,3.02)
# The easterly arc just north of the theatre has a short link to the service yard.
for side,p in enumerate((extA,extB)):
 join(p,3.861 if side==1 else 3.581,'river')
 path('riveredge',p,4.173 if side==1 else 3.89,1.2)
join(extC,3.226,'river',1.6)
path('riveredge',extC,3.507,1.61)
for p,w in [
 ([(106.92,-481.729),(125.381,-480.037),(135.906,-473.259)],2.671),
 ([(93.033,-387.72),(111.501,-389.073),(130.17,-397.677)],2.968),
 ([(74.497,-330.641),(110.9,-315.193),(129.286,-307.546)],2.827),
 ([(59.625,-287.368),(57.751,-296.322),(55.664,-303.527)],3.692),
 ([(10.23,-298.87),(5.348,-306.492)],3.13),
 ([(111.486,-299.759),(119.076,-329.343),(118.529,-374.76)],2.513)
]:join(p,w,'river',2.5)
# Low north bridge and a granite fan at the larger stone bridge. The ribbon ends short of the bridge joint.
join([(13.25,-95.052),(18.021,-95.052)],3.927,'river',drop=False)
join([(44.277,-95.052),(58.788,-94.981),(70.799,-93.232)],3.916,'river',drop=False)
flag('landing',Polygon([(-2.8,-185.561),(4.916,-185.517),(4.916,-174.113),(-1.881,-172.839)]))
flag('landing',Polygon([(58.773,-186.515),(75.71,-187.231),(75.721,-175.173),(58.71,-175.047)]))
# Stone nose and bands below the student centre, cut to the mapped boundary. No third crossing.
bayside=[(9.623,-273.929),(15.614,-270.356),(24.36,-262.206),(30.72,-256.657),(41.253,-265.616),(44.316,-270.016),(45.416,-274.88)]
bayline=list(spline(bayside,3.77).coords)
bayplot=Polygon(bayline+[(44.681,-278.989),(38.213,-280.383),(19.367,-281.12),(11.882,-280.941)])
flag('bay',bayplot)
for dx,wt in [(1.885,.356),(2.747,.171),(5.754,.244),(6.434,.159),(8.461,.278)]:
 path('inlay',[(x,y-dx) for x,y in bayline],wt)
for x,y in [(14.549,-269.896),(17.951,-268.181),(21.066,-265.31),(24.149,-262.396),(27.279,-259.594),(31.614,-257.145),(35.811,-261.733),(39.125,-263.352),(42.283,-267.932)]:
 path('inlay',[(30.734,-283.759),(x,y)],.103)
join([(9.022,-272.332),(15.291,-273.63),(25.489,-274.43),(37.235,-274.268),(46.544,-273.08),(61.894,-272.807)],3.321,'river',2.91)
join([(15.186,-246.799),(13.767,-261.857),(20.263,-271.037)],2.493,'sand',3.13)
path('sand',[(15.496,-246.872),(15.826,-261.723),(21.745,-268.018)],1.312,2.)
out['bay']=bayline
# Student centre and the eastern threshold of living services. Keep the three entrances and the service entrances open.
flag('student',Polygon([(-120.931,-199.439),(-104.127,-202.047),(-103.62,-194.461),(-3.757,-195.083),(3.785,-193.233),(9.441,-191.763),(9.255,-184.442),(1.176,-181.16),(1.312,-170.111),(-9.834,-175.478),(-84.714,-174.001),(-120.926,-166.927)]))
flag('student',box(-120.96,-277.611,-102.208,-195.174))
flag('student',box(-112.091,-282.625,3.098,-276.406))
flag('student',Polygon([(0.195,-193.961),(8.87,-193.35),(8.521,-211.449),(3.346,-223.601),(3.42,-256.336),(3.345,-276.73),(-2.39,-276.73),(-2.208,-200.434),(.189,-199.66)]))
join([(-126.68,-171.86),(-109.646,-174.028),(-60.514,-178.61),(-13.851,-179.426),(5.231,-179.768)],8.469,'student',4.13)
join([(-126.2,-212.689),(-100.714,-212.671)],5.835,'student')
join([(-52.956,-288.637),(-52.967,-275.984)],6.759,'student')
join([(-4.793,-238.567),(13.673,-238.531)],3.474,'river')
join([(-126.39,-149.882),(-100.338,-151.877),(-12.791,-157.991),(7.164,-158.483)],4.191,'sand',4.16)
for x,y,w,d in [(-108.249,-189.738,19.74,4.829),(-80.42,-191.511,20.44,4.466),(-38.941,-192.293,14.007,4.488),(-14.061,-191.856,14.335,4.682)]:
 planter(x,y,w,d,.472,'botanical')
for j in range(3):
 x=-13.99+j*7.109
 planter(x,-184.662,3.644,4.504,.295,'shade')
for yy in (-210.814,-233.218,-255.22):planter(-116.373,yy,3.212,14.219,.589,'dense')
for x in (-85.157,-36.226,-11.657):planter(x,-280.159,16.269,2.092,.633,'hedge')
for j in range(25):
 x=-117.041+4.867*j
 path('inlay',[(x,-195.314),(x,-178.305)],.184)
for y in (-187.746,-186.979,-185.858,-177.141):path('inlay',[(-116.234,y),(.233,y)],.147)
# Teaching hall. The central run of pale pavers and close tree rows line up with the covered northern door.
flag('teaching',box(131.28,-95.711,156.123,-31.431))
flag('teaching',box(74.863,-94.436,181.508,-83.991))
flag('teaching',box(68.619,-171.227,79.236,-83.765))
flag('teaching',box(177.358,-175.671,186.188,-84.081))
flag('teaching',box(68.911,-187.253,185.886,-170.231))
flag('teaching',box(151.183,-93.091,172.675,-78.677))
flag('teaching',box(101.6,-98.691,123.737,-78.729))
flag('teaching',Polygon([(83.014,-92.075),(96.791,-91.567),(99.244,-119.785),(107.143,-119.624),(108.001,-139.013),(86.22,-140.113)]))
join([(143.463,-25.943),(143.493,-95.001)],18.409,'teaching')
join([(57.083,-105.754),(79.136,-105.591)],9.422,'teaching')
join([(57.121,-105.712),(51.203,-105.69)],3.746,'river')
join([(70.376,-95.573),(75.112,-95.778)],4.199,'teaching')
join([(168.176,-80.451),(192.692,-80.413)],4.111,'teaching')
join([(192.593,-126.917),(176.986,-126.97)],5.87,'teaching')
join([(59.385,-181.284),(191.482,-183.553)],12.54,'teaching')
for yy in (-79.531,-64.879,-31.923):
 p=[(65.388,yy),(192.562,yy-.05)]
 avenue('red',p,3.28,'border',.371)
for sx in [-1,1]:
 x=143.497+sx*12.713
 path('border',[(x,-81.014),(x,-31.431)],.45)
 for j in range(7):
  y=-38.079-j*6.693
  if -65.931<y<-63.137:continue
  walktree(x+sx*.435,y,1.631,rand.uniform(4.024,6.058),j%2)
 for r in (12.431,13.729):
  path('inlay',[(143.503+sx*r,-92.263),(143.503+sx*r,-33.2)],.191)
for y in (-181.734,-178.771,-173.233):
 path('inlay',[(67.441,y),(186.249,y-.394)],.327)
for k in range(6):
 x=78.221+k*18.192
 if k!=3:planter(x,-177.403,9.673,3.145,.351,'hedge')
for x0,y0,w0,d0 in [(87.052,-81.442,27.39,2.113),(117.597,-81.352,16.521,2.097),(178.614,-81.699,10.832,2.413)]:
 planter(x0,y0,w0,d0,.31,'hedge')
for k in (-1,1):
 x=143.461+k*16.769
 for y in (-50.331,-71.895):planter(x,y,3.548,12.518,.263,'hedge')
for i in range(5):
 x=74.923+10.953*i
 for y in [-57.804,-44.561]:
  tree_row(x-2.94,y,x+4.39,y,2,5.12,9.356,i%2)
join([(50.734,-158.334),(66.127,-149.312),(78.763,-149.667)],3.769,'river',4.19)
# The loop around life sciences connects the two eastern lawns to the east gate.
for x in [161.883,188.287,262.689,311.387]:
 if x<198:join([(x,-25.938),(x,32.224),(x,48.972)],3.278,'brick')
 else:join([(x,25.939),(x,47.43)],4.162,'stone')
join([(198.882,11.458),(199.12,31.969),(200.612,49.013)],7.539,'stone')
join([(343.81,39.37),(274.777,39.37),(217.273,39.498)],3.673,'stone')
# All open residential centre slots continue to a walk; use the built ground outline rather than a roof trace.
for no,x,y,w,d,*_ in load('footprints')['dorms']:
 bottom=y-d/2;top=y+d/2;west=x-w/2;east=x+w/2
 for sx in [-1,1]:
  join([(x+sx*(w/2+1.519),bottom-1.736),(x+sx*(w/2+1.519),top+1.843)],2.991,'brick',drop=False)
  p=[(west-2.887,y+sx*(d*.5+1.824)),(east+2.889,y+sx*(d*.5+1.824))]
  path('brick',p,3.668)
 if no in (1,2,3):
  ylo=-286.92 if no<3 else -167.058;yhi=-167.266 if no==2 else -170.292 if no==1 else -56.122
  edgeL=-296.442 if no==1 else -440.141
  edgeR=-126.28 if no==1 else -296.442
 else:
  ylo=[-288.77,-184.468,-398.611][no-4];yhi=[-184.484,-25.971,-289.161][no-4]
  edgeL=[188.309,191.522,152.02][no-4];edgeR=342.241
  if no==6:west=188.172
 for gateY,roadY in [(bottom,ylo),(top,yhi)]:
  if no<=3 and -173<roadY<-163:
   rampCuts.append(qbox(x,roadY,0,8.452,8.643))
   join([(x,roadY),(x,gateY)],7.77,'dorm',drop=True)
   continue
  join([(x,gateY+copysign(.391,gateY-roadY)),(x,roadY)],9.326 if no!=6 else 12.871,'dorm')
  if abs(gateY-roadY)>12.7:
   for sign in (-1,1):
    path('border',[(x+sign*4.1,gateY),(x+sign*4.1,roadY)],.166)
 for s0,x0,x1 in [(-1,west,edgeL),(1,east,edgeR)]:
  if no==4 and s0<0:x1=184.819
  if no==6 and s0<0:x0=188.13
  join([(x0,y),(x1,y)],3.824,'dorm',drop=True)
# Four and five share one red east-west walk, continuing the axis of the bridge past the teaching hall.
avenue('grey',[(191.47,-184.63),(279.361,-184.574),(343.12,-185.033)],3.495,'red',2.075,1.296)
join([(191.22,-184.63),(343.15,-185.036)],6.32,'dorm')
join([(261.436,-398.544),(261.429,-409.621)],16.1,'dorm')
join([(174.021,-402.791),(174.11,-407.75),(231.623,-407.771)],3.402,'brick',2.394)
join([(343.219,-397.65),(343.72,-406.01),(348.313,-409.544)],6.512,'mill',3.121)
for y in (-430.155,-477.542,-522.28):
 join([(337.539,y),(348.751,y)],3.612,'dorm',drop=False)
# Link all four passages in the dining block, its north walk and the tracks. No raised kerb in front of a threshold.
for y in (-94.019,-115.683,-137.151):
 join([(-137.147,y),(-126.14,y)],3.011,'dorm')
for x in (-259.611,-178.506):
 join([(x,-63.25),(x,-56.05)],5.712,'dorm')
for x in (-175.294,-155.428,-218.62,-286.183):
 join([(x,-158.12),(x,-171.51)],2.166,'brick')
for y in (-83.631,-115.73,-152.562):join([(-298.51,y),(-290.31,y)],3.991,'dorm')
for x in (-310.771,-365.221):join([(x,-56.199),(x,-50.9)],3.521,'dorm')
join([(-416.121,-56.199),(-417.331,-40.737)],3.51,'dorm')
# On the aerial photograph the reddish walkway follows the curved western return in front of
# the south parking area. The spline for the original road axis cuts the corner. Follow the
# actual asphalt boundary instead. Continue the grey strip round the inside of the bend.
bendWest=Polygon([(111.391,-286.27),(122.521,-289.328),(154.223,-265.31),(179.82,-244.242),
                  (171.609,-235.626),(143.812,-249.737),(111.66,-269.018)])
bendEast=Polygon([(158.481,-283.069),(171.313,-252.427),(180.713,-240.854),(206.11,-266.39),
                  (189.472,-281.143),(178.062,-287.06),(166.288,-286.674)])
# Leave a narrow grey edge course alongside the road. Painted limits and kerb cuts stay unchanged.
bendStone=slab.buffer(3.186,quad_segs=12)
flag('sidebrick',bendStone.intersection(bendWest).difference(slab.buffer(.53,quad_segs=6)))
flag('side',slab.buffer(2.679,quad_segs=12).intersection(bendEast))
# Bring the dropped corner up to the red path that turns towards the eastern service yard.
flag('side',Polygon([(347.18,-144.376),(348.921,-144.376),(349.615,-148.925),(346.032,-150.073)]))
# Every marked pedestrian crossing has a contiguous apron across both dropped kerbs.
for x,y,a,w in cross:
 wideflare=abs(x-155.91)<.11 or (abs(x+276)<.11 and abs(y-384.5)<.23)
 q=qbox(x,y,a,5.216,w+(17.34 if wideflare else 6.392))
 if wideflare:rampCuts.append(q.buffer(.32))
 flag('access',q);accesses.append(q)
run('walk_tiles')
