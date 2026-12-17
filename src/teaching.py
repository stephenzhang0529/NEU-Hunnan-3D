"""First teaching building. Teaching-room groups follow the as-built north/west vs south/east split."""
col('33  一号教学楼  |  阶梯大教室与八角声学墙')
academic_obj=view_mask('一号教学楼 · 切角教室')
academic_dm=25.4
tp=[(74,-170.5),(177.6,-170.5),(177.6,-87),(165.1,-87),(165.1,-96.6),(159.7,-96.6),(159.7,-111.5),(156,-111.5),(156,-151.6),(90,-151.6),(90,-156.3),(80,-156.3),(80,-160.6),(74,-160.6)]
podium=[(76,-143),(93,-143),(93,-153),(156,-153),(156,-111),(151,-111),(151,-100),(131,-100),(131,-87),(80,-87),(80,-111),(76,-111)]
southDz=(25.4-.726)/6
S2=southDz+.222
aw=(177.6-74)/27
awx=lambda j:74+(j+.5)*aw
academic_dz=11.0/3.
def keep_academic(x,y,z,w,d,h):
 # Keep the six-storey L. Rebuild the low lecture wing from the permit-plan outline.
 if x<155.81 and y>-151.29 and x+w*.5<156.61:return False
 if x<155.81 and -153.27<y<-151.29 and w>51.5 and z<6.46 and d<.43 and abs(y+153)<.31:return False
 if 158.85<x<165.31 and y>-110.984 and z<25.32 and w<5.73 and d<15.27 and z+h/2<25.402 and z>.0:return False
 if abs(x-119)<.016 and abs(y+106)<.02 and 57.92<w<58.7 and 4.9<d<5.72 and z>6:return False
 if abs(x-125.8)<.017 and w>103 and 83<d<84.8 and h>24:return False
 if abs(x-116)<.07 and w>79.9 and d>65.9 and 5.9<z+h/2<6.29:return False
 if abs(x-96.81)<.036 and abs(y+98.37)<.056 and w>15.4 and h>11.2:return False
 if abs(y+170.574)<.107 and w<3.42:
  if any(abs(x-awx(i))<aw*.485 for i in (6,7,8,9,12,13,14,15,16,17,18,19,20)) and 4.5<z<8.25:return False
  if any(abs(x-awx(i))<aw*.485 for i in (6,7,8)) and 8.6<z<12.37:return False
 if abs(x-96.81)<2.21 and min(abs(y+87.99),abs(y+108.75))<.365 and 6.53<z<12.82 and w<1.4:return False
 return True
report['replaced']['教学楼重新开洞的实体与外窗']=filter_parts(academic_obj,keep_academic)
pStone=varnish(modular('一教 · 磨光芝麻灰',(.249,.241,.216),(.091,.086,.076),.805,.805,.0016,0,.066,False,rough=.151,relief=.00057),.446,.082)
pLight=varnish(modular('一教 · 浅米色地砖',(.613,.541,.387),(.278,.253,.178),.644,.644,.0016,0,.04,False,rough=.195,relief=.00072),.33,.108)
soundWall=timber_finish('一教 · 蜂蜜色穿孔吸声板',(.461,.269,.113),(1.927,18.25,14.21),.453,.101)
soundGap=shade('吸声板 · 退台暗缝',(.125,.07,.024),.767)
maple=timber_finish('一教 · 圆角浅枫木',(.432,.175,.062),(1.821,24.31,41.1),.379,.141)
orangeTop=timber_finish('一教 · 浅橙木饰板',(.584,.219,.053),(1.814,23.16,32.17),.315,.127)
backboard=shade('一教 · 深绿色搪瓷板',(.008,.034,.021),.582,noise=.332,scale=.058,bump=.00039)
graphite=shade('一教 · 教室钢门',(.043,.055,.071),.392,.279,.151,.147)
shelving=shade('课桌 · 灰色喷粉钢',(.201,.216,.224),.468,.384,.147,.048)
fuzzy=shade('吸声板 · 灰白微孔',(.689,.659,.596),.744,noise=.21,scale=.006,bump=.00042)
sliver=shade('黑板 · 铝合金包边',(.373,.359,.309),.223,.746)
legexit=make('门上 · 疏散灯',(.004,.176,.057),.342,emit=.956)
ceilingW=make('教学馆 · 教室灯盘',(.956,.976,1.),.32,emit=6.123)
zincTile=shade('墙裙 · 灰色磨砂金属',(.161,.159,.143),.287,.526)
def wing_openings():
 # Replace only the solid cores. Glazed rooms now have through-views down to the real paths.
 perimeter_shell(tp,.012,25.189,redCool,.43,(0,3,4,5))
 f=Face(0,-170.5)
 openings=[]
 for i,level in [(i,1)for i in (6,7,8,9,15,16,17,18,19,20)]+[(i,2)for i in (6,7,8)]:
  u=awx(i);w=.416*aw+.073;h=southDz-1.046;sill=level*southDz+.674
  # Keep the slender pier between the first computer-lab bay and the south hall.
  if level==1 and i==15:u+=.123;w-=.246
  openings.append((u-.5*w,u+.5*w,sill,sill+h))
  window_grille(f,u,.024,sill,w,h,iron,clear,2,.631)
  for sg in (-1,1):f(u+sg*(w*.5+.117),-.141,sill-.021,.219,.351,h+.051,redCool)
  f(u,-.116,sill-.107,w+.391,.477,.111,gran)
 x=awx(13);WW=2.912*aw
 openings.append((x-WW*.5,x+WW*.5,S2+.011,S2+3.553))
 window_grille(f,x,.046,S2+.012,WW,3.553,pewter,clear,7,.938)
 f(x,-.057,S2-.081,WW+.319,.38,.119,gran)
 for sg in (-1,1):f(x+sg*(WW/2+.105),-.128,S2,.218,.34,3.562,redCool)
 trimmed_wall(f,74,177.6,.012,25.18,openings,redCool,.446)
 # The north link and podium are generated with the window reveals in north.py.
 # Thin shells in the L wing, with a floor at every existing storey line.
 for j in range(6):
  z=.222+j*southDz
  poly(tp,z-.206,cement if j!=1 else pStone,.206)
 # Lower tier slabs follow the clipped outline.
 flush('一教 · 教学翼各层楼板、深窗与天井洞口')
