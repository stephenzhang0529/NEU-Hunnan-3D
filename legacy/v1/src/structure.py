col('16A  图书馆 · 分层楼板与结构')
def slab(x0,x1,y0,y1,z,t=.34):
 block(x0,x1,y0,y1,z-t,t-.024,plaster)
 block(x0,x1,y0,y1,z-.024,.024,stone)
def deck(x0,x1,y0,y1,z,holes):
 xp=sorted({x0,x1,*[a for span in holes for a in span[:2]]})
 for a,b in zip(xp,xp[1:]):
  cy=y0
  for l,r,lo,hi in sorted(holes,key=lambda item:item[2]):
   if l<=a and b<=r:
    if cy<lo:slab(a,b,cy,lo,z)
    cy=hi
  if cy<y1:slab(a,b,cy,y1,z)
def bounds(x):return 8.12+max(0,abs(x)-13)*.135
def wing(x1,x2,k,z,t=.34):
 p=[(x1,k*bounds(x1)),(x2,k*bounds(x2)),(x2,k*15.6),(x1,k*15.6)]
 poly(p,z-t,plaster,t-.022);poly(p,z-.022,stone,.022)
for level in range(5):
 z=Z[level]
 if level==0:slab(-45.96,45.96,-45.88,45.88,z)
 elif level==1:
  deck(-45.96,45.96,-45.88,45.88,z,[(-7.92,7.92,-43.8,-13.55),(-7.92,7.92,13.55,43.8)])
 else:
  for k in [-1,1]:
   lo,hi=sorted((15.6*k,45.88*k))
   hl,hh=sorted((21.7*k,33.4*k));xl,xh=sorted((-9.4*k,-12.04*k))
   deck(-45.96,45.96,lo,hi,z,[(xl,xh,hl,hh)])
   for x1,x2 in [(-45.96,-13),(-13,13),(13,45.96)]:wing(x1,x2,k,z) if not (level==4 and x1==-13) else slab(-13,13,10.03*k,15.6*k,z)
   if level==2:
    p=[(k*x,y*bounds(x)) for x,y in [(20.6,-1),(35,-1),(35,1),(20.6,1)]]
    poly(p,z-.482,plaster,.458);poly(p,z-.024,stone,.024)
   if level==3:
    p=[(k*x,y*bounds(x))for x,y in [(23.98,-1),(29.67,-1),(29.67,1),(23.98,1)]]
    poly(p,z-.579,plaster,.555);poly(p,z-.024,stone,.024)
 for k in [-1,1]:
  for x in (-38.8,-30.3,-21.8,-13.3,13.3,21.8,30.3,38.8):
   for y in (18.65,27.36,36.3,44.53):
    box(x,k*y,z,.747,.747,Z[level+1]-z,con)
    box(x,k*y,z,.768,.768,.117,gray)
  if level==0:
   for x in [-1,1]:tube(x*29.4,k*4.2,z,.421,4.85,con,32)
  if level==2:
   for y in [-5.52,5.52]:tube(26.9*k,y,z,.421,4.59,con,42)
for k in [-1,1]:
 # inside reveals and continuous head of the two wing roofs
 box(0,k*31,24.61,91.56,29.96,.185,plaster)
 box(0,k*14.03,24.61,91.65,4.38,.24,plaster)
 box(k*40.4,0,10.28,11,31,.57,plaster)
 for j in range(5):
  z=Z[j];H=Z[j+1]-z
  for x in [-1,1]:
   box(44*x,44.11*k,z,3.68,3.42,H,plaster)
  box(0,45.56*k,z,14.3,.39,H,plaster) if j>=2 else None
  if j==1:box(0,45.56*k,z+1.55,14.3,.39,H-1.55,plaster)
 # vertical closure alongside top of east/west glazing
 for r in [-1,1]:
  box(k*40.35,13.97*r,10.78,10.85,.38,14,plaster)
  box(k*35.14,r*13.05,10.87,.293,4.84,16.8,masonry)
 # support walls below the projecting east and west gallery terraces
 for j in [-1,1]:box(k*20.72,7.912*j,5.85,.41,3.969,4.614,masonry)
 box(k*20.72,0,9.018,.41,11.99,1.446,masonry)
 for r in [-1,1]:box(k*32.66,r*12.83,5.85,25.49,.246,4.77,plaster)
flush('现浇楼板 · 中庭与楼梯留洞')
# grand paired stairs from the entrance level. Two flights and a generous central landing.
def straight(x,y0,y1,z0,z1,w,n,frameMat=steel,edgeMat=steel):
 dy=(y1-y0)/n;dz=(z1-z0)/n
 for j in range(n):
  y=y0+(j+.5)*dy;z=z0+(j+1)*dz
  box(x,y,z-.327,w,abs(dy)+.002,.306,stone)
  box(x,y,z-.021,w+.014,abs(dy)+.032,.021,marble)
  for t in [.026,.05]:box(x,y0+dy*j+copysign(t,dy),z,w,.011,.0017,rim)
 for edge in [-1,1]:
  u=x+edge*(w/2-.053)
  for j in range(0,n,3):
   v=y0+(j+.39)*dy;h=z0+dz*(j+.37)
   tube(u,v,h,.018,.974,frameMat,10)
  for ht in [.946,.958,.376]:cyl((u,y0,z0+ht),(u,y1,z1+ht),.029 if ht>.9 else .013,edgeMat,12)
