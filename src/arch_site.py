"""Fit the A-wing perimeter to the elevation, entrance photographs and plan 11.
Keep upper galleries, north and west brick screens, existing roof, water and high link."""
def aChanges():
 # The original continuous plinth galleries are kept on the south and west.
 a=bpy.data.objects['建筑A座 · 抹灰墙及陶红凸窗']
 h=bpy.data.objects['建筑A座 · 内庭窗套']
 report['arch_removed']={}
 def keep(x,y,z,w,d,k):
  if x>-69.26 and y>242.431 and y<301.122 and w<4.0 and k<14:return False
  return True
 report['arch_removed']['east_panels']=filter_parts(a,keep)
 # The ground slab was only a ceiling in the earlier exterior file.
 # Raise the first suspended floor inside the spandrel and set it back at the three vaults.
 m=a.data
 slab=set()
 for p in m.polygons:
  if m.materials[p.material_index].name=='暖白石灰石' and 3.888<p.center.z<4.58:
   slab.update(p.vertices[:])
 for i in slab:
  v=m.vertices[i];v.co.z+=.709
  if v.co.x>-67.1:v.co.x=-69.817
 report['arch_removed']['soffit_changed']=len(slab)
 m.update()
 def innerKeep(x,y,z,w,d,k):
  return not (z<4.001 and (x>-81.38 and y>259.73 or y>280.976 or x<-107.68 and 261.<y<288.2))
 report['arch_removed']['inner_plinth']=filter_parts(h,innerKeep)
 report['arch_removed']['panel_A']=filter_parts('建筑 · 三面分离砖幕墙及三角穿孔',lambda x,y,z,w,d,k:not(x>-74 and y<303.23))
aChanges()
aAx=Face(-66.92,273.482,pi/2)
aGrey=modular('建筑学馆 · 深灰页岩砖',(.122,.118,.109),(.05,.044,.039),.253,.076,.0037,.5,.262,rough=.737,relief=.0039)
aAmber=brick('建筑馆 · 赤褐砖墙',(.259,.081,.047))
aPav=modular('建筑馆 · 浅灰麻石砖',(.343,.338,.335),(.063,.056,.041),.219,.112,.0034,.5,.187,False,rough=.614)
aFloor=varnish(modular('建筑馆 · 浅灰磨光地面',(.326,.339,.346),(.073,.082,.087),.825,.825,.0012,0,.048,False,rough=.137,relief=.00041),.302,.116)
aPipe=shade('建筑馆 · 管道灰',(.316,.316,.304),.449,.383,.071,.031)
aGRID=shade('建筑馆 · 深灰网架',(.131,.134,.128),.456,.416,.114,.078)
aBlue=shade('建筑馆 · 楼层导视蓝',(.013,.058,.13),.382)
aIvory=shade('建筑馆 · 米灰色内返',(.571,.533,.476),.727,noise=.217,scale=.039,bump=.00112)
aWarm=shade('建筑馆 · 暖灰踢脚',(.105,.089,.072),.396,.151)
aPlate=shade('建筑馆 · 门扇铜饰',(.36,.193,.072),.39,.592,.317,.033)
aCarved=shade('建筑馆 · 刻字',(.052,.028,.014),.503,.207)
aAsphalt=shade('建筑馆 · 沟缝',(.111,.083,.054),.706)
aBay=shade('建筑馆 · 上部深灰反射',(.033,.058,.076),.276,.71,.211,.334)
def cleanPrism(f,l,r,b,t,d,m=aAmber,v=.0):
 if r-l>.001 and t-b>.001:wall(f,l,r,b,t-b,m,d,v)
def lsVoidWall(f,l,r,z0,z1,holes,m,d=.265,v=0):
 # Rectangular doors and display niches with a real cut through all cladding.
 cuts=sorted(set([l,r]+[x for a,b,z,k in holes for x in (a,b)if l<x<r]))
 for x,y in zip(cuts,cuts[1:]):
  zs=sorted([(max(z0,b),min(t,z1))for a,c,b,t in holes if a<(x+y)/2<c and b<z1 and t>z0])
  last=z0
  for b,t in zs:
   cleanPrism(f,x,y,last,b,d,m,v);last=max(last,t)
  cleanPrism(f,x,y,last,z1,d,m,v)
def horizontal_mat(f,x,y,z,w,d,h,m):f(x,y,z,w,d,h,m)
def aScenicRoom(f,z,w,d,h):
 f(0,d/2,z-.081,w,d,.081,gran)
 f(0,d/2,z+h,w,d,.071,cement)
 f(0,d+.06,z,w,.13,h,behind[0])
 for q in [-1,1]:
  f(q*w/2,d*.5,z,.122,d,h,cement)