wing_openings()
transom_clear=pane('一教 · 上亮窗清透玻璃',(.977,.986,.989),.009,.019,.871)
def class_door(f,u,z,w=1.676):
 # 2.70 m leaves, .50 m fanlight and narrow safety glass, as described in the 2017 university record.
 g=f.off(u,0);H=2.7
 # No opaque transom back or fake window insert.
 for k in (-1,1):
  a=.251*w*k
  g(k*(w+.087)/2,.016,z,.097,.24,3.25,graphite)
  half=w*.25-.008
  trimmed_wall(g,a-half,a+half,z+.012,z+H-.012,[(a-.103,a+.103,z+1.278,z+2.11)],graphite,.084,.015)
  for side in (-1,1):
   g(a+side*.103,.024,z+1.277,.021,.103,.838,iron)
  for b in (1.278,2.099):g(a,.024,z+b,.231,.11,.014,iron)
  g.sheet(a,.009,z+1.284,.191,.826,opalGlass)
  g(a,.019,z+.009,w/2-.031,.012,.073,zincTile)
  g(.124*k,.013,z+.727,.058,.047,.346,zinc)
  g(.124*k,-.032,z+.941,.044,.099,.047,nickel)
  g(.168*k,-.087,z+.945,.149,.032,.034,nickel)
  for b in (.245,1.369,2.431):tube(*g.xy(k*w*.5,-.011),z+b,.0145,.115,zinc)
 g(0,.034,z+H,w+.053,.177,.075,graphite)
 g(0,.036,z+H+.463,w+.135,.201,.067,graphite)
 g.sheet(0,.084,z+H+.051,w-.02,.42,transom_clear)
 g(0,.055,z+H+.024,.058,.141,.462,graphite)
 g(0,-.007,z+3.251,.337,.071,.118,iron)
 g(0,-.052,z+3.264,.298,.019,.1,legexit)
 g.label('安全出口',.028,-.066,z+3.313,.048,white,.001,'一教 · 通道标识')
 # Slim door outline, running person and directional arrow on the acrylic exit light.
 g(-.119,-.066,z+3.284,.021,.005,.061,white)
 g(-.113,-.071,z+3.289,.019,.005,.05,legexit)
 roundel(g,-.098,-.07,z+3.337,.0055,white,14,.003)
 for line in [[(-.097,.329),(-.087,.319),(-.077,.324)],[(-.083,.327),(-.097,.329),(-.107,.318)],[(-.094,.327),(-.088,.313),(-.112,.311),(-.119,.294)],[(-.09,.314),(-.084,.301),(-.073,.295)]]:
  path3(g,[(x,-.073,z+3+y)for x,y in line],.0034,white,8)
 g(-.091,-.073,z+3.312,.008,.004,.013,white)
 g(0,0,z-.016,w+.18,.213,.03,nickel)