def rail(a,b,z):
 for x,y in zip(np.linspace(a[0],b[0],7),np.linspace(a[1],b[1],7)):tube(x,y,z,.021,.973,steel,10)
 for ht in (.23,.45,.67,.958):cyl((*a,z+ht),(*b,z+ht),.034 if ht>.9 else .012,steel,12)
col('16B  图书馆 · 门厅大台阶与交通核')
for k in [-1,1]:
 for j in [-1,1]:
  x=5.117*j
  straight(x,25.48*k,20.32*k,1,3.425,5.337,16,steel,wood2)
  slab(x-2.669,x+2.669,k*20.32,k*18.71,3.425)
  straight(x,18.71*k,13.55*k,3.425,5.85,5.337,16,steel,wood2)
  for i in [x-2.617,x+2.617]:rail((i,20.32*k),(i,18.71*k),3.425)
  for p,q in [(13.472,28.311),(32.316,43.73)]:box(j*8.06,k*(p+q)/2,1,.31,q-p,9.59,masonry)
  box(j*8.06,k*30.314,4.1,.31,4.02,6.49,masonry)
  box(j*8.06,k*44.95,1,.31,2.58,9.59,masonry)
  for u in range(7):down(j*4.42,k*(16+u*4.48),10.59,.178)
  for u in range(4):areaL(j*4.29,k*(17+u*7.6),9.92,147,4.2,4.7,(.944,.964,1))
  for y in [28,39,43]:plant(6.92*j,k*y,1,3)
 slab(-2.45,2.45,13.55*k,16.705*k,5.85)
 rail((-2.44,16.55*k),(2.44,16.55*k),5.85)
 for j in [-1,1]:rail((j*2.4,13.61*k),(j*2.4,16.55*k),5.85)
 # hall backdrop between the stairs
 box(0,k*21.04,1,4.75,8.67,4.85,masonry)
 for j in [-1,1]:box(j*1.82,25.43*k,1,.115,.111,3.587,marble)
 box(0,25.43*k,4.585,3.756,.111,.133,marble)
 box(0,25.45*k,2.552,3.37,.084,1.91,blue)
 label(0,25.506*k,3.63,'东北大学图书馆',.276,ceramic,pi if k>0 else 0)
 label(0,25.506*k,3.226,'NORTHEASTERN UNIVERSITY LIBRARY',.113,ceramic,pi if k>0 else 0)
 for j in [-1,1]:plant(1.94*j,26.67*k,1,3)
 # vestibule glass windbreak with two open leaves
 for u in range(-6,7):
  if abs(u)>1:box(u*1.34,43.89*k,1,.058,.098,3.35,steelD)
 for j in [-1,1]:
  box(j*5.1,43.89*k,1,5.71,.024,3.35,window)
  box(j*2.31,43.89*k,1,.078,.167,3.35,steelD)
  box(j*2.31,44.82*k,1,.059,1.894,3.256,window)
  tube(j*2.19,44.89*k,1.72,.025,1.04,steel,14)
 box(0,43.89*k,4.25,16.1,.16,.118,steelD)
 box(0,43.89*k,4.36,16.1,.049,2.313,window)
 # through stairs between the upper reading halls
 x=-k*10.72
 for j in range(1,4):
  z=Z[j];h=Z[j+1];t=(z+h)/2
  straight(x,k*33.4,k*28.45,z,t,2.59,15,steel,oakx)
  straight(x,k*26.65,k*21.7,t,h,2.59,15,steel,oakx)
  slab(x-1.292,x+1.292,k*26.65,k*28.45,t)
 rail((x-1.31,k*33.4),(x+1.31,k*33.4),Z[4])
 for l in range(1,5):
  for d in [-1,1]:
   box(x+d*1.38,k*27.55,Z[l],.167,11.9,1.107,plaster)
   box(x+d*1.38,k*27.55,Z[l]+1.107,.196,11.93,.066,oakx)
 # additional grid of lifts and services along each branch
 for j in [-1,1]:
  x=j*10.42
  # Enclosed washroom cores and offset entrances beside the atrium.
  for level in range(1,5):
   z=Z[level];H=Z[level+1]-z
   box(x,k*12.52,z,4.5,.139,H,plaster)
   for dx in [-2.19,2.19]:box(x+dx,k*14.31,z,.122,3.64,H,plaster)
   box(x+j*.831,k*16.115,z,2.86,.14,H,plaster)
   box(x-j*1.39,k*16.115,z+2.326,1.571,.139,H-2.326,plaster)
   box(x-j*1.35,k*15.116,z,1.59,.118,2.338,plaster)
   box(x+j*.254,k*16.194,z+1.74,.908,.044,.367,blue)
   label(x+j*.254,k*16.235,z+1.92,'卫生间',.151,ceramic,pi if k==1 else 0)
   box(x,k*13.011,z,.588,.062,.029,steel)
 if k in [-1,1]:
  x=10.61*k
  box(x,k*23.24,1,3.28,3.104,23.55,plaster)
  for level in range(5):
   z=Z[level]
   box(x,k*21.66,z,2.214,.112,2.537,gray)
   for d in [-1,1]:box(x+.461*d,k*21.59,z,.914,.041,2.28,steel)
   box(x,k*21.586,z+2.426,.447,.038,.125,black)
   label(x,k*21.554,z+2.426,str(level+1),.118,tape,0 if k==1 else pi)
   box(x+1.32,k*21.67,z+1.129,.126,.09,.324,gray)
 flush('交通核 · 分跑踏步、拉丝钢与木扶手',.003)

