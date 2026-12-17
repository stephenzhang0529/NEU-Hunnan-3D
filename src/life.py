"""Life Sciences building. Site plan has a stepped gallery, not one continuous six-level extrusion.
The ground and roof of each main wing are independently defined to avoid floating plant."""
col('46  生命学馆  |  分层庭院、南立面与楼梯大厅')
replace('生命学馆等高院落和原排气箱',lambda o:o.name.startswith(('生命学馆 · 双开口庭院','生命学馆 · 排风与送风支管')))
region(127.211,272.331,34.306,178.732)
lfZ=.486;lfFloor=4.172
lfLevel=[lfZ+i*lfFloor for i in range(7)]
lfGlass=pane('生命学馆 · 石墨蓝中空玻璃',(.788,.832,.864),.119,.037,1.164)
lfRed=brick('生命学馆 · 红色页岩砖',(.247,.071,.041))
lfSand=modular('生命学馆 · 室外片石',(.414,.36,.352),(.13,.101,.086),.638,.318,.0037,.5,.123,False,rough=.681)
lfStone=modular('生命学馆 · 浅灰石材竖肋',(.604,.587,.552),(.146,.147,.142),.868,1.319,.0038,0,.092,rough=.512)
lfAwning=shade('生命学馆 · 乳白型材',(.618,.59,.569),.352,.252,.078,.179,.00032)
lfHearth=shade('生命学馆 · 廊柱暖红砖',(.197,.062,.034),.633,.03,.42,.029,.0023)
lfGreen=shade('生命学馆 · 玻璃后百叶',(.178,.197,.192),.439,.04,.124,.047,.00021)
lfDamp=shade('生命学馆 · 阴影槽',(.033,.024,.016),.672)
lfFront=Face(181.34,48.176)
lfNorth=[(132.367,102.831),(181.34,102.831),(181.34,120.781),(149.864,120.781),(149.864,152.55),(200.744,152.55),(200.744,170.119),(132.367,170.119)]
lfSouth=[(181.34,48.176),(254.749,48.176),(254.749,65.271),(199.939,65.271),(199.939,121.63),(181.34,121.63)]
lfEast=[(237.317,65.271),(254.749,65.271),(254.749,79.478),(258.999,79.478),(258.999,111.82),(255.216,111.82),(255.216,119.836),(236.081,119.836),(236.081,80.478),(237.317,80.478)]
lfRooms=[[(199.939,65.271),(215.52,65.271),(215.52,80.44),(199.939,80.44)],[(171.022,126.768),(197.139,126.768),(197.139,142.958),(171.022,142.958)],[(236.29,127.71),(270.832,127.71),(270.832,144.864),(236.29,144.864)]]
lfParts=[(lfNorth,4,'北翼'),(lfSouth,6,'南翼'),(lfEast,5,'东翼'),(lfRooms[0],3,'小庭院'),(lfRooms[1],1,'西小厅'),(lfRooms[2],2,'东小厅')]
report['life_sciences']={'datum':'由公示总图 3 号楼分段层数、外轮廓、项目底图屋顶错位和公开立面推算','wings':{tag:[n,round(lfLevel[n],3),p]for p,n,tag in lfParts},'atrium':'南入口实拍、校方健步行报道，厅堂尺度及位置为推定'}

lfHub=Face(200.669,48.176)
def lfBays(f,L,n,m,k0=0):
 # Brick punched windows on the lower levels. Above the stone sill, closer white mullions span the upper two levels.
 if L<3.481:
  wall(f,-L/2,L/2,lfLevel[k0],lfLevel[n]-lfLevel[k0],lfRed,.397)
  return
 nb=max(1,round((L-.524)/4.095));step=(L-.534)/nb
 for k in range(k0,n):
  up=k>=4
  bt=lfLevel[k];tp=lfLevel[k+1]-.206
  holes=[]
  for j in range(nb):
   u=step*(j-(nb-1)/2)
   w=step*(.841 if up else .623)
   hh=3.188 if up else 2.433
   lower=bt+(.456 if up else .974)
   holes.append((u-w/2,u+w/2,lower,lower+hh))
   bkStripWindow(f,u,.187,lower,w,hh,3 if up else 2,lfGlass,True,.633)
   if up:
    f(u-w/2-.213,-.191,bt,.503,.624,lfFloor-.024,lfAwning)
    f(u-w/2-.213,-.527,bt+.024,.552,.065,lfFloor-.046,white)
   elif k%3==0 or (j+2*k)%5==0:
    for q in (-1,1):f(u+q*(w/2-.093),.148,lower+.069,.082,.109,hh-.147,bkSoffit)
    f(u,.153,lower+hh-.123,w-.111,.121,.08,bkSoffit)
  trimmed_wall(f,-L/2,L/2,bt,tp+.237,holes,lfStone if up else m,.422)
  if up:
   f(0,-.089,bt-.043,L+.061,.315,.121,bkSoffit)
  if k==0:
   f(0,-.041,.062,L+.018,.181,bt+.014,dkgran)
  if k==3 and n>4:
   f(0,-.228,lfLevel[4]-.144,L+.129,.638,.276,lfAwning)
 # Small vertical services on the inner returns.
 if L>12 and k0==0:
  hopper(f,L/2-.263,-.233,.621,lfLevel[n]-.577,bkDrip)
