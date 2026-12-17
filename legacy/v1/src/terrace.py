# The two sloping planes are modelled in a local north/depth/height coordinate system.
# Preserve upper terraces, roof and all rear openings. Discard every old front-window component.
def rear(x,y,z,dx,dy,dz):
 v=-395.7-x;u=y-43
 return (dy>95 and dz<.2) or (z-dz/2>=3.917 and v>1.5) or (v>7.86 and dy<1 and abs(u)>46.45)
assert remove_parts('下层用房',rear)>160
remove_parts('体育场灯杆和灯具',lambda x,y,z,dx,dy,dz:not(-395.69<x<-394.94 and abs(y-43)<46 and z<.8))
C=next(c for c in s.collection.children if c.name.startswith('14 ·') and '01　'in c.name)
C.name='14 · 西看台  /  01　斜面横窗与中部门厅'
facepaint=[make('西看台 · 细骨料暖灰板 %02d'%j,tuple(q*u for u in (.415,.341,.298)),.69,scale=.39,bump=.0017,noise=(.892,1.113))for j,q in enumerate((.937,.975,1.0,1.034,1.049))]
returnpaint=make('西看台 · 窗洞返边',(.26,.216,.195),.74,scale=.077,bump=.0008,noise=(.843,1.151))
shadow=make('西看台 · 阴面灰',(.088,.076,.07),.87)
def F(z):return 1.718-.476*z
def prism(a,b,z0,z1,front,back,material):
 # Positive local U runs north, positive depth runs west.
 points=[(-395.7-f(z),43+u,z)for z in [z0,z1]for u,f in [(a,front),(b,front),(b,back),(a,back)]]
 B.add(points,cube,material)
def skin(a,b,z0,z1,sloping=True,split=1.282):
 def D(z):return F(z)if sloping else -.024
 prism(a,b,z0,z1,lambda z:D(z)+.045,lambda z:2.51,returnpaint)
 cuts=[a+(b-a)*j/max(1,round((b-a)/split)) for j in range(max(1,round((b-a)/split))+1)]
 zs=[z0]+[x for x in [.37,1.125,2.53,3.283] if z0+.042<x<z1-.042]+[z1]
 for l,r in zip(cuts,cuts[1:]):
  m=pick(facepaint[1:])
  for p,q in zip(zs,zs[1:]):
   prism(l+.004,r-.004,p+.0035,q-.0035,D,lambda z:D(z)+.0465,m if p>.33 else facepaint[0])
def facing(a,b,z0,z1,v0,v1,m):
 win(.5*(a+b),.5*(v0+v1),z0,b-a,v1-v0,z1-z0,m)
# Replace the former solid infill with rooms behind the sixteen recessed openings.
win(0,9.841,.064,92.8,6.26,3.856,cast)
win(0,4.484,3.794,92.79,4.53,.126,concrete)
win(0,4.49,.088,92.72,4.48,.053,concrete)
for side in [-1,1]:
 win(side*46.26,4.552,.077,.28,4.37,3.844,facepaint[1])
 for j in range(9):win(side*(11.75+3.96*j),4.606,.14,.138,4.35,3.66,returnpaint)
win(0,.068,3.88,93.06,.602,.132,gran)
win(0,.092,4.014,93.12,.647,.089,concrete)
for u in [-46.17,46.17]:win(u,6.69,3.918,.54,13.31,.886,cast)
Z0=1.125;Z1=2.53;W=2.774;V=1.705
centres=[s0*(13.73+3.96*j) for s0 in (-1,1)for j in range(8)]
for side in [-1,1]:
 lo=10.926;end=46.4
 for j in range(8):
  u=13.73+j*3.96
  for a,b,z0,z1 in [(lo,u-W/2,.087,3.881),(u-W/2,u+W/2,.087,Z0),(u-W/2,u+W/2,Z1,3.881)]:
   skin(*sorted([a*side,b*side]),z0,z1)
  lo=u+W/2
 skin(*sorted([lo*side,end*side]),.087,3.881)
 # The vertical centre breaks the outward rake of both side wings.
 skin(*sorted([1.822*side,10.926*side]),.087,3.881,False)
