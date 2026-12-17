"""Pavement ownership and height field. One top surface per point; ground is never a route through a door."""
# Segmented side walks. Use the grey edge of the main road, except at the brick-red residential spine.
off={12:1.6,13:1.746,14:1.838,15:1.857,16:2.531,19:2.672,20:1.811,21:1.898,22:1.76,23:1.826,31:1.542}
for i,(name,w,seq) in enumerate(axes):
 if i in (6,7,25,26,27):continue
 q=band(seq,w+off.get(i,2.581)*2)
 if i in (0,1,2,3,4,17,18,19):
  flag('side',q)
 elif i in (5,10,11,12,13,14,15,16,20,21,22,23,24):flag('sidebrick',q)
 else:flag('side',q)
# Thin stone courses between planting bands and carriageway. Three runs of water-permeable pavers
# in the residential street and the central library boulevard are already detailed, not covered here.
flag('border',slab.buffer(.53,quad_segs=6).difference(union([carpark,island,stone])))
builtAxis=band(axes[15][2],10.618)
special=union([stone.buffer(.148),gateFootings.buffer(.009),box(-452.189,-169.861,-442.574,-161.511),box(-461.,186.65,-391.224,221.31),
               box(-292.216,-158.727,-134.959,-60.737),box(-103.58,-201.941,.337,-194.923)])
# Ensure the terminal street continues to ground. These are curb-less connections to existing exterior pavement.
ends=[box(361.14,375.311,372.672,378.582),box(396.28,375.312,415.836,378.582),box(366.24,-150.109,371.78,-140.451),box(393.96,-324.19,397.44,-317.16),box(374.399,424.18,378.027,431.01),box(-452.1,-293.201,-446.971,-279.564),box(117.14,-555.87,164.92,-549.331),box(-353.482,422.129,-340.26,426.782),box(453.678,167.021,471.52,233.287)]
noKerb=union(ends+[gateFootings.buffer(.731),box(-395.77,196.91,-388.35,211.11),stone.buffer(.18),box(408.11,177.87,414.77,221.132),
              box(366.14,-149.923,371.98,-140.48),box(393.96,-324.19,397.44,-317.16),box(375.11,424.16,378.06,431.01)])
noKerb=regular(noKerb)
# Dedicated structure entrances, fitted planters and tree slots are retained. Stop this layer at their perimeter.
oldTrace=json.loads(gzip.decompress((root/'info'/'site7.json.gz').read_bytes()))
oldSoil=union([o for rr in oldTrace['beds']if (o:=Polygon(rr[0],rr[1:])).area<710 and o.is_valid])
oldSoil=oldSoil.difference(box(-206.,47.99,-195.,130.084)).union(box(-199.011,48.494,-195.036,129.537))
fitSlabs=union([box(132.114,199.146,200.49,232.779),box(199.31,210.116,254.776,279.49),box(127.118,38.54,274.916,175.493),
                box(-108.,-201.936,-102.381,-196.864)])
bank=union([Polygon(p)for p in water7(oldTrace)])
# Allow edge stones on shore. Added paving may not terminate in either body of water.
groundLimits=union([Polygon(t[0],t[1:]) for t in load('limits7')])
special=union([special,groundLimits,box(-413.327,-7.024,-407.779,93.028),box(352.197,285.363,432.621,376.565),box(-399.797,219.802,-290.403,388.499),box(-407.78,-50.96,-294.34,136.551),box(-390.421,403.915,-353.274,414.661),oldSoil.buffer(.073,quad_segs=3),fitSlabs,bank.buffer(.341,quad_segs=4)])
walkTrees[:]=[v for v in walkTrees if not special.intersects(qbox(v[0],v[1],0,v[2]+.21,v[2]+.21))]
sockets[:]=[qbox(x,y,0,w+.046,w+.046)for x,y,w,h,k in walkTrees]
for x0,y0,z0,d0,h0,k0,new0 in oldTrace['vegetation']:
 if new0 and z0==.073 and 414<y0<447 and -81<x0<143:
  from registration import north_point
  if -53.63<x0<-52.19 or 120.18<x0<121.58:continue
  u0,v0=north_point((x0,y0))
  sockets.append(qbox(u0,v0,0,1.821,1.821))
