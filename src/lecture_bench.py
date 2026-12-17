"""Stepped lecture bench. Desk in tier j and the back/seat in tier j-1 are one connected, shared assembly."""
row_pitch=.951
step_h=.118
benchW=.589
desk_depth=.412
desk_center=-.116
edge_y=desk_center-desk_depth/2
# Measured in each rear desk frame, with -v toward the chalkboard.
back_thickness=.024
back_top_gap=.006
shellTop=edge_y-back_top_gap-back_thickness*.5
back_z=.724
frontseat_top=.457-step_h
bench_frame=shade('阶梯桌椅 · 石墨灰喷粉支架',(.142,.158,.159),.462,.423,.125,.039,.000154)
edgeABS=shade('阶梯桌椅 · 深色防撞条',(.089,.041,.019),.423,.18)
pressboard=timber_finish('阶梯桌椅 · 暖橙色弯曲木',(.368,.126,.054),(1.234,17.68,43.43),.361,.163)
veneerOrange=timber_finish('阶梯桌椅 · 桌面木纹',(.409,.148,.05),(1.812,22.591,23.424),.327,.159)
def through_bolt(f,x,y,z,rad=.011,ln=.035):
 f.pipe((x,y,z),(x,y+ln,z),rad,sliver,12)
 roundel(f,x,y+.001,z,rad*1.12,nickel,16,.005)
 roundel(f,x,y-.004,z,.47*rad,iron,6,.001)
def formed_ply(f,h0,h1,y0,y1,btm,top,thick,material,n=14):
 # A laminated plywood back with gentle transverse bow, real cut edges and a radiused crown.
 rows=[]
 for j in range(9):
  t=j/8;w=btm+(top-btm)*t
  a=[]
  for i in range(n+1):
   x=i/n*2-1
   u=x*w/2;z=h0+(h1-h0)*t-.014*abs(x)**5*t**4+.008*abs(x)**4*(1-t)**4
   # The crown nearly touches the underside of the rear table. The lower shell tilts forward.
   v=y0+(y1-y0)*t-.022*x*x-.007*sin(pi*t)
   a.append((u,v,z))
  rows.append(a)
 pts=[f.at(u,v+offset,z)for offset in (-thick*.5,thick*.5)for row in rows for u,v,z in row]
 c=n+1;N=c*len(rows);fs=[]
 for j in range(len(rows)-1):
  for i in range(n):
   p=j*c+i
   fs.extend([(p,p+1,p+c+1,p+c),(p+N,p+c+N,p+c+1+N,p+1+N)])
  a=j*c;b=a+n
  fs.extend([(a,a+c,a+c+N,a+N),(b,b+N,b+c+N,b+c)])
 for i in range(n):
  x=N-c+i
  fs.extend([(i,i+N,i+N+1,i+1),(x,x+1,x+1+N,x+N)])
 B.add(pts,fs,material)
def stepped_bench(f,mode):
 # mode 0 = leading desk only, 1 = paired desk and front seat, 2 = terminal seat.
 desk=mode!=2;seat=mode!=0
 if desk:
  soft_rect(f,0,desk_center,.705,benchW-.006,desk_depth,.036,.018,.0051,veneerOrange,4)
  soft_rect(f,0,desk_center,.698,benchW-.008,desk_depth-.004,.009,.019,.0028,edgeABS,3)
  # Tight U saddle and open cubby under the writing board.
  f(0,-.082,.542,benchW-.024,.312,.024,pressboard)
  f(0,-.237,.552,benchW-.018,.018,.111,pressboard)
  f(0,-.257,.435,benchW-.014,.04,.096,bench_frame)
  f(0,-.237,.607,benchW-.017,.081,.078,bench_frame)
  for k in (-1,1):
   u=k*(benchW*.5-.024)
   f(u,-.113,.008,.034,.539,.032,bench_frame)
   for v in (-.344,.124):
    f(u,v,0,.044,.081,.027,iron)
    tube(*f.xy(u,v),.039,.009,.007,nickel,8)
   tapered(f,u,-.197,.039,.036,.073,.637,0,.047,bench_frame)
   f(u,-.119,.658,.041,.398,.043,bench_frame)
   f(u,-.089,.552,.026,.322,.128,bench_frame)
   f.pipe((u,-.197,.365),(u,.043,.655),.014,bench_frame,8)
 if not seat:return
 # In the double-sided units the arm plates intersect the desk saddle, not the floor of the previous tier.
 y0=-.389
 formed_ply(f,.387,back_z,y0,shellTop,.445,.487,back_thickness,pressboard,20)
 for k in (-1,1):
  x=k*.198
  # Continuous steel lug bridging writing board and back. Its inner face touches the bent wood.
  shape(f.off(x,0,-pi*.5),[(.201,.581),(.292,.534),(.379,.557),(.38,.692),(.299,.712),(.182,.699)],.021,.042,bench_frame)
  f(x,-.331,.653,.041,.129,.056,bench_frame)
  f(x,-.355,.537,.039,.072,.137,bench_frame)
  through_bolt(f,x,-.391,.627,.009,.089)
  through_bolt(f,x,-.404,.514,.009,.084)
  # Steel bracket from desk pedestal down to hinge barrel.
  f(x,-.346,.329,.048,.113,.211,bench_frame)
  f(x,-.286,.297,.056,.206,.119,bench_frame)
  f(k*.242,-.264,.273,.072,.214,.135,bench_frame)
  f(k*.232,-.384,.264,.036,.159,.112,bench_frame)
  f.pipe((k*.182,-.429,.268),(k*.259,-.429,.268),.038,iron,16)
  f.pipe((k*.177,-.429,.268),(k*.27,-.429,.268),.013,nickel,12)
  f(x,-.533,.264,.032,.311,.041,bench_frame)
  if mode==2:
   # Last row has an independent terminal frame and no table hovering behind it.
   f(x,-.389,-step_h,.051,.064,.443,bench_frame)
   f(x,-.543,-step_h,.048,.379,.042,bench_frame)
   for t in (-.686,-.451):tube(*f.xy(x,t),-step_h+.038,.011,.009,apron,9)
 f(0,-.318,.292,benchW-.108,.055,.067,bench_frame)
 soft_rect(f,0,-.559,frontseat_top-.031,.462,.361,.031,.057,.008,pressboard,5)
 f(0,-.573,.291,.397,.196,.018,bench_frame)
 if mode==2:f(0,-.263,.448,.446,.069,.077,bench_frame)
stdDesk,pairedDesk,tailChair=[prefab(name,stepped_bench,i)for i,name in enumerate(('阶梯教室 · 首排桌','阶梯教室 · 后排桌与前排连体靠背','阶梯教室 · 末排收口背架'))]
def populate_tiers(cells):
 pairs=0;solo=0
 for (j,i),(f,z)in cells.items():
  connected=(j-1,i)in cells
  if connected:pairs+=1
  place('阶梯连体桌椅' if connected else '阶梯首排桌',pairedDesk if connected else stdDesk,f,z)
  if (j+1,i)not in cells:
   place('阶梯收尾靠背',tailChair,f.off(0,row_pitch),z+step_h)
   solo+=1
 assert pairs+solo==len(cells)
 # Shared local geometry makes spacing invariant to the radial rotation of each pair.
 report['lecture_seating']={'pitch':row_pitch,'riser':step_h,'paired':pairs,'terminal':solo,'desk_edge_m':edge_y,'back_top_m':shellTop+back_thickness*.5,'gap_mm':round((edge_y-shellTop-back_thickness*.5)*1000,2),'method':'弧背、座板、钢鞍与后排写字板共享同一个网格；各列末排配收口架。'}
