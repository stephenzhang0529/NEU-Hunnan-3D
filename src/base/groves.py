# Courtyard paths are also part of the vegetation exclusion mask.
col('06D  林荫步道和庭院')
extra_walks=[]
def foot(p,w=2.55,m=pave,z=.122):
 path(p,z-.009,w+.24,.013,gran,.29)
 path(p,z,w,.014,m,.235)
 extra_walks.append((p,w+.24))
for x,y,w,d in dorms:
 foot([(x,y-d*.5-3.7),(x,y-d*.5+17),(x-19.31,y+d*.5-17)],2.96)
 foot([(x-19.31,y+d*.5-18.78),(x+w/2-18,y+d*.5-18.78)],2.63)
 for j in [-1,1]:
  for u in range(4):
   tree(x+j*(18.6+u*4.32),y+U(-4,4),U(4.13,7.62),pick([0,1]),.092,.94)
  for u in range(11):tree(x+j*U(12,32),y+U(-8,8),U(.692,2.7),pick([1,3]),.096,.94)
# loop offset from the residential facades, retaining the access at the west
foot([(154,-408),(170,-408),(265,-408),(342,-408)],5.54,road,.084)
for x in [174,265,352]:
 foot([(x,-408),(x,-530)],5.49,road,.085)
for y in [-445,-491,-530]:
 foot([(174,y),(352,y)],5.32,road,.089)
for x in (214,315):
 for y in (-422,-468,-514):
  foot([(x,y-9.5),(x,y-14.7)],2.95,pave,.103)
  for j in [-1,1]:
   for u in [9,15,21,27]:
    tree(x+j*u,y-13.03+U(-.41,.41),U(4.66,7.55),pick([0,1]),.025,.756)
for x,y,w,d in [(174,137,37,21),(219,91,27,39)]:
 ground(x,y,w,d,lawn,.084)
 for j in [-1,1]:
  for q in range(5):tree(x+j*U(4,w*.416),y+U(-d*.404,d*.404),U(4,8.45),pick([0,1]),.08,.97)
foot(point(1111705552)[:11],3.42,pave,.05)
for j in [-1,1]:
 for u in range(6):
  x=34+j*(40+u*5.5)
  tree(x,425-u*2.15-4.37,7.76,0,.039,.857)
  tree(x,421-u*2.15-4.37,6.13,1,.039,.84)
 for t in range(38):
  x=34+j*U(19,45);y=U(16,73)
  if inside(x,y,point(1111705550)):tree(x,y,U(5.2,9),pick([0,1]),.094,.91)
 for x,y,d,n in [(34+j*51,104,25,16),(34+j*18,-153,110,68),(34+j*80,316,51,37),(34+j*80,66,45,21)]:
  for i in range(n):
   tree(x+U(-6.41,6.41),y+U(-d,d),U(4.8,9.71),pick([0,0,0,1,2]),.03,1.06)
for x,y,r,d,n in [(-16,-391,37,75,214),(89,-378,19,76,72),(19,-315,48,14,59),(-228,378,24,5,18),(297,381,32,5,21),(316,263,17,12,19),(106,-228,32,44,33)]:
 for i in range(n):tree(x+U(-r,r),y+U(-d,d),U(5,11.1),pick([0,0,1,0,2]),.024,1.087)
flush('场地 · 六院步道、林带、扇形草地与生活区环路')
for x,y,w,d in [(-47,-279.4,96,3.76),(-105.2,-234,4.92,61),(127,-177.51,102,5.16),(105,-78,58,8.42),(68.2,-121,4.19,64.88),(-46,-196,80,4.3)]:
 ground(x,y,w,d,lawn,.097)
 for i in range(int(max(w,d)/6.74)):
  dx=i*6.74-max(w,d)*.5+2.66
  if abs(dx)<7 or (x==-47 and abs(dx+7)<4) or (x==-46 and abs(dx+13)<4):continue
  tree(x+(dx if w>d else U(-.46,.46)),y+(dx if d>w else U(-.44,.44)),U(4.23,7.41),pick([0,1]),.094,.847)
for p in [[(68,-93),(75.3,-93)],[(113,-74),(113,-87)],[(125,-171),(125,-185)],[(177.7,-128),(195,-128)],[(-54,-283.36),(-54,-276.57)],[(-59,-184.75),(-59,-202)]]:foot(p,4.6,pave,.106)
flush('场地 · 教学楼和活动中心沿街林带')