skin(-1.822,1.822,2.426,3.881,False)
flush('两翼斜面、竖向分格和中间实墙',.0043)
for j,u in enumerate(centres):
 a=u-W/2;b=u+W/2
 # Deep wedge jambs, folded head flashing, recessed seal and sill draining outward.
 for x in [a+.017,b-.017]:
  prism(x-.018,x+.018,Z0,Z1,lambda z:F(z)+.002,lambda z:V+.136,facepaint[0])
  prism(x-.018,x+.018,Z0,Z1,lambda z:F(z)+.092,lambda z:F(z)+.11,returnpaint)
 win(u,(F(Z1)+V+.15)/2,Z1-.035,W,V+.15-F(Z1),.036,returnpaint)
 win(u,F(Z1)+.08,Z1-.051,W,.022,.017,zinc)
 for t in range(4):
  v0=F(Z0)-.025+t*(V+.21-F(Z0))/4
  v1=F(Z0)-.025+(t+1)*(V+.21-F(Z0))/4
  win(u,(v0+v1)/2,Z0-.002,W+.02,v1-v0,.028+.006*t,gran)
 win(u,F(Z0)-.013,Z0-.047,W+.03,.044,.058,gran)
 for q in [-1,1]:
  win(u+q*(W/2-.072),V,Z0+.046,.073,.122,Z1-Z0-.081,metal)
  win(u+q*(W/2-.112),V-.034,Z0+.056,.012,.066,Z1-Z0-.128,seal)
 for z in [Z0+.041,Z1-.102]:
  win(u,V,z,W-.079,.136,.067,metal)
  win(u,V-.076,z+.025,W-.077,.015,.013,cap)
 for m in range(3):
  pos=u+(m-1)*.854
  win(pos,V+.004,Z0+.104,.834,.023,1.202,glasses[(j*7+m//2)%4])
  if m!=2:
   win(pos+.427,V-.017,Z0+.09,.046,.104,1.219,metal)
   win(pos+.427,V-.076,Z0+.11,.021,.018,1.185,zinc)
 # Actual side and rear bounce surfaces inside, some blue shades visible in the reference.
 shade=[.18,.06,.34,.1,.92,.08,.39,.07,.075,.106,.17,.11,.036,.4,.974,.88][j]
 linen=make('西看台 · 防晒帘 %d'%j,(.043,.124,.185) if shade>.7 else (.296,.295,.26),.85,scale=.032,noise=(.86,1.13),bump=.0002)
 win(u,1.913,Z1-shade*1.38,W-.07,.021,shade*1.38,linen)
 win(u,1.91,Z1-shade*1.38-.016,W-.06,.047,.025,zinc)
 win(u,6.673,.172,3.94,.07,3.6,shadow)
 for dx in [-1,1]:win(u+1.22*dx,V-.081,Z0+.073,.081,.012,.017,seal)
flush('16 樘横窗 · 楔形侧壁、滴水、三分格窗与内卷帘',.0024)
# One entrance only, centred on the pitch. Recessed glazing with four vertical panels.
for k in [-1,1]:
 win(k*1.788,.2,.088,.067,.434,2.35,metal)
 win(k*1.07,1.294,.098,.056,2.47,.035,gran)
win(0,.29,.088,3.71,1.44,.073,gran)
win(0,1.95,2.43,3.64,2.86,.102,shadow)
for j in range(4):
 u=(j-1.5)*.887
 win(u,.286,.192,.842,.036,2.008,glasses[1])
 win(u,.291,2.253,.842,.036,.121,glasses[1])
 for z,h in [(.154,.116),(2.176,.065),(2.362,.066)]:win(u,.273,z,.921,.128,h,metal)
for k in range(-2,3):win(k*.887,.25,.16,.058,.124,2.26,metal)
for k in [-1,1]:
 lb((k*.113,.092,.811),(k*.113,.092,1.52),.018,railmat)
 for z in [.863,1.476]:lb((k*.113,.089,z),(k*.113,.244,z),.015,railmat)
 win(k*1.337,.204,1.164,.811,.01,.052,cap)
win(0,-.614,3.788,18.79,1.472,.197,concrete)
win(0,-1.343,3.822,18.88,.076,.18,cap)
for i in range(-10,11):
 win(i*.887,-.664,3.719,.057,1.27,.091,zinc)
 win(i*.887,-.74,3.704,.084,.088,.016,cap)
for i in [-6.86,-4.61,4.61,6.86]:
 lb((i,-.035,3.36),(i,-1.076,3.782),.027,metal)
for k in [-1,1]:
 for a in [9.18,11.09]:
  win(a*k,.608,4.093,.217,1.651,1.85,facepaint[1])
  win(a*k,.608,5.939,.251,1.71,.061,gran)
 win(k*10.134,-.078,4.094,1.925,.201,1.849,cast)
 win(k*10.134,-.078,5.926,2.12,.246,.068,gran)
flush('中部唯一出入口 · 玻璃门与通长挑檐',.007)
s['west_stand']='东北大学体育场馆管理中心正面实拍及用户短片。中央入口、两翼各八樘横窗。倾斜度、分格和尺寸推估。'
report['stand']=dict(centres=centres,width=W,sill=Z0,head=Z1,frame_depth=V,projection_per_m=.476,reveal_bottom=V-F(Z0),reveal_top=V-F(Z1),entry_count=1)