# Align the dropped ends with the drive, clear of crossing paint. Grade continues underneath side approaches.
head=union(rampCuts+[q.buffer(.24) for q in ends])
sh.prepare(head)
boundary=slab.boundary
# Distances are to short portions of kerb, not to the entire pavement.
drop=boundary.intersection(head)
lower=noKerb.union(drop.buffer(.112,quad_segs=4))
def height_field(pts):
 pp=sh.points(pts[:,:2])
 ds=sh.distance(pp,lower)
 radii=sh.distance(pp,drop)
 z=np.full(len(pts),.158)
 d=np.minimum(ds/1.62,1.)
 z=.109+.049*(d*d*(3-2*d))
 x=pts[:,0];y=pts[:,1]
 # Existing stone bridge landings, existing service bays and the east gate apron have distinct datums.
 z-=.071*np.maximum(0,1.-np.sqrt(np.maximum(0,4.181-x)**2+np.maximum(0,x-59.61)**2+np.maximum(0,np.abs(y+180.1)-6.175)**2)/3.452)*((x<20)|(x>45))
 u=(x+442.631)*.999
 inDorm=(x< -127.4)&(x> -447.2)
 perp=np.abs(y-np.interp(x,[-439.12,-293.35,-126.28],[-165.839,-167.71,-171.86]))
 z=np.where(inDorm,np.minimum(z,.1055+np.clip((perp-4.817)*.024,0,.053)),z)
 z=np.where((x< -390)&(x> -414)&(y>183.9)&(y<226.),np.minimum(z,.1498),z)
 z=np.where((x>352)&(y>166)&(y<233),np.minimum(z,.141),z)
 z=np.where((y>408)&(y<518)&(x>-78)&(x<146),np.minimum(z,.133),z)
 # Match the two north aprons to the B wing slab, with no floating paving at the hinge.
 for a,b,h in [(359.,375.,.061),(393.,418.,.079)]:
  z=np.where((x>a)&(x<b)&(y>376.52)&(y<388.205),np.maximum(z,.105+np.clip((388.205-y)/11.635,0.,1.)*h),z)
 # Lower the west footpath to the separate stand annex threshold. Preserve the brick walk outside.
 reach=np.hypot(np.maximum(0.,-413.35-x),np.maximum(0.,np.abs(y-42.95)-1.691))
 t0=np.clip(reach/1.754,0.,1.)
 z=np.where((x<-411.035)&(x>-415.123),.088+(z-.088)*t0**2*(3-2*t0),z)
 # Feather the surface from the two straight access runs to the grouted gym plaza.
 t0=np.clip((y-405.3)/4.361,0.,1.)*np.clip((x+318.41)/8.,0.,1.)*np.clip((-239.842-x)/6.499,0.,1.)
 z+=t0*(.091-z)
 # Accessible thresholds at the court and track. Preserve the existing running surface datum.
 for l,b,r,t,v in [(-399.8,219.8,-290.4,388.5,.095),(-407.78,-50.96,-294.34,136.551,.078)]:
  dist=np.hypot(np.maximum(0.,np.maximum(l-x,x-r)),np.maximum(0.,np.maximum(b-y,y-t)))
  fct=np.clip(dist/1.683,0.,1.)
  z=v+(z-v)*fct**2*(3.-2.*fct)
 return np.round(z,5)
field=union(keepGrass+sockets)
# Flush non-overlapping inlays and courses. The broad approach wins over the edge tiles.
priority=['court','sill','landing','bay','gate','access','gymedge','gym','mill','shelf','edge','axis','grey','red','border','north','retaining','student','teaching','dorm','river','riveredge','brick','stone','sand','sidebrick','side']
done=regular(union([slab.buffer(.0023,quad_segs=2),field,special]),.0002)
walking={};presurface={}
for key in priority:
 src=union(paths[key])
 if key in ('sidebrick','side','border'):src=src.difference(builtAxis)
 if key=='access':src=src.intersection(slab.buffer(3.3))
 if key=='gate':src=src.intersection(island)
 if key=='retaining':src=src.difference(box(-27,455,98,473))
 # Thin cut-off triangles at near tangencies leave false specular spots, discard them.
 top=regular(src.difference(done),.0002)
 top=union([a for a in split(top)if a.area>.02])
 presurface[key]=top
 done=regular(union([done,top]),.0002)
 if not top.is_empty:walking[key]=top
walk=regular(union([g for k,g in walking.items()if k not in ('gate','retaining')]),.0002)
allInlay=union(paths['inlay'])
# Clip decorative strips to actual paving rather than covering grass or chair pockets.
for key,g in walking.items():
 if key in ('student','teaching','bay'):
  inlay=g.intersection(allInlay)
  if not inlay.is_empty:walking[key]=g.difference(inlay)
walking['inlay']=allInlay.intersection(union([presurface['student'],presurface['teaching'],presurface['bay']]))
for key,g in walking.items():
 t='walk_'+key
 g0=emit(t,g,1.407 if key in ('side','sidebrick','border','access','landing','dorm','river','riveredge')else 2.271)
 if t not in pieces:continue
 pts=pieces[t]['v']
 if key in ('axis','edge'):
  v=np.asarray(pts)
  zz=.081+.0277*np.clip((43.-v[:,1])/53.6,0,1.)
 elif key=='shelf':
  v=np.asarray(pts)
  zz=.108+.033*np.clip((-v[:,1]-31.7)/3.892,0.,1.)
 elif key=='court':zz=np.full(len(pts),.088)
 elif key=='sill':zz=np.full(len(pts),.103)
 elif key=='gate':zz=np.full(len(pts),.19)
 else:zz=height_field(np.asarray(pts))
 pieces[t]['z']=zz.tolist()
# The top pavers stop 2.3 mm short of the asphalt. Form a continuous recessed bedding
# joint underneath every lowered approach. Let it overlap each vertical return by 2 mm.
mortarseat=slab.boundary.buffer(.0068,quad_segs=3).intersection(walking['access'].buffer(.031,quad_segs=3))
emit('_apron_bedding',mortarseat)
out['apron_bedding']=pieces.pop('_apron_bedding')
# Sample every landing and taper back up to its immediate neighbour. Remove excess canopy only in open routes.
out['beds']=beds
out['groves']=groves
out['trees']=walkTrees
out['waterwalks']=[extA,extB,extC]
out['accesses']=links
out['no_kerb']=export_shape(noKerb)
out['lawn']=export_shape(lens)
out['geocheck']={'access_count':len(links),'walk_area':round(walk.area,2),'length_lowered':round(drop.length,2),
        'vehicle_overlap':round(walk.intersection(slab).area,4),'water_overlap':round(walk.intersection(bank).area,4)}