def green_board(f,w,z,h,pair=False):
 f(0,.032,z,w,.141,h,iron)
 n=2 if pair else 1
 for i in range(n):
  for j in range(n):
   x=(i-(n-1)/2)*w/n;y=z+j*h/n
   f(x,-.069,y,w/n-.027,.083,h/n-.027,backboard)
   for k in (-1,1):f(x+k*(w/n-.031)*.5,-.127,y,.035,.046,h/n,sliver)
   for t in [0,h/n-.031]:f(x,-.136,y+t,w/n,.073,.029,sliver)
 f(0,-.116,z-.083,w+.133,.251,.062,zinc)
 f(0,-.226,z-.024,w+.119,.027,.027,nickel)
 for t in (-1,1):
  f(t*(w/2-.119),-.204,z+h-.28,.052,.101,.207,zinc)
  f(t*w*.392,-.181,z-.013,.18,.072,.045,iron)
 for x in (-.512,-.71,1.217):f.pipe((x,-.188,z-.011),(x+.077,-.182,z-.011),.008,pvc,8)
def podium_teacher(f,z):
 f(0,0,z,1.279,.707,.089,apron)
 f(0,0,z+.079,1.21,.66,.857,pvc)
 f(0,-.339,z+.143,.775,.027,.746,graphite)
 f(-.478,-.331,z+.256,.192,.024,.534,white)
 for k in range(10):f(.533,-.335,z+.215+k*.042,.095,.031,.013,zinc)
 f(0,0,z+.916,1.349,.723,.101,apron)
 soft_rect(f,0,0,z+.989,1.404,.759,.055,.043,.008,teak)
 f(-.121,.044,z+1.042,.579,.361,.022,reflect)
 f(.396,.081,z+1.041,.171,.23,.023,zinc)
 for j in range(4):f(.39,.042+j*.033,z+1.061,.114,.017,.007,white)
 path3(f,[(-.529,.17,z+1.037),(-.531,.169,z+1.394),(-.435,.17,z+1.477),(-.237,.14,z+1.531)],.008,iron)
 f.pipe((-.26,.143,z+1.526),(-.164,.128,z+1.551),.025,black,14)
def projector(f,u,v,z,drop=.256):
 f(u,v,z-.031,.259,.211,.05,apron)
 tube(*f.xy(u,v),z-drop,.029,drop,nickel,16)
 f(u,v,z-drop-.026,.417,.297,.049,zinc)
 soft_rect(f,u,v,z-drop-.152,.524,.402,.132,.029,.012,pvc)
 roundel(f,u+.118,v-.192,z-drop-.081,.058,black,24,.029)
 roundel(f,u+.118,v-.224,z-drop-.081,.04,glassblack,24,.009)
 for j in range(14):f(u-.211+j*.014,v-.202,z-drop-.118,.008,.004,.067,iron)
def assignment_desk(f,pitch,kind=0):
 # Real folded-steel support, cable shelf, pivoting seat, bent timber back and underside bolts.
 ar=orangeTop if not kind else maple
 for k in [-1,1]:
  u=k*(pitch*.5-.044)
  f(u,-.037,.009,.042,.561,.036,shelving)
  for sy in (-1,1):
   f(u,sy*.231-.04,0,.051,.057,.041,graphite)
   tube(*f.xy(u,sy*.23-.039),.036,.008,.013,nickel,8)
  tapered(f,u,-.176,.038,.037,.081,.653,.0,.149,shelving,1.)
  f(u,-.091,.617,.038,.375,.084,shelving)
  f(u,.011,.321,.041,.298,.049,shelving)
  f.pipe((u,-.137,.139),(u,.084,.654),.014,shelving,8)
  f.pipe((u,.043,.346),(u,.303,.384),.023,shelving)
  f.pipe((u,.303,.366),(u,.355,.805),.017,shelving)
 soft_rect(f,0,-.115,.704,pitch-.007,.403,.037,.026,.006,ar,3)
 f(0,-.119,.549,pitch-.049,.341,.024,iron)
 f(0,-.297,.361,pitch-.031,.029,.316,ar)
 for h in (.437,.629):f(0,-.312,h,pitch-.047,.008,.012,sliver)
 soft_rect(f,0,.193,.406,pitch-.114,.321,.036,.047,.014,ar,4)
 soft_rect(f,0,.319,.576,pitch-.094,.026,.247,.011,.006,ar,4,dy=.043,dw=.037)
 for k in (-1,1):
  f(k*(pitch-.096)*.5,.341,.624,.036,.034,.157,iron)
  f.pipe((k*(pitch-.12)*.5,.332,.653),(k*(pitch-.12)*.5,.373,.653),.0075,nickel)
  f(k*(pitch-.121)*.5,.326,.619,.061,.022,.113,zinc)

