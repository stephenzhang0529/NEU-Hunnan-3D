"""No.1 teaching building. Lecture wing and approach at north and west.
Metric fit to the plan of the No.6 dormitory application and NEU's as-built photographs.
The occupied lecture theatre, skylight and its splayed doors are kept in their prior locations.
"""
col('34.1  一号教学楼  |  北入口、透砌砖墙及折面瓦顶')
ntTile=modular('一教 · 红棕沥青瓦',(.257,.072,.049),(.112,.041,.031),.349,.151,.0024,.5,.221,False,rough=.811,relief=.0028)
ntCold=modular('一教 · 褐红陶土砖',(.198,.068,.05),(.141,.098,.078),.249,.074,.0039,.5,.266,rough=.694)
ntWarm=modular('一教 · 淡赤色烧结砖',(.234,.082,.056),(.139,.101,.086),.248,.075,.0036,.5,.222,rough=.711)
ntMetal=shade('一教 · 铝板折边',(.226,.078,.047),.458,.362,.176,.11,.00042)
ntSill=shade('一教 · 浅色石质窗台板',(.389,.378,.346),.539,0,.145,.031,.00058)
ntMar=shade('一教 · 窗框深棕',(.032,.029,.027),.352,.396)
ntDark=shade('一教 · 凹入处阴影',(.014,.017,.023),.821)
ntGlaze=pane('一教 · 阶梯教室侧窗',(.576,.717,.768),.054,.057,1.18)
ntRooms=[]
def ntSlopes(f,r,d,cut,h,ht,ridge,k):
 # Shingles cover both slopes. Upswept pressed-aluminium flashing follows every clipped end.
 half=ridge*.5
 m=(ht-h)/(r-half)
 for sg in [-1,1]:
  def point0(u,v,offset=0.):return f.at(sg*u,v,ht-m*(u-half)+offset)
  idx=[(half,-d),(r-cut,-d),(r,-d+cut),(r,d-cut),(r-cut,d),(half,d)]
  pts=[point0(*p)for p in idx]
  solid_xy(pts if sg>0 else pts[::-1],.076,ntTile)
  for i in (0,1,2,3,4):
   p,q=pts[i:i+2]
   if i!=2:
    vs=[p,(*p[:2],h-.035),(*q[:2],h-.035),q]
    B.add(vs,[(0,1,2,3)if sg>0 else (3,2,1,0)],ntCold)
   a,b=idx[i:i+2]
   off=Vector((b[1]-a[1],a[0]-b[0])).normalized()
   def extend(v,m,z=-.079):return point0(v[0]+m*off.x,v[1]+m*off.y,z)
   lip=[extend(u,t)for u,t in [(a,.099),(b,.099),(b,-.064),(a,-.064)]]
   solid_xy(lip if sg>0 else lip[::-1],.184,ntMetal)
   n=max(1,round(math.dist(a,b)/1.582))
   for j in range(1,n):
    u=Vector(a).lerp(Vector(b),j/n)
    cyl(extend(u,.088,.108),extend(u,-.043,.108),.008,ntMetal,6)
  for j in range(1,ceil((r-half)/.205)):
   u=half+j*.205
   if u>r-.11:continue
   L=d-max(0,u-r+cut)-.094
   f(sg*u,0,ht-m*(u-half)+.071,.015,2*L,.011,ntTile)
  f(sg*half,0,ht-.107,.131,2*d+.048,.189,ntMetal)
  f(sg*(half-.066),0,ht+.073,.093,2*d+.01,.13,bkDrip)
  for t in [-1,1]:
   f(sg*.5*half,d*t,h-.031,half,.294,ht-h+.062,ntCold)
   f(sg*.5*half,d*t,ht-.046,half+.114,.319,.132,ntMetal)
  f(sg*(half-.17),0,ht+.073,.127,2*d-.37,.095,cement)
 f(0,0,ht-.003,ridge+.019,d*2,.116,roofSkin)
 f(0,0,ht+.112,ridge-.423,d*2-.481,.034,bkSoffit)
 for j in range(-int(d/1.381),int(d/1.381)+1):f(0,j*1.38,ht+.146,ridge-.443,.012,.002,bkDrip)
 for q in [-1,1]:
  for t in [-1,1]:
   f((r-.021)*q,t*(d-cut-.268),h-.481,.156,.183,.463,ntMetal)
   hopper(f,r*q-.058*q,t*(d-cut-.274),.395,h-.825,ntMetal)
