"""Rebuild the exterior reveals and face brick with the same storey elevations as the slabs."""
saved=R.getstate();R.seed(23706)
bed=bpy.data.materials['勾缝 · 灰白砂浆']
kiln=[bpy.data.materials['页岩面砖 · 窑色 %d'%j] for j in range(8)]
darkmetal=bpy.data.materials['深灰金属窗框']
sillmetal=bpy.data.materials['铝合金压顶']
blindcloth=pat('窗内 · 亚麻卷帘',(.254,.216,.168),.81,.012,.00021,.229)
spandrel=make('层间背衬 · 深灰蓝',(.016,.033,.045),.247,.35)
def cladding(x,y,a,spans,nm):
 # Running bond, retaining mortar at window reveals. Batches keep the individual solids editable.
 f=frame(x,y,a)
 count=0
 for left,right,low,high,v in spans:
  f((left+right)/2,v-.0013,low,right-left,.0028,high-low,bed)
  for j in range(floor(low/.076),ceil(high/.076)):
   z=max(low,j*.076+.0035);h=min(high,(j+1)*.076-.0035)-z
   if h<.013:continue
   l0,r0=left,right
   if abs(abs(left)-41.44)<.023:l0=round((left-.125*(j%2))/.25)*.25+.125*(j%2)
   if abs(abs(right)-41.44)<.023:r0=round((right-.125*(j%2))/.25)*.25+.125*(j%2)
   u=(floor(l0/.25)-1)*.25+.125*(j%2)
   while u<r0:
    a0=max(l0,u+.0042);a1=min(r0,u+.2458)
    if a1-a0>.018:
     depth=U(.008,.014)
     brickmesh(x,y,a,a0,a1,z,h,v,depth,pick(kiln[1:7] if R.random()<.83 else kiln))
     count+=1
     if count%25000==0:flush(nm)
    u+=.25
 flush(nm);return count
def window_band(f,centre,W,N,start,levels,side,aspect):
 step=W/N;ww=step*.746;lo=centre-W*.5;hi=centre+W*.5
 spans=[]
 def band(l,r,b,t):
  if t<=b:return
  f((l+r)/2,.423,b,r-l,.846,t-b,masonry)
  spans.append((l,r,b,t,0))
 windows_z=[(Z[t]+(.16 if t==0 else .694),Z[t+1]-.631)for t in levels]+[(25.826,29.22)]
 base_z=start
 for j,(zb,zt) in enumerate(windows_z):
  band(lo,hi,base_z,zb)
  for i in range(N+1):
   u=lo+i*step
   band(max(lo,u-.127*step),min(hi,u+.127*step),zb,zt)
  for i in range(N):
   u=lo+(i+.5)*step
   f(u,.376,zb-.056,ww+.11,.841,.083,sillmetal)
   f(u,.402,zt-.072,ww,.816,.073,masonry)
   if j==len(levels):
    if i%4!=1:f(u+ww*.202,.505,zb,ww*.436,.825,zt-zb,masonry)
    continue
   level=levels[j];height=zt-zb
   # Outer wall pane recessed 460 mm behind the face brick. The floor edge lies entirely behind the spandrel.
   f(u,.518,zb+.054,ww-.107,.063,height-.122,lowe)
   for k in [-1,1]:
    f(u+k*(ww*.5-.051),.467,zb,.102,.142,height,darkmetal)
    f(u+k*(ww*.5-.092),.387,zb,.027,.022,height,sillmetal)
   for h in [zb+.032,zt-.143]:
    f(u,.468,h,ww,.125,.088,darkmetal)
   f(u,.498,zt-.426,ww-.154,.09,.046,darkmetal)
   f(u,.468,zt-.471,ww-.173,.069,.011,sillmetal)
   if level==0 or (aspect=='EW' and i in (0,N-1)):
    f(u,.472,zb+.07,.062,.12,height-.138,darkmetal)
   else:
    f(u,.777,zb+.277,ww,.028,.033,steelD)
    for q in [-.452,.452]:f(u+q*ww,.772,zb,.033,.038,.3,steelD)
   if R.random()<.42:
    drop=U(.146,min(1.38,height*.45))
    f(u,.707,zt-drop-.13,ww-.157,.02,drop,blindcloth)
    f(u,.706,zt-drop-.166,ww-.156,.044,.035,gray)
   facade_checks.append((aspect,side,level,round(u,4),round(zb+.054,4),round(zt-.068,4)))
  base_z=zt
 band(lo,hi,base_z,30.36)
 f(centre,.389,30.36,W+.006,.975,.133,sillmetal)
 return spans
