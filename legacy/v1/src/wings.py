def door(x,y,z,a,tag=''):
 f=frame(x,y,a)
 for j in [-1,1]:f(.954*j,0,z,.069,.142,2.383,steelD)
 f(0,0,z+2.351,1.97,.142,.073,steelD)
 for j in [-1,1]:
  f(j*.46,.021,z,.917,.049,2.341,window)
  f(j*.46,-.004,z+.87,.917,.024,.136,gray)
  f(j*.134,-.079,z+.64,.036,.039,.777,steel)
  f(j*.445,-.007,z+.047,.922,.027,.13,steelD)
 if tag:label(x,y,z+2.66,tag,.179,ceramic,a)
def wallwithdoor(x,y,z,w,h,a,tag):
 f=frame(x,y,a)
 for j in [-1,1]:
  f(j*(w/4+.48),0,z,w/2-.96,.227,h,plaster)
 f(0,0,z+2.37,1.92,.227,h-2.37,plaster)
 f(0,-.115,z+2.43,1.744,.072,.443,blue)
 door(*localpt(x,y,a,0,-.155),z,a,tag)
def lighting(k,z,ceiling,level):
 for x in np.arange(-42.5,43,4.25):
  if abs(x)<13:continue
  for y0 in (16.15,22.85,30.75,38.42,43.51):
   y=k*y0;box(x,y,ceiling-.096,.188,4.09,.094,gray)
   box(x,y,ceiling-.112,.143,4.061,.017,neon)
   if y0<43:box(x,y,ceiling-.115,.184,.031,.024,steelD)
  for y in [17.6,37.58]:vent(x+1.41,k*y,ceiling,.632,.632)
 for r in [-1,1]:
  for x in [18.5,29.25,40.5]:
   for y in [18,30.4,41.31]:
    p=282 if level>=2 else 236
    areaL(r*x,y*k,ceiling-.179,p,9.5,8.9,(1,.87,.697))
  if level>=2:
   for x in [17,25.7,32.6]:
    areaL(r*x,k*12.66,ceiling-.15,143,5.21,2.1,(1,.69,.399))
  for u in [21,25,29,33,37,41]:
   if level>=2:
    down(r*4.44,k*u,ceiling)
 for u in [18.3,28.23,38.5]:
  areaL(0,k*u,ceiling-.147,261,10,8.41,(1,.789,.542))
def screenbay(x,y,z,a=0):
 f=frame(x,y,a)
 f(0,0,z,.306,.171,.022,gray);f(0,0,z,.062,.06,.238,gray)
 f(0,0,z+.179,.544,.052,.333,steelD)
 f(0,-.026,z+.194,.513,.01,.307,screen)
 f(0,-.216,z,.389,.136,.023,black)
 f(.276,-.224,z,.059,.096,.036,ink)
def rowtable(x,y,z,a):
 repeat(table,x,y,z,a)
 for k in [-1,1]:
  for j in [-1,1]:
   seat(*localpt(x,y,a,k*.399,j*.793),z,a+pi if j>0 else a)
   screenbay(*localpt(x,y,a,k*.399,j*.126),z+.762,a+pi if j>0 else a)
def signpost(x,y,z,txt,sub,a=0):
 f=frame(x,y,a);f(0,0,z,1.54,.096,.54,blue)
 for dx in [-.6,.6]:f(dx,0,z+.54,.014,.014,.681,steel)
 label(*localpt(x,y,a,0,-.054),z+.318,txt,.162,ceramic,a)
 label(*localpt(x,y,a,0,-.054),z+.12,sub,.083,ceramic,a)
def booth(x,y,z,a):
 f=frame(x,y,a)
 for j in [-1,1]:
  f(.965*j,0,z+.015,.663,1.723,.337,oakx);f(.965*j,0,z+.349,.669,1.739,.127,pblue)
  f(1.239*j,0,z+.454,.148,1.737,.498,sand)
 f(0,0,z+.675,.748,1.485,.051,marble)
 f(0,0,z,.165,.625,.676,steelD)
 clutter(x,y,z+.73,a+pi/2,.86)
def room_ceil(x,y,z,w,h,depth):
 box(x,y,z+h-.155,w,depth,.155,plaster)
 for i in [-.3,0,.3]:
  box(x+i*w,y,z+h-.203,.158,depth-.48,.053,neon)
def closed(x,y,z,w,h,d,a,tag):
 f=frame(x,y,a)
 for j in [-1,1]:f(w*.5*j,0,z,.149,d,h,plaster)
 f(0,d*.5,z,w,.143,h,plaster)
 wallwithdoor(*localpt(x,y,a,0,-d*.5),z,w,h,a,tag)
 desk(x,y,z,a)
