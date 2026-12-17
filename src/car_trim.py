"""Project-only NEU plates. Geometry and local Z are derived from the backing panel on each vehicle."""
def trimMarks():
 bright=shade('号牌 · 白色压字',(.706,.741,.723),.337,.148)
 dark=shade('号牌 · 墨色压字',(.007,.016,.012),.441,.109)
 fake={}
 for letter in '辽ANEU0123456789':
  ob=sign('校区示意字模',letter,(0.,0.,0.),0.,.108,bright,.00058,font if letter=='辽' else None)
  me=ob.data
  # Keep the extruded sides and rounded shoulder of the glyph. The back is embedded slightly.
  points=np.array([list(v.co) for v in me.vertices],dtype=float)
  top=points.max(axis=0);bottom=points.min(axis=0)
  normal=(points-(top+bottom)*.5)/(top-bottom)
  fake[letter]=(normal.tolist(),[tuple(p.vertices)for p in me.polygons])
  bpy.data.objects.remove(ob,do_unlink=True)
 def panelBases(me):
  # Signed X is front/rear in the vehicle's local frame. Derive the outside plane rather than repeat a world offset.
  panels=sorted([p for p in me.polygons if me.materials[p.material_index]in (carPlate,carGreen)and abs(p.normal.x)>.99 and p.center.x*p.normal.x>0],key=lambda p:-p.center.x)
  assert len(panels)==2
  return [p.center.copy() for p in panels]
 def press(f,panels,label,mt):
  for j,loc in enumerate(panels):
   q=f.off(loc.x,loc.y,pi/2 if j==0 else -pi/2)
   z=loc.z
   for k in (-1,1):
    q(.2075*k,-.00025,z-.058,.0026,.00078,.116,mt)
    q(0,-.00025,z+k*.058-.0013,.4176,.00078,.0026,mt)
   dx=.386/(len(label)+.346);u=-.193+.5*dx
   for ix,letter in enumerate(label):
    if ix==2:
     roundel(q,u-.327*dx,.00012,z,.00506,mt,20,.00129)
     u+=.346*dx
    pts,faces=fake[letter]
    w=dx*(.826 if ix==0 else .637 if letter!='1'else .314)
    B.add([q.at(u+tx*w,-.000658-.00149*tz,z+.078*ty)for tx,ty,tz in pts],faces,mt)
    u+=dx
 cars=sorted([o for o in s.objects if 'bay_number'in o],key=lambda o:o['bay_number'])
 assert len(cars)==len(R7['parking']['cars'])
 bases={};presses={}
 for car in cars:
  i=car['bay_number'];t=car['body_type']
  if t not in bases:bases[t]=panelBases(car.data)
  label='辽ANEU'+('0'if t==2 else '')+('%02d'%((i*17+9)%100))
  key=(t,label)
  if key not in presses:
   presses[key]=prefab('示意压印 · '+label,press,bases[t],label,dark if t==2 else bright)
  plate=place('停放示意 · 虚拟编号 NEU',presses[key],Face(0,0))
  plate.parent=car;plate.matrix_parent_inverse.identity()
  plate['mock_plate']=i
 report['vehicles']['enamel_sets']=len(cars)
 report['vehicles']['stamp_meshes']=len(presses)
trimMarks()