def deskitems(f):
 f(0,.011,.0,.239,.292,.02,blueInk)
 f(0,.011,.02,.229,.28,.003,white)
 for j in range(5):
  for i in range(3):
   f(-.014+.034*i,.098-(j*3+i)*.014,.023,.123,.0013,.0007,zinc)
 f(.111,.003,.025,.012,.171,.012,graphite)
 for i in range(11):tube(*f.xy(-.111,.014*i-.073),.021,.006,.006,iron,9)
studentPad=prefab('课堂 · 笔记与签字笔',deskitems)
schooldesk=prefab('课堂 · 橙色连排课桌',assignment_desk,.628)
run('lecture_bench')
def panelled(f,length,z,h):
 f(0,.044,z,length,.088,h,soundWall)
 n=max(1,round(h/.081))
 for j in range(n):f(0,-.004,z+(j+.5)*h/n,length,.018,.0081,soundGap)
 for u in np.linspace(-length*.5+.601,length*.5-.498,max(1,round(length/1.43))):f(u,-.009,z,.007,.013,h,walnut)
 f(0,-.012,z,length,.064,.118,teak)
run('angled_doors')
def auditorium():
 # This is the northern, clipped 15.61 × 20.76 m lecture shell.
 f=Face(96.81,-98.37,-pi*.5);r=10.38;d=7.805;cut=20.76*.256
 hull=[(-r+cut,-d),(r-cut,-d),(r,-d+cut),(r,d-cut),(r-cut,d),(-r+cut,d),(-r,d-cut),(-r,-d+cut)]
 pts=[f.xy(*p)for p in hull]
 z=6.394;ceiling=12.108
 poly(pts,z-.223,pLight,.225)
 for i,g,w in edgeframes(pts):
  if i in (2,6):
   holes=[]
   for j in [-1,0,1]:
    u=j*.269*w
    ht=(17.62-6.7)/3-1.54
    holes.append((u-w*.067,u+w*.067,7.16,7.16+ht))
    window_grille(g,u,-.027,7.16,w*.134,ht,pewter,clear,1,.646)
   trimmed_wall(g,-w/2,w/2,6.244,12.411,holes,redCool,.395)
   trimmed_wall(g,-w/2,w/2,z,ceiling,holes,warmW,.056,.389)
   g(0,.481,z+2.814,w,.189,.193,graphite)
   for j in range(16):g((j-7.5)*w/16,.478,z+2.849,w/16-.017,.199,.071,white)
  else:
   g(0,.224,6.247,w,.448,6.164,redCool)
   if i in (3,4,5):
    g(0,.461,z,w,.044,ceiling-z,warmW)
    continue
   if i in [0,1,7]:panelled(g.off(0,.534,pi),w-.192,z,ceiling-z)
   else:g(0,.477,z,w,.063,ceiling-z,warmW)
  if i in (3,4,5):continue
  g(0,.529,ceiling-.569,w-.246,.319,.581,cUpper if 'cUpper' in globals()else warmW)
  for a in np.arange(-w*.5+.67,w*.5-.24,1.126):
   roundel(g.off(a,.694,pi),0,0,ceiling-.297,.117,white,24,.018)
   roundel(g.off(a,.694,pi),0,-.022,ceiling-.297,.083,iron,24,.022)
 front_limit=splayed_front(f,z,ceiling)
 # Fan-shaped desk groups and radial stairs. All support feet follow the tier, including in the side sectors.
 rows=11;count=0;cells={}
 for j in range(rows):
  y=3.591-j*row_pitch;step=step_h*j
  def half(t):return min(front_limit(t),r-max(0,abs(t)-(d-cut))-.679)
  t0=y-.529;t1=y+.423
  domain=[(-half(t0),t0),(half(t0),t0),(half(t1),t1),(-half(t1),t1)]
  f.plate(domain,z+.002,step+.039,pLight)
  f(0,t1-.026,z+.036+step,half(t1)*2-.011,.036,.009,zincTile)
  for sg in (-1,1):f(0,t1-.077+sg*.017,z+.042+step,half(t1)*2-.071,.011,.004,gran)
  # Outer groups toe inward. Central group continues to step down towards the lectern.
  avail=min(half(t0),half(t1))-.48
  sideN=max(0,int((avail-4.081)/.61))
  for i in range(-5-sideN,5+sideN):
   k=1 if i>=0 else -1;idx=i if k==1 else -i-1
   outer=idx>=5
   x=k*((idx+.5)*.591+(.984 if outer else 0))
   angle=k*.083 if outer else k*.006*idx
   q=f.off(x,y-.051,pi+angle)
   cells[(j,i)]=(q,z+step+.041)
   if (j*7+i*3)%39==13:place('阶梯 · 笔记本',studentPad,q.off(0,-.089),z+step+.783)
   count+=1
  for k in (-1,1):
   f(k*3.444,t1-.14,z+step+.041,.86,.038,.007,teak)
   if j:f(k*3.444,t1-.088,z+step-.085,.302,.021,.032,fixture)
 populate_tiers(cells)
 f(0,-6.977,z,10.714,.994,.039+(rows-1)*step_h,pLight)
 for k in (-1,1):
  for a in (1,2,3,4,5,6,7,8):
   x0=k*(.61+(a-1)*1.236)
   w=2*min(7.251,d-max(0,abs(x0)+.813-(r-cut))-.488)
   f(x0,0,ceiling-.025,.005,w,.037,cap)
 poly(pts,ceiling+.004,fuzzy,.226)
 for j in range(5):
  y=(j-2)*2.719
  n=6 if j in (0,4) else 7 if j in (1,3) else 8
  w=2*(r-max(0,abs(y)+1.041-(d-cut))-.578)
  f(0,y-1.262,ceiling-.024,w,.01,.029,cap)
  for i in range(-n,n):
   x=(i+.5)*1.112
   if abs(x)>w*.5-.177:continue
   ceiling_light(f,x,y,ceiling-.033,.243,1.747)
   if i%4==0:fit_lamp('一教 · 阶梯灯带',f,x+1.227,y,ceiling-.111,194 if y<1.45 else 255,2.928,1.746,(1.,.954,.884))
 for u in [-2.53,2.53]:
  projector(f.off(u,1.267,pi),0,0,ceiling-.064,.457)
  fit_lamp('一教 · 讲台洗墙灯',f,u,5.673,ceiling-.201,248,3.772,1.483)
 for y in (-4.219,3.817):
  tube(*f.xy(0,y),ceiling-.911,.004,.902,black,8)
  tube(*f.xy(0,y),ceiling-1.057,.026,.15,iron,14)
 report['auditorium']={'level':z,'desks':count,'rows':rows,'building':'1号教学楼北翼','center_m':[f.x,f.y]}
 flush('一号教学楼 · 阶梯、讲台、穿孔吸声木饰面与灯带',.002)