for level in [2,3,4]:
 col('18'+['C  三层 · 社科藏书','D  四层 · 科技藏书','E  五层 · 科图法与专题阅览'][level-2])
 z=Z[level];ceiling=Z[level+1]-(.34 if level<4 else .18)
 for k in [-1,1]:
  lighting(k,z,ceiling,level)
  counter(0,k*16.38,z,0 if k>0 else pi)
  for r in [-1,1]:
   q={(1,1):2,(1,-1):1,(-1,-1):0,(-1,1):3}[(r,k)]
   title=[['中文社科图书']*4,['中文科技图书']*3+['经济管理图书'],['科图法藏书']*3+['外文图书']][level-2][q]
   txt=[['A - D','D, E, G','G - I','I - K'],['N - TN','TP','TQ - Z','F'],['01 - 36','37 - 72','73 - 98','00 - 98']][level-2][q]
   code='ABCD'[q]+str(level+1)+'01'
   signpost(16.67*r,14.326*k,ceiling-1.218,title,code+'    /    '+txt,pi if k<0 else 0)
   for row in [18.77,23.28,30.21,34.68]:
    for dx in [16.07+i*1.845 for i in range(11)]:
     if (level==4 and row==34.68 and k==1) or (level==4 and k==1 and r==-1 and dx>26.55):continue
     if row in [18.77,34.68] and min(abs(dx-t) for t in [21.8,30.3])<.766:continue
     if row==30.21 and abs(dx-21.8)<.67:continue
     stack(dx*r,row*k,z)
   # The full-height and low perimeter reading bays
   for d0 in [16.48,20.78,25.06,29.53,33.88,38.26,42.6]:
    for xx in [37.03,41.36]:
     if level==4 and d0>37:continue
     if abs(d0-44.11)<2 or (xx==37.03 and d0==38.26 and level==4):continue
     desk(xx*r,d0*k,z)
   if level!=4:
    for d0 in [16.26,20.72,24.86,29.49,33.36]:
     for y0 in [38.21,42.38]:desk(r*d0,k*y0,z,pi*.5)
   else:
    if k>0:
     closed(r*23.36,41.52,z,29.54,4.51,7.522,0,'古籍阅览' if r<0 else '东大文库')
     label(r*23.36,37.551,z+2.286,'D502' if r<0 else 'C503',.111,brass)
     for dx in [12.569,17.886,27.593,34.495]:
      desk(r*dx,41.55,z)
     for dx in [10,14.4,19.66,26.77,29.9,35.22]:stack(r*dx,44.49,z,pi/2)
    elif r<0:
     closed(-25.32,-41.903,z,25.336,4.51,7.452,pi,'综合办公室')
     closed(-10.54,-41.903,z,4.02,4.51,7.452,pi,'办公室')
     for dx in [-33.35,-29.1,-20.34,-15.48]:rowtable(dx,-41.86,z,0)
    else:
     for n,(a0,b0) in enumerate(zip([8.466,12.72,16.95,21.12,25.35,29.56],[12.72,16.95,21.12,25.35,29.56,37.98])):
      closed((a0+b0)/2,-41.903,z,b0-a0-.031,4.51,7.452,pi,'研修室' if n else '办公室')
      label((a0+b0)/2,-37.978,z+2.265,'B50'+str(n+3),.114,brass,pi)
    if k==1 and r==-1:
     for d0 in [17.9,22.63,25.74,31.88,35.59]:desk(-32.14,d0,z)
   plant(13.68*r,k*12.59,z,2);plant(36.95*r,k*13.46,z,3)
   plant(42.044*r,k*14.39,z,2)
   for jj in [0,1,2]:desk((r*(2.2+2.386*jj)),k*24,z)
   for d0 in [20.16,28.11,31.86,35.51]:
    for dx in [2.14,5.793]:
     if d0==31.86:rowtable(r*dx,k*d0,z,0)
     else:desk(r*dx,k*d0,z)
   for h in [18.78,31.69,37.37]:
    plant(8.28*r,k*h,z,pick([0,2,3]))
   for v in [39.1,42.77]:
    seat(5.17*r,k*v,z,r*pi*.5)
  for x in [-2,2]:plant(x,k*14.567,z,2)
  # secondary ceiling lamps behind the balustrades
  for x in [-7.32,-2.32,2.32,7.32]:
   for y0 in [17.6,26,35.59,40.4]:box(x,k*y0,ceiling-.054,.17,3.776,.05,neon)
  flush('开架区 · 顶棚灯排、检索台、楼层标识',.002)
# 2F: A reading area / B periodicals / C media / D information commons
col('18B  二层 · 阅览、期刊、信息共享与创客空间')
z=Z[1];ceiling=Z[2]-.34
for k in [-1,1]:
 lighting(k,z,ceiling,1)
 for r in [-1,1]:
  a=0 if k>0 else pi
  title=('信息共享空间' if r<0 else '多媒体与创客空间') if k>0 else ('阅览区' if r<0 else '学术期刊阅览区')
  signpost(16.37*r,16.925*k,ceiling-1.219,title,['A201','B201','D201','C201'][int((k+1)+(r+1)*.5)],a)
  for col0 in range(7):
   x=r*(16.321+3.859*col0)
   for row in range(6):
    y=k*(18.63+4.19*row)
    if min(abs(x-r*x1) for x1 in (21.8,30.3,38.8))<1.25 and min(abs(y-k*y1) for y1 in (18.65,27.36,36.3))<1.46:continue
    if k<0 and r>0 and col0<3:
     stack(x,y,z)
    elif k>0 and r<0:rowtable(x,y,z,0)
    elif k>0 and r>0:booth(x,y,z,pi/2)
    else:desk(x,y,z,0)
  for x in [14.2,38.4]:plant(r*x,14.976*k,z,3)
  for g in [-1,1]:
   for h in [23.87,32.43,38.44]:desk(g*43.55,k*h,z,pi/2) if r==1 else None
  flush('公共阅览区 · 计算机与期刊陈列',.0025)
