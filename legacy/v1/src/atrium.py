col('17A  中庭 · 锯齿天窗与混凝土梁')
def section(x,q,length,material):
 if area(q)<0:q=q[::-1]
 n=len(q)
 B.add([(x+u,v,z)for v in [-length,length]for u,z in q],
 [tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(j,j+n,n+(j+1)%n,(j+1)%n) for j in range(n)],material)
pitch=70/17
for j in range(18):
 x=-35+j*pitch
 # deep section, with tall staggered upstands for indirect daylight
 half=min(12.78,bounds(x)+1.4)
 section(x,[(-.26,24.04),(.26,24.04),(.26,25.443),(.32,25.698),(.581,25.989),(1.926,27.333),(1.926,27.69),(.046,26.62),(-.046,26.62),(-1.918,27.69),(-1.918,27.335),(-.545,25.941),(-.308,25.67),(-.26,25.35)],half,con)
 box(x,0,26.469,.41,half*2,.273,gray)
 if j==17:continue
 u=x+pitch*.5;h=bounds(u)+.81
 box(u,0,27.527,.489,h*2,.043,window)
 # clerestory covers a second slot above one of the inclined wings
 for c in [-1,1]:box(u+c*.177,0,27.522,.042,h*2,.087,steelD)
 for y in spans(-h,h,1.4):box(u,y,27.597,.386,.04,.038,steelD)
 areaL(u,0,26.91,252,.3,2*h-1,(.34,.59,1.0))
for k in [-1,1]:
 for a,b in [(-35,-13),(-13,13),(13,35)]:
  p=[(u,k*w)for u,w in [(a,bounds(a)+.02),(b,bounds(b)+.02),(b,16.75),(a,16.75)]]
  poly(p,24.46,plaster,.375)
  segment(p[0],p[1],24.35,.253,3.38,con)
 box(k*34.94,0,26.29,.17,23.24,2.27,gray)
 box(k*34.868,0,10.89,.144,23.02,.156,steelD)
 for y in np.arange(-5,6)*31/16:
  cyl((k*34.61,y,11.23),(k*34.987,y,12.331),.033,steelD,12)
  box(k*34.86,y,10.93,.362,.089,15.37,steelD)
 for h in [10.88+3.52*i for i in range(5)]:box(k*34.862,0,h,.315,22.87,.085,steelD)
 areaL(k*34.23,0,19.075,1165,18,10,(.684,.861,1),(0,0,11))
flush('中庭 · 连续混凝土 Y 梁及天窗压框',.009)
col('17B  中庭 · 页岩陶土砖与深窗洞')
def centre_wall(k):
 a=0 if k>0 else pi;v=k*8.12
 f=frame(0,v,a)
 def panel(lo,hi,z,t):
  f((lo+hi)/2,.208,z,hi-lo,.416,t-z,masonry)
  face(*localpt(0,v,a,(lo+hi)/2,0),a,hi-lo,z,t)
 for j in [-1,1]:
  panel(j*10.555-2.445,j*10.555+2.445,9.627,24.56)
  for d in [0,1]:
   z=Z[2+d]
   f(j*8.278,2.527,z,.32,4.811,3.957 if d==0 else 8.71,masonry)
   face(*localpt(0,v,a,j*8.106,2.695),a-j*pi/2,4.89,z,z+(3.92 if d==0 else 8.54))
 panel(-8.11,8.11,9.663,Z[2])
 panel(-8.11,8.11,14.07,Z[3])
 f(0,.298,13.778,16.213,.764,.302,con)
 f(0,2.35,13.78,16.203,3.78,1.416,plaster)
 f(0,3.095,18.85,14.182,2.494,.939,plaster)
 f(0,2.79,24.151,16.203,1.137,.137,plaster)
 # top bridge is set back from the facade
 f(0,1.948,Z[4]-1.13,14.09,.215,1.126,masonry)
 face(*localpt(0,v,a,0,1.834),a,14.08,Z[4]-1.131,Z[4])
 f(0,1.982,Z[4]-1.273,14.21,.423,.149,con)
 f(0,1.661,24.151,16.234,3.347,.312,plaster)
 for t in [2,3,4]:
  level=Z[t]
  start=.175 if t!=4 else 2.042
  w=16.18 if t!=4 else 13.88
  linebar(localpt(0,v,a,-w*.5,start),localpt(0,v,a,w*.5,start),level)
  for x in np.linspace(-7.22,7.22,8):
   z=[13.78,18.85,24.151][t-2]
   down(*localpt(0,v,a,x,(1.55 if t==2 else (2.19 if t==3 else 2.79))),z)
  areaL(0,v+k*(2.422 if t!=4 else 3.67),[13.58,18.62,23.979][t-2],383,13,2.4)
 # suspended plenum, linear air nozzles underneath
 f(0,.222,8.798,26.04,.625,.843,con)
 for u in np.arange(-12.56,12.7,1.57):
  for off,r,mt in [(-.095,.133,gray),(-.117,.108,plaster),(-.158,.081,ink),(-.166,.062,black)]:
   p=localpt(0,v,a,u,off)
   q=localpt(0,v,a,u,off-.018)
   cyl((*p,9.192),(*q,9.192),r,mt,22)
   if mt==black:f(u,off+.018,9.144,.084,.009,.092,black)