def lfFloors(p,n,name):
 z=lfLevel[n]
 poly(p,.059,gran,lfZ-.059)
 for k in range(1,n+1):
  h=lfLevel[k]
  if name=='南翼'and k==1:
   for a,b,c,d in [(181.34,190.644,48.176,65.271),(210.694,254.749,48.176,65.271),(181.34,199.939,65.271,121.63)]:
    bkSlab(a,b,c,d,h-.293,.293,cement)
   continue
  poly(p,h-.286,roofSkin if k==n else bkSoffit,.286)
 for j,f,L in edgeframes(p):
  bkParapet(f,-L/2,L/2,z,.56,.243,lfStone if n>4 else lfRed)
  if name=='南翼' and j==0:continue
  if name=='南翼' and j==5:
   # Attachment to lower four-storey western wing, skip the coincident end.
   lfBays(Face(181.34,75.503,-pi/2),54.654,6,lfRed)
   lfBays(Face(181.34,111.751,-pi/2),17.862,6,lfRed,4)
   continue
  if name=='南翼' and j==2:
   for x1,x2,skip in [(199.939,215.52,3),(215.52,237.317,0),(237.317,254.749,5)]:
    lfBays(Face(.5*(x1+x2),65.271,pi),x2-x1,n,lfRed,skip)
   continue
  if name=='南翼' and j==3:
   lfBays(Face(199.939,72.856,pi/2),15.169,n,lfRed,3)
   lfBays(Face(199.939,101.035,pi/2),41.19,n,lfRed,0)
   continue
  if name=='小庭院' and j in (0,3):continue
  if name=='东翼'and j==0:continue
  if name=='北翼' and j==1:continue
  if name=='北翼' and j==0:
   # One row of windows on each side of the large A identification.
   lfNorthElevation(f,L)
   continue
  if name in ('西小厅','东小厅') and ((j==1 and name=='西小厅')or(j==3 and name=='东小厅')):
   w=min(L-3,6.773)
   for a,b in [(-L/2,-w/2),(w/2,L/2)]:wall(f,a,b,lfZ,z-lfZ,lfRed,.38)
   entry(f,0,.262,lfZ,w,3.247,iron,bkGlass,2.363)
   f(0,.241,lfZ+3.244,w,.44,z-lfZ-3.245,lfRed)
   f(0,-1.182,lfZ+3.143,w+.436,2.631,.176,cap)
   bkPortico(f,lfZ,w+.211,1.124,3)
   continue
  lfBays(f,L,n,lfRed)
 flush('生命学馆 · '+name+' · 开窗、窗侧和分层结构',.0015)
def lfNorthElevation(g,L):
 f=g.off(-L/2);w=2.651
 holes=[]
 for k in range(4):
  z=lfLevel[k]+.863
  for j in range(11):
   u=2.464+j*4.087
   holes.append((u-w/2,u+w/2,z,z+2.483))
   bkStripWindow(f,u,.211,z,w,2.483,2,lfGlass,True,.61)
   if j%2:
    f(u,.124,z+1.91,w,.153,.073,cap)
    for q in (-1,1):f(u+q*1.241,.11,z,.069,.19,2.473,cap)
 trimmed_wall(f,0,L,.219,lfLevel[4],holes,lfRed,.636)
 f(L*.5,-.01,.073,L,.184,.447,dkgran)
 f(L*.5,-.041,lfLevel[4]-.231,L,.284,.168,cap)
 plate_label(f,'A',L-2.834,-.021,15.174,1.074,1.316,lfAwning,.08,'生命学馆 · 北翼座号')