def ntWindow(g,u,z,w,h,depth=.326,mt=ntCold,sill=True):
 v=depth
 g(u,v+.34,z,w+.051,.103,h,ntDark)
 g.sheet(u,v,z,w,h,ntGlaze)
 for t in [-1,1]:
  g(u+t*(w-.036)/2,v,z,.071,.085,h,ntMar)
  g(u+t*(w+.049)/2,v+.162,z,.062,.341,h,cement)
  g(u+t*(w-.006)/2,v-.038,z,.012,.031,h,pewter)
 for z0 in [z+.009,z+h-.067]+([z+h*.62] if h>1.887 else []):
  g(u,v-.011,z0,w,.099,.058,ntMar)
  g(u,v-.064,z0+.005,w,.013,.018,iron)
 if h>2.006:g(u,v,z,.049,.065,h,ntMar)
 if sill:
  g(u,v*.433,z-.063,w+.129,v+.165,.069,ntSill)
  g(u,-.022,z-.064,w+.134,.105,.036,bkDrip)
 n=max(4,round((w+.222)/.077))
 for j in range(n):
  g(u+(j-(n-1)*.5)*(w+.222)/n,.054,z+h+.005,(w+.222)/n-.006,.121,.203,pick(brickColors))
def ntPod(key,f,W,D,cut,eave,crestZ,ridge,windows,stair=False):
 r=W/2;d=D/2
 ids=[(-r+cut,-d),(r-cut,-d),(r,-d+cut),(r,d-cut),(r-cut,d),(-r+cut,d),(-r,d-cut),(-r,-d+cut)]
 ring=[f.xy(*p)for p in ids];ntRooms.append({'id':key,'ring':ring,'eaves':eave,'ridge':crestZ})
 course=ntWarm if key in ('N4','N1','W2','W3')else ntCold
 for i,g,L in edgeframes(ring):
  holes=[];l=-L*.5;r0=L*.5
  if key=='N2' and i==4:
   # The classroom windows have real apertures on this panel below the lecture-room ceiling.
   for j in [-1,0,1]:
    u=j*.269*L;w=L*.134
    for side in [-1,1]:
     g(u+side*(.5*w+.056),-.103,7.161,.116,.259,2.091,ntCold)
    g(u,-.123,7.088,w+.213,.374,.076,ntSill)
  if key=='N2' and i==0:
   # Leave the occupied hall's internal daylight opening unobstructed.
   g(0,.215,.019,L,.431,6.228,ntWarm)
   g(0,.216,12.391,L,.434,eave-12.39,ntWarm)
   continue
  if i in windows:
   count=2 if stair else (1 if L<2.28 else 3 if L>4.13 else 2)
   width=min(L/(count+1)*.548,1.053 if not stair else .869)
   pitch=(L-1.176)/max(1,count)
   if count==1:width=L*.45
   if key=='N4' and i==4:count=2;pitch=1.746;width=.941
   if key=='N2' and i==3:count=2;pitch=1.956;width=.896
   if key=='N2' and i==5:count=2;pitch=1.91;width=.918
   for k in range(count):
    u=(k-(count-1)*.5)*pitch
    if stair:
     zs=[(6.318+j*3.92,1.554)for j in range(3 if key!='N3'else 2)]
    else:
     zs=[(1.031,3.526),(6.115,3.973),(11.387,3.951),(16.673,3.775)]
    if key=='N2' and i!=4:zs=[(1.031,3.526),(12.683,3.024),(16.592,3.669)]
    if key=='N2' and i==4:zs=[(1.09,3.824),(12.728,3.072),(16.687,3.446)]
    for z,h in zs:
     if z+h>eave-.19:h=eave-z-.518
     if h<1.12:continue
     holes.append((u-width*.5,u+width*.5,z,z+h))
     ntWindow(g,u,z,width,h,.421 if not stair else .211,course)
  if key=='N3' and i==4:
   holes.append((-1.587,1.587,.225,3.578))
   entry(g,0,.711,.226,3.172,3.351,ntMar,smoke,2.576)
   for t in [-1,1]:g(1.704*t,.56,.189,.236,1.22,3.544,ntCold)
   g(0,.542,3.51,3.328,1.093,.178,ntCold)
   g(0,-.746,3.535,3.728,1.868,.453,bkStrip)
   g(0,-.879,3.451,2.677,.119,.084,swingWhite)
   g(0,.357,.088,3.23,1.376,.141,gran)
   g(0,2.308,.035,3.342,.214,3.77,ntDark)
  base=4.583 if key=='C3' and i in [3,4,5] else .02
  if key=='N2':
   # The occupied second storey has its own inner walls. Continue the outer brick leaf from the sill.
   trimmed_wall(g,l,r0,.014,6.252,holes,course,.477,-.018)
   # Do not close the north glazing or the cheeks next to the two transoms.
   if i==4:
    outline=[(k*.269*L-L*.067,k*.269*L+L*.067,7.16,9.26) for k in [-1,0,1]]
    trimmed_wall(g,l,r0,6.248,12.391,outline,course,.036,-.021)
   elif i in [1,2,3,5,6,7]:
    trimmed_wall(g,l,r0,6.253,12.391,[],course,.026,-.017)
   base=12.391
  trimmed_wall(g,l-.013,r0+.013,base,eave+.006,holes,course,.497,-.018 if key=='N2' else 0)
  if base!=4.583:g(0,.014,.027,L+.03,.142,.37,bkSand)
  if i in windows:
   for t in [-1,1]:g(t*(L*.5-.021),.011,.368,.154,.172,eave-.396,course)
  for z in [5.748,10.857,16.059]:
   if z<eave-.127:g(0,-.003 if key!='N2' else -.024,z,L+.04,.009,.036,bkInfill)
 if key!='N2':
  for v in [.212,5.807,10.919,16.145,eave]:
   if key=='C3' and v<.5:continue
   if v<eave+.02:poly([f.xy(.973*xx,.973*yy)for xx,yy in ids],v-.118,cement,.118)
 else:poly(ring,eave-.184,cement,.184)
 ntSlopes(f,r,d,cut,eave,crestZ,ridge,key)
 flush('一教 · '+key+' 砌体开窗与折线铝板压顶')