# Ground-level teaching, cafe and exhibition spaces outside the auditorium.
col('18F  首层 · 阅读区、研修室、咖啡书吧与展示交流')
z=1;ceiling=Z[1]-.34
for k in [-1,1]:
 lighting(k,z,ceiling,0)
 for r in [-1,1]:
  a=0 if k==1 else pi
  title=('咖啡书吧' if r==-1 else '展示交流区') if k==1 else ('阅览区' if r==-1 else '教师研修室')
  wallwithdoor(r*27.29,k*12.118,z,36.91,4.51,a,title)
  for y0 in [18.72,23.91,29.2,34.59,39.51]:
   for x0 in [15.07,19.78,24.41,29.03,33.56,38.09,42.54]:
    if min(abs(x0-t)for t in [21.8,30.3,38.8])<1.3 and min(abs(y0-t)for t in [18.65,27.36,36.3])<1.49:continue
    if k<0:
     if r<0 and x0<17:stack(x0*r,y0*k,z)
     elif r==1 and x0<17:plant(x0*r,y0*k,z,2)
     else:desk(x0*r,y0*k,z,a)
    elif r<0:
     if x0==19.78:stack(-x0,y0,z)
     else:booth(-x0,y0,z,0)
    else:
     if x0>37:
      desk(x0,y0,z)
     elif x0 in [19.78,29.03]:
      if x0==19.78 and y0==18.72:x0-=.693
      box(x0,y0,z,4.08,.166,2.971,wood);box(x0,y0-.109,z+.546,3.738,.072,2.184,marble)
      label(x0,y0-.155,z+2.231,'东北大学',.284,ink)
      for q in range(3):box(x0+1.131*(q-1),y0-.16,z+.913,.962,.017,.817,[red,mint,blue][q])
  if r==-1 and k==1:counter(-31,15.46,z,pi)
  for x0 in [13.34,27.04,39.21]:plant(x0*r,13.59*k,z,2)
  for y0 in [16,27,37]:box(33.917*r,y0*k,z,.392,.392,4.5,con)
  flush('首层各区 · 桌椅、书吧与展板',.002)
for k in [-1,1]:
 for x in [22,33,42]:
  areaL(x*k,0,5.01,294,6,15,(1,.784,.518))
  for y in range(-9,10,3):down(x*k,y,5.505)
 for g in [-1,1]:plant(k*41.288,g*5,1,2)
# Tiered public lecture room, with central stage, rows of upholstered chairs and two aisles
col('18G  首层 · 报告厅与舞台')
for k in [-1,1]:
 box(0,k*11.774,1,23.54,.415,4.512,walnut)
 box(k*11.786,0,1,.28,10.38,4.51,walnut)
 for d in [-1,1]:
  wallwithdoor(k*11.782,d*8.428,1,6.51,4.51,k*pi/2,'报告厅')
 for j in range(14):
  box(k*11.601,-4.971+j*.756,1,.07,.65,4.54,wood)
 box(k*7.944,10.967,1.26,.44,.44,3.764,walnut)
 for i in range(6):box(k*7.2,10.9,1.45+i*.547,.113,.1,.513,oakx)
box(0,9.099,1,19.45,4.913,.458,oakx);box(0,10.682,1.834,7.46,.149,3.358,black)
box(0,10.595,1.883,7.311,.041,3.251,sign)
box(-5.49,8.619,1.454,.821,.614,1.093,walnut)
for k in [-1,1]:
 for i in range(3):box(k*8.26,5.96+i*.271,1,2.48,.273,.153*(i+1),oakx)
for j in range(19):
 y=5.411-.875*j;rr=1.+.081*j
 box(0,y,1,22.961,.875,.012+.081*j,brown)
 for k in [-1,1]:
  for i in range(16):
   if j<4 and i==15:continue
   x=(i+.5)*.581+(.0 if i<=6 else 1.256)
   repeat(hall,k*x,y,rr+.012)
for y0 in [-9,-4,1,6,10]:
 for x0 in [-8,-4,0,4,8]:
  box(x0,y0,5.446,2.818,.164,.061,tape)
 areaL(0,y0,5.27,362,19.87,3,(1,.774,.524))
flush('分层坐席、舞台与投影幕',.003)
s['library_volumes']=bookcount
print('BOOKS',bookcount,flush=True)

