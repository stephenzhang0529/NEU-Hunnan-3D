"""Reinstate the deep exterior ribs and walk-through recessed entries behind four registered roof folds."""
col('30  生活服务中心  |  红砖花洞、深窗与四跨折板')
replace('生活服务中心旧立面',lambda o:o.name.startswith('生活中心 · 第 ')and any(a in o.name for a in ('跨楼体与退进入口','跨红砖墙肋和窗带')))
report['replaced']['服务中心谷沟下旧实体']=filter_parts('生活中心 · 三处跨间风井与谷沟',lambda x,y,z,w,d,h:z>13.84 and not (-95<y<-93.0 and (w>32 or -252.5<x<-213.35)))
# Keep four roof envelopes, valleys, spouts and rooflights at their original coordinates.
folds=D['ribbons'];floor0=.278;deck1=4.821;deck2=9.528;deck3=14.049
cRed=brick('生活中心 · 红褐条砖',(.249,.058,.033));cBrick=brick('生活中心 · 橙红砖',(.311,.083,.047))
cRecess=brick('生活中心 · 退进墙砖',(.219,.054,.033))
cEdge=shade('折板 · 赭红压边',(.248,.054,.029),.355,.325,.126,.064)
cFlank=shade('红砖门套 · 深棕',(.107,.028,.016),.42,.317,.19,.047)
cGlass=pane('生活中心 · 沿街玻璃',(.747,.821,.84),.073,.037,1.22)
cMat=modular('大堂 · 浅色釉面地砖',(.58,.552,.499),(.22,.197,.164),.81,.81,.0022,0,.039,False,rough=.204,relief=.00096)
cUpper=shade('公共区域 · 象牙白吊顶',(.74,.715,.676),.619,noise=.086,scale=.22,bump=.00013)
cBronze=shade('木色铝立柱',(.251,.051,.023),.411,.328,.124,.047)
porchStone=modular('服务中心 · 入口灰石',(.29,.27,.242),(.14,.11,.089),1.21,.608,.003,0,.093,False,rough=.478)
report['service']={'folds':4,'pierced_triangles':0,'ribs':0,'entries':[]}
def ridge(k,x):
 pts=folds[k][2]
 if x<pts[0][0]:return pts[0][1]
 for (l,h),(r,t)in zip(pts,pts[1:]):
  if x<=r:return h+(x-l)*(t-h)/(r-l)
 return pts[-1][1]
def gable(f,k,side,w,H):
 # Trapezoids around individual voids. Reverse skin and three full-depth soffits remain visible.
 thick=.834 if side>0 else .643
 wall(f,-w/2,w/2,.096,.255,dkgran,thick)
 wall(f,-w/2,w/2,5.633,H-5.74,cRed,thick)
 wall(f,-w/2,w/2,H-.689,.534,cRed,thick+.048,-.026)
 wall(f,-w/2,w/2,H-.175,.125,cEdge,thick+.124,-.059)
 # x centre, width, base, rise, inner point. The triangular apertures at ground are asymmetrical.
 holes=[(-6.258,.788,1.287,.849,.326),(-5.047,.78,2.618,.656,.61),(-3.275,1.467,1.416,.916,.517),
        (-1.297,1.452,3.555,1.209,.58),(.174,.601,2.065,.623,.61),(1.863,1.067,1.226,.81,.327),
        (3.061,.635,3.152,.51,.459),(4.53,1.35,2.031,1.121,.427),(6.229,.836,3.683,.802,.562)]
 if k==0 and side>0:holes=[(-1.795,.57,1.216,.548,.514),(-.667,.755,1.86,.699,.39),(.72,.802,2.89,.594,.5),(2.514,1.39,3.792,1.003,.628),(4.037,.724,2.169,.663,.401),(5.018,.637,3.287,.773,.536),(6.479,.881,4.01,.662,.5)]
 if side<0:holes=holes[:4] if k in (0,3) else []
 a=-w/2
 for j,(x,sz,z,h,pc) in enumerate(holes):
  l=x-sz*.5;r=x+sz*.5;b=z+h;t=l+pc*sz
  wall(f,a,l,.35,5.286,cRed,thick)
  wall(f,l,r,.35,z-.35,cRed,thick)
  wall(f,l,r,b,5.636-b,cRed,thick)
  if j in (0,3,4,6,8):
   tri1=[(l,z),(t,z),(l,b)];tri2=[(r,b),(t,z),(r,z)]
  else:
   tri1=[(l,z),(t,b),(l,b)];tri2=[(r,b),(t,b),(r,z)]
  for tri in [tri1,tri2]:shape(f,tri,thick,thick,cRed)
  a=r;report['service']['pierced_triangles']+=1
 wall(f,a,w*.5,.35,5.286,cRed,thick)
 for i in (5.73,10.52):
  f(0,.003,i,w,.022,.018,cRecess)
 # Reinforced return of the inner face.
 for sg in (-1,1):
  u=sg*(w*.5-.339)
  f(u,thick+.113,.16,.677,.313,H-.432,cRed)
  f(u,thick+.042,.162,.686,.859,.094,dkgran)
