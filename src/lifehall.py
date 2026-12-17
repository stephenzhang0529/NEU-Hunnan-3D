"""Life Sciences B, an interior study of the stair hall in the university walk photographs."""
lhLight=varnish(modular('生命学馆 · 浅芝麻灰水磨石',(.457,.438,.399),(.107,.113,.109),1.166,.593,.0022,0,.109,False,rough=.206,relief=.00042),.317,.138)
lhDark=varnish(modular('生命学馆 · 深芝麻灰水磨石',(.245,.237,.232),(.091,.089,.085),1.166,.593,.0019,0,.119,False,rough=.278,relief=.00043),.213,.161)
lhSeal=shade('生命学馆 · 烤漆栏杆',(.172,.184,.199),.376,.421,.169,.068,.00026)
lhSide=shade('生命学馆 · 楼梯白粉刷',(.684,.666,.627),.681,.035,.081,.047,.00014)
lhLetter=shade('生命学馆 · 门廊题牌',(.039,.073,.133),.36,.29)
lhPort=timber_finish('生命学馆 · 暗红色护面',( .284,.083,.036),(23.,19.51,1.78),.293,.207)
lhSky=make('生命学馆 · 透光软膜',(.933,.956,1.),.446,emit=3.291)
def lhFlight(g,x0,sign,v,z,w,h,n,L):
 # Construct the load-bearing inclined slab separately from the tread nosings.
 x1=x0+sign*L
 a=x0-.121*sign;b=x1+.058*sign
 shape(g,[(a,z-.268),(b,z+h-.318),(b,z+h-.028),(a,z+.069)],v+w/2,w,lhSide)
 for j in range(n):
  x=x0+sign*(j+.5)*L/n;zz=z+h*(j+1)/n
  g(x,v,zz-h/n-.112,L/n+.002,w,.079+h/n,lhSide)
  g(x-.011*sign,v,zz-.038,L/n+.023,w+.005,.038,lhLight)
  for d in (.037,.054,.069):g(x-sign*(.5*L/n-d),v,zz-.001,.008,w-.068,.002,dh)
 for j,q in enumerate([-1,1]):
  y=v+q*(w/2-.042)
  p0=(x0,y,z+h/n+.971)
  p1=(x1,y,z+h+.971)
  g.pipe(p0,p1,.042,lhSeal,18)
  for k in range(n):
   x=x0+sign*(k+.21)*L/n;d=sign*(x-x0)/L
   zz=z+h*(k+1)/n
   g(x,y,zz,.051,.056,.984,lhSeal)
   for p in (.535,.854):g(x+(L/n*sign*(p-.21)),y,zz,.024,.026,.968+p*h/n,lhSeal)
   g(x,y,zz,.099,.104,.041,bkDrip)
  g.pipe((x0,y,z+.236),(x1,y,z+h+.196),.018,lhSeal,10)
def lhStairs(g):
 a=-1.807;b=-5.946;w=1.972
 bz=lfZ+.029;h=lfFloor*.5
 lhFlight(g,a,-1,6.947,bz,w,h,13,a-b)
 lhFlight(g,b,1,9.032,bz+h,w,h,13,a-b)
 g(b-.83,7.986,bz+h-.251,1.671,4.037,.221,lhSide)
 g(b-.83,7.986,bz+h-.034,1.688,4.058,.034,lhLight)
 bkRail(g.off(b-1.629,7.986,pi/2),0,0,bz+h,4.001,1.016,lhSeal,lhSeal)
 for i in (-1,1):bkRail(g,b-.83,7.986+1.973*i,bz+h,1.714,1.024,lhSeal,lhSeal)
 # A short upper landing opens to the gallery. Guard against the well on its free edge.
 g(a+.947,11.126,bz+2*h-.281,1.917,6.294,.254,lhSide)
 g(a+.947,11.126,bz+2*h-.037,1.912,6.277,.037,lhLight)
 bkRail(g,a+.948,8.024,bz+2*h,1.908,1.049,lhSeal,lhSeal)
 for x in [a+.033,a+1.846]:
  bkRail(g.off(x,12.031 if x<0 else 11.063,pi/2),0,0,bz+2*h,4.071 if x<0 else 6.132,1.053,lhSeal,lhSeal)
dh=shade('生命学馆 · 防滑铜条',(.263,.194,.117),.289,.72)

