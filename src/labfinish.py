# Equipment rooms and patterned skylights, asphalt ramp, forecourt, entry to west of the hall.
def plantroom(a,b,c,d,z,H):
 slab(a,b,c,d,z-.747,H-.129,cast)
 slab(a-.054,b+.054,c-.055,d+.055,H-.129,H,zinc)
 for u,v,ang,w in [(a,d,0,b-a),(a,c,-pi/2,d-c),(b,c,pi,b-a)]:
  f=outside(u,v,ang)
  for i in range(1,round(w/2.7)+1):
   mid=i*w/(round(w/2.7)+1);f(mid,-.041,z-.31,1.096,.101,1.57,metal)
   for k in range(16):f(mid,-.136,z-.29+k*.097,1.107,.128,.03,cap)
 for i in range(1,round(b-a)):slab(a+i-.017,a+i+.017,c,d,H,H+.012,cap)
for p in [(9.19,18.58,8.95,20.32),(20.42,32.49,12.95,40.53),(25.19,31.4,4.22,9.92)]:plantroom(*p,39.15,41.65)
for p in [(47.82,55.6,15.02,21.32),(56.54,61.96,55.65,67.89)]:plantroom(*p,29.55,32)
for v in (70.28,72.39,74.48):skylight(53.75,63.96,v,29.55)
for u,v,z in [(3.471,45.7,39.15),(32.784,44.941,39.15),(63.83,11.74,29.55)]:
 for j in range(8):
  tube(bx+u,by-v-j*.86,datum+z-.75,.191,.682,cap,20)
  tube(bx+u,by-v-j*.86,datum+z-.069,.255,.115,zinc,20,.181)
flush('B 座 · 机房、排风筒和条形采光带',.007)
# Inlaid stone bands on the south square, stepped approach and northern service apron.
slab(-9.91,70.52,-7.61,83.602,-.54,-.354,gran)
for j in range(48):
 a=-9.91+j*1.282;mat=pick([pave,gran,gran,cast,polished])
 for h in range(37):
  b=54.039+h*.799
  slab(a,a+1.271,b,b+.792,-.355,-.331,gran if h in (13,28)else mat)
for j in range(3):slab(22.81+j*.393,51.7,56.551,72.98-j*.386,-.341,-.217+j*.108,cast)
for j in range(3):slab(20.79+j*.45,23.962,57.28,67.95,-.337,-.236+j*.115,gran)
for j in range(21):
 v=7.626+j*2.04
 for k in (-1,1):slab(-6.344,-1.541,v,v+.097,-.352,-.345,linepaint)
slab(36.01,51.593,-7.57,8.841,-.353,-.336,road)
for k in [-1,1]:
 for j in range(5):bollard(bx+43.8+k*6.88,by+6.4-j*2.937)
f=outside(35.9,8.9,pi/2)
f(4.421,-.171,0,5.52,.418,4.727,metal)
for j in range(24):f(4.421,-.435,.025+j*.183,5.43,.167,.166,zinc)
f(4.421,-.872,4.715,6.341,2.133,.222,blacksteel)
flush('B 座 · 南侧石铺广场、台阶与货运出入口',.004)
camera(36,'1号综合实验楼 B 座 · 西南俯瞰',(290,204,119),(395,329.8,17.68),45,-129,39)
camera(37,'B 座 · 主入口',(350.2,269.86,2.971),(393.32,311.54,5.97),29,-123,31,.103)
camera(38,'B 座 · 北向正射',(395.35,330.66,249),(395.35,330.66,0),41,-130,49,0,162)
report['labB']=dict(origin=[bx,by,datum],drawing='沈阳市 2025-08 公示图 B 座，单位 m',local_axis='东，南，上',west=[35.9,54,39.15,41.65],east=[14.8,76.6,29.55,32.0],hall=[15.8,24.1,19.6,15.1],canopy=[23.95,51.7,57,71.8,5.4])

