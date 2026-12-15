# Frontal proportions from Zhang Yin, slide 19; roof length from the imagery, in metres.
X=-410.9;Y=204.04
box(X,Y,-.171,9.711,42.145,.224,findmat("细叶草坪"))
pathpad(X-9,Y,57.25,34.62,.15)
box(X-8.92,Y,.167,57.21,9.62,.014,road)
box(-444.195,Y,.036,20.31,37.85,.116,road)
for k in [-1,1]:
 box(X+6.96,Y+k*4.903,.166,25.18,.167,.105,gran)
 box(X+6.96,Y+k*4.563,.183,25.15,.113,.009,linepaint)
 fence(X,*sorted((Y+k*19.345,Y+k*(25.61 if k==1 else 37.22))),2.06)
 for j in range(4):bollard(X-4.057,Y+k*(10.616+j*1.627))
 grate(X-2.417,Y+k*13.026,5.44)
 lanes(X+.49,Y+k*12.961,4,1.208)
for j in range(4,7):box(X+(j-4)*6.83,Y,.182,3.56,.091,.006,hazard)
box(X,Y,-.12,2.24,38.78,.28,polished)
box(-433.572,Y,.022,30.53,38.47,.146,road)
# Red wall with three actual through-openings. One consistent running bond across all piers, spandrels and returns.
half=19.39;dep=2.24;H=10.52
zfaces=[(-half,-15.7,.17),(-15.7,-10.19,4.151),(-10.19,-5.347,.17),(-5.347,5.347,4.895),(5.347,10.19,.17),(10.19,15.7,4.151),(15.7,half,.17)]
stonew=[make('西门 · 浅灰花岗岩 %d'%j,tuple(t*c for c in (.56,.512,.47)),.579,scale=.035,noise=(.72,1.28),bump=.00073)for j,t in enumerate((1,.93,.86))]
ins=make('西门 · 金属字',(.733,.622,.496),.334,.48,scale=.048,noise=(.93,1.07),bump=.00042)
brickwest=[make('西门 · 暗红砖 %d'%j,tuple(t*c for c in (.255,.061,.042)),.695,scale=.067,noise=(.79,1.25),bump=.00137)for j,t in enumerate((1,.884,.96,1.1,1.03))]
mortar=make('西门 · 凹灰缝',(.163,.095,.078),.818)
for a,b,h in zfaces:
 box(X,Y+(a+b)*.5,h,dep-.048,b-a,H-h,mortar)
 if h<1:box(X,Y+(a+b)*.5,.153,dep+.079,b-a+.023,.231,polished)
 else:
  box(X,Y+(a+b)*.5,h-.029,dep,b-a,.031,stonew[2])
  for t in (a+.011,b-.011):
   box(X,Y+t,.167,dep,.036,h-.166,brickwest[2])
   for j in range(20):
    box(X,Y+t,.18+j*.194,dep+.011,.041,.005,mortar)
  for i in [-1,1]:
   for j in [-1,1]:tube(X+i*.61,Y+(a+b)/2+j*(b-a)*.25,h-.06,.16,.046,diffuser,28)
box(X,Y,H-.031,dep+.139,2*half+.174,.07,stonew[1])
box(X,Y,H+.039,dep+.08,2*half+.113,.025,blacksteel)
flush('西门 · 三孔墙体与洞内石材',.007)
for row in range(134):
 z=.384+.076*row
 for k in [-1,1]:
  x=X+k*(dep/2-.015)
  for j in range(-80,80):
   lo=max(-half,.246*(j+(row%2)*.5));hi=min(half,.246*(j+1+(row%2)*.5))
   if hi-lo<.015:continue
   for a,b,h in zfaces:
    if h>z and lo<b and hi>a:
     if lo<a:hi=a
     elif hi>b:lo=b
     else:lo=hi
   if hi-lo>.012:box(x,Y+(lo+hi)*.5,z,.032+U(-.003,.003),hi-lo-.007,.069,pick(brickwest))
  for j in range(9):box(X+(j-4)*.245,Y+k*(half+.011),z,.238,.029,.069,pick(brickwest))
