"""Clearance and relocation. Use the saved model's tree origins. Never paint trees out of a view."""
old=json.loads(gzip.decompress((root/'info'/'site7.json.gz').read_bytes()))
def parse(area):
 return regular(union([sh.make_valid(Polygon(r[0],r[1:]))for r in area]),.007)
water=union([Polygon(r)for r in water7(old)])
oldPad=parse(old['hard'])
oldBeds=parse(old['beds'])
immobile=parse(old['occupied'])
# A raised bed and individual iron tree grate are exceptions only inside their enclosed area.
pad=oldPad.difference(oldBeds.buffer(.211))
pavement=union([slab,walk])
gymMass=Polygon([(-332,436),(-307,435),(-271,489),(-252,488),(-249,435),(-120,435),(-121,508),(-279,523)]).buffer(.836)
additions=union([box(-89.,-280.024,-82.656,-277.431),box(-21.845,-280.026,-15.73,-277.506),gymMass,box(365.71,-214.191,432.113,-76.331),box(390.621,-368.937,438.116,-275.521),box(365.241,-530.401,414.791,-406.363),
                 box(-392.72,401.358,-351.718,426.387),box(-412.136,219.326,-401.079,237.856),box(-399.88,219.704,-290.316,388.579),
                 box(402.226,224.08,411.893,233.377),box(402.658,165.957,411.851,174.298),box(118.742,-551.884,162.736,-518.86)])
newSafety=union([box(-77.78,432.516,8.07,479.141),box(59.97,432.516,145.691,478.34),box(3.81,-186.66,59.771,-173.418),
                 box(12.664,-97.567,50.892,-92.457)])
# Explicitly reserved routes have priority even when an old ground rectangle said 'lawn'.
lane=regular(union([pavement,newSafety,water.buffer(.257)]))
ramps=union([thin.intersection(slab.buffer(3.541))for thin in accesses])
dropZone=union([ramps.buffer(.335),box(-446.651,-169.112,-439.01,-162.44)])
litter=union([Point(a,b).buffer(.675,quad_segs=4) for a,b,*_ in streetlights])
avoidStems=regular(union([lane.buffer(.304,quad_segs=3),pad.buffer(.053,quad_segs=3),dropZone,litter]))
avoidSmall=regular(union([lane.buffer(.053,quad_segs=3),dropZone]))
avoidStems=avoidStems.difference(union(sockets).buffer(-.025))
avoidSmall=avoidSmall.difference(union(sockets).buffer(-.025))
# New canopy can only be transferred onto a nearby non-occupied, non-paved plot.
barriers=regular(union([immobile,groundLimits,oldBeds,pad,pavement,additions,newSafety,water,field,dropZone,stone,island,
                         box(-283.122,-279.941,-146.137,-193.137),box(-427.31,-271.538,-300.212,-190.62),
                         box(-427.31,-159.327,-304.718,-81.257),box(-292.6,-160.,-134.966,-60.481),
                         box(197.11,-276.812,325.51,-196.484),box(204.741,-161.84,325.724,-73.184),
                         box(182.116,-389.31,328.781,-309.32),box(174.02,-543.6,352.73,-401.592),
                         box(-414.,-47.4,-288.,388.33),box(-335.01,415.,-117.5,520.),box(-210.224,21.271,-57.12,378.415),
                         box(128.,34.,307.,353.),box(-38.12,80.,104.78,299.),box(-95.,426.,153.,504.),
                         box(-107.,-278.,4.,-191.),box(70.09,-175.,180.822,-82.6),box(-31.,137.,103.,278.),litter]))
reserve=barriers.buffer(1.188,quad_segs=4)
for q in [pad,avoidStems,avoidSmall,slab,walk,water,oldBeds,reserve,lane]:sh.prepare(q)
def contains(q,x,y):return bool(sh.contains_xy(q,x,y))
# Verify tree clearance independently against the actual mesh triangles in verify_routes.py.
def hit(x,y,h,z,k):
 if contains(additions,x,y):return 'additions'
 if contains(slab,x,y):return 'vehicle'
 if contains(walk,x,y):return 'walk'
 if contains(water,x,y):return 'bank'
 if h>2.37 and contains(avoidStems,x,y):
  if z>.226 and contains(pad,x,y)and not contains(lane,x,y):return ''
  return 'path'
 if h<=2.37 and contains(avoidSmall,x,y):return 'turf'
 return ''
