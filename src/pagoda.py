"""Small-scale timber models for the architecture exhibition. Lengths are those of the maquettes."""
pagElm=timber_finish('木塔 · 桦木层板',(.581,.327,.153),(.921,151.,19.),.358,.157)
pagEnd=timber_finish('木塔 · 檐边浅榉木',(.641,.371,.181),(14.,21.,.31),.411,.172)
pagOak=timber_finish('木塔 · 椴木梁架',(.139,.044,.018),(.208,51.,64.),.444,.134)
pagWood=timber_finish('木塔 · 深色廊柱',(.084,.024,.013),(63.,59.,.347),.416,.184)
pagPaint=shade('木塔 · 栗色平座',(.153,.037,.018),.391,.039,.224,.024,.000083)
pagBrass=shade('木塔 · 塔刹金属',(.422,.229,.102),.304,.669,.192,.006,.000089)
pagDark=shade('木塔 · 门洞',(.018,.007,.003),.536,noise=.439,scale=.008,bump=.00006)
pagBase=timber_finish('木塔 · 红褐色木台',(.083,.029,.017),(.51,35.,76.),.31,.215)
pagYell=shade('木塔 · 檐头色',(.74,.467,.209),.473,noise=.127,scale=.002,bump=.000036)
pgS=tan(pi/8)
def pgLevel(f,z,r,h,m):
 f.plate([(r*sin((j+.5)*pi/4)/cos(pi/8),-r*cos((j+.5)*pi/4)/cos(pi/8))for j in range(8)],z,h,m)
def pgPanel(f,z0,level,r0,r1,h):
 # Each octant has its own swept eave and raised hip rib. Both side returns meet the adjacent sector.
 def face(u,t,dy=0):
  k=.35*t+.65*t*t
  r=(1-t)*r0+t*r1
  v=z0+h*k+dy+(.018+.012*(level==5))*abs(u)**3.18*(1-t)**1.31
  return (u*pgS*r,-r,v)
 def sheet(n,k,fn,mat,up=True):
  p=[f.at(*fn(-1.+2.*i/n,j/k)) for j in range(k+1)for i in range(n+1)]
  fs=[]
  for j in range(k):
   for i in range(n):
    a=(n+1)*j+i
    loop=(a,a+1,a+n+2,a+n+1)
    fs.append(loop if up else loop[::-1])
  B.add(p,fs,mat)
 segs=32
 J=17 if level==5 else 8
 sheet(segs,J,face,pagElm)
 sheet(segs,J,lambda u,t:face(u,t,-.0117),pagOak,False)
 sheet(segs,1,lambda u,t:face(u,.0,(t-1)*.0117),pagEnd)
 def railRow(U,rr,mat,H=0,nt=7):
  path3(f,[face(U,j/J,H)for j in range(J+1)],rr,mat,nt)
 railRow(-1,.0064,pagEnd,.003,11)
 railRow(-1,.0029,pagYell,.01,10)
 u,v,z=face(-1,0)
 f.pipe((u,v,z),(u*1.021,v*1.021,z+.028),.0043,pagEnd,9)
 tube(*f.xy(u*1.02,v*1.02),z+.026,.0052,.008,pagYell,9,.0021)
 path3(f,[face(t,.0,.001)for t in np.linspace(-1.,1.,23)],.0033,pagEnd,8)
 nr=round(2*pgS*r0/.0138)
 for j in range(nr):
  U=(j+.5)*2/nr-1.
  railRow(U,.00117,pagEnd,.000027,6)
  p,q=face(U,.0,-.012),face(U,.639,-.013)
  f.pipe(p,q,.00213,pagOak,6)
  f.pipe((p[0],p[1]-.003,p[2]),(p[0],p[1]+.002,p[2]),.00226,pagYell,7)
