"""Replace global-axis scatter on the three affected faculty footprints. Read the actual roof faces."""
from mathutils.bvhtree import BVHTree
from collections import defaultdict
def replace_machines():
 rep={}
 for prefix in ('文管学馆 · 围合庭院','建筑学馆 · 围合庭院','信息学馆 · 围合庭院'):
  obs=[o for o in s.objects if o.name.startswith(prefix)]
  assert len(obs)==2,(prefix,len(obs))
  previous=[];planes=[]
  for o in obs:
   me=o.data
   for face in me.polygons:
    if me.materials[face.material_index].name!='屋面防水层' or face.normal.z<.98:continue
    pts=[me.vertices[k].co.copy()for k in face.vertices]
    ax=pts[1]-pts[0];angle=atan2(ax.y,ax.x)
    planes.append((*tuple(face.center),angle,ax.length))
   def keep(x,y,z,w,d,h):
    if z<19.8:return True
    for a,b,c in [(3.25,1.65,1.04),(3.1,1.55,.08),(1.16,1.14,.05),(.24,.24,.03),(3,.04,.043)]:
     if abs(a-w)<.014 and abs(b-d)<.015 and abs(c-h)<.006:
      if c==1.04:previous.append((x,y,z-.52))
      return False
    # The former cable strips also sat above the membrane with no brackets.
    if abs(h-.09)<.003 and max(w,d)>11:return False
    return True
   removed=remove_parts(o.name,keep)
   assert removed>0
  def bvh(o):
   data=o.data
   return BVHTree.FromPolygons([v.co for v in data.vertices],[p.vertices[:]for p in data.polygons])
  trees=[(o,bvh(o))for o in obs]
  def supported(x,y,z):
   hits=[]
   for o,t in trees:
    p,n,idx,_=t.ray_cast((x,y,60),(0,0,-1),100)
    if p is not None:hits.append((p.z,o.data.materials[o.data.polygons[idx].material_index].name))
   return hits and abs(max(hits)[0]-z)<.004 and max(hits)[1]=='屋面防水层'
  prior=sum(not all(supported(x+d,y+e,z)for d in (-1.62,1.62)for e in (-.824,.824)) for x,y,z in previous)
  placed=[];name=prefix.split(' ·')[0]
  candidate=[]
  for x,y,z,a,w in planes:
   if w<19:continue
   for off in [0,-2.89,2.89]:
    n=max(1,int((w-11)/4.66))
    for j in range(n):
     X,Y=localpt(x,y,a,(j-(n-1)/2)*4.66,off)
     candidate.append((abs(off),abs(j-(n-1)/2),X,Y,z,a))
  # Only visible groups remain. The early draft had entire repetitive strings of condensers.
  anchors={'文管学馆':[(-158,54),(-174,54),(-141,54),(-162,118),(-150,121),(-186,82),(-130,74),(-72,151),(-80,164),(-93,164),(-92,110)],'建筑学馆':[(-139,329),(-158,293),(-73,248),(-98,250)],'信息学馆':[(144,266),(225,317),(180,288)]}[name]
  def score(e):return min(hypot(e[2]-x,e[3]-y)for x,y in anchors)+.57*e[0]
  count={'文管学馆':21,'建筑学馆':6,'信息学馆':4}[name]
  for t,q,x,y,z,a in sorted(candidate,key=score):
   if len(placed)==count:break
   if any(hypot(x-X,y-Y)<4.18 for X,Y,Z,A in placed):continue
   if not all(supported(*localpt(x,y,a,i,j),z) for i in (-1.895,-1.15,0,1.15,1.895)for j in (-1.12,0,1.12)):continue
   placed.append((x,y,z,a))
   equipment(name,len(placed),x,y,z,a)
  assert len(placed)==count and placed,(name,len(placed),len(previous))
  rep[name]=dict(original_count=len(previous),prior_with_corner_off_roof=prior,old_locations=previous,positions=placed)
  print('ROOFTOP',name,prior,len(placed),len(planes),flush=True)
 return rep