def pier_wall(sx,sy):
 # tapered edge of the reading wings
 l,r=13,35
 t0=(sx*l,sy*bounds(l));t1=(sx*r,sy*bounds(r))
 if sx!=sy:t0,t1=t1,t0
 ang=atan2(t1[1]-t0[1],t1[0]-t0[0]);L=math.dist(t0,t1)
 f=frame(*t0,ang)
 def piece(u,v,z,h):
  if v-u<.01:return
  f((u+v)/2,.41,z,v-u,.82,h,masonry)
  face(*localpt(*t0,ang,(u+v)/2,0),ang,v-u,z,z+h)
 # openings have full masonry returns
 bays=[(u,u+2.30) for u in [.72,5.28,11.78,16.26,19.69]]
 if sx!=sy:bays=[(L-r,L-l)for l,r in bays[::-1]]
 last=0
 for i,(l,r) in enumerate(bays):
  piece(last,l,9.694,14.864);last=r
  for t in [2,3,4]:
   z=Z[t];c=(l+r)/2
   xpair=sorted(abs(localpt(*t0,ang,u,0)[0])for u in (l,r))
   closed=not ((t==2 and 20.6<=xpair[0] and xpair[1]<=35) or (t==3 and 23.98<=xpair[0] and xpair[1]<=29.67))
   piece(l,r,z+3.547,Z[t+1]-z-3.547)
   f(c,.442,z+3.36,r-l+.044,1.022,.199,con)
   for e,j in [(l,1),(r,-1)]:
    face(*localpt(*t0,ang,e,.414),ang+pi*j/2,.827,z,z+3.357)
   if closed:
    linebar(localpt(*t0,ang,l,.134),localpt(*t0,ang,r,.134),z,chairs=True)
   down(*localpt(*t0,ang,c,.522),z+3.351)
  piece(l,r,9.694,Z[2]-9.694)
 piece(last,L,9.694,14.864)
 f(L/2,.251,8.798,L,.564,.918,con)
 for u in spans(0,L,1.52):
  cyl((*localpt(*t0,ang,u,-.043),9.195),(*localpt(*t0,ang,u,-.134),9.195),.125,gray,16)
  f(u,-.127,9.108,.164,.026,.176,black)
for k in [-1,1]:
 centre_wall(k)
 for e in [-1,1]:pier_wall(e,k)
 flush('观景洞口 · 砖面、侧壁、窗头与风口')
print('INTERIOR BRICKS',bricks,flush=True)
col('17C  中庭 · 读书平台与端部休闲区')
def sofa(x,y,z,a):
 arcwall(x,y,z+.031,1.303,.692,.314,a-1.137,a+1.137,wood2,58)
 arcwall(x,y,z+.105,1.635,.079,.832,a-1.137,a+1.137,oak3,58)
 arcwall(x,y,z+.337,1.274,.635,.123,a-1.118,a+1.118,sand,58)
 arcwall(x,y,z+.442,1.521,.151,.452,a-1.093,a+1.093,pblue,58)
 for k in [-1,1]:
  u=a+k*1.112;box(x+1.289*cos(u),y+1.289*sin(u),z+.145,.669,.086,.669,oak3,u)
 tube(x,y,z,.375,.024,steelD,36);tube(x,y,z+.022,.061,.567,steel,22);tube(x,y,z+.586,.68,.046,oakx,68)
 clutter(x,y,z+.634,a+pi/2,.91)
for k in [-1,1]:
 # two end decks at 3F, one narrower crossing per end at 4F
 for level,x0,x1 in [(2,20.6,35),(3,23.98,29.67)]:
  z=Z[level];w=bounds(x0)*2
  linebar((x0*k,k*w*.5),(x0*k,-k*w*.5),z)
  box(k*(x0+.134),0,z-.637,.322,w,.632,masonry)
  face(x0*k,0,-k*pi/2,w,z-.621,z-.01)
  box(k*(x0+.087),0,z-.847,.227,w,.216,plaster)
  box(k*x0,0,z-.75,.019,w,.102,steelD)
  for y in np.arange(-w*.468,w*.468,.081):box(k*(x0-.017),y,z-.814,.046,.028,.139,gray)
  if level==3:
   span1=2*bounds(x1)
   box(k*(x1-.144),0,z-.643,.303,span1,.64,masonry)
   face(k*x1,0,k*pi/2,span1,z-.626,z-.012)
   box(k*(x1-.084),0,z-.849,.21,span1,.223,plaster)
   box(k*x1,0,z-.769,.026,span1,.129,steelD)
   for y in np.arange(-span1*.489,span1*.489,.078):box(k*(x1+.023),y,z-.817,.041,.022,.137,gray)
   linebar((k*x1,-k*bounds(x1)),(k*x1,k*bounds(x1)),z,chairs=False)
   for y in np.linspace(-9,9,7):
    for x in [24.74,26.83,28.94]:down(x*k,y,z-.58,.114)
    vent(k*27.18,y+.8,z-.58,.526,.526)
   areaL(26.66*k,0,14.82,547,4.61,18)
   for y in [-6,2]:plant(28.86*k,y,z,2)
  else:
   for j in range(3):sofa(k*31.21,-5.86+j*5.75,z,pi if k>0 else 0)
   for y in np.arange(-8.7,9.0,2.35):
    x=k*33.97
    box(x,y,z+.089,.899,1.494,.363,oak3)
    box(x,y,z+.404,.733,1.404,.116,sand)
    box(x+.386*k,y,z+.449,.156,1.494,.437,pred)
    for u in [-1,1]:box(x,y+.714*u,z+.214,.902,.081,.484,oak3)
   for d in [-1,1]:
    plant(k*32.34,d*8.87,z,3);plant(k*26.99,d*6.33,z,2)
  flush('东西平台 · 长桌、弧形卡座及线形风口',.004)

