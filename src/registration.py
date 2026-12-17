"""Plan registration for the northern pair only. Local drawings nominally used 1.72 m/pixel.
Cross-checks between the station at 341.20 m, the two residence axes and the southern distributor
give 1.88 m/pixel. The rear ridge has an additional short shift to line up with the aerial path."""
K=1.88/1.72
TX=33.96*(1-K)
TY=341.20*(1-K)+3.26
def north_point(p):
 return (p[0]*K+TX,p[1]*K+TY,*p[2:])
def refit(sc,report):
 import bpy
 col=next(c for c in sc.collection.children if c.name.startswith('47 '))
 ref=bpy.data.objects.new('北广场 · 两翼与展陈统一配准',None)
 col.objects.link(ref)
 ref.empty_display_size=.717
 ref.scale=(K,K,1);ref.location=(TX,TY,0)
 for group in sc.collection.children:
  if group.name.startswith(('47 ','47.1 ','47.2 ','47.3 ')):
   for o in list(group.objects):
    if o!=ref and o.parent is None:o.parent=ref
 note=report['north_pavilions']
 note['plan_grid_um_per_pixel']=round(1.e6*1.88/12.8)
 note['adjustment']=[K,TX,TY]
 for name,vs in note['controls']:
  vs[:]=[[round(t,4)for t in north_point(v)]for v in vs]
 for v in note['portals']:
  v[1:3]=[round(t,4)for t in north_point(v[1:3])];v[5]=round(v[5]*K,3)
 if 'computing'in report:
  q=report['computing']
  q['entry']=north_point(q['entry']);q['area_shown_m2']=round(q['area_shown_m2']*K*K)
 bpy.context.view_layer.update()