auditorium()

col('34  一号教学楼  |  普通教室、南门厅和西侧天井')
def ajar_door(f,z,flip=1):
 # Door swings into the 1 m recess. No door leaf obstructs the corridor.
 w=1.77
 for k in (-1,1):
  f(k*(w/2+.011),0,z,.115,.261,3.288,graphite)
  g=f.off(k*(w/2-.031),0,(k*.469*pi if k==flip else 0)).off(-k*.427,0)
  g(0,0,z+.013,.836,.047,2.687,graphite)
  g(0,-.028,z+.018,.831,.018,.173,apron)
  for b in (1,-1):
   g(-k*.077,b*.026,z+1.219,.221,.029,.859,black)
   g.sheet(-k*.077,b*.047,z+1.241,.186,.804,skyGlass)
   g(-k*.311,b*.038,z+.807,.044,.043,.217,sliver)
   g(-k*.311,b*.078,z+.99,.039,.081,.036,nickel)
   g(-k*.241,b*.113,z+.987,.177,.034,.037,nickel)
  for h in (.243,1.36,2.418):tube(*f.xy(k*(w/2-.04),-.078),z+h,.014,.148,apron,10)
 f(0,0,z+2.694,w,.182,.081,graphite)
 f(0,0,z+3.213,w+.053,.186,.079,graphite)
 f.sheet(0,.003,z+2.729,w,.492,opalGlass)
 f(0,-.014,z+2.715,.049,.118,.531,graphite)
 f(0,.002,z-.014,1.972,.267,.022,nickel)
