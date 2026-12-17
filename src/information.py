"""Computer science courtyard and its taller neighbour, with the west building entrance at hallH.
All numbers use the project metric grid. Geometry is registered to the plan and the two roof heights."""
col('39  信息学馆  |  四层华天楼与六层院落')
iStone=modular('华天楼 · 水平缝浅灰花岗岩',(.471,.449,.42),(.151,.143,.129),1.874,.838,.006,0,.056,rough=.496,relief=.0027)
iTile=modular('华天楼 · 米灰铺地砖',(.356,.333,.311),(.103,.098,.09),.342,.158,.0038,.5,.233,False,rough=.686,relief=.0024)
iShade=shade('信息学馆 · 浅色铝遮阳',(.592,.582,.541),.318,.404,.122,.076)
iGlass=pane('信息学馆 · 反射蓝灰中空玻璃',(.747,.843,.901),.086,.046,1.214)
iAngle=shade('信息学馆 · 窗框灰',(.067,.077,.079),.356,.468,.141,.114)
iFlame=make('华天楼 · 电子屏红点',(.886,.031,.008),.329,emit=1.346)
iLedger=shade('华天楼 · 电子屏消光面',(.031,.032,.032),.421,.352,.121,.061)
iPavers=modular('信息学馆 · 浅绛条石',(.216,.083,.051),(.052,.041,.037),.32,.183,.003,.5,.167,False,rough=.594)
iPerfs=modular('华天楼 · 厚砖包边',(.244,.077,.051),(.103,.081,.069),.243,.077,.004,.5,.246,rough=.648,relief=.0043)
iEx=[.235,4.571,8.736,12.951,17.08,21.43,25.74]
iInfo=[
 # main extent, courtyard extent, number of levels
 (133.288,199.288,232.76,299.7,149.056,183.52,249.09,284.00,4),
 (183.625,250.955,279.46,346.58,199.34,235.24,295.18,330.86,6)]