flush('西门 · 红砖逐皮错缝')
# Stone caps, three projecting string courses and moulded chevrons on each lintel.
for u,w,head,scale,n in [(0,10.694,4.895,1,6),(-12.945,5.51,4.151,.66,5),(12.945,5.51,4.151,.66,5)]:
 y=Y+u
 for k in (-1,1):
  xx=X+k*dep/2
  for z,off,extra,h,mat in [(0,.18,.37,.132,1),(.132,.26,.515,.154,0),(.286,.206,.435,.733,1),(.531,.33,.83,.128,1),(.971,.285,.613,.094,2),(1.064,.419,.854,.117,0),(1.181,.231,.355,.287,1)]:
   box(xx+k*off*.47*scale,y,head+z*scale,(off+.025)*scale,w+extra*scale,h*scale,stonew[mat])
  for j in range(n+2):
   t=y+(j-(n+1)*.5)*w/(n+2)
   box(xx+k*.096*scale,t,head+1.461*scale,.207*scale,w/(n+2)*.882,.148*scale,stonew[1])
   box(xx+k*.116*scale,t,head+1.61*scale,.24*scale,w/(n+2)*.618,.112*scale,stonew[0])
  for j in range(n):
   step=(w+.09)/n;cy=y+(j-(n-1)*.5)*step
   for p in (-1,1):
    for l in (0,1):
     pts=[(xx+k*a*scale,cy+p*b*step,head+c*scale) for a in (.187,.344) for b,c in ((.004,.727-l*.287),(.393,.392-l*.195),(.499,.441-l*.23),(.004,.913-l*.287))]
     B.add(pts,cube if k*p>0 else [tuple(reversed(t))for t in cube],stonew[0])
    box(xx+k*.265*scale,cy+p*step*.339,head+.664*scale,.178*scale,step*.183,.196*scale,stonew[0])
   box(xx+k*.239*scale,cy,head+.804*scale,.213*scale,step*.226,.213*scale,stonew[1])
  for p in (-1,1):
   for j in range(3):box(xx+k*.155*scale,y+p*(w/2+(.214+.092*j)*scale),head+(.302+.122*j)*scale,.351*scale,(.342-.054*j)*scale,.123*scale,stonew[0])
flush('西门 · 三组石门楣、叠涩线脚与折纹',.009)
eng=textmesh('西门 · 英文校名','N O R T H E A S T E R N     U N I V E R S I T Y',X-dep/2-.055,Y,7.698,-pi/2,.667,ins,.059)
bpy.context.view_layer.update()
eng.scale.x=8.94/eng.dimensions.x;eng.scale.y=.451/eng.dimensions.y
for k in [-1,1]:
 box(X-dep/2-.062,Y+k*12.946,6.856,.127,.425,1.349,blacksteel)
 box(X-dep/2-.141,Y+k*12.946,6.902,.098,.306,1.251,diffuser)
 # Black metal sliding leaves with upper and lower rail, spindles and a circular emblem.
 for j in range(5):
  cy=Y+k*(.115+(j+.5)*1.042)
  for z in (.268,.408,1.384,1.493):box(X,cy,z,.099,1.046,.063,blacksteel)
  for i in range(8):box(X,cy+(i-3.5)*.13,.308,.044,.028,1.301,blacksteel)
  for p in [-1,1]:box(X,cy+p*.504,.208,.126,.057,1.448,metal)
  if j==1:
   cyl((X-.073,cy,.945),(X-.11,cy,.945),.389,stonew[1],48)
 box(X,Y+k*.19,.181,.354,.226,1.523,zinc)
 box(X-.181,Y+k*.19,1.279,.027,.196,.14,diffuser)
flush('西门 · 横移铁门与壁灯',.004)
report['west_elevation']={'photo':'张引 2022 第19页 / 软件学院同学摄','front_width':2*half,'head_heights':[4.151,4.895,4.151],'estimated':True}
camera(33,'西门 · 三孔红砖门楼',(-453.81,201.42,1.985),(-410.9,204.1,2.21),33,-126,32,.078)

a,b,c,d=-448.36,-419.43,185.39,222.91
p=[(a,c),(b,c),(b,d),(a,d)]
for i,j in ((0,1),(1,2),(2,3),(3,0),(0,2),(1,3)):segment(p[i],p[j],.19,.159,.009,hazard)
flush('西门 · 网状禁停线')