def lfVisor(f,u,v,z,x,y):
 f(u,v,z,x,y,.203,bkSoffit)
 f(u,v-y*.5+.035,z+.018,x+.075,.124,.343,bkPale)
 for k in (-1,1):
  f(u+k*x/2,v,z+.031,.128,y,.311,bkPale)
  lightpanel(f,u+k*x*.264,v,z-.083,.837,.172)
def lfSouthElevation(f):
 # The building has an open vertical gallery near the west end and a continuous set of white fins near the east return.
 L=73.409;H=lfLevel[4];holes=[];bays=14;step=4.056
 for k in range(4):
  z=lfLevel[k]
  for i in range(bays):
   u=11.144+i*step
   if k==0 and i in (1,2,3):continue
   w=2.549;h=2.581;bottom=z+.749
   holes.append((u-w/2,u+w/2,bottom,bottom+h))
   bkStripWindow(f,u,.258,bottom,w,h,2,lfGlass,not (k==1 and i in (1,2,3)),.561)
   for q in (-1,1):
    f(u+q*(w+.033)/2,.139,bottom,.075,.309,h,lfHearth)
    f(u+q*.673,.161,bottom+.031,.045,.112,h-.066,iron)
    if i%4==2 or (i+k)%4==2:
     f(u+.647*q,.175,bottom+.055,1.208,.054,.068,lfAwning)
   if i in (5,8,11):f(u,.144,bottom-.098,w+.141,.348,.099,gran)
 # Subtract the void across the first bay group and the three glazed entrance panels.
 holes+=[(1.459,8.197,z+.827,z+3.018)for z in lfLevel[:4]]
 holes.append((14.709,23.941,lfZ,lfZ+3.628))
 trimmed_wall(f,.0,66.397,.034,H,holes,lfRed,.468)
 for j in range(4):
  zz=lfLevel[j]
  bkStripWindow(f,4.827,2.423,zz+.826,6.741,2.196,6,lfGlass,True,.67)
  for k in (-1,1):f(4.827+k*3.363,1.341,zz+.831,.081,2.192,2.197,lfHearth)
  f(4.826,1.322,zz+3.012,6.719,2.374,.102,bkSoffit)
  f(4.826,1.331,zz+.724,6.719,2.373,.103,gran)
  bkRail(f,4.821,.067,zz+.822,6.719,.391,bkDrip)
 for a,b in [(0,1.449),(8.211,9.853),(12.433,14.696),(23.953,26.081),(65.174,66.399)]:
  physical_skin(f,a,b,lfZ,H-.123,-.011)
 for a,b in [(0.,14.708),(23.94,66.396)]:strip(f,a,b,-.038,.051,.249,.474,dkgran)
 # White fins vary in width, including four double slots.
 f(33.224,-.169,H-.179,66.439,.728,.307,lfStone)
 f(33.17,-.512,H-.208,66.317,.058,.068,bkDrip)
 pattern=[1.203,.743,1.142,2.00,.865,1.412,.831,.847,1.941,.929,.712,.879,.877,2.341,.784,.874,1.272,.843,1.972,.829,.877,1.219,.891,.918,1.961,.862,.716,.917,1.977,.813,1.183,1.172]
 factor=66.37/(sum(pattern)+1.122*len(pattern))
 cursor=0
 for j in range(len(pattern)+4):
  isEnd=j>=len(pattern)
  if isEnd:
   if j==len(pattern):cursor=66.37
   w=1.144 if j!=len(pattern)+3 else L-cursor
   gap=1.122 if j!=len(pattern)+3 else 0
  else:
   w=pattern[j]*factor;gap=1.122*factor
  z1=.128 if isEnd else H+.109;z2=lfLevel[6]+.421
  if w>.01:
   f(cursor+w/2,-.009,z1,w,.691,z2-z1,lfStone)
   for t in (cursor+.034,cursor+w-.031):f(t,-.364,z1,.048,.018,z2-z1,lfAwning)
   if j%4==2:
    for t in range(1,8):f(cursor+w/2,-.353,H+t*1.11,w,.014,.012,bkDrip)
  cursor+=w
  if gap<.011:break
  for k in range(0 if isEnd else 4,6):
   z=lfLevel[k]
   bkStripWindow(f,cursor+.5*gap,.018,z+.071,gap,lfFloor-.141,1,lfGlass,True,1.494,trim=False)
   f(cursor+gap/2,.151,z-.176,gap,.446,.237,iron)
  cursor+=gap
 f(L/2,-.103,lfLevel[6]-.216,L+.121,.593,.487,lfStone)
 f(L/2,-.391,lfLevel[6]+.266,L+.086,.057,.067,bkDrip)
 # A recessed south entry, with two smaller fixed panels at the sides of the canopy.
 g=lfHub
 entry(g,0,.682,lfZ,5.251,3.611,iron,bkGlass,2.613)
 for q in [-1,1]:
  bkStripWindow(g,q*3.623,.649,lfZ,1.973,3.621,2,lfGlass,False,.804)
  g(4.591*q,.421,lfZ,.16,.926,3.627,lfHearth)
  g(q*2.706,.222,lfZ,.187,.617,3.814,lfStone)
  physical_skin(g,q*2.71-.105,q*2.71+.105,lfZ,lfZ+3.726,-.127)
 lfVisor(g,0,-1.315,lfZ+3.472,5.972,3.121)
 g(0,-.901,lfZ-.243,9.455,3.282,.243,bkWarm)
 bkPortico(g.off(0,-2.53),lfZ,6.872,1.17,3,.164)
 # Two 26 mm rails seat the nameplate on the middle mullion of the recessed left light.
 # Their back edge is at v=.5595. The face of the aluminium glazing cap is at .5555.
 for dz in [-.132,.132]:
  g(-3.623,.5465,lfZ+2.033+dz-.017,.584,.026,.034,platePad)
 g(-3.623,.547,lfZ+1.866,.047,.028,.334,iron)
 plate_trim(g,-3.623,.487,lfZ+2.033,.724,.454,steelSheet,steelTurn,.538,.027,0.,.0094)
 plate_neu(g,-3.623,.487,lfZ+2.144,.279,jText,.00119,'生命学馆 · 南门校名')
 plate_label(g,'生命学馆',-3.623,.487,lfZ+1.972,.511,.093,jText,.00209,'生命学馆 · 南门导视')
 flush('生命学馆 · 南面深窗和错落白色通高肋',.0017)
