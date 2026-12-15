def clear_ground(x,y):
 return ('onstreet'in globals()and onstreet(x,y))or(-455<x<-397 and 182.0<y<226.6)or(-463<x<-427 and -174.25<y<-157.2)or('lab_ground'in globals()and lab_ground(x,y))
forest=next(c for c in s.collection.children if c.name.startswith('10 '))
bad=[o for o in forest.objects if clear_ground(o.location.x,o.location.y)]
proxy=next(c for c in s.collection.children if c.name.startswith('13 '))
for o in proxy.objects:
 me=o.data
 coords=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',coords)
 m=bmesh.new();m.from_mesh(me)
 pool={v for v in m.verts if -477<v.co.x<469 and -563<v.co.y<528}
 remove=[]
 while pool:
  vs=[pool.pop()]
  for v in vs:
   for e in v.link_edges:
    q=e.other_vert(v)
    if q in pool:pool.remove(q);vs.append(q)
  x,y,z=np.mean([t.co[:]for t in vs],0)
  if clear_ground(x,y):remove.extend(vs)
 if remove:bmesh.ops.delete(m,geom=remove,context='VERTS');m.to_mesh(me);me.update()
 m.free()
s['plants_removed_for_clearance']+=len(bad)
s['tree_instances']-=len(bad);bpy.data.batch_remove(ids=bad)
report['cleared_plants']=len(bad)
assert not any(clear_ground(o.location.x,o.location.y)for o in forest.objects)
report['trunks_on_axes']=sum(onstreet(o.location.x,o.location.y)for o in forest.objects) if 'onstreet'in globals() else None