col('02E  学馆屋面  |  落地机组与减振支座')
acpaint=make('风冷箱体 · 浅灰粉末漆',(.641,.632,.585),.393,.215)
acbase=make('空调 · 预制承台',(.314,.312,.296),.742,scale=.088,bump=.0019,noise=(.77,1.25))
fan=make('风扇叶片',(.066,.073,.074),.502,.31)
def equipment(name,num,x,y,z,a):
 f=frame(x,y,a)
 for k in [-1,1]:
  for j in [-1,1]:
   u=1.23*k;v=.59*j
   f(u,v,z-.002,.491,.388,.04,seal)
   f(u,v,z+.038,.442,.344,.158,acbase)
   f(u,v,z+.195,.365,.277,.04,rubber)
   f(u,v,z+.232,.364,.279,.022,cap)
   for i in [-1,1]:tube(*localpt(x,y,a,u+.126*i,v),z+.239,.027,.057,zinc,6)
  f(k*1.23,0,z+.253,.152,1.577,.095,zinc)
  f(0,k*.775,z+.346,3.282,.092,.105,zinc)
 f(0,0,z+.348,3.237,1.637,.953,acpaint)
 for k in [-1,1]:
  f(0,.823*k,z+.511,2.994,.02,.668,metal)
  for j in range(16):f(0,.845*k,z+.524+j*.041,3.06,.044,.014,cap)
  for j in [-1,0,1]:f(1.46*j,.851*k,z+.49,.052,.052,.744,acpaint)
  f(1.632*k,.055,z+.662,.033,.741,.53,cap)
  f(k*1.652,.183,z+.953,.018,.349,.109,snow)
 f(0,0,z+1.298,3.31,1.694,.054,acpaint)
 for u in [-.787,.787]:
  px,py=localpt(x,y,a,u,0)
  tube(px,py,z+1.351,.629,.034,metal,44)
  for j in range(7):
   t=tau*j/7
   poly([(px+r*cos(t+q),py+r*sin(t+q))for r,q in [(.09,0),(.52,.3),(.559,.61),(.141,.68)]],z+1.39,fan,.006)
  for j in range(9):
   q=j*.118-.472;l=sqrt(.596**2-q*q)
   for dx,dy,wx,wy,dz in [(q,0,.014,2*l,0),(0,q,2*l,.014,.009)]:f(u+dx,dy,z+1.411+dz,wx,wy,.012,cap)
  tube(px,py,z+1.384,.116,.06,zinc,24)
  for j in range(36):
   def rimpt(j):return (px+.612*cos(tau*j/36),py+.612*sin(tau*j/36),z+1.408)
   cyl(rimpt(j),rimpt(j+1),.014,zinc,7)
 flush(name+' · 风冷机组 %02d'%num,.003)
rep=replace_machines()
Path('rooftops.json').write_text(json.dumps(rep,indent=2,ensure_ascii=False))
report['roof_count']={k:len(v['positions'])for k,v in rep.items()}
camera(35,'文管学馆 · 两院屋面',(-27,-6,116),(-130,108,19.8),45,-49,32)

# A continuous enclosed passage, with wedge-shaped returns seated in the court walls.
assert remove_parts('连廊',lambda x,y,*_:not(-150<x<-100 and 95<y<140))==6
def linkends(y):return (-122-.8*(y-102)-.71,-108-17/46*(y-102)+.71)
corners=[(linkends(y)[idx],y)for y,idx in [(113,0),(113,1),(123,1),(123,0)]]
poly(corners,4.04,glasses[2],10.97)
for i in range(4):poly(corners,3.921+i*3.67,cap,.286)
for y in [113,123]:
 l,r=linkends(y)
 for j in range(1,14):box(l+(r-l)*j/14,y,4,.091,.171,11.085,metal)
 for z in (6.83,10.5,14.17):box((l+r)/2,y,z,r-l,.165,.078,metal)
 for t in (l+2.37,r-2.37):box(t,y+(1 if y==113 else -1),.03,.548,.551,4.01,concrete)
flush('文管学馆 · 两院斜接连廊',.005)