for p0,levels,name0 in lfParts:lfFloors(p0,levels,name0)
lfSouthElevation(lfFront)

def lfConnect():
 # Bridges enclose the central passage. Over the E-W link the roof opens over the small entrance court.
 for x1,x2,y1,y2 in [(174.799,178.357,120.781,126.768),(175.934,184.942,142.958,152.55),(188.994,194.813,121.63,126.768),(216.929,236.081,104.037,113.625),(242.086,252.977,119.836,127.71),(199.939,216.929,104.037,113.625)]:
  x=(x1+x2)*.5;y=(y1+y2)*.5;dx=x2-x1;dy=y2-y1
  g=Face(x,y,0 if dx>dy else pi/2);w=max(dx,dy);d=min(dx,dy)
  g(0,0,.146,w,d,lfZ-.146,lfSand)
  g(0,0,lfLevel[1]-.154,w,d,.267,roofSkin)
  for q in (-1,1):
   gg=g.off(0,q*d*.5,pi if q>0 else 0.)
   bkStripWindow(gg,0,.044,lfZ,w,lfFloor-.174,max(2,round(w/1.43)),lfGlass,False,.737)
   gg(0,.073,lfLevel[1]-.163,w,.368,.419,lfRed)
   gg(0,.073,lfLevel[1]+.24,w,.441,.058,zinc)
   if w>14:
    for k in (-1,0,1):
     u=k*w*.413
     gg(u,.016,lfZ,.347,.614,lfFloor,lfHearth)
     gg(u,-.371,lfZ-.197,.417,.29,.598,gran)
 g=Face(218.672,108.781)
 for q in (-1,1):
  g.pipe((q*4.512,-4.702,lfLevel[1]+.157),(-q*4.512,4.702,lfLevel[1]+.157),.081,zinc,8)
  for j in range(5):
   g(q*3.861,3.416-j*1.68,lfLevel[1]+.121,.311,.738,.083,iron)
 flush('生命学馆 · 两座附厅和低位连廊',.002)