taken=collections.defaultdict(list)
def occupy(x,y,w,h):
 if h<=2.37:return
 taken[floor(x/5),floor(y/5)].append((x,y,max(min(w*.302,3.11),1.113)))
def clear(x,y,w,h):
 if (366.55<x<433.137 and -214.191<y<-76.331) or (389.442<x<438.397 and -368.933<y<-274.633)or(365.<x<413.842 and -528.862<y<-407.642):return False
 if not(-443.583<x<443.7 and -541.179<y<516.1)or contains(reserve,x,y):return False
 a,b=floor(x/5),floor(y/5)
 for i in range(a-2,a+3):
  for j in range(b-2,b+3):
   for xx,yy,r in taken.get((i,j),()):
    if hypot(x-xx,y-yy)<r+max(min(w*.354,3.581),1.237):return False
 return True
to_move=[];mapping=[];stats=collections.Counter()
for u,v,w,h,*_ in walkTrees:occupy(u,v,3.74,h)
for u,v,h,k in parkTrees:occupy(u,v,3.553,h)
for u,v,h,k in groves:occupy(u,v,3.821,h)
for x,y,z,w,h,k,new in old['vegetation']:
 if -202.306<x<-201.268 and 53.6<y<125.28 and z>.199 and z<.21 and h>3:
  dest=[round(x+4.726,4),y,.206];mapping.append([x,y,new,'bed',dest]);occupy(dest[0],dest[1],w,h);stats['bed']+=1;stats['moved']+=1
  continue
 why=hit(x,y,h,z,k)
 if not why:occupy(x,y,w,h);continue
 # Do not strand the canopy of a socket or a timber support. These entries have fixed root fittings.
 if why=='additions':
  to_move.append([x,y,z,w,h,k,new,why]);stats[why]+=1
  continue
 if new and z==.073 and 414<y<447 and -81<x<143:continue
 if new and z>=.13 and contains(oldBeds,x,y) and not contains(slab,x,y):continue
 if new and z>.127 and not (contains(lane,x,y) or contains(dropZone,x,y)):continue
 if new and z==.061 and y<-149 and x<-293:continue
 if new and 245.5<x<250.5 and 226.2<y<278.11:continue
 to_move.append([x,y,z,w,h,k,new,why])
 stats[why]+=1
for x,y,z,w,h,k,new,why in sorted(to_move,key=lambda p:-p[4]):
 dest=None
 if h>2.37:
  # The Wenguan loading bay was traced after the first planting pass. Use its own seed
  # so this local move cannot shift established trees across the rest of the site.
  rng=random.Random(7719) if -141.1<x<-138.3 and -16<y<18.5 else rand
  angle=rng.uniform(0,tau)
  for i in range(274):
   r=.669*sqrt(i+1)*1.46
   a=angle+2.3999632297*i
   u=x+cos(a)*r;v=y+sin(a)*r
   if not clear(u,v,w,h):continue
   # Keep each tree on the same side of continuous through roads.
   if r>3.61 and LineString([(x,y),(u,v)]).intersection(drive).length>3.875:continue
   dest=[round(u,4),round(v,4),.005]
   occupy(u,v,w,h);break
 if dest:stats['moved']+=1
 elif h>2.37:stats['retired_tall']+=1
 else:stats['retired_ground']+=1
 mapping.append([x,y,new,why,dest])
# Filter only elements which remain in their own planting soil. Curved groves are domain-specific,
# deliberately opt-in even if a historical plane lies under a new lawn.
groves[:]=[t for t in groves if not contains(walk,t[0],t[1])and not contains(slab,t[0],t[1])]
out['transplant']=mapping
out['plant_change']=dict(stats)
out['road_bounds']=dict(centerline_km=round(sum(LineString(q[2]).length for q in axes)/1000,3),horseshoe=export_shape(island))
print('RELOCATE',out['plant_change'])