def cut_at_breaks(k,start,end):
 return list(zip([start]+[x for x,h in folds[k][2]if start<x<end],[x for x,h in folds[k][2]if start<x<end]+[end]))
def folded_lintel(k,y,side,a,b,offset,depth,lo,hi,m,level=None):
 for p,q in cut_at_breaks(k,a,b):
  ym=y-side*(offset+depth/2)
  xy=rect((p+q)*.5,ym,q-p,depth)
  vs=[(x,t,ridge(k,x)+lo if level is None else level)for x,t in xy]+[(x,t,ridge(k,x)+hi)for x,t in xy]
  B.add(vs,cube,m)
def fmain(k,side):
 y,d,pts=folds[k];return Face(0,y+side*d/2,pi if side>0 else 0)
def service_entry(f,v,w,tag,z=floor0,h=3.458):
 glazed(f,0,v,z+h,w,.512,skyGlass,iron,1.209,.01)
 entry(f,0,v,z,min(w,5.239),h,iron,clear,2.518)
 if w>5.24:
  for k in [-1,1]:glazed(f,k*(w+5.243)*.25,v,z,(w-5.239)/2,h,cGlass,iron,1.181,.744)
 q=f.off(0,v)
 q(0,-1.382,.147,w+.336,3.31,.132,porchStone)
 q(0,-3.137,.108,w+.414,.365,.126,gran)
 q(0,-2.989,.219,w+.346,.052,.019,dkgran)
 q(0,-.413,z+.003,min(w-.195,3.889),.725,.012,iron)
 for j in range(15):q(0,-.759+j*.047,z+.016,min(w-.211,3.873),.015,.005,zinc)
 if tag:
  ww=min(w-.119,3.657)
  plate_trim(q,0,-.138,z+h+.241,ww,.322,redSheet,redSheet,-.045,.035,.0,.0103,False,.012)
  plate_label(q,tag,0,-.138,z+h+.241,min(ww-.17,.196*len(tag)),.179,white,.0054,'服务中心 · 门厅导视')
  report['service']['entries'].append([tag,round(q.x,3),round(q.y,3)])
def end_gallery(k,side):
 y,d,pts=folds[k]
 x,H=pts[0] if side<0 else pts[-1]
 f=Face(x,y,side*pi/2)
 gable(f,k,side,d,H)
 # A clear transverse passage behind the screen with light admitted from each open end.
 v=4.812 if side==1 else 3.803
 f(0,(v+.67)*.5,.139,d-.022,v-.678,.14,porchStone)
 f(0,v+.071,.142,d-.663,.424,.27,gran)
 for j in (0,1,2):
  z=[floor0,deck1,deck2][j];h=[deck1,deck2,deck3][j]-z
  if not j:
   w=d-3.18
   for t in (-1,1):
    span=(w-4.316)*.5
    glazed(f,t*(4.316+span)/2,v,z,span,h-.519,cGlass,iron,1.227,.85)
   service_entry(f,v,4.316,'',z)
   f(0,v+.116,z+h-.569,d-1.321,.414,.598,cRed)
  else:
   for i in range(5):
    w=(d-2.96)/5;u=(i-2)*w
    if i in (0,3)or(i==2 and k%2):
     f(u,v+.202,z,w,.404,.818,cRecess);f(u,v+.202,z+h-.949,w,.404,.949,cRecess)
     glazed(f,u,v+.134,z+.803,w-.103,h-1.746,skyGlass,iron,1.057,.692)
     f(u,v+.622,z+.813,w,.066,h-1.749,behind[1])
    else:f(u,v+.204,z,w,.402,h,cRecess)
  for t in [-1,1]:f(t*(d-2.017)/2,v+.147,z,.98,.687,h,cRed)
 f(0,v+.116,deck3,d-1.645,.593,H-deck3+.429,cRed)
 for r in np.arange(1.031,v+.175,.315):
  f(0,r,H-.392,d,.104,.072,cFlank)
 for t in (-1,1):
  for i in (1.133,v-.861):
   tube(*f.xy(t*d*.34,i),H-.592,.163,.213,iron,24)
   tube(*f.xy(t*d*.34,i),H-.603,.136,.022,fixture,24)
  grate(f.off(t*(d*.5-.489),.5*(v+.726),pi/2),0,0,.282,.127,v-.858)
 if k==0 and side==1:
  q=fmain(0,1).off(-(x-v*.5-.32),.717)
  report['service']['entries'].append(['北侧主入口',round(q.x,3),round(q.y,3)])
  q(0,-.327,.157,v-.638,1.097,.123,porchStone)
  q(0,-1.012,.127,v-.639,.411,.104,gran)
  q(0,-1.407,.117,v-.643,.385,.081,gran)
 flush('一食堂 · 第 %d 跨%s侧通廊、镂空山墙和内门'%(k+1,'东' if side>0 else '西'),.004)