def ordinary_class():
 z=S2+.017;ceiling=z+3.486
 xmin=97.174;xmax=112.23;ym=-165.729
 tilezone(xmin,xmax,-170.079,-161.346,z,.022,pLight)
 boxgrid(pMatch,xmin,xmax,-170.084,-161.304,ceiling,.612,fuzzy)
 for x in (xmin,xmax):
  box(x,ym,z,.173,8.773,3.607,warmW)
  box(x,ym,z,.208,8.801,.113,zincTile)
 f=Face(0,-170.066)
 cuts=[]
 for i in (6,7,8,9):
  u=awx(i);w=.416*aw+.073;h=southDz-1.046
  cuts.append((u-.5*w,u+.5*w,southDz+.674,southDz+.674+h))
  radiator(f,u,.123,z+.015,1.378)
  f(u,.117,z+3.171,2.667,.214,.111,apron)
  # Narrow folds at the jambs leave the campus visible beyond.
  for sg in (-1,1):
   g=u+sg*(w/2+.25);panel=[f.at(g+(i-6)*.064,.181+.054*(-1)**i,z+hh)for hh in (.141,3.171)for i in range(13)]
   B.add(panel,[(i,i+1,i+14,i+13)for i in range(12)],curtain[1])
  for sg in (-1,1):
   f(u+sg*.494,0,z+1.19,.022,.051,.162,zinc)
 trimmed_wall(f,xmin,xmax,z,ceiling,cuts,warmW,.069,-.049)
 f(104.74,.06,z,15.059,.041,.123,dkgran)
 # Double recessed doorway at the front and rear. Both face the real corridor.
 north=Face(0,-161.451,pi)
 offsets=[-110.323,-99.289]
 trimmed_wall(north,-xmax,-xmin,z,z+3.811,[(c-1.026,c+1.026,z,z+3.533)for c in offsets],warmW,.217)
 for u in offsets:
  q=north.off(u,.847)
  for k in (-1,1):q(k*.96,-.385,z,.167,.923,3.604,warmW)
  q(0,-.313,z+3.263,1.946,.972,.374,warmW)
  ajar_door(q,z,1 if u<-105 else -1)
  q(.0,-.994,z+3.382,.442,.107,.163,graphite)
  q(.0,-1.056,z+3.411,.374,.031,.112,legexit)
  q(1.457,-.857,z+1.377,.267,.068,.427,nickel)
  for t in range(5):q(1.457,-.896,z+1.473+t*.054,.2,.021,.009,zinc)
 stage=Face(xmin+.089,ym,pi/2)
 green_board(stage.off(0,-.028),5.405,z+.989,1.414,True)
 stage(0,-.836,z,6.936,1.656,.11,maple)
 stage(0,-1.653,z+.069,6.936,.048,.06,zinc)
 podium_teacher(stage.off(.661,-1.042),z+.111)
 for k in [-1,1]:stage(k*3.247,-.146,z+2.314,.274,.274,.461,pvc)
 # A straight run of grouped desks, two aisles.
 n=0
 for row in range(10):
  x=101.003+.941*row
  for j in range(8):
   v=(j-3.5)*.629+(-.956 if j<2 else .956 if j>5 else 0)
   q=Face(x,ym+v,-pi/2)
   place('普通教室 · 连排钢架课桌',schooldesk,q,z)
   if (j+row*5)%19==2:place('普通教室 · 笔记',studentPad,q.off(0,-.098,U(-.19,.19)),z+.742)
   n+=1
 for j in range(5):
  x=98.706+j*3.027
  for k in range(3):
   y=ym+(k-1)*2.439
   ceiling_light(pMatch,x,y,ceiling,1.192,.559)
   if j%2==0:fit_lamp('一教 · 普通教室面光',pMatch,x+.36,y,ceiling-.126,169,1.643,1.016,(1.,.969,.903))
  for k in (-1,1):
   y=ym+k*1.219
   if j%2:vent(pMatch,x+.876,y,ceiling-.01,.462,.462)
   else:ceiling_disc(pMatch,x+.877,y,ceiling-.005,.052)
 for k in [-1,1]:
  ceiling_light(pMatch,97.993,ym+1.48*k,ceiling-.017,.096,2.226)
  projector(Face(100.563,ym+1.029*k,-pi/2),0,0,ceiling,.191)
 f=Face(xmax-.125,ym,-pi/2)
 f(0,0,z+1.44,.442,.114,.498,pvc)
 roundel(f,0,-.066,z+1.704,.173,graphite,36,.023)
 roundel(f,0,-.089,z+1.704,.156,opalm,36,.014)
 for i in range(12):
  a=pi*i/6;f.pipe((.131*cos(a),-.106,1.704+z+.131*sin(a)),(.151*cos(a),-.106,1.704+z+.151*sin(a)),.004,iron,6)
 f.pipe((0,-.113,z+1.704),(.055,-.113,z+1.636),.006,iron,7)
 f.pipe((0,-.113,z+1.704),(-.11,-.113,z+1.649),.005,iron,7)
 report['ordinary']={'desks':n,'door_m':2.7,'fanlight_m':.5,'floor':z,'bounds':[xmin,xmax,-170.5,-161.451]}
 flush('一教 · 普通教室、凹龛门与四组窗',.0024)
ordinary_class()