# The four existing northern axes were within 0.7m of the registered centres. Fit the facade to them.
ntPod('N1',Face(82.347,-95.866),12.439,14.211,4.012,18.304,21.05,3.923,(6,))
ntPod('N2',Face(96.81,-98.37),15.61,20.76,20.76*.256,20.862,24.612,3.734,(3,4,5))
ntPod('N3',Face(111.24,-97.46),8.374,12.992,1.865,19.126,21.852,3.986,(4,),True)
ntPod('N4',Face(123.179,-97.179),14.682,16.568,4.764,20.387,23.544,4.354,(4,5))
ntPod('C1',Face(113.596,-116.271),13.931,15.738,4.69,19.114,22.063,3.916,(0,1,7))
ntPod('C2',Face(128.098,-116.271),14.419,15.738,4.689,19.098,22.068,3.886,(0,1,7))
ntPod('C3',Face(142.976,-115.126),8.279,13.061,1.896,18.457,21.101,3.917,(0,2,6),True)
ntPod('W1',Face(83.41,-115.736,pi/2),14.512,15.471,4.747,19.684,22.738,3.966,(3,4,5))
ntPod('W2',Face(83.41,-131.81,pi/2),16.062,17.46,5.73,20.712,24.228,3.798,(3,4,5))
ntPod('W3',Face(99.72,-139.31,pi/2),8.886,12.949,1.957,18.91,21.526,3.879,(0,2,6),True)
report['teaching_halls']=ntRooms
def ntEdges():
 # Recessed links unite the cut corners. Keep them below the pitched roof and clear of the lecture room.
 for idx,(l,r,b,t,z)in enumerate([(87.369,90.127,-99.859,-94.617,17.131),(104.415,107.7,-101.103,-94.935,19.567),(114.461,117.216,-101.031,-95.41,18.863),(80.884,85.415,-124.126,-122.129,18.6),(86.975,94.67,-140.881,-137.452,16.226),(95.403,99.713,-135.977,-108.743,16.751),(99.712,131.639,-108.974,-106.032,17.284),(134.769,139.616,-117.386,-112.719,16.755),(145.637,156.178,-116.153,-111.521,15.778)]):
  X=(l+r)*.5;Y=(b+t)*.5
  box(X,Y,.029,r-l,t-b,z-.029,findmat('玻璃天光'))
  box(X,Y,z,r-l+.114,t-b+.118,.156,roofSkin)
  for ht in (4.172,8.916,13.526):
   if ht<z:box(X,Y,ht,r-l+.056,t-b+.051,.129,ntMar)
  for j,g,W in edgeframes(rect(X,Y,r-l,t-b)):
   m=ceil(W/1.15)
   for i in range(m+1):g((i/m-.5)*W,0,.124,.054,.102,z-.124,pewter)
 # Lower covered connector around the open courtyard.
 for l,r,b,t in [(88.17,155.935,-151.679,-145.429),(92.227,102.189,-145.496,-108.118),(145.724,155.998,-117.311,-111.037)]:
  box((l+r)/2,(b+t)/2,.087,r-l,t-b,.128,pStone)
  box((l+r)/2,(b+t)/2,5.68,r-l,t-b,.47,cement)
  box((l+r)/2,(b+t)/2,6.149,r-l,t-b,.047,roofSkin)
  edge=Face((l+r)/2,t,pi) if r-l>t-b else Face(r,(b+t)/2,pi/2)
  L=max(r-l,t-b)
  n=max(2,round(L/4.146))
  for j in range(n+1):
   x=(j/n-.5)*(L-.497)
   edge(x,.324,.078,.498,.651,5.801,ntCold)
   edge(x,.311,.173,.539,.692,.162,ntSill)
  for j in range(n):
   u=((j+.5)/n-.5)*(L-.497)
   edge(u,1.127,.211,(L-.497)/n,.423,5.639,ntCold)
   w=(L-.497)/n-.971
   ntWindow(edge,u,1.078,w,3.627,.514)
 for j in range(3):
  c=117.34+8.04*j
  box(c,-138.78,.09,7.61,13.229,.112,bkWarm)
  for q in range(7):box(c,-143.24+q*1.211,.202,6.82,.955,.031,gran)
 for x,r in [(117.369,2.216),(125.173,1.954),(134.172,2.331)]:
  tube(x,-128.274,.021,r,.321,ntSill,48)
  tube(x,-128.274,.299,r-.22,.051,green,48)
  plant(x,-128.274,U(4.47,5.97),.35,.65,1)
  for j in range(9):plant(x+cos(tau*j/9)*1.27,-128.274+sin(tau*j/9)*1.27,U(.57,.821),.35,.79,3)
 flush('一教 · 各组团架空通廊与围合内院')
