col('18A  二层 · 中央大厅与问询台')
z=Z[1]
# lightly reflective stone with a dark stone border every eight tiles
box(0,0,z,41.06,25.3,.006,joint)
for j in range(-15,15):
 for i in range(-24,24):
  x=(i+.5)*.846;y=(j+.5)*.846
  m=rim if i%10==4 or j%9==4 else pick(mats)
  box(x,y,z+.006,.8435,.8435,.014,m)
for x in [-12.69,-4.23,4.23,12.69]:
 for y in [-11.42,-3.807,3.807,11.42]:box(x-.423,y,z+.019,.841,.84,.002,marble)
for k in [-1,1]:
 box(0,k*1.779,z+.019,8.67,.031,.027,steel)
 box(k*4.33,0,z+.019,.031,3.546,.027,steel)
box(0,0,z+.021,8.63,3.529,.018,grass)
for x,h in [(-3.5,3),(-2.68,2),(-1.63,1),(1.46,2),(2.92,3),(3.34,0)]:
 for _ in range(7):repeat(pick([ferns[0],ferns[1],ferns[4]]),x+U(-.548,.54),U(-.78,.82),z+.041,U(-pi,pi))
 repeat(ferns[h],x,U(-.53,.53),z+.041,U(-pi,pi))
for k in [-1,1]:
 for j in [-1,1]:
  for x in [7.87,12.46,16.044]:
   for q in range(7):repeat(pick([ferns[0],ferns[4],ferns[1]]),x*j+U(-.646,.65),k*(bounds(x)+.417)+U(-.32,.32),z+.331,U(-pi,pi))
   box(x*j,k*(bounds(x)+.417),z+.022,1.658,.76,.316,walnut)
   box(x*j,k*(bounds(x)+.417),z+.338,1.595,.711,.021,soil)
  for x in [5.46,14.64]:
   areaL(x*j,k*9.45,9.132,168,6,1.2)
  for y in [10.67]:down(j*8.86,y*k,10.596)
 for x in np.arange(-17,17.6,2.44):
  down(x,k*10.779,10.597) if bounds(x)<10.7 else None
 # central service desks under the wings
 for j in [-1,1]:counter(j*16.74,k*15.126,z,0 if k>0 else pi)
 for j in [-1,1]:plant(2.86*j,k*11.628,z,2)
# desk at the base of the east reading terrace
box(18.879,0,z+.024,1.209,9.33,.934,oakx)
box(18.861,0,z+.954,1.265,9.513,.074,marble)
box(18.253,0,z+.121,.034,9.12,.054,tape)
for g in [-1,0,1]:
 y=2.59*g
 box(18.945,y,z+1.028,.256,.34,.026,black);box(18.97,y,z+1.045,.061,.066,.244,steelD)
 box(18.93,y,z+1.21,.071,.563,.334,steelD)
 seat(19.892,y,z,pi/2)
for y in [-5.54,5.54]:
 plant(18.841,y,z+.018,3);plant(17.709,y,z+.025,0)
for g in [-1,1]:
 for i in range(-5,6):
  if i!=0:box(g*20.497,i*1.064,z+.109,.034,1.05,3.156,window)
  box(g*20.457,(i+.5)*1.064,z+.06,.114,.054,3.171,steelD)
  if abs(i)<=1:box(g*20.428,i*1.064,z+2.434,.083,1.085,.073,steelD)
  if abs(i)==1:box(g*20.377,i*.634,z+.902,.047,.052,.778,steel)
  if abs(i)>1:box(g*20.42,i*1.064,z+1.106,.018,1.066,.113,gray)
 for y0 in [-3.66,3.66]:
  plant(g*21.538,y0,z,3)
  box(g*23.66,y0,z,.66,.494,2.013,oakx)
  box(g*23.66,y0,z+1.78,.692,.53,.082,tape)
 for u in [22.48,26.24,30.39]:
  areaL(u*g,0,9.948,282,2.1,8.3,(.713,.847,1))
  box(u*g,0,10.05,.17,9.9,.234,neon)
 box(g*20.36,0,9.043,.221,12.94,1.043,blue)
 box(g*20.237,0,9.078,.032,8.188,.972,sign)
 label(g*20.212,0,9.689,'东北大学图书馆',.437,blue,-g*pi*.5)
 label(g*20.212,0,9.253,'NORTHEASTERN   UNIVERSITY   LIBRARY',.174,blue,-g*pi*.5)
 for fdir in [-1,1]:
  for row in range(4):
   box(g*20.233,fdir*5.24,9.209+.192*row,.032,1.51-row%2*.19,.04,screen)
 if g==1:
  for q in [-4,-2,2,4]:
   tube(17.615,q,z+.022,.218,.363,ceramic,24,.25)
   repeat(ferns[0],17.615,q,z+.377,U(-pi,pi))
 for k in [-1,1]:
  x=g*18.09;y=k*7.193
  box(x,y,z+.029,.482,.876,1.818,ceramic)
  box(x-g*.246,y,z+.872,.021,.762,.87,screen)
  box(x-g*.272,y,z+.81,.422,.72,.062,gray)
  down(x,y,10.447)
 areaL(g*18.11,0,10.162,521,2.46,14)
# floor directories
for k in [-1,1]:
 f=frame(k*4.14,k*3.188,-k*pi/2)
 f(0,0,z+.021,1.713,.498,.061,blue)
 f(0,0,z+.051,1.464,.236,.863,ceramic)
 f(0,-.146,z+.823,1.616,.21,.467,blue)
 label(k*3.876,k*3.188,z+1.145,'楼 层 导 览',.134,ceramic,-k*pi/2)
 label(k*3.876,k*3.188,z+.963,'FLOOR  GUIDE',.074,ceramic,-k*pi/2)
flush('米灰分格地面 · 中岛绿植与咨询服务台',.002)