def main_corridor():
 z=S2+.014;top=z+3.465
 # A single through corridor, with the double doors set back by .85 m.
 tilezone(92.381,155.94,-161.432,-157.161,z,.026,pStone)
 tilezone(119.247,132.551,-170.019,-161.397,z,.024,pStone)
 f=Face(0,-161.44,pi)
 boxgrid(pMatch,92.492,156.023,-161.42,-157.018,top,.597,fuzzy)
 boxgrid(pMatch,119.191,132.639,-170.039,-161.409,top,.608,fuzzy)
 for a,b in [(92.37,97.171),(112.235,119.282),(132.538,155.934)]:
  holes=[(u-.853,u+.853,z,z+3.233)for u in (-115.621,-135.23,-141.557,-149.92)if -b<u<-a]
  trimmed_wall(f,-b,-a,z,z+3.482,holes,warmW,.19)
  trimmed_wall(f,-b,-a,z,z+.118,holes,zincTile,.057,-.051)
 for u in (-115.621,-135.23,-141.557,-149.92):
  class_door(f.off(u,-.062),0,z)
  if u>-132:door_view(f.off(u,0),z,3.341,2.151)
 f=Face(0,-157.093)
 for j in range(9):
  a=92.31+j*7.08
  holes=[(a+1.656,a+3.372,z,z+3.243)] if j in [2,3,5,6,8] else []
  trimmed_wall(f,a,a+7.08,z,z+3.551,holes,redLight if j in (1,4,5) else warmW,.181)
  trimmed_wall(f,a,a+7.08,z,z+.129,holes,zincTile,.051,-.032)
  if holes:
   class_door(f.off(a+2.514,-.051),0,z)
   door_view(f.off(a+2.514),z,3.43,2.482)
  else:notice(f,a+3.017,-.088,z+1.061,2.379,1.162,6,'教 学 公 告')
 for x,t in [(92.316,-1),(155.911,1)]:
  q=Face(x,-159.345,t*pi*.5+pi)
  q(0,.077,z,4.399,.153,3.618,red)
  q(0,-.039,z+.232,3.881,.161,3.201,behind[4])
  glazed(q,0,-.18,z+.311,3.732,3.081,skyGlass,iron,.861,.922)
  pot(q,1.429,-.728,z,1.319)
  fit_lamp('一教 · 走廊端景',q,0,-.671,top-.127,246,2.414,.614,(.923,.948,1.))
 # Full height glass in the south hall is directly connected to the corridor.
 for k in (-1,1):
  a=125.872+k*6.622;q=Face(a,-165.741,k*pi*.5+pi)
  holes=[(u-.857,u+.857,z,z+3.246)for u in (-2.562,.916)]
  trimmed_wall(q,-4.355,4.355,z,z+3.708,holes,red,.232)
  trimmed_wall(q,-4.355,4.355,z,z+.128,holes,dkgran,.114,-.051)
  for x in (-2.562,.916):
   class_door(q.off(x,-.034),0,z)
   if k<0:door_view(q.off(x),z,2.509,1.732)
  q(-2.342,-.145,z+.342,.498,.166,.147,graphite)
  q(-2.342,-.235,z+.364,.412,.027,.111,legexit)
  f=Face(125.8+k*6.263,-169.972)
  f(0,.117,z,1.101,.125,3.684,red)
 for j in range(3):
  u=120.64+j*5.158;f=Face(u,-169.414)
  for k in range(3):tube(*f.xy(k*1.72,0),z,.031,1.136,nickel,14)
  for h in (.192,.469,.768,1.135):f.pipe((0,0,z+h),(5.159 if j<2 else .032,0,z+h),.03 if h>1 else .014,nickel,12)
 for x in np.arange(93.83,155.871,2.976):
  ceiling_light(pMatch,x,-159.301,top,.589,.59)
  if round(x)%3:vent(pMatch,x+.75,-157.92,top,.421,.424)
  fit_lamp('一教 · 走廊灯',pMatch,x,-159.312,top-.107,92,.672,.726,(.959,.977,1.))
 for u in (-1,0,1):
  for v in (-1,0,1):
   x=125.758+u*3.623;y=-165.764+v*2.472
   ceiling_light(pMatch,x,y,top,.573,.591)
   if u==0:fit_lamp('一教 · 大厅灯',pMatch,x,y,top-.11,178,2.213,1.531,(.941,.976,1.))
 flush('一教 · 南向落地窗厅、公告和贯通走廊',.0027)