ntEdges()
def ntPocket(f,L,H,start,end,cols,rows,side):
 # A ventilated outer leaf in front of recessed glazing. Gaps run through the full depth.
 pitch=L/cols;dh=(end-start)/rows;sh=.135
 for j in range(rows+1):
  z=start+j*dh
  f(0,.193,z-sh*.5,L+.122,.342,sh,ntCold)
  for k in range(cols+(j%2)):
   u0=max(-L*.5,(k-.5*(j%2))*pitch-L*.5)
   u1=min(L*.5,(k+1-.5*(j%2))*pitch-L*.5)
   if u1-u0<.051:continue
   for h in range(2):
    brickmesh(f.x,f.y,f.a,u0+.003,u1-.003,z-sh*.5+.003+h*sh/2,sh/2-.006,.024,U(.037,.059),pick(brickColors))
    report['bricks']+=1
  if j==rows:continue
  for k in range(cols+1):
   u=(k-cols*.5)*pitch
   f(u,.188,z+sh/2,pitch*.292,.316,dh-sh,ntWarm)
   for t in range(5):
    dv=(dh-sh)/5
    brickmesh(f.x,f.y,f.a,u-pitch*.146,u+pitch*.146,z+sh/2+.003+t*dv,dv-.006,.041,.059+U(.001,.029),pick(brickColors))
    report['bricks']+=1
 for i in (-1,1):
  f(i*(L/2+.14),.381,start-.049,.277,.813,H-start+.048,ntWarm)
 f(0,.315,H-.142,L+.543,.636,.145,ntCold)
 f(0,.311,H-.009,L+.627,.711,.106,bkDrip)
 f(0,1.472,start-.14,L+.44,.672,H-start+.146,ntDark)
 for j in range(3):
  h=(end-start)/3
  glazed(f,0,.899,start+h*j,L,h,ntGlaze,ntMar,1.381,.651)
  f(0,.839,start+h*j,L,.337,.219,bkDrip)
 for t in range(5):f((t-2)*L*.237,.636,start,.117,.522,H-start,ntMar)
 report.setdefault('perforated_screens',{})[side]=[cols,rows]