def rib(f,u,width,H,mt,refined=False):
 f(u,.921,.127,width,1.861,H-.671,mt)
 f(u,.789,.102,width+.025,1.624,.263,dkgran)
 f(u,.779,H-.882,width+.028,1.641,.079,cFlank)
 f(u,.712,H-.833,width+.038,1.582,.118,cRed)
 if refined:
  physical_skin(f,u-width/2,u+width/2,.296,min(8.923,H-1.691),-.013)
  for sg in (-1,1):
   g=f.off(u+sg*width/2,.731,sg*pi/2)
   physical_skin(g,-.732,.73,.354,4.545,-.002)
 report['service']['ribs']+=1
def outer_wall(k,side):
 y,d,pts=folds[k];Y=y+side*d/2;x0,x1=pts[0][0],pts[-1][0]
 a=x0+3.794;b=x1-4.813
 f=fmain(k,side)
 v=1.563
 # The flank under every folded metal sheet follows its *local* slope along X.
 folded_lintel(k,Y,side,x0,x1,-.014,.443,-.812,-.059,cRed)
 folded_lintel(k,Y,side,x0,x1,-.018,.168,-.113,.016,cEdge)
 folded_lintel(k,Y,side,x0,x1,-.023,.068,-.787,-.722,cFlank)
 folded_lintel(k,Y,side,x0,x1,.029,1.764,-.814,-.682,cRecess)
 folded_lintel(k,Y,side,a,b,v,.411,-.254,-.16,cRecess,deck3-.063)
 exposed=k==0 and side>0 or k==3 and side<0
 faces=[(a,b)]
 doors={(0,1):[(-259.639,5.433,'生活服务中心')],(0,-1):[(-274.403,4.397,'')],(1,1):[(-168.498,4.977,'餐 厅')],(2,1):[(-275.759,4.057,'')],(3,-1):[(-240.931,4.628,'清真餐厅'),(-211.552,4.931,'餐 厅'),(-177.679,4.483,'')]}
 op=doors.get((k,side),[])
 # The glazed inter-span galleries are open on the inside at all three levels.
 if not exposed:
  j=k-1 if side>0 else k
  nextrow=folds[k-1 if side>0 else k+1][2]
  aa=max(x0,nextrow[0][0])+6.24;bb=min(x1,nextrow[-1][0])-6.24
  faces=[(a,aa),(bb,b)]
  for t in (aa,bb):f(-side*t,v+.181,.157,.653,.662,deck3-.22,cRed)
 for a0,b0 in faces:
  if a0>=b0-.046:continue
  # A long dining room elevation, separated from the clear path by grouped fins.
  n=max(1,round((b0-a0)/7.64));mod=(b0-a0)/n
  for j in range(n):
   left=a0+j*mod;right=left+mod;mid=(left+right)*.5
   u=-side*mid
   entry0=next(((q,w,label)for q,w,label in op if left<=q<right),None)
   if entry0:
    q,w,label=entry0;w=min(w,mod-.172)
    q=min(right-w/2-.048,max(left+w/2+.048,q));entry_q=q;entry_w=w
    service_entry(f.off(-side*q),v,w,label)
    for aa,bb in [(left,q-w*.5),(q+w*.5,right)]:
     if bb-aa>.391:glazed(f,-side*(aa+bb)/2,v,floor0,bb-aa,3.953,cGlass,iron,1.26,.749)
     else:f(-side*(aa+bb)/2,v+.146,floor0,bb-aa,.331,3.97,cRed)
   elif j%5==2 and k==3:
    f(u,v+.143,.156,mod,.288,4.061,cRecess)
    for i in (-1,0,1):louver(f,u+i*mod*.266,v,1.311,min(mod*.18,1.245),1.687,iron)
   else:
    f(u,v+.118,.131,mod,.342,.308,dkgran)
    glazed(f,u,v+.079,.421,mod,3.814,cGlass,iron,1.219,.671)
    f(u,v-.014,.406,mod,.232,.084,zinc)
    f(u,v+.053,1.133,mod,.118,.068,iron)
    if k in (2,3):f(u,v+2.405,.241,mod,.087,4.124,behind[j%4])
   f(u,v+.123,4.215,mod,.346,.642,cRecess)
   f(u,v-.02,4.219,mod,.112,.063,cFlank)
   for level,z in enumerate((deck1,deck2)):
    # A wall between windows is solid. One or two tall slits sit at varying depths.
    ht=(deck2 if level==0 else deck3)-z
    w=2.478 if (j+k)%6==3 else 1.192 if j%3==1 else 1.756
    if (j+2*k)%5==2 and not entry0:w=.0
    w=min(w,mod-.33)
    if w>.54:
     c=u+(mod-w)*[.191,-.036,-.137,.043][(j+k)%4]
     for l,r in [(u-mod/2,c-w*.5),(c+w*.5,u+mod/2)]:wall(f,l,r,z,ht,cRecess,.372,v)
     f(c,v+.182,z,w,.364,.735,cRecess)
     f(c,v+.182,z+ht-.824,w,.364,.824,cRecess)
     glazed(f,c,v+.164,z+.724,w,ht-1.499,skyGlass,iron,.748,.638)
     f(c,v+.371,z+.782,w,.039,ht-1.566,pick(behind))
     f(c,v-.016,z+.667,w+.144,.19,.076,cFlank)
    else:f(u,v+.185,z,mod,.37,ht,cRecess)
    if (j+3*k)%7==0 and level:louver(f,u+mod*.286,v-.04,z+3.401,.923,.399,iron)
   h=ridge(k,mid)
   if (j+2*k)%4==0 and h>17:louver(f,u-mod*.176,v-.035,14.984,mod*.213,.783,iron)
   pat=[(.19,.442),(.073,.278,.775,.971),(.271,.465,.659),(.171,.482,.793),(.244,.483),(.076,.29,.504,.719),(.166,.368,.568,.767)][(j+2*k+(0 if side>0 else 2))%7]
   if exposed and k==0:pat=[(.166,.364,.561),(.384,.603,.823),(.076,.289),(.137,.395,.66,.919),(.151,.457),(.286,.543,.798),(.083,.268,.453,.638,.824)][j%7]
   if mod<4.91:pat=(.23,.631) if mod>2.981 else ()
   for t in pat:
    xx=left+t*mod
    if any(abs(xx-q)<ww/2+.288 for q,ww,_ in op):continue
    if entry0 and abs(xx-entry_q)<entry_w/2+.324:continue
    wd=.437 if (j+2*k)%4 else .573
    rib(f,-side*xx,wd,ridge(k,xx),cBrick if j%3 else cRed,exposed and (k==0 and -236<xx<-185 or k==3 and -228<xx<-208))
   if j>1 and j%5==0:hopper(f,u+mod*.482,v-.171,.449,h-1.184,cFlank)
  for t in (a0+.252,b0-.252):rib(f,-side*t,.512,ridge(k,t),cRed)
  # Fascia joints are only 14 mm deep, seen as a thin shadow line.
  for xx in np.arange(a0+.379,b0-.197,1.42):f(-side*xx,-.031,ridge(k,xx)-.666,.012,.009,.522,cFlank)
 flush('服务中心 · 第 %d 跨%s墙窄窗、成组砖肋与檐底'%(k+1,'北'if side>0 else '南'))