main_corridor()
def west_ceiling():
 # West octagonal lightwell with genuine stepped masonry and a glazed rectangular aperture.
 f=Face(84.248,-105.579);z=.245;top=16.47
 w=4.143;d=2.258;k=1.151
 pts=[(-w+k,-d),(w-k,-d),(w,-d+k),(w,d-k),(w-k,d),(-w+k,d),(-w,d-k),(-w,-d+k)]
 ring=[f.xy(*p)for p in pts]
 for j,g,L in edgeframes(ring):
  q=g.off(0,.073,pi)
  q(0,.202,5.746,L+.043,.387,top-5.693,redCool)
  # Several bands of hit-and-miss brickwork change the high-angle shadow.
  m=round(L/.248);pitch=L/m
  dh=.078
  for row in range(int((top-5.714)/dh)):
   zz=5.714+row*dh
   perforated=any(a<zz<b for a,b in ((5.78,6.483),(7.319,8.77),(10.176,11.414),(12.759,14.363),(15.513,16.234)))
   for i in range(m+row%2):
    a=max(-L*.5,-L*.5+(i-.5*(row%2))*pitch)
    b=min(L*.5,-L*.5+(i+1-.5*(row%2))*pitch)
    depth=.079 if perforated and (i+row)%2==1 else -.004
    if b-a<.009:continue
    q((a+b)/2,-.027-depth*.5,zz,b-a-.008,.058+depth,dh-.008,pick(brickColors))
    report['bricks']+=1
  q(0,-.009,5.544,L+.142,.686,.177,cap)
  q(0,-.023,top-.303,L+.114,.347,.142,zinc)
  q(0,-.195,top-.184,L+.107,.258,.128,opalm)
  if j%2==1:
   q(0,.22,z,L+.178,.483,5.317,red)
   q(0,.021,z,L+.147,.098,.174,gran)
  if j in (0,4):
   for sg in [-1,1]:q(sg*(L*.5-.572),.174,z,1.161,.353,5.314,red)
   q(0,.182,z+3.663,L,.343,1.642,red)
  if j in (3,7):
   q(0,-.14,top-1.464,.616,.256,.256,cFlank if 'cFlank'in globals()else metalRed)
   q(0,-.153,top-1.279,.521,.044,.12,warmSpot)
 # Strip skylight. Metal channels are below the glass, flashing wraps around the outside.
 for t in (-1,1):
  f(0,t*1.591,top-.15,8.794,1.744,.246,warmW)
  f(t*3.606,0,top-.15,1.532,1.788,.246,warmW)
  f(0,t*.805,top-.129,5.938,.143,.373,satin)
  f(t*2.826,0,top-.128,.144,1.58,.371,satin)
  f(0,t*2.384,top+.093,8.824,.072,.052,zinc)
 for j in range(15):
  x=(j-7)*.402
  f(x,0,top-.053,.042,1.678,.104,pvc)
  if j<14:
   B.add([f.at(x+t,b,top+.086)for t,b in [(0,-.851),(.402,-.851),(.402,.851),(0,.851)]],[(0,1,2,3)],opalGlass)
 f(0,0,top-.061,5.644,.041,.058,pvc)
 # Tapered infill covers corner gaps at the head, not the lantern.
 for i in [-1,1]:
  for j in [-1,1]:
   f(i*(w-k*.5),j*(d-k*.5),top-.153,1.44,1.562,.221,warmW)
 f(0,0,.228,12.441,8.911,.018,pStone)
 # West door leads into the real forecourt. Entry glazing is on the exterior face.
 for sy in [-1,1]:
  q=f.off(0,sy*4.629,pi if sy<0 else 0)
  holes=[(u-.856,u+.856,z,z+3.241)for u in (-2.027,2.027)]
  trimmed_wall(q,-5.206,5.206,z,z+5.611,holes,red,.147)
  for u in (-2.027,2.027):
   class_door(q.off(u,-.03),0,z)
   door_view(q.off(u),z,2.64,1.281)
  for u in (-3.713,3.713):pot(q,u,-.486,z,1.519)
  fit_lamp('西门厅 · 入口漫反射',q,0,-1.021,4.652,445,3.731,1.046,(1.,.91,.819))
 fit_lamp('西门厅 · 天光',f,0,0,top-.148,873,5.21,1.070,(.927,.969,1.))
 for k in [-1,1]:
  lamp0=fit_lamp('西门厅 · 砖墙掠光',f,0,k*1.451,6.144,87,4.951,.529,(1.,.757,.494))
  lamp0.rotation_euler.x=pi*.809*k
 report['west_foyer']={'center_m':[f.x,f.y],'walls':8,'height':top,'rooflight':[5.628,1.61]}
 flush('一教 · 西门厅跳砖、八角竖井和天窗')
west_ceiling()
run('north')
labRandom=R.getstate()
R.seed(268957)
run('class_labs')
R.setstate(labRandom)