def ntWest():
 axis=Face(75.454,-105.65,-pi*.5)
 ntPocket(axis,6.931,16.704,5.603,16.465,15,23,'west')
 for sg in [-1,1]:
  axis(sg*3.7,1.046,.008,.522,2.592,16.712,ntCold)
  axis(sg*3.69,3.608,.052,.256,2.51,5.413,ntWarm)
  axis(sg*3.172,2.872,.219,1.121,.439,4.981,ntWarm)
  axis(sg*3.733,2.726,5.443,1.852,5.249,.151,cement)
  axis(sg*3.727,.622,5.571,1.891,1.329,10.925,ntWarm)
 axis(0,1.439,4.809,7.674,5.124,.669,ntSill)
 axis(0,2.83,3.471,5.286,.498,1.372,ntWarm)
 entry(axis,0,2.753,.245,5.294,3.247,iron,clear,2.436)
 for t in range(4):ceiling_disc(axis,(t-1.5)*1.66,.456,4.809,.123)
 axis(0,.076,.037,8.697,6.238,.205,bkWarm)
 axis(0,3.987,.068,7.172,2.776,.177,pStone)
 for t in [-1,1]:fit_lamp('一教 · 西门行人照明',axis,1.431*t,4.454,4.645,159,1.381,1.986,(1.,.91,.845))
 for t in range(2):axis(0,-3.217-t*.444,.062,8.883,.453,.155-t*.041,ntSill)
 axis(0,-2.838,.208,7.842,.139,.017,iron)
 for j in range(137):axis((j-68)*.057,-2.837,.224,.029,.131,.004,pewter)
 flush('一教 · 西厅退台门框及层间通风格')
ntWest()