def islab(x1,x2,y1,y2,z,h,m):
 if x2>x1 and y2>y1:box((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,h,m)
def iRoof(i):
 L,R0,A,T,l,r,b,t,n=iInfo[i]
 roof=iEx[n]
 x=R0 if i else 183.625
 y=T if i else 279.46
 name='信息学馆 · '+('B' if i else 'A')
 # The SW corner of the upper block cuts the NE corner of the lower block.
 for h in range(n+1):
  hi=iEx[h];dh=.291 if h else .186
  mt=roofSkin if h==n else (cement if h else gran)
  if not h:hi-=.027
  blocks=[(L,l,A,T),(l,r,A,b),(l,x,t,T),(r,R0,b,min(y,t)),(r,R0,A,b)]
  if not i:
   blocks[2]=(l,x,t,T);blocks+=[(r,x,y,t)]
  for j,(x0,x1,y0,y1) in enumerate(blocks):
   # Open-air arcades have paving, no wall infill or ground floor windows.
   if h==0 and ((i==0 and j==3) or (i==1 and j==0)):
    if i:
     islab(x0,x1,y0,b,hi-dh,dh,mt);islab(x0,x1,t,y1,hi-dh,dh,mt)
    continue
   islab(x0,x1,y0,y1,hi-dh,dh,mt)
  if h==n:
   # Stepped brick caps, a taller reveal along the two outer returns.
   ends=[(L,l,A,T),(r,R0,A,y)]
   for x0,x1,y0,y1 in ends:
    islab(x0,x1,y0-1.065,y0,hi-dh,dh,mt)
    if y1==T:islab(x0,x1,T,T+1.065,hi-dh,dh,mt)
   outer=[(L,A-1.065),(l,A-1.065),(l,A),(r,A),(r,A-1.065),(R0,A-1.065),(R0,y)]
   if i:outer+=[(R0,T+1.065),(r,T+1.065),(r,T),(l,T)]
   else:outer+=[(x,y),(x,T),(l,T)]
   outer+=[(l,T+1.065),(L,T+1.065)]
   inner=[(l,b),(r,b),(r,t),(l,t)]
   # Concealed metal backflashing, copings and local drain covers.
   for polyline,k in [(outer,0),(inner,1)]:
    for p0,p1 in zip(polyline,polyline[1:]+polyline[:1]):
     if p0==p1:continue
     sx,sy=p0;ex,ey=p1
     u=(sx+ex)/2;v=(sy+ey)/2
     isred=not k and (v<A-.05 or v>T+.05)
     q=.643 if isred else (.418 if not k else .387)
     segment(p0,p1,hi-.034,.238,q+.034,iPerfs if isred else iStone,.115)
     segment(p0,p1,hi+q,.303,.046,zinc,.21)
     segment(p0,p1,hi+q-.066,.289,.021,dkgran,.18)
   for px,w,py,d in blocks:
    # Long weather strips, joints and low mushroom vents rather than a solid roof box.
    if w-px<2 or d-py<2:continue
    for j in range(1,ceil((d-py)/7.9)):
     yp=py+(d-py)*j/ceil((d-py)/7.9)
     islab(px+.2,w-.2,yp-.012,yp+.012,hi,.009,zinc)
    for j in range(1,ceil((w-px)/7.9)):
     xp=px+(w-px)*j/ceil((w-px)/7.9)
     islab(xp-.013,xp+.013,py+.2,d-.2,hi,.008,zinc)
    for xx in [px+1.622,w-2.619]:
     for yy in [py+1.517,d-2.535]:
      tube(xx,yy,hi,.178,.099,apron,28,.104);tube(xx,yy,hi+.098,.087,.209,zinc,24)
      tube(xx,yy,hi+.296,.155,.05,apron,28,.063)
   report['information'][i].update(outer=outer,court=inner,deck=hi)
 flush(name+' 座 · 分层楼板、双圈女儿墙与屋面泛水')
def shadeRail(f,a,b,z,v,stagger=True):
 # Light, folded shadow lines on the stone ribbons, with raised middle sections.
 W=b-a
 hi=.451 if stagger and W>14 else .0
 stations=[(a,0),(a+.233*W,0),(a+.304*W,hi),(b-.141*W,hi),(b-.084*W,0),(b,0)] if hi else [(a,0),(b,0)]
 for (x,g0),(y,g1) in zip(stations,stations[1:]):
  for dz,w,h,depth,m in [(0,.471,.077,.012,iShade),(-.029,.061,.049,-.224,apron),(.077,.052,.058,-.232,iShade)]:
   rows=[]
   for x0,dh in [(x,g0),(y,g1)]:
    rows.append([f.at(x0,v+depth+u,z+dh+dz+t)for u,t in [(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)]])
   B.add(rows[0]+rows[1],cube,m)
  n=max(1,round((y-x)/1.72))
  for k in range(n):
   t=(k+.5)/n
   f(x+(y-x)*t,v+.019,z+g0*(1-t)+g1*t-.047,.055,.561,.06,iAngle)
def iRibbon(f,a,b,h,v,side,shadeIt,openframe=False):
 z0=iEx[h];w=b-a
 sill=z0+(.616 if h==0 else (1.273 if h in (2,4) else .848))
 gap=2.473 if h==0 else (1.312 if h in (2,4) else 2.159)
 if side:sill+=.214;gap-=.242
 if h==0 and openframe:sill=.246;gap=3.562
 if w<.301:return
 m=iPerfs if side else iStone
 z1=iEx[h+1];c=.5*(a+b)
 pad=.118 if side else .048
 high=sill+gap
 wall(f,a,b,z0-.027 if h else .021,sill-z0+.027 if h else sill-.021,m,.471,v)
 wall(f,a,b,high,z1-high+.004,m,.49,v)
 for z in (high-.035,sill):
  f(c,v+.027,z,w,.363,.057,iron)
 f(c,v-.024,sill-.062,w,.398,.065,zinc)
 for p in [a+.038,b-.038]:f(p,v+.128,sill,.076,.422,gap,iAngle)
 g=v+pad+.032
 f.sheet(c,g,sill+.012,w-.03,gap-.033,iGlass)
 nr=round(w/1.147);d=w/max(nr,1)
 for j in range(nr+1):
  x=a+j*d
  f(x,g-.007,sill,.058,.163,gap,iAngle)
  f(x,g-.093,sill+.016,.037,.012,gap-.026,zinc)
  if j==nr:break
  x+=d*.5
  if j%4 in [0,3]:
   for k in [-1,1]:f(x+k*(d*.5-.063),g-.047,sill+.026,.028,.072,gap-.068,iAngle)
   f(x,g-.038,high-.086,d-.048,.091,.043,iAngle)
   if h%2==1 or h==0:f(x,g-.062,sill+gap*.646,d,.113,.038,iAngle)
  if not openframe:
   f(x,g+.781,sill-.057,d+.003,.059,gap+.114,pick(behind))
   if R.random()<.348:
    wid=d*U(.243,1.);vx=x+(d-wid)*.5
    mt=pick(curtain)
    f(vx,g+.45,sill,wid,.018,gap,mt)
    for t in range(1,max(2,round(wid/.093))):
     f(vx-wid/2+t*.093,g+.426,sill,.052,.041,gap,mt)
 if shadeIt and h>0:shadeRail(f,a,b,sill+.322 if h in (2,4) else sill+.569,v-.181,not side)
 return sill,high
def iEnd(f,a,b,n,v,redside=False,upper=True,first=0,lighting=True):
 if b-a<.28:return
 for h in range(first,n):
  iRibbon(f,a,b,h,v,redside,lighting)
def iPier(f,u,z=0):
 f(u,0,z,.641,.641,4.354,cement);f(u,0,z+.028,.689,.689,.229,dkgran)
 f(u,0,z+3.986,.769,.769,.362,iStone)
def iGate(f,w,i):
 if not i:
  # Complete the two returns against the already built entrance to the Huatian exhibition.
  for q in [-1,1]:
   for xa,xb in [(4.55,4.76),(11.473,11.881),(12.312,w)]:
    l,r=sorted([q*xa,q*xb]);wall(f,l,r,.129,3.783,iStone,1.168,.02)
   f(8.07*q,.146,.054,7.361,1.136,1.151,iStone)
   f(8.081*q,.096,1.19,7.151,1.134,.042,apron)
   f(8.079*q,.42,zH+3.633,7.719,.978,.112,iStone)
  f(0,.412,3.834,w*2,1.245,.758,iStone)
  f(0,.094,3.784,w*2,.507,.077,gran)
  f(0,.107,3.835,6.722,1.573,.064,apron)
  f(0,-.256,4.081,8.403,.224,.817,iAngle)
  f(0,-.376,4.127,8.304,.031,.712,iLedger)
  f.label('欢迎来到东北大学计算机科学与工程学院',0,-.401,4.474,.339,iFlame,.004,'华天楼 · 南门电子屏示意')
  for x in [-3.82,-2.023,0,2.023,3.82]:
   f(x,-.144,4.234,.062,.275,.38,iAngle)
  for x in [-3.984,3.984]:
   plate_trim(f,x,-.078,1.88,.516,.356,brassSheet,brassTurn,.022,.025,.0,.0093)
   plate_neu(f,x,-.078,1.952,.192,inkBrown,.00098,'华天楼 · 入口小牌')
   plate_label(f,'华 天 楼',x,-.078,1.838,.345,.073,inkBrown,.00143,'华天楼 · 入口小牌')
   f(x,-.041,2.51,.158,.066,.313,apron);f(x,-.082,2.548,.102,.041,.243,fixture)
  for x in [-1.7,1.7]:
   for j in range(6):f(x,-.913+.132*j,zH-.004,3.243,.103,.003,iron)
  f(0,-.693,.098,13.51,2.173,.136,gran)
  for i in range(-5,6):f(i*1.131,-1.17,.233,.005,1.201,.002,dkgran)
  f(0,-1.987,.063,13.72,.444,.133,iStone)
  f(0,-2.378,.037,13.849,.383,.113,iStone)
  f(0,-1.941,.193,13.711,.045,.005,gran)
  wordsRelief(f,0,-.124,12.319,1.556,'楼',hSign)
  for x in [-1.411,.089,1.585]:
   f(x,-.047,12.324,.047,.173,.069,hCopper)
  return
 # The six-storey building has a separate, one-storey glazed vestibule on the plan.
 W=12.858;v=-6.712
 for q in [-1,1]:
  a,b=sorted([q*W,q*w]);iRibbon(f,a,b,0,0,False,False)
  a,b=sorted([q*4.283,q*W])
  glazed(f,(a+b)/2,v,zH,b-a,3.864,iGlass,iAngle,1.105,.858)
  qf=f.off(W*q,v*.5,q*pi/2)
  glazed(qf,0,0,zH,-v,3.864,iGlass,iAngle,1.115,.858)
  for x in [4.741,10.847]:
   iPier(f.off(x*q,-5.835),0)
  f(q*8.551,-.147,.197,8.586,.28,4.262,iStone)
  f(q*W,3.221,.097,.387,6.593,4.34,iStone)
  f(q*7.695,6.168,.097,10.374,.387,4.34,iStone)
  for j in range(3):
   x=q*(5.238+1.374*j)
   f(x,v-.127,1.164,1.083,.095,1.969,bronze)
   f(x,v-.186,1.222,.978,.076,1.858,hPaper)
   for y in range(6):
    f(x,v-.231,1.573+y*.112,.749,.012,.031,teak)
   f(x,v-.233,2.353,.711,.012,.53,apron)
   f(x,v-.234,1.367,.942,.012,.049,hRed)
  for j in range(4):
   ceiling_disc(f,q*(1.944+3.17*j),v+1.689,4.066,.095)
   ceiling_disc(f,q*(1.944+3.17*j),v+4.544,4.066,.095)
 glazed(f,0,.064,.233,8.599,3.867,smoke,iAngle)
 entry(f,0,v,zH,8.557,3.864,iAngle,clear,2.625)
 f(0,v*.5,.111,2*W,-v,.121,hLobby)
 f(0,v*.5,4.093,2*W,-v,.217,apron)
 f(0,v*.5,4.304,2*W+.279,-v+.263,.149,roofSkin)
 f(0,v*.5,4.415,2*W+.432,-v+.389,.091,iAngle)
 f(0,v*.5,4.505,2*W+.144,-v+.129,.015,roofSkin)
 for j in (0,1,2):f(0,v-.4-j*.479,.033,W*2+.697+j*.34,1.19,.199-.05*j,gran)
 f(0,6.18,.204,5.119,.297,4.113,behind[1])
 for q in [-1,1]:
  fit_lamp('信息学馆 · 六层入口',f,5.622*q,-2.511,3.964,124,4.224,3.551,(1.,.934,.868))
def iCourtWall(f,w,n,kind,arcade=False):
 # f uses the face pointing into the open court.
 if arcade:
  for k in [-.462,-.219,.0,.219,.462]:
   iPier(f.off(w*k,1.072),0,.129)
   f(w*k,6.765,3.729,.549,13.91,.585,iStone)
  f(0,7.782,4.096,w,15.571,.235,warmW)
  for j in range(-3,4):
   for y in [3.167,7.749,12.43]:ceiling_disc(f,j*4.437,y,4.054,.072)
 else:
  if n==4 and kind==1:
   # The room just behind this elevation is the museum. A shallow reveal and opaque
   # service backing stay entirely on the courtyard side of the actual wall.
   f(0,.038,.146,w,.188,4.435,iStone)
   for x in [-14.78,14.78]:
    f(x,-.067,1.21,3.157,.126,1.961,behind[0])
    glazed(f,x,-.149,1.218,3.163,1.979,iGlass,iAngle,1.058,.636)
   for j in range(5):
    f((j-2)*5.565,-.122,2.922,.108,.168,.248,apron)
    f((j-2)*5.565,-.211,2.979,.086,.018,.152,fixture)
  elif kind in [0,1]:
   a=-w/2;b=w/2
   for l,r in [(a,-2.77),(2.77,b)]:iRibbon(f,l,r,0,0,False,False)
   entry(f,0,.191,.206,5.551,3.524,iAngle,smoke,2.592)
   f(0,.147,3.705,5.592,.572,.897,iStone)
   f(0,-.439,3.507,6.178,1.576,.126,zinc)
   f(0,1.895,.196,5.678,.318,3.999,behind[4])
   f(0,-.428,.076,5.824,1.018,.13,gran)
  else:iRibbon(f,-w/2,w/2,0,0,False,False)
 iEnd(f,-w/2,w/2,n,0,False,first=1,lighting=False)
 for x in [-w/2+.461,w/2-.439]:
  hopper(f,x,-.171,4.089 if arcade else .113,iEx[n]-(4.089 if arcade else .113),zinc)
def iEnvelope(i):
 L,R0,A,T,l,r,b,t,n=iInfo[i]
 name='信息学馆 · '+('B' if i else 'A')
 x=(l+r)/2;y=(b+t)/2;w=(r-l)/2
 fs=Face(x,A);fn=Face(x,T,pi)
 # Projecting brick ends return into the recessed central spandrel.
 for f,W,lim in [(fs,w,True),(fn,w,False)]:
  for q in [-1,1]:
   west=(q<0)==lim
   if not (i or lim or west):continue
   ww=(l-L if west else R0-r)
   a0,b0=sorted([q*W,q*(W+ww)])
   iEnd(f,a0,b0,n,-1.065,True)
   # End returns are solid brick with individually staggered bond near eye level.
   ff=f.off(q*W,0,-q*pi/2)
   lo,hi=sorted([.0,q*1.065])
   wall(ff,lo-.036,hi+.021,.041,iEx[n]-.041,iPerfs,.229)
   for h in range(n):
    z=iEx[h]
    for v in (-1.041,-1.157):
     f(q*(W+ww*.5),v,z-.036,ww,.197,.091,apron if v< -1.1 else iPerfs)
   if lim:
    physical_skin(f,a0+.034,b0-.034,.104,1.041,-1.077)
    physical_skin(f,a0+.034,b0-.034,3.12,5.619,-1.076)
  if lim:
   iGate(hallH if not i else f,W,i)
   iEnd(f,-W,W,n,0,first=1)
  else:iEnd(f,-W,W,n,0)
 flush(name+' 座 · 南北带形窗、转折挑檐、分格石材和凸出红砖翼')
 for q in [-1,1]:
  f=Face(R0 if q>0 else L,0,q*pi/2)
  arcade=(q>0)!=bool(i)
  for j,(u0,u1,side) in enumerate([(A-1.065,b,False),(b,t,True),(t,T+1.065,False)]):
   if not i and q>0:u1=min(u1,279.46)
   if u1-u0<.1:continue
   a0,b0=sorted([u0*q,u1*q])
   if arcade and j==1:
    iEnd(f,a0,b0,n,0,True,first=1,lighting=False)
    if not i:
     for k in (b+1.117,b+7.889,b+15.835,b+23.891,278.627):
      iPier(f.off(k,1.073),0,.127)
    if i:
     for k in (b+1.412,b+9.989,b+17.92,b+25.811,t-1.517):iPier(f.off(-k,1.076),0,.127)
    continue
   # A painted letter is fixed to the brick return near the south corner.
   if j==0 and q>0:
    width=2.294
    iEnd(f,a0+width,b0,n,0,False)
    wall(f,a0,a0+width,.026,iEx[n]-.018,iPerfs,.378,0)
    f.label('B' if i else 'A',a0+width*.492,-.051,iEx[n]-.882,1.146,iShade,.034,'信息学馆 · 座号')
    physical_skin(f,a0+.004,a0+width-.003,.091,5.391,-.012)
   else:iEnd(f,a0,b0,n,0,side,lighting=not side)
  if arcade:
   f=Face((l+L)/2 if i else (r+R0)/2,b,pi)
   f(0,0,.152,(l-L) if i else (R0-r),.419,4.164,iStone)
   Face(f.x,t)(0,.123,.157,(l-L) if i else (R0-r),.364,4.158,iStone)
 flush(name+' 座 · 外侧折带、架空柱列与山墙嵌字')
 for k,(f,length) in enumerate([(Face(x,t),r-l),(Face(x,b,pi),r-l),(Face(l,y,pi/2),t-b),(Face(r,y,-pi/2),t-b)]):
  iCourtWall(f,length,n,k,(k==2 and i==1)or (k==3 and i==0))
 flush(name+' 座 · 院内回廊与庭院出入口')
report['information']=[{'building':'华天楼 A','levels':4},{'building':'信息学馆 B','levels':6}]
for iIndex in (0,1):
 iRoof(iIndex);iEnvelope(iIndex)
def iMachines():
 src=[bpy.data.objects['信息学馆 · 风冷机组 %02d'%k]for k in range(1,5)]
 def move(o,k,x,y,j):
  if k>4:
   o=o.copy();C.objects.link(o);o.name='信息学馆 · 风冷机组 %02d'%k
  for c0 in list(o.users_collection):
   if c0!=C:c0.objects.unlink(o)
  if o.name not in C.objects:C.objects.link(o)
  bounds=np.array([(o.matrix_world.to_3x3()@Vector(p))[:]for p in o.bound_box])
  loc=(bounds.min(0)+bounds.max(0))/2
  top=report['information'][j]['deck']
  o.location=Vector((x-loc[0],y-loc[1],top-.002-bounds[:,2].min()))
  report['information'][j].setdefault('plant',[]).append([o.name,x,y])
 for k,(ix,x,y,j) in enumerate([(0,142.09,262.39,0),(1,139.41,274.17,0),(2,145.737,292.038,0),(3,243.193,308.66,1),(1,243.082,318.136,1),(0,212.551,340.868,1)],1):
  move(src[ix],k,x,y,j)
iMachines()
def iYard(j):
 L,X,Y,T,l,r,b,t,n=iInfo[j]
 x=(l+r)/2;y=(t+b)/2
 islab(l-.032,r+.032,b-.03,t+.039,.059,.119,tread)
 if j==0:islab(r-.201,X+.049,b-.219,279.368,.063,.116,iTile)
 else:islab(L-.007,l+.147,b-.139,t+.056,.065,.114,iTile)
 # Diagonal grid observed in the two courtyards on the planning drawing.
 f=Face(x,y,atan(.493))
 ax=-.976 if j==0 else .124
 for q in [-1,1]:
  for n1 in [-1,1]:
   x1,y1=f.xy(ax+n1*6.981,q*7.339)
   if l<x1<r and b<y1<t:
    bed(f,ax+n1*6.981,q*7.339,8.161,7.927,.21,green,.379,gran)
    plant(x1,y1,U(5.972,8.271),.217,.761)
    for k in range(5):
     plant(*f.xy(ax+n1*6.981+(k-2)*1.121,q*7.339+2.516),U(.583,.959),.21,.951,3)
   bench(f.off(ax+n1*6.981,q*2.778,0 if q>0 else pi),.178,2.827)
  f(ax+q*1.379,0,.178,1.098,26.19,.007,iPavers)
  f(ax,q*1.275,.178,27.556,.792,.008,iPavers)
 islab(l-.018,l+1.385,b+.219,t-.218,.176,.009,iPavers)
 islab(r-1.185,r+.018,b+.219,t-.218,.176,.009,iPavers)
 for yy in (t-1.845,b+1.841):
  for xx in (l+1.84,r-1.846):
   grate(Face(xx,yy),0,0,.186,.253,1.158)
 bin2(f.off(-1.861,5.157),.178)
 flush('信息学馆 · '+('六层' if j else '四层')+'院落斜铺、柱下步道和植栽池')
for iIndex in (0,1):iYard(iIndex)
iFlora=[shade('华天楼 · 花序 %d'%j,c,.494,noise=.281,scale=.017,bump=.00014)for j,c in enumerate([(.548,.022,.009),(.656,.028,.023),(.786,.076,.022),(.338,.005,.004),(.842,.343,.109)])]
iStems=[shade('华天楼 · 夏季叶 %d'%j,c,.571,noise=.193,scale=.039,bump=.0004)for j,c in enumerate([(.044,.115,.009),(.078,.174,.018),(.102,.148,.021),(.029,.083,.016)])]
def spireCluster(f,k):
 for h in range(13):
  x=U(-.221,.221);y=U(-.205,.205);H=U(.169,.348)
  dx,dy=U(-.068,.068),U(-.064,.064)
  f.pipe((x,y,0),(x+dx,y+dy,H),.0038,iStems[0],5)
  for j in range(7):
   q=j*.102+.15
   g=f.off(x+dx*q,y+dy*q,j*2.43+1.71*h)
   w=U(.019,.035);z=H*q;L=U(.061,.104)
   B.add([g.at(0,0,z),g.at(w,L*.42,z+.021),g.at(0,L*.561,z+.028),g.at(0,L,z+.042),g.at(-w,L*.42,z+.012)],[(0,1,2),(1,3,2),(2,3,4),(2,4,0)],pick(iStems))
  mt=pick(iFlora[:3]if k!=2 else iFlora)
  for j in range(8):
   a=j*2.44+1.134*h;h0=H-.065+.0113*j
   x1=x+dx+.009*cos(a);y1=y+dy+.009*sin(a)
   tube(x1,y1,h0,.0038,.021,mt,6,.0098)
   tube(x1,y1,h0+.021,.0098,.006,pick(iFlora[:4]),6,.0113)
spires=[prefab('华天楼 · 一串红花序',spireCluster,k) for k in range(3)]
def iFlowerbed(f,x,y,w,d,z):
 bed(f,x,y,w,d,z,earth,.121,iStone)
 p=round(w/.377);q=round(d/.364)
 for j in range(p):
  for k in range(q):
   a=f.off(x+w*((j+.5)/p-.5),y+d*((k+.5)/q-.5),U(-.68,.68))
   place('华天楼 · 路旁花丛',pick(spires),a,z,(.971,.972,U(.79,1.086)))
def iPlaza():
 f=hallH
 f(0,-16.82,.009,68.408,33.66,.107,iTile)
 for q in [-1,1]:
  # A straight sightline from the path to the south-facing bust and hall entrance.
  f(q*6.391,-18.014,.116,.29,31.233,.006,gran)
  f(q*12.458,-17.421,.116,.711,32.311,.005,iPavers)
  iFlowerbed(f,q*5.746,-14.216,1.872,12.738,.139)
  for k in range(3):
   v=-19.173+k*5.062
   h=[9.117,8.374,8.996][k]+U(-.644,.458)
   plant(*f.xy(q*5.951,v),h,.139,.724,k%2)
   tube(*f.xy(q*5.951,v),.143,.125,1.066,white,14,.099)
  bed(f,q*21.608,-11.311,14.623,14.929,.136,green,.524,iStone)
  bed(f,q*22.071,-25.835,14.478,8.521,.136,green,.481,gran)
  for k in range(4):
   y=-16.812+3.821*k
   plant(*f.xy(q*17.07,y),U(6.14,9.21),.143,.764,0)
   plant(*f.xy(q*24.626,y+.465),U(7.41,10.77),.143,.871)
   for n1 in range(3):plant(*f.xy(q*(15.42+U(.03,.579)),y+1.172*n1),U(.65,1.16),.138,1.395,3)
  for k in range(5):
   plant(*f.xy(q*(16.733+2.651*k),-24.218+U(-.941,.311)),U(5.07,7.537),.139,.641,pick([1,0,0]))
  for k in range(3):
   bench(f.off(q*13.59,-7.427-4.765*k,-q*pi/2),.117)
  bin2(f.off(q*12.799,-4.378,-q*pi/2),.117)
  grate(f,q*9,-9.852,.119,.236,12.253)
  # Open avenue to the six-storey glass vestibule.
 x=217.29
 islab(199.311,254.773,210.112,279.491,.017,.085,iTile)
 for q in [-1,1]:
  islab(x+q*6.78-.34,x+q*6.78+.34,210.527,271.113,.102,.008,iPavers)
 for j in range(3):
  yy=224.19+j*16.235
  bed(Face(234.151,yy),0,0,12.76,13.48,.134,green,.783,gran)
  for v in [-4.226,-.269,3.834]:
   for u in [-3.537,3.466]:plant(234.151+u,yy+v,U(5.199,9.654),.135,.775,pick([1,0,0]))
  for k in range(10):plant(229.166+U(-.221,.313),yy+(k-4.5)*1.087,U(.644,1.126),.141,1.226,3)
  if j==0:continue
  bed(Face(203.66,yy),.0,.0,5.545,13.131,.129,green,.735,gran)
  for v in [-3.242,2.995]:
   plant(203.94+U(-.612,.181),yy+v,U(5.654,8.402),.131,.761)
  bench(Face(207.167,yy,pi/2),.102,2.357)
 # Replant buffers to the north and west without encroaching on the diagonal arcade or entries.
 for k in range(10):
  plant(128.176+U(-.775,1.193),233.427+k*6.32,U(7.352,10.693),.001,.792,pick([1,0,0]))
 for j in range(7):
  for k in range(6):
   x=130.955+7.74*j;y=306.684+7.571*k
   if 140<x<167 and 320<y<335:continue
   if j>5 and k in (1,2,3):continue
   plant(x+U(-1.227,1.32),y+U(-1.281,1.731),U(6.66,11.78),.003,.943,pick([1,0,0]))
 for i in range(7):
  for j in range(4):
   x=248.533+j*.067;y=228.392+i*12.668+j*2.981
   if y<277:plant(x+U(-1.02,1.036),y,U(6.88,9.715),.103,.636)
 flush('信息学馆 · 南广场、步道、街具和花池')
iPlaza()