def lhHall(g):
 z=lfZ+.029;nextZ=lfLevel[1]+.029;top=lfLevel[2]-.307
 # Paired bands of two different grey granites continue below the balustrades.
 for k in range(18):
  x=(k-8.5)*1.111
  for j in range(15):
   v=(j+.5)*1.11+.212;w=1.104
   g(x,v,z-.035,w,1.106,.035,lhLight if k%2==0 else lhDark)
   g(x,v-.557,z-.016,1.111,.005,.016,bkInfill)
 for k in range(-9,10):g(k*1.111,8.413,z-.018,.007,16.45,.018,bkInfill)
 for i in (0,1):
  bz=z if not i else nextZ
  for q in (-1,1):
   side=g.off(q*10.019,7.958,-q*pi/2)
   trimmed_wall(side,-7.761,8.36,bz,lfLevel[i+1],[(4.014*q-1.221,4.014*q+1.221,bz,bz+2.69)],lhSide,.249,.018)
   entry(side,4.014*q,.077,bz,2.438,2.698,iron,bkTint,2.313)
   for k in [-5.222,-1.625,1.023]:
    bkDoor(side,k*q,-.014,bz,1.31,2.327)
    side(k*q,-.056,bz+2.451,.516,.046,.161,lhLetter)
   for a,b in [(-2.953,-.369),(.369,2.953)]:
    side((a+b)/2,-.066,bz+.121,b-a,.078,.394,apron)
    for j in range(33):side(a+.048+j*(b-a)/33,-.124,bz+.128,.049,.097,.368,bkSoffit)
  if i==0:continue
  # Gallery fascia, square cut-outs and side passage facing the stair.
  for q in (-1,1):
   x=q*8.802
   g(x,7.806,nextZ-.415,2.418,15.612,.409,lhSide)
   g(x,7.806,nextZ-.041,2.418,15.612,.041,lhLight)
   g(x,7.806,nextZ-.455,2.434,15.612,.044,lhSeal)
   bkRail(g.off(q*7.607,8.416,pi*.5),0,0,nextZ,11.399,1.065,lhSeal,lhSeal)
   for j in range(5):
    v=2.884+j*2.492
    ceiling_light(g,x,v,nextZ-.425,.343,.178)
    if j%2==1:fit_lamp('生命学馆 · 侧廊照明',g,x,v,nextZ-.495,41,.41,.224)
  for v in (1.544,15.324):
   g(0,v,nextZ-.42,15.171,2.512,.412,lhSide)
   g(0,v,nextZ-.04,15.171,2.512,.04,lhLight)
   g(0,v,nextZ-.469,15.19,2.523,.058,lhSeal)
  bkRail(g,0,2.779,nextZ,15.155,1.11,lhSeal,lhSeal)
  for l,r in [(-7.582,-1.771),(.082,7.582)]:bkRail(g,(l+r)/2,14.091,nextZ,r-l,1.11,lhSeal,lhSeal)
 # Two levels of square brick piers and warm protective wall panels with a 90 mm recessed toe.
 for x in [-7.263,2.552,7.244]:
  for v in [3.204,13.156]:
   g(x,v,z,.534,.527,top-z,lhPort)
   for j in range(6):
    for q in (-1,1):g(x+q*.259,v,z+.618+j*1.27,.028,.531,.009,lhSeal)
   g(x,v,z-.018,.561,.552,.133,dh)
   g(x,v,top-.132,.569,.577,.121,iron)
 # The opening extends into the rear hall and the second floor overlooks it on three sides.
 g(0,8.832,top-.309,20.036,17.387,.133,bkSoffit)
 for q in (-1,1):
  g(q*5.984,8.217,top-.386,8.052,16.213,.088,warmW)
  g(q*2.021,8.122,top-.523,.119,6.079,.238,lhSide)
  g(q*5.439,8.143,top-.399,.117,16.11,.018,lhSeal)
  for v in (1.965,4.252,6.576,8.883,11.233,13.494,15.632):
   g(q*5.419,v,top-.426,.238,.742,.051,iron)
   g(q*5.419,v,top-.431,.182,.627,.028,swingWhite)
   ceiling_light(g,8.813*q,v,top-.394,.269,.269)
 g(0,8.211,top-.389,4.012,5.897,.071,lhSky)
 for v in (5.223,11.213):g(0,v,top-.516,4.147,.132,.227,lhSide)
 fit_lamp('生命学馆 · 中庭顶光',g,0,8.211,top-.561,936.,3.813,5.743,(1.,.934,.847))
 for v in [3.073,10.681,15.611]:
  for q in (-1,1):fit_lamp('生命学馆 · 正白嵌灯',g,4.341*q,v,top-.509,192.,1.256,1.633,(1.,.962,.891))
 # Recessed route into the north annexe.
 back=g.off(0,15.939,pi)
 for k in range(2):
  bz=[z,nextZ][k]
  trimmed_wall(back,-10.,10.,bz,bz+4.165,[(-1.446,1.446,bz,bz+2.83)],lhSide,.174)
  entry(back,0,.119,bz,2.89,2.821,iron,bkTint,2.334)
  for q in (-1,1):
   bkDoor(back,6.762*q,0,bz,1.101,2.362)
   plate_trim(back,q*4.046,-.094,bz+1.743,2.672,1.063,steelSheet,steelTurn,.001,.021,.0,.0127)
   back(q*4.046,-.094,bz+1.311,2.492,.034,.869,lfGreen)
   for j in range(3):
    xt=q*4.046+(j-1)*.804
    back(xt,-.114,bz+1.33,.726,.021,.79,white)
    for r in range(7):back(xt,-.129,bz+1.511+r*.064,.577,.01,.015,bkDrip)
  back(0,-.032,bz+2.994,.531,.094,.172,lhLetter)
  back.label('安全出口',0,-.083,bz+2.999,.108,white,.001,'生命学馆 · 通道指引')
 for k in (1,2,3):
  for q in (-1,1):
   g(7.209*q,5.632+k*1.968,z,.377,.372,.318,dkgran)
   g(7.209*q,5.632+k*1.968,z+.304,.439,.426,.122,oak)
 # stair head and landing are aligned to the central upper well
 lhStairs(g)
 flush('生命学馆 · B座楼梯厅、灰白带状石地、上下回廊',.002)
lhHall(lfHub)