def ntStair():
 # Six narrow pairs of openings and two-level returns at the east end of the grill.
 x,y=159.139,-93.53;W=8.263;h=25.319
 f=Face(x,y,pi)
 ring=[(x-4.131,y-10.96),(x+4.131,y-10.96),(x+4.131,y-1.871),(x+2.414,y),(x-2.414,y),(x-4.131,y-1.871)]
 for i,g,L in edgeframes(ring):
  if i==0:continue
  if i==3:
   holes=[(-1.749,1.749,.214,3.643)]
   for j in range(5):
    z=6.243+j*4.102
    for k in [-1,1]:
     u=.826*k
     holes.append((u-.434,u+.434,z,z+1.587))
     ntWindow(g,u,z,.868,1.587,.223)
   trimmed_wall(g,-.5*L,.5*L,.024,h+.012,holes,ntWarm,.478)
   entry(g,0,.365,.224,3.477,3.427,iron,skyGlass,2.52)
   g(0,-.226,3.641,L+.141,1.034,1.137,bkPale)
   g(0,-.393,3.599,2.541,.159,.047,stripe)
   for k in [-1,1]:g(k*2.092,.317,.221,.672,.702,3.498,bkPale)
   g(0,.427,.115,L,1.791,.112,bkWarm)
   solid_xy([g.at(a,b,z0)for a,b,z0 in [(-2.447,-4.109,.054),(2.447,-4.109,.054),(2.447,-.427,.117),(-2.447,-.427,.117)]],.109,bkWarm)
  else:g(0,.216,.014,L+.006,.431,h,ntWarm)
 for k in range(6):
  z=.215+k*4.103
  poly([(x+(a-x)*.981,y-5.48+(b-y+5.48)*.981)for a,b in ring],z-.139,cement,.14)
  f(0,6.793,z,7.441,.246,4.012,ntDark if k==0 else bkSoffit)
  if k==0:
   g=f.off(0,6.499);security_door(g,0,0,z,2.28,2.597,graphite)
   for t in [-1,1]:g(1.623*t,0,z,.814,.256,3.997,bkPale)
  if k==0:
   for j in range(4):ceiling_disc(f,(j-1.5)*.797,2.29,z+3.961)
   fit_lamp('一教 · 东北副入口',f,0,2.22,4.121,112,2.682,1.348)
 ntSlopes(Face(x,y-5.48),4.131,5.48,1.87,h,29.156,3.771,'E')
 for k in [-1,1]:f(k*2.977,9.967,h-1.626,2.2,2.523,1.644,ntWarm)
 # Join to the six-storey wing and close the western jamb of the stair.
 box(163.834,-96.438,.036,2.677,3.881,25.215,ntCold)
 box(163.81,-96.472,25.245,2.732,4.111,.178,roofSkin)
 box(159.993,-107.727,.023,.612,7.846,25.242,ntWarm)
 box(159.905,-104.612,.031,9.029,.415,25.273,ntWarm)
 box(164.984,-90.862,.024,.402,7.787,25.293,ntCold)
 for k in range(5):
  x0=177.688-k*.459
  box(x0,-86.815,.216,.167,.561,25.068,ntCold)
  box(x0,-86.615,25.27,.207,.286,.117,ntMetal)
 for j in range(5):
  y0=-87.62-j*.477
  box(177.744,y0,.194,.413,.168,25.174,ntCold)
  box(177.747,y0,25.31,.469,.223,.087,ntMetal)
 for u in (165.414,175.593):box(u,-86.843,.181,.176,.412,25.18,ntCold)
 flush('一教 · 东北入口双孔窗、竖肋及六层楼梯间')
