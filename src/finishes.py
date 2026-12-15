col('18H  图书馆 · 导览与建筑细部')
# Enclosed side services and circulation at level 2 beside the central hall
for k in [-1,1]:
 for j in [-1,1]:
  box(k*28.714,9.507*j,5.85,15.46,.23,4.62,plaster)
  wallwithdoor(k*28.7,j*12.814,5.85,15.677,4.49,pi if j>0 else 0,'备品库房')
  for q in [24.12,27.92,31.6]:
   box(q*k,j*6.32,5.94,.617,3.644,1.82,gray)
   for h in range(5):box(q*k,j*6.32,6.201+h*.31,.68,3.69,.032,plaster)
  # small doors in the outer wraparound passage
  box(k*40.752,j*12.65,5.85,9.136,.147,4.531,plaster)
  door(k*40.38,j*12.51,5.85,0 if j>0 else pi)
  for x in [38.64,43.64]:
   for y in [7.812,5.498,3.179,1.05]:
    box(k*x,j*y,5.85,1.19,1.83,1.06,plaster);box(k*x,j*y,6.92,1.19,1.83,.03,stone)
  for x in [25.4,32,39,44]:
   for y in [3.4,8.1]:
    down(x*k,j*y,10.271)
    areaL(x*k,j*y,9.957,83,4.75,4.9,(1,.877,.746))
 for j in [-1,1]:box(k*36.408,j*5.38,5.85,.217,8.75,4.561,plaster)
 # cap gaps behind the brick skins at the ends of high level reading rooms
 for j in [-1,1]:
  box(k*40.44,j*12.36,10.91,10.902,.168,13.783,masonry)
  box(k*45.589,14.154*j,10.91,.269,3.57,13.71,masonry)
  box(k*43.575,44.41*j,1,4.26,2.68,23.69,plaster)
 # physical sills and radiator cabinets in the reading wings
 for j in [-1,1]:
  for z in [10.94,15.53,20.12]:
   box(45.64*k,30.14*j,z-.41,.421,29.93,.994,plaster)
   box(45.64*k,30.14*j,z+.584,.578,29.93,.038,marble)
   box(45.852*k,30.14*j,z-.41,.055,29.93,.435,steelD)
   box(22.65*k,45.556*j,z-.41,45.296,.48,1.013,plaster)
   box(22.65*k,45.556*j,z+.603,45.296,.54,.04,marble)
   box(22.65*k,45.813*j,z-.409,45.296,.047,.452,steelD)
   for u in range(6):
    x=k*45.271;y=j*(20.318+u*4.13)
    for e in [-1,1]:box(x,y+1.06*e,z,.11,.137,.113,gray)
    box(x,y,z+.084,.193,2.67,.412,plaster)
    box(x,y,z+.51,.259,2.71,.033,marble)
    for n in range(14):box(x,y-1.178+n*.18,z+.543,.112,.056,.008,gray)
 # floor borders on the lower level and entrance display
 for j in range(15):
  for i in range(16):
   box(i-7.5,k*(26.04+j*1.28),1.001,.997,1.276,.008,pick(mats))
 for x in [-5.41,5.41]:
  box(x,k*35,1.009,.18,18.84,.009,rim)
 for j in [-1,1]:
  face(j*7.9,k*20.83,-pi/2 if j==1 else pi/2,14.114,1.01,10.51)
  for pos in [16.118,21.433,27.201,34.21,40.713]:
   for a0 in [.084,.15]:box(7.701*j,k*pos,10.53,.023,a0,.068,steelD)
 # map lightbox derived from the public four-zone layout. Both faces have readable headings.
 for d in [-1,1]:
  f=frame(0,27.819*k,pi if d==1 else 0)
  start=len(B.v);marks=[]
  f(0,-.37,1.436,2.664,.062,.847,sign)
  for q in range(6):
   center=(q-2.5)*.432
   for row in [-1,1]:
    for col0 in [-1,1]:
     f(center+col0*.086,-.409,1.894+row*.075,.158,.009,.137,[blue,mint,walnut,red][(col0+1)+(row+1)//2])
     for l in range(1+q%3):
      f(center+col0*(.039+l*.041),-.419,1.893+row*.076,.007,.005,.117,ceramic)
   f(center,-.418,1.894,.204 if q>=3 else .085,.014,.057+.026*(q%3),ceramic)
   marks.append((-center*d,1.521,['B1','1F','2F','3F','4F','5F'][q],.064))
   for j in range(5):f(center,-.411,1.587+j*.028,.251-.037*((j+q)%3),.006,.007,ink)
  marks.append((0,2.156,'东北大学图书馆   ·   浑南校区楼层分布',.082))
  def tilt(y,z):
   return 27.819*k+d*((y-.37)-(z-1.852)*.428),(z-1.852)*.921+(y-.37)*.428+1.852
  for n in range(start,len(B.v)):
   x0,y0,z0=B.v[n];B.v[n]=(x0,*tilt((y0-27.819*k)*d,z0))
   B.v[n]=(x0,B.v[n][1]+d*.315,B.v[n][2])
  for x0,z0,t0,sz in marks:
   y0,z0=tilt(.43,z0)
   lab=label(x0,y0+d*.315,z0,t0,sz,blue,pi if d>0 else 0)
   lab.rotation_euler.x-=.437
  for u in [-1,1]:
   f(u*1.643,-.25,1.114,.552,.071,1.456,sign)
   for j in range(17):f(u*1.643,-.304,1.435+j*.049,.392-.071*(j%3),.012,.011,ink)
   label(-d*u*1.643,27.819*k+.31*d,2.355,'Entrance Rules' if u<0 else 'Borrowing System',.052,blue,pi if d>0 else 0)
   label(-d*u*1.643,27.819*k+.31*d,2.467,'入馆须知' if u<0 else '借阅制度',.097,blue,pi if d>0 else 0)
 box(0,27.819*k,1.03,2.698,.162,1.207,ceramic)
 box(0,27.819*k,1.046,2.693,.896,.421,ceramic)
 box(0,27.819*k,1.018,3.891,.721,.068,blue)
 for j in [-1,1]:
  box(j*1.643,27.819*k,1.081,.557,.457,1.493,ceramic)
  box(j*5.54,30.16*k,10.151,2.56,.119,.471,blue)
  for u in [-1,1]:tube(j*5.54+.962*u,30.16*k,10.61,.018,.28,steel,10)
  label(j*5.54,30.238*k,10.394,'中央大厅',.173,sign,pi if k>0 else 0)
 # refine the backs of the information boards
 f=frame(k*4.14,k*3.188,-k*pi/2)
 f(0,.123,5.913,1.433,.021,1.027,oakx)
 for j in range(4):f(0,.145,6.151+j*.106,.991,.036,.018,gray)
 for j in [-1,1]:
  for q in range(3):
   box(k*19.371,j*(5.35+q*.513),5.86,.419,.249,.823,steelD)
   box(k*19.371,j*(5.35+q*.513),6.685,.424,.258,.055,gray)
   box(k*19.16,j*(5.35+q*.513),6.422,.031,.185,.077,dirgreen)
  for y in [8,9.23]:
   plant(k*19.277,j*y,5.867,2)
 # full-depth slatted soffits on ground floor
 for y in np.arange(-10.8,11,.28):
  box(k*16.76,y,5.424,7.426,.042,.089,oakx)
 for y in [-7,0,7]:
  box(k*15.54,y,5.345,3.681,.113,.073,tape)
  for x in [15.66,25.66,38.73]:
   box(x*k,y,1.002,3.619,.747,.281,wood)
   box(x*k,y,1.283,3.709,.801,.112,sand)
  plant(15.566*k,y+1.54,1,3)
 flush('入口地图灯箱、分区服务设施与收口',.0018)
# the auditorium has ribbed acoustic walls, a motorised lectern, control screen and individually framed lights
for x in [-11.348,11.348]:
 for j in range(131):
  y=10.135-j*.154
  if abs(abs(y)-8.428)>1.18:box(x,y,1.101,.042,.044,4.27,wood2)
for x in [-8,-4,0,4,8]:
 for y in [-9,-4,1,6,10]:
  box(x,y,5.496,2.93,.224,.018,steelD)
  for q in [-1,1]:box(x,y+.093*q,5.431,2.888,.021,.069,gray)
for y in [-7.56,-2.49,2.54,7.35]:
 box(0,y,5.475,22.78,.116,.042,gray)
 for x in [-6.15,6.15]:vent(x,y+.726,5.506,.712,.712)
for j in [-1,1]:
 box(7.53*j,8.786,1.462,2.268,.754,.746,walnut)
 box(7.53*j,8.786,2.207,2.319,.797,.058,oakx)
 for i in [-1,1]:seat(7.53*j+i*.521,9.53,1.464,pi)
box(-5.49,8.619,2.547,.926,.72,.051,steelD)
for j in [-1,1]:
 x=-5.49+j*.26
 cyl((x,8.41,2.589),(x,8.6,2.956),.014,black,12)
 cyl((x,8.6,2.956),(x,8.726,2.978),.023,steelD,16)
for x in [-8.88,8.88]:
 box(x,10.394,3.86,.676,.473,.914,steelD)
 for g in [-1,1]:
  cyl((x,10.143,4.311+g*.193),(x,10.121,4.311+g*.193),.152,black,24)
flush('报告厅 · 会议席与吸声顶棚',.003)