def life_structure():
 for k,(y,d,pts)in enumerate(folds):
  a=pts[0][0]+3.811;b=pts[-1][0]-4.798
  l=y-d/2+1.824;r=y+d/2-1.824
  for iz,z in enumerate((floor0,deck1,deck2,deck3)):
   if k==0 and iz==1:
    # Clear opening for the escalator pair.
    for x1,x2,y1,y2 in [(a,-211.064,l,r),(-197.599,b,l,r),(-211.064,-197.599,l,-87.632),(-211.064,-197.599,-83.479,r)]:
     tilezone(x1,x2,y1,y2,z,.302,cMat)
   else:tilezone(a,b,l,r,z,.17 if not iz else .303,cMat if iz<3 else warmW)
  for side in (-1,1):end_gallery(k,side);outer_wall(k,side)
 for k in range(3):
  y,d,pts=folds[k];y2,d2,P=folds[k+1]
  a=max(pts[0][0],P[0][0])+6.24;b=min(pts[-1][0],P[-1][0])-6.24
  l=y2+d2/2-1.841;r=y-d/2+1.841
  for iz,z in enumerate((floor0,deck1,deck2,deck3)):
   if k==0 and iz:
    for q,t in [(a,-252.364),(-213.434,b)]:tilezone(q,t,l,r,z,.26,porchStone if iz==3 else cMat)
   else:tilezone(a,b,l,r,z,.261,porchStone if iz==3 else cMat)
  for tx,sg in [(a,-1),(b,1)]:
   g=Face(tx,(r+l)*.5,sg*pi/2)
   for iz,z in enumerate((floor0,deck1,deck2)):
    ht=[deck1,deck2,deck3][iz]-z
    if k==0 and sg>0 and iz==0:
     # Split the curtain wall around the leaves. No transom frame behind either handle.
     span=((r-l)-4.379)*.5
     for side in (-1,1):glazed(g,side*(2.1895+span/2),.05,z,span,ht-.261,cGlass,cFlank,.76,.754)
     glazed(g,0,.05,z+3.432,4.379,ht-.261-3.432,skyGlass,cFlank,1.081,0.)
    else:glazed(g,0,.05,z,r-l,ht-.261,cGlass if iz==0 else skyGlass,cFlank,1.022,.754)
    g(0,.026,z+ht-.264,r-l,.221,.267,cEdge)
   if not k and sg>0:
    entry(g,0,.05,floor0,4.251,3.441,iron,clear)
    g(0,-.443,.069,5.102,.892,.209,tread)
    g(0,-1.061,.036,5.503,.356,.181,gran)
    for side in (-1,1):
     g(2.171*side,.018,.146,.088,.336,3.61,iron)
     lightpanel(g,side*1.612,-.269,3.711,.471,.373)
  for u in np.arange(a+1.389,b,7.453):
   for v in (l+.104,r-.104):
    if k==0 and -253.2<u<-210:continue
    box(u,v,.167,.628,.626,13.881,cBronze)
  flush('生活中心 · 跨间连通廊 %d 与楼板'%(k+1),.004)