def pgBay(g,z,h,r,eave,k):
 w=r*pgS*2;d=w/3
 g(0,-r+.011,z,w,.026,h,pagOak)
 # Octagonal gallery, three openings in each face, lattices and bracket clusters.
 for j in [-1,0,1]:
  x=j*d
  g(x,-r-.002,z+.009,d*.683,.008,h-.027,pagDark)
  for side in [-1,1]:
   g(x+side*d*.343,-r-.007,z+.003,.0054,.0061,h-.022,pagPaint)
  if k or j:
   for t in range(-3,4):g(x+d*t/12,-r-.008,z+.02,.0029,.0052,h-.034,pagWood)
   for dh in [.017,h*.581,h-.019]:g(x,-r-.009,z+dh,d*.697,.006,.0039,pagPaint)
 g(0,-r-.007,z+h-.029,w,.037,.011,pagWood)
 g(0,-r-.014,z+h-.02,w+.005,.041,.007,pagPaint)
 for j in range(4):
  x=(j-1.5)*d;U=x/(w*.5)
  base=-r-.018
  if j<3:
   tube(*g.xy(x,base),z+.004,.0065,h-.028,pagWood,11)
   tube(*g.xy(x,base),z,.0095,.009,pagOak,11,.0071)
   tube(*g.xy(x,base),z+h-.037,.0087,.01,pagPaint,11)
  for i in range(3):
   g(x,base-.008*i,z+h-.037+i*.008,.0141+i*.01,.018+.011*i,.00674,pagOak)
   g(x,base-.009*i,z+h-.033+i*.008,.007,.026+.013*i,.0041,pagPaint)
  g.pipe((x,base,z+h-.037),(U*eave*pgS*.893,-.897*eave,z+h-.009+.014*abs(U)**3),.0035,pagOak,8)
 if k>1:
  ra=r+.032
  for j in range(9):
   x=(j-4)*ra*pgS/4
   g(x,-ra,z-.012,.0034,.0041,.041,pagPaint)
  for h1 in (.002,.021,.029):g(0,-ra,z+h1,2*pgS*ra,.0047,.0038,pagPaint)
def woodenTower(f,z):
 # The maquette has the low double eave in the photographs, then four galleries and a chased spire.
 g=f.off(0,0)
 soft_rect(g,0,0,z,1.112,1.112,.046,.005,.0016,pagBase,4)
 for k in range(4):
  h=g.off(0,0,k*pi/2)
  h(0,-.559,z,.431,.146,.045,pagBase)
 pgLevel(g,z+.046,.46,.052,pagPaint)
 pgLevel(g,z+.097,.464,.006,pagOak)
 for k in range(4):
  h=g.off(0,0,k*pi/2)
  for j in range(8):
   h(0,-.569+.014*j,z+.046,.203,.0145,.00679*(j+1),pagWood)
   h(0,-.575+.014*j,z+.052+.00679*j,.206,.0029,.0027,pagOak)
  for q in [-1,1]:
   h.pipe((q*.106,-.579,z+.054),(q*.106,-.458,z+.112),.0055,pagOak)
 flush('梁思成纪念馆 · 木塔八角基台、抱厦与四面台阶')
 heights=[.298,.453,.698,.94,1.161,1.362];radii=[.473,.437,.406,.379,.358,.334]
 for k,(hz,rad) in enumerate(zip(heights,radii)):
  r=rad-[.082,.093,.09,.082,.077,.081][k]
  sill=z+([.104,.346,.535,.779,1.022,1.249][k])
  if k>1:
   pgLevel(g,sill-.02,r+.031,.014,pagWood)
   pgLevel(g,sill-.007,r+.037,.008,pagPaint)
  else:pgLevel(g,sill-.022,r+.021,.024,pagWood)
  for j in range(8):pgBay(g.off(0,0,j*pi/4),sill,z+hz-sill-.003,r,rad,k)
  pgLevel(g,z+hz-.018,r+.024,.028,pagOak)
  flush('梁思成纪念馆 · 木塔第 %d 道檐下的斗拱、阑额、门扇及栏板'%(k+1))
  for j in range(8):pgPanel(g.off(0,0,j*pi/4),z+hz,k,rad,.018 if k==5 else r-.038,.174 if k==5 else .065)
  flush('梁思成纪念馆 · 木塔第 %d 重出檐、翼角、瓦垄和檐椽'%(k+1))
 lathe(g,0,0,z+1.527,[(.054,.001),(.055,.011),(.037,.017),(.036,.034),(.022,.042),(.023,.049),(.031,.053),(.031,.063),(.02,.07),(.02,.109),(.016,.125),(.022,.13),(.024,.153),(.013,.163),(.004,.17),(.002,.229)],pagBrass,62)
 for i in range(6):wire_ring(g,0,0,z+1.602+i*.011,.026-i*.00116,.0034,pagOak,42,9)
 for d in (.179,.205,.227):tube(g.x,g.y,z+1.523+d,.0077,.007,pagBrass,23,.0042)
 for k in range(8):
  h=g.off(0,0,k*pi/4)
  path3(h,[(0,-.018,z+1.687),(0,-.049,z+1.615),(0,-.094,z+1.555),(0,-.337,z+1.393)],.00117,pagBrass,7)
 flush('梁思成纪念馆 · 相轮、塔刹及金属细索')