ntStair()
def ntCanopy():
 # north screen at the back of the sloping entrance porch
 f=Face(143.209,-102.729,pi);z=.222
 H=21.168;L=23.901
 g=Face(146.307,-102.724,pi)
 ntPocket(g,17.316,H,5.223,20.879,30,25,'north')
 for x,w in [(134.037,7.095),(155.073,.327)]:box(x,-103.338,5.277,w,1.216,H-5.277,ntCold)
 box(134.09,-103.172,H-.029,7.266,1.048,.111,bkDrip)
 # Real door leaves and the solid flanking areas from ground level to the rain hood.
 holes=[(-2.932,2.932,z,3.712),(4.782,7.817,.986,3.219),(-8.671,-5.649,.933,3.256)]
 trimmed_wall(f,-11.898,12.992,.023,5.396,holes,ntWarm,.522,.001)
 entry(f,0,.245,z,5.864,3.49,ntMar,skyGlass,2.529)
 for a,b,l,h in holes[1:]:
  bkStripWindow(f,(a+b)/2,.265,l,b-a,h-l,3,bkTint,False,.55,iron)
  f((a+b)/2,.15,l-.086,b-a+.138,.52,.087,ntSill)
 for a,b in [(-11.723,-8.689),(-5.626,-2.945),(2.944,4.768),(7.822,11.155)]:physical_skin(f,a,b,.393,4.722,-.01)
 for t in [-1,1]:
  u=t*3.114
  f(u,-.118,z,.263,.468,4.528,ntWarm)
  f(u,-.206,z+.084,.277,.318,.171,ntSill)
 f(0,.104,3.708,5.969,.741,.663,bkPale)
 f(0,-.284,3.718,5.974,.027,.058,ntMetal)
 for u in (-1.879,.01,1.866):lightpanel(f,u,.033,3.638,.647,.166)
 # Asymmetric triangular slope rising toward the back and the western return.
 # Leftmost edge is clipped against the pod. No raised duplicate roof under the pitch.
 eave=5.792;val=4.641;hi=9.189
 xl=-11.851;xr=12.837;front=-7.696
 corners=[(xl,front),(9.117,front),(xr,-4.123),(xr,0),(xl,0)]
 p=[f.at(a,b,eave+.008) for a,b in corners]
 f.plate(corners,val,eave-val,cement)
 for i,g0,W in edgeframes([f.xy(a,b)for a,b in corners]):
  g0(0,-.012,val-.009,W+.073,.08,1.141,bkPale)
  for j in range(1,ceil(W/1.492)):g0(-.5*W+j*1.49,-.056,val+.021,.011,.009,1.066,bkDrip)
  g0(0,-.018,eave-.084,W+.122,.145,.111,ntMetal)
  g0(0,-.023,val-.008,W+.11,.13,.046,bkDrip)
 peak=f.at(5.708,.022,hi)
 for i0 in range(len(p)):
  u=p[i0];v=p[(i0+1)%len(p)]
  # Avoid a coplanar flap at the straight edge of the rear wall.
  if i0==3:continue
  B.add([u,v,peak],[(0,1,2)],ntTile)
  cyl(u,peak,.069,ntMetal,9)
  for j in range(1,18):
   v0=Vector(u).lerp(Vector(peak),j/18);v1=Vector(v).lerp(Vector(peak),j/18)
   cyl(v0,v1,.007,ntMetal,6)
 # Flashing up the sloping end walls, return at each drip.
 shape(f,[(xl,eave),(xr,eave),(5.707,hi+.016)],.143,.16,ntCold)
 f(0,-7.707,5.69,18.262,.216,.203,ntMetal)
 for i in range(-4,5):
  for k in [1,2]:
   x=i*2.167
   if x>8.97 and k==2:continue
   ceiling_disc(f,x,-2.926*k,val-.011,.103)
  if i%2==0:fit_lamp('一教 · 北门檐下',f,i*2.15,-2.334,val-.127,46,1.526,.939)
 f(0,-3.614,.09,24.615,8.522,.132,bkWarm)
 # Taper toward the forecourt at a minimal change of grade.
 solid_xy([f.at(x,y,z0) for x,y,z0 in [(-11.745,-10.346,.074),(9.12,-10.346,.074),(9.12,-7.869,.144),(-11.745,-7.869,.144)]],.078,bkSand)
 # Upper link and service roof behind the patterned wall.
 f(-.74,3.627,20.829,21.896,6.384,.165,roofSkin)
 f(-.739,3.57,20.976,21.977,6.361,.184,ntCold)
 f(-.739,3.543,21.158,21.668,6.024,.049,roofSkin)
 f(-.707,6.582,6.018,22.027,.368,14.96,ntCold)
 for t in [-1,1]:f(-.707+t*10.879,3.583,6.098,.419,6.32,14.972,ntCold)
 for i in range(3):
  x=-6.926+i*4.611
  f(x,2.842,21.192,1.796,1.179,.228,bkSand)
  f(x,2.842,21.409,1.084,.789,.664,bkSoffit)
  f(x,2.842,22.073,1.258,.913,.129,bkDrip)
  louver(f,x,2.422,21.537,.783,.456,ntMar,5)
 # Short lobby visible through glass, no extrapolation to unfurnished classrooms.
 f(0,3.724,z-.075,23.817,7.691,.074,pStone)
 f(0,3.721,4.268,23.892,7.692,.236,fuzzy)
 f(0,7.422,z-.121,24.315,.911,.123,pStone)
 f(.834,7.446,.114,25.904,.236,4.329,ntWarm)
 for k in [-1,1]:
  f(k*10.711,3.617,z,.342,7.214,4.26,ashlar)
  security_door(f,k*6.049,7.315,z,2.28,3.104,graphite)
  for v in [1.361,5.339]:
   f(4.611*k,v,z,.603,.582,4.136,ntCold)
   f(4.611*k,v,z,.684,.646,.128,ntSill)
  f(4.429*k,7.289,z,8.831,.181,.133,dkgran)
  pot(f,3.731*k,1.103,z,1.074)
 for i in range(-4,5):
  for j in range(3):
   ceiling_light(f,i*2.179,j*2.113+1.516,4.262,.616,.6,ceilingW)
   if i%2==0:fit_lamp('一教 · 北厅灯盘',f,i*2.179,j*2.113+1.516,4.204,74,.606,.601,(.96,.991,1.))
 # The campus source explicitly describes a laid-brick NEU sign. Its typography is a reconstruction.
 q=f.off(0,7.314)
 q(0,.102,z,7.715,.211,4.071,joint)
 def n_mark(x,y):
  if y<0 or y>1:return False
  if 0<x<1:return x<.187 or x>.813 or abs(x+.843*y-.921)<.123
  if 1.272<x<2.272:return x<1.449 or y<.164 or y>.837 or (abs(y-.487)<.083 and x<2.126)
  if 2.544<x<3.544:
   u=x-3.044
   return abs(u)>.302 if y>.371 else .311<hypot(u,(y-.383)*1.223)<.495
  return False
 for j in range(54):
  for k in range(32+j%2):
   L=max(-3.83,(k-16-.5*(j%2))*.2394);R0=min(3.83,(k+1-16-.5*(j%2))*.2394)
   if R0-L<.025:continue
   mark=n_mark((L+R0)/3.428+1.772,(j-14.5)/25.)
   brickmesh(q.x,q.y,q.a,L+.004,R0-.004,z+.002+.0749*j,.067,.005,.101+U(0,.009)if mark else .01+U(0,.012),pick(brickColors[3:] if mark else brickColors[:5]))
   report['bricks']+=1
 q(0,-.036,.208,7.669,.099,.151,dkgran)
 for i in [-1,0,1]:
  light=fit_lamp('一教 · 砌字掠光',q,i*2.102,-.761,4.127,63,1.871,.352,(1.,.895,.74))
  light.rotation_euler=(Vector(q.at(i*2.102,.21,2.336))-light.location).to_track_quat('-Z','Y').to_euler()
 flush('一教 · 北面坡顶门廊与挑檐下的透砌砖屏')
ntCanopy()