life_structure()

def food_sky():
 x0=-252.364;x1=-213.434
 y0=folds[1][0]+folds[1][1]/2-1.841;y1=folds[0][0]-folds[0][1]/2+1.841
 y=(y0+y1)/2
 for a,b in [(-258.241,x0),(x1,-182.02)]:
  tilezone(a,b,y0,y1,14.171,.229,asphalt)
  for sy in (-1,1):box((a+b)/2,y+.564*sy,14.15,b-a,.252,.243,iron)
 for a in (x0,x1):
  box(a,y,14.044,.17,y1-y0,.721,white)
  box(a,y,14.755,.21,y1-y0,.124,zinc)
 n=19
 for j in range(n+1):
  x=x0+j*(x1-x0)/n
  box(x,y,14.294,.156,y1-y0,.332,pvc)
  box(x,y,14.612,.079,y1-y0,.082,iron)
  if j==n:continue
  B.add([(x,y0,14.634),(x+(x1-x0)/n,y0,14.634),(x+(x1-x0)/n,y1,14.634),(x,y1,14.634)],[(0,1,2,3)],clear)
 for k in (-1,1):
  box((x0+x1)/2,y+k*(y1-y0)*.241,14.507,x1-x0,.079,.161,pvc)
  box((x0+x1)/2,y+k*((y1-y0)*.5-.043),14.016,x1-x0,.19,.794,pvc)
 flush('生活中心 · 中庭天窗及屋面谷沟')
food_sky()