def foguang(f,z):
 # Low hipped roof and seven bays as in the first exhibit, including transverse rafters and corner brackets.
 a=.762;b=.473
 soft_rect(f,0,0,z,1.749,1.145,.055,.009,.002,pagBase,4)
 f(0,0,z+.052,1.6,1.032,.033,pagOak)
 for k in (-1,1):
  f(0,k*.511,z+.061,.503,.139,.018,pagWood)
  for j in range(4):f(0,k*(.599-j*.025),z+.057,.447,.027,.008*(j+1),pagOak)
 for k in range(4):
  h=f.off(0,0,k*pi/2)
  w,d,n=(1.379,.407,7) if k%2==0 else (.814,.6895,4)
  h(0,-d+.013,z+.085,w,.038,.296,pagElm)
  h(0,-d,z+.346,w+.085,.047,.026,pagPaint)
  for j in range(n):
   x=(j+.5-n/2)*w/n
   h(x,-d-.007,z+.093,w/n*.742,.023,.224,pagDark)
   for p in [-1,1]:
    h(x+p*w/n*.37,-d-.022,z+.085,.011,.017,.242,pagWood)
    h(x+p*w/n*.178,-d-.02,z+.105,.009,.018,.203,pagOak)
   for t in range(12):h(x+(t-5.5)*w/n*.051,-d-.021,z+.133,.0028,.011,.167,pagEnd if j%2 else pagOak)
   for t in [0,1,2]:h(x,-d-.035,z+.096+t*.106,w/n*.742,.009,.0056,pagOak)
   h(x,-d-.024,z+.089,w/n*.729,.024,.046,pagElm)
  for j in range(2*n+1):
   x=(j-n)*w/(2*n)
   if j%2==0:
    tube(*h.xy(x,-d-.024),z+.081,.015,.237,pagWood,12,.0118)
    tube(*h.xy(x,-d-.024),z+.079,.019,.018,pagOak,12,.017)
   for t in range(4):
    h(x,-d-.019-t*.017,z+.308+t*.012,.028+t*.015,.044+t*.021,.009,pagOak)
    h(x,-d-.023-t*.025,z+.309+t*.012,.011,.051+t*.027,.009,pagWood)
   h.pipe((x,-d-.033,z+.32),(x*1.061,-d-.112,z+.354),.0052,pagOak)
 # Continuous sweep of the four roof planes from upturned corners to a straight ridge.
 for k in range(4):
  h=f.off(0,0,k*pi/2)
  w,d=(.941,.611)if k%2==0 else(.611,.941)
  def roofPoint(u,t,H=0):
   side=(1.-t)*w+(.397*t if k%2==0 else 0.)
   depth=d*(1.-t)+(.397*t if k%2 else 0.)
   return u*side,-depth,z+.358+.377*(.592*t+.408*t*t)+.043*abs(u)**3*(1.-t)**2+H
  n=109 if k%2==0 else 81
  rows=[[h.at(*roofPoint(u,t))for u in np.linspace(-1.,1.,n)]for t in np.linspace(.0,.9993,22)]
  B.add(sum(rows,[]),[(l,l+1,l+1+n,l+n)for i in range(21)for l in range(i*n,i*n+n-1)],pagElm)
  path3(h,[roofPoint(-1,t,.008)for t in np.linspace(0,1,32)],.016,pagEnd,10)
  path3(h,[roofPoint(u,.0,.0)for u in np.linspace(-1.,1.,44)],.009,pagOak,9)
  for j in range(n):
   u=2*j/(n-1)-1.
   path3(h,[roofPoint(u,t,.0) for t in np.linspace(0,.987,9)],.0023,pagEnd,7)
   h.pipe(roofPoint(u,.0,-.008),roofPoint(u,.329,-.017),.0037,pagOak,7)
  h.pipe(roofPoint(-1,0,0),(-w-.014,-d-.013,z+.431),.0083,pagOak,11)
 for q in [-1,1]:
  tube(*f.xy(q*.393,0),z+.709,.019,.087,pagOak,14,.011)
  tube(*f.xy(q*.393,0),z+.785,.015,.024,pagEnd,15,.012)
 f(0,0,z+.719,.811,.021,.044,pagEnd)
 flush('梁思成纪念馆 · 佛光寺东大殿模型、七开间格扇与庑殿顶')