def lfRoof():
 # Rows of roof plant were visible in the northern image and on the two re-entrant wings.
 for x,y,j,n,t,ang in [(142.674,163.411,8,4,6.747,0.),(140.831,116.108,6,4,6.121,pi/2),(246.546,86.168,4,5,7.321,pi/2),(191.525,84.146,4,6,6.907,pi/2),(214.211,56.72,3,6,6.447,0)]:
  f=Face(x,y,ang);z=lfLevel[n]
  # Keep the base plates clear of the service conduits and all four sides on the slab.
  for side in [-1,1]:
   f((j-1)*t/2,side*1.06,z-.007,(j-1)*t+2.907,.159,.094,dkgran)
   f((j-1)*t/2,side*1.06,z+.084,(j-1)*t+2.91,.172,.028,bkDrip)
   for j2 in range(2*j-1):f(j2*t*.5,side*1.06,z+.109,.084,.186,.02,iron)
  for a in range(j):
   g=f.off(a*t,0)
   for q in [-1,1]:
    bkVent(g.off(-.032,q*2.114),z,.251)
    g(0,q*1.139,z+.298,.439,1.814,.329,zinc)
    g(0,q*1.638,z+.273,.458,.052,.389,iron)
    g(0,q*1.903,z,.365,.419,.386,bkDrip)
   bkHVAC(g,z,1.)
  f((j-1)*t*.5,-3.672,z-.012,(j-1)*t+4.75,.842,.047,gran)
 for u,v,w,d,n in [(247.176,72.219,6.132,7.489,5),(247.178,57.79,8.551,5.648,6),(186.244,110.315,5.811,8.596,6),(196.282,164.732,5.252,7.76,4),(155.979,111.218,6.821,6.372,4)]:
  f=Face(u,v);z=lfLevel[n]
  f(0,0,z,w,d,2.539,lfStone);f(0,0,z+2.535,w+.391,d+.398,.13,roofSkin)
  bkDoor(f,-1.531,-d/2-.027,z,.995,2.19)
  louver(f,.89,-d/2-.031,z+.949,1.849,1.064,iron)
  for k in (-1,1):f(k*(w/2-.187),0,z+2.67,.121,d+.29,.123,bkDrip)
 for a,b,c,d in [(137.,150.,4,6),(176.84,132.821,1,2),(252.39,136.771,2,2),(188.536,52.932,6,3)]:
  for j in range(d):bkVent(Face(a+1.37*j,b),lfLevel[c],.124)
 flush('生命学馆 · 分区送排风设施、支座与机房',.0021)
lfConnect()
lfRoof()

run('lifehall')
def lfGround():
 # Separate paving from the active drives. Tree strips do not obstruct the south entry.
 for a,b,c,d in [(127.542,205.889,30.173,174.719),(205.889,277.208,32.094,174.719),(127.088,280.669,174.739,179.675)]:
  bkSlab(a,b,c,d,.054,.112,lfSand)
 f=lfHub
 for x,y,w,d in [(155.607,75.684,42.715,38.44),(219.121,88.536,27.79,14.913),(218.113,151.12,17.311,28.653),(260.31,152.113,17.142,5.714),(162.411,136.67,11.207,18.54)]:
  g=Face(x,y)
  bed(g,0,0,w,d,.221,green,.947,bkSand)
  for j in range(15 if x==219.121 else max(1,int(w*d/32))):
   u=U(-w*.43,w*.43);v=U(-d*.431,d*.434)
   plant(*g.xy(u,v),U(3.791,7.61),.232,.739,0 if j%3 else 1)
  for j in range(round(w/.78)):
   plant(*g.xy(-w/2+.426+j*.747,-d/2+.521),U(.31,.652),.233,.797,3)
 for l,r in [(129.616,173.416),(176.099,195.181),(206.06,246.644),(249.056,261.882)]:
  w=r-l;g=Face((r+l)/2,34.666 if r<200 else 35.195)
  bed(g,0,0,w,5.47,.218,green,.334,bkSand)
  n=round(w/6.428)
  for j in range(n):
   x=(j+.5)*w/n-w*.5
   plant(*g.xy(x,U(-.51,.59)),U(4.277,7.083),.246,.744,j%2)
   for k in range(5):
    plant(*g.xy(x-1.632+.792*k,U(-2.47,-1.691)),U(.339,.641),.247,.94,3)
 for x in (-5.548,5.548):
  bench(f.off(x,-4.087),.167)
  bin2(f.off(x,-5.973),.167)
  for j in range(3):plant(*f.xy(x*1.55+j,-2.711),U(.983,1.64),.169,.737,3)
 f(0,-10.879,.113,6.888,14.153,.061,sidewalk)
 for y in [54.81,71.098,84.789,96.382,117.559,128.753,142.839,156.704]:
  x=272.853
  tube(x,y,.164,.066,4.238,iron,14,.044);box(x,y,4.368,.312,.384,.104,bkDrip)
 flush('生命学馆 · 南园和连廊外的树阵',.0023)
lfGround()