facade_checks=[];units=0
for side in [-1,1]:
 a=0 if side==-1 else pi;sy=side*46.5;f=frame(0,sy,a);sp=[]
 for k in [-1,1]:
  sp+=window_band(f,k*24.45,34,8,10.51,[2,3,4],side,'NS')
  for u,w,z0,z1,v in [(43.965,5.07,.15,30.36,0),(6.74,1.46,8,30.36,0),(4.09,1.31,8,30.36,0),(26.86,29.17,1,9.695,.495)]:
   sp.append((k*u-w/2,k*u+w/2,z0,z1,v))
  f(k*26.86,1.027,7.007,29.17,1.07,2.721,masonry)
  f(k*10.9,-.55,6.773,.67,2.2,2.992,masonry)
  # Narrower brick backing behind the recessed central window bay.
  f(k*6.04,.896,10.51,1.62,.099,18.47,spandrel)
 sp.append((-7.45,7.45,29,30.36,.012))
 f(0,.436,9.889,83.02,1.27,.621,masonry)
 f(0,-1.21,9.654,82.6,4.63,.415,con)
 f(0,-3.519,9.647,82.64,.097,.468,sillmetal)
 for zb,zt in [(1.01,5.389),(6.199,9.58)]:
  for i in range(16):
   u=(i-7.5)*24.54/16
   if abs(u)<2.6 and zb<2:continue
   f(u,.392,zb,1.503,.055,zt-zb,lowe)
  f(0,.307,zt-.058,24.56,.173,.109,darkmetal)
 for i in range(17):f((i-8)*24.54/16,.324,6.14,.079,.159,3.549,darkmetal)
 f(0,.39,5.39,24.58,.187,.81,spandrel)
 for t in [5.394,6.152]:f(0,.272,t,24.62,.129,.076,sillmetal)
 # Centre panel of the reading wing has an opaque backing instead of looking through a plaster wall.
 for z0,z1 in [(10.59,14.94),(16.26,19.43),(20.78,24.12)]:
  f(0,.786,z0,13,.081,z1-z0,spandrel)
  f(0,.675,z0,13,.066,z1-z0,lowe)
 for z0,z1 in [(14.94,16.26),(19.43,20.78),(24.12,24.8)]:f(0,.742,z0,13,.154,z1-z0,spandrel)
 flush('南北窗洞 · 阅览层、层间带和入口挑檐',.006)
 units+=cladding(0,sy,a,sp,'南北立面 · 逐块砌筑')
 a=side*pi/2;xx=side*46.5;f=frame(xx,0,a);sp=[]
 for k in [-1,1]:
  sp+=window_band(f,k*30.62,24.8,6,.122,[0,1,2,3,4],side,'EW')
  for u,w,z0,z1 in [(17.05,3.1,.15,30.3),(44.74,3.52,.15,30.31),(10.8,9.8,.1,10.74)]:
   sp.append((k*u-w/2,k*u+w/2,z0,z1,0))
 sp.append((-5.9,5.9,4.89,10.74,0))
 for k in [-1,1]:
  box(side*40.646,13.193*k,10.862,11.489,4.92,19.49,masonry)
  box(side*40.646,13.193*k,30.352,11.52,4.96,.126,sillmetal)
  units+=cladding(side*40.647,k*10.735,0 if k==1 else pi,[(-5.735,5.735,10.89,30.35,0)],'中庭端部 · 砌筑回墙')
 flush('东西窗洞 · 边框、窗楣和遮阳帘',.005)
 units+=cladding(xx,0,a,sp,'东西立面 · 逐块砌筑')
assert len(facade_checks)==216 and all(Z[j]<z0<z1<Z[j+1]-.34 for _,_,j,_,z0,z1 in facade_checks)
s['brick_count']=s['brick_count']-334814+units
s['facade_windows']=len(facade_checks)
s['facade_bricks']=units
Path('fenestration.json').write_text(json.dumps(dict(levels=Z,old_cladding=334814,new_cladding=units,columns=['facade','sign','level_index','u','pane_sill','pane_head'],panes=facade_checks),indent=1))
print('WINDOWS ALIGNED',len(facade_checks),units,flush=True)
R.setstate(saved)
