"""No. 1 teaching building. Computer and language classrooms, based on the project office photographs.
The bays line up with the south wing. The exact classroom locations and equipment inventory are inferred.
All assets are local mesh instances, including the keyboards and headsets."""
col('34.2  一号教学楼  |  计算机与语音教室')
labInk=shade('机房 · 玄色磨砂 ABS',(.013,.014,.016),.393,.048,.129,.021,.00014)
labKey=shade('机房 · 注塑键帽',(.024,.026,.029),.446,.036,.081,.009,.00007)
labLegend=shade('机房 · 浅灰移印',(.557,.546,.487),.618)
labSoft=shade('语音教室 · 耳罩革面',(.021,.018,.016),.428,.011,.114,.009,.000197)
labPanel=varnish(shade('机房 · 深灰防眩液晶',(.0065,.0091,.0116),.286,.068,.117,.036,.000024),.191,.285)
labRubber=shade('机房 · 软包线缆',(.009,.011,.015),.613,.007,.157,.006,.000195)
labPowder=shade('机房 · 乳白钢管烤漆',(.654,.661,.623),.358,.181,.066,.012,.000117)
labWood=timber_finish('机房 · 浅橙榉木覆板',(.581,.263,.062),(28.,1.93,19.1),.327,.164)
labEdge=shade('机房 · 封边条',(.361,.14,.036),.447,.009)
labOak=timber_finish('语音教室 · 暗红木饰面',(.106,.022,.014),(36.4,1.76,23.6),.347,.198)
labRed=timber_finish('语音教室 · 深色分隔侧板',(.095,.015,.009),(1.88,19.8,38.31),.296,.221)
labVinyl=shade('机房 · 蓝灰塑钢',(.038,.069,.092),.379,.074,.134,.041,.000117)
labLeg=shade('机房 · 深青钢管',(.023,.047,.058),.366,.439,.092,.063,.000144)
labCloth=shade('语音教室 · 暗枣红织物',(.135,.036,.039),.81,.003,.344,.008,.00042)
labWall=shade('机房 · 浅暖白乳胶漆',(.754,.761,.706),.834,.0,.059,.051,.000331)
labStone=varnish(modular('机房 · 象牙色抛光地砖',(.623,.611,.529),(.168,.147,.141),.801,.801,.00234,0,.041,False,rough=.211,relief=.00047),.278,.161)
labBlue=shade('机房 · 接口内衬',(.007,.097,.245),.36,.099)
labSteel=shade('机房 · 消光镀锌',(.247,.252,.261),.297,.729,.086,.044,.00015)
labMark=shade('语音教室 · 座号标签纸',(.766,.774,.723),.637)
labWire=shade('语音教室 · 耳机灰带',(.514,.538,.548),.471,.041,.165,.018,.00016)
labLED=make('机房 · 待机指示',(.632,.185,.024),.267,emit=.54)
labCyan=make('机房 · 网络端口灯',(.047,.311,.126),.292,emit=.46)
labStrip=make('机房 · 柔光格栅灯',(.942,.966,1.),.31,emit=5.949)
def labCable(f,path,r=.002,mat=None,count=23,n=10):
 # Smooth cubic spans. Adjacent spans share the endpoint.
 pts=[]
 for j in range(0,len(path)-3,3):
  a,b,c,d=[Vector(p)for p in path[j:j+4]]
  for k in range(count):
   t=k/count;q=1-t
   pts.append(tuple(a*q**3+b*(3*q*q*t)+c*(3*q*t*t)+d*t**3))
 path3(f,pts+[path[-1]],r,mat or labRubber,n)
def labScreen(f,wide=True):
 w=.527 if wide else .444;h=.318 if wide else .257;z=.104 if wide else .064
 soft_rect(f,0,.003,0,w*.436,.161,.014,.027,.0042,labInk,6)
 soft_rect(f,0,.012,.009,w*.285,.097,.011,.023,.0041,labKey)
 soft_rect(f,0,.035,.015,.064,.056,z+.152,.014,.008,labInk,6,dy=-.007)
 for side in (-1,1):
  f.pipe((.039*side,.031,z+.142),(.026*side,.031,z+.142),.022,labKey,19)
 # Return lip and recessed, non-emissive glass.
 body=ringbox(w,h,.0085,6)
 shape(f,[(x,z+h/2+y)for x,y in body],.023,.039,labInk)
 shape(f,[(x,z+h*.504+y)for x,y in ringbox(w*.89,h*.77,.037,5)],.037,.016,labKey)
 shape(f,[(x,z+h*.515+y)for x,y in ringbox(w-.023,h-.036,.003,3)],-.0167,.0012,labPanel)
 for u in (-1,1):f((w/2-.0053)*u,-.017,z+.006,.0081,.004,h-.013,labInk)
 f(0,-.017,z+h-.009,w-.009,.004,.008,labInk)
 f(0,-.017,z+.003,w-.011,.007,.017,labKey)
 f(-.014,-.0206,z+.009,.024,.00065,.0024,labSteel)
 for n in range(5):f(w*.31+n*.011,-.019,z+.001,.006,.003,.0024,labRubber)
 roundel(f,w*.447,-.021,z+.011,.00117,labLED,13,.001)
 # Cooling slots, model sticker, four screws, hinge and rear leads.
 for u in (-1,1):
  for k in range(21):
   f(u*(.041+k*.006),.0376,z+h*.805,.00266,.0019,.0185,labRubber)
  for v in (.154,.75):
   roundel(f,.35*w*u,.0388,z+h*v,.003,labRubber,12,.00195)
 # The serial label follows the rear cover.
 f(.067,.03727,z+h*.568,.045,.00065,.021,labLegend)
 for k in range(15):
  f(.049+k*.0025,.03768,z+h*.58,.00134 if k%3==0 else .00068,.00027,.009,labInk)
 f(.067,.03768,z+h*.626,.029,.00026,.00113,labInk)
 f(.016,.038,z+.052,.135,.017,.034,labInk)
 for k in (-1,1):
  u=k*.053
  f(u,.047,z+.02,.018,.014,.026,labRubber)
  labCable(f,[(u,.047,z+.038),(u,.048,.066),(u-.019,.069,.018),(-.022,.033,.012)],.00245)
def labTower(f):
 soft_rect(f,.0,.0,.0,.168,.386,.368,.006,.0035,labInk,5)
 f(0,-.194,.007,.161,.009,.353,labKey)
 f(0,-.199,.297,.15,.007,.039,labInk)
 f(0,-.203,.302,.118,.002,.003,labRubber)
 roundel(f,.046,-.202,.245,.0117,labSteel,24,.0025)
 roundel(f,.046,-.205,.245,.0098,labInk,24,.0025)
 roundel(f,.068,-.204,.246,.0014,labCyan,12,.001)
 for u in (-.059,-.036):
  f(u,-.201,.241,.017,.005,.009,labRubber)
  f(u,-.204,.245,.013,.002,.002,labBlue)
 for j in range(11):
  f(0,-.199,.037+.0116*j,.126,.0025,.005,labRubber)
 for h in (.023,.344):
  for u in (-1,1):f(u*.071,.0,h,.004,.326,.002,labSteel)
 for side in (-1,1):
  for j in range(11):f(.0835*side,.086,.048+j*.008,.003,.137,.0025,labRubber)
 f(-.037,.193,.142,.068,.004,.121,labSteel)
 f(-.033,.197,.17,.051,.012,.015,labBlue)
 f(.057,.196,.174,.017,.012,.032,labRubber)
 for x in (-.031,.057):
  labCable(f,[(x,.198,.174),(x,.25,.172),(x*.7,.249,.274),(-.032,.285,.348)],.003,labRubber,16,10)
# Printed 3 × 5 legends follow the physical cap rows. No external font or texture is required.
glyphs={'1':'26227','2':'71747','3':'71717','4':'55711','5':'74717','6':'74757','7':'71111','8':'75757','9':'75717','0':'75557',
 'Q':'75573','W':'55575','E':'74647','R':'65655','T':'72222','Y':'55222','U':'55557','I':'72227','O':'75557','P':'75744',
 'A':'25755','S':'74717','D':'65556','F':'74644','G':'74557','H':'55755','J':'11157','K':'55655','L':'44447',
 'Z':'71247','X':'55255','C':'74447','V':'55552','B':'65656','N':'57775','M':'57755'}
def labKeyboard(f):
 soft_rect(f,0,0,0,.447,.159,.014,.007,.003,labInk,6)
 rows=[[(1.41,'')]+[(1,c)for c in '1234567890']+[(1,'')]*2+[(1.59,'')],[(1.59,'')]+[(1,c)for c in 'QWERTYUIOP']+[(1,'')]*2+[(1.41,'')],
       [(1.75,'')]+[(1,c)for c in 'ASDFGHJKL']+[(1,'')]*2+[(2.25,'')],[(2.2,'')]+[(1,c)for c in 'ZXCVBNM']+[(1,'')]*3+[(2.8,'')],
       [(1.262,'')]*3+[(6.166,'')]+[(1.262,'')]*4]
 def cap(x,y,w,c):
  r=.00935*w
  levels=[(.012,r-.00069,.0084),(.018,r-.00116,.0077),(.023,r-.0026,.00689),(.02361,r-.00299,.00621)]
  loft([[f.at(x+u,y+v,z)for u,v in ringbox(rx*2,ry*2,.00187,2)]for z,rx,ry in levels],labKey)
  if c:
   for j,mask in enumerate(glyphs[c]):
    b=int(mask)
    for r in range(3):
     if b & (4>>r):
      f(x-.0035+r*.00083,y+.004-j*.000764,.023612,.00078,.00077,.000079+.000028,labLegend)
  else:f(x-.0036,y+.0019,.023616,.0068,.00086,.000116,labLegend)
 for j,line in enumerate(rows):
  u=-.21441
  for w,c in line:
   cap(u+.00937*w,.0246-j*.01887,w,c);u+=.01874*w
 for s0,num in ((-.205,1),(-.164,4),(-.076,4),(.012,4),(.086,3)):
  for j in range(num):cap(s0+j*.01881,.055,1,'')
 for r in range(5):
  for j in range(4):cap(.149+j*.01881,.0246-r*.01887,1,'789 456 123 0   '.ljust(20)[4*r+j].strip())
  for j in range(3):
   if r<2 or r==4 or (r==3 and j==1):cap(.086+j*.01881,.0246-r*.01887,1,'')
 for j in range(3):f(.156+j*.017,.056,.014,.005,.003,.00094,labCyan if j==0 else labRubber)
def labMouse(f):
 # Asymmetric barrel with a thumb seam and rubber scroll wheel.
 ring=[]
 for h,rx,ry,y in [(0,.028,.047,0),(.005,.032,.052,0),(.011,.032,.053,0),(.025,.03,.045,-.005),(.033,.024,.036,-.01),(.039,.011,.018,-.012)]:
  ring.append([f.at(rx*cos(k*tau/32)*(1-.055*sin(k*tau/32)),y+ry*sin(k*tau/32),h)for k in range(32)])
 loft(ring,labInk)
 f.pipe((-.005,.019,.033),(.005,.019,.033),.008,labKey,20)
 path3(f,[(0,.003,.039),(0,.02,.034),(0,.037,.026),(0,.052,.012)],.00086,labRubber)
def labChair(f,language=False):
 mat=labCloth if language else labVinyl
 for u in (-.183,.183):
  if language:
   tapered(f,u,-.169,.008,.028,.023,.418,0,.04,labLeg)
   tapered(f,u,.17,.008,.028,.023,.418,0,-.066,labLeg)
   for side in (-1,1):f(u,.168*side,0,.037,.031,.014,labRubber)
  else:
   soft_rect(f,u,-.008,.011,.028,.431,.028,.007,.005,labLeg,3)
   for sg in (-.188,.175):f(u,sg,0,.034,.038,.029,labRubber)
   tapered(f,u,-.018,.031,.028,.063,.389,0,.024,labLeg)
  f(u,.0,.396,.026,.329,.023,labLeg)
  path3(f,[(u,-.115,.4),(u,-.187,.405),(u,-.203,.482),(u,-.232,.739)],.013,labLeg,10)
 f(0,.046,.396,.37,.033,.026,labLeg)
 soft_rect(f,0,0,.416,.426,.401,.051 if language else .023,.042,.01,mat,8)
 if not language:
  soft_rect(f,0,.014,.435,.377,.33,.0085,.066,.0034,mat)
 # Contoured back, side rivets and inset moulding.
 lo,hi=(.487,.847) if language else (.535,.814)
 formed_ply(f,lo,hi,-.197,-.236,.411,.426,.044 if language else .023,mat,24)
 for side in (-1,1):
  for dz in (.035,.179):roundel(f,.18*side,-.22-.153*dz,lo+dz,.0058,labSteel,16,.0035)
 if not language:
  shape(f,[(x,z+.709)for x,z in ringbox(.038,.023,.004)],-.238,.002,labLeg)
  for j in range(2):f(0,-.241,.707+.004*j,.017,.001,.0018,labVinyl)
def labAlcove(f):
 # Bench top, steel frame and under-desk rack.
 w=.995
 soft_rect(f,0,0,.716,w,.652,.034,.0065,.0024,labWood)
 f(0,-.326,.717,w-.005,.002,.008,labEdge)
 f(0,-.326,.712,w-.001,.0016,.005,labPowder)
 f(.02,.07,.648,w-.055,.048,.069,labPowder)
 for side in (-1,1):
  x=side*(w/2-.023)
  for d in (-.278,.27):
   f(x,d,.014,.038,.049,.704,labPowder)
   f(x,d,.005,.042,.053,.024,labRubber)
   tube(*f.xy(x,d),0,.021,.008,labRubber,14)
  f(x,0,.659,.037,.549,.055,labPowder)
  f(x,-.016,.062,.037,.537,.026,labPowder)
  roundel(f,x,-.302,.677,.006,labSteel,8,.002)
 f(.35,-.008,.069,.224,.479,.023,labPowder)
 f(.246,.185,.089,.012,.042,.599,labPowder)
 f(.246,-.179,.089,.012,.042,.599,labPowder)
 f(0,.264,.422,w-.056,.083,.016,labInk)
 f(0,.299,.424,w-.056,.012,.068,labInk)
 for q in (-1,1):
  f(.226*q,.242,.436,.025,.025,.234,labRubber)
 tube(*f.xy(.224,.247),.750,.042,.0036,labRubber,24)
 tube(*f.xy(.224,.247),.753,.031,.0014,labKey,24)
 f(.224,.219,.754,.038,.018,.0016,labRubber)
def labHeadphones(f):
 # Spun profiles of the cup, two compression seams and the rounded, leatherette cushion.
 # Viewed from the outer face the profile runs from the rear towards the listener.
 for t in (-1,1):
  face=f.off(t*.082,0,t*pi*.5)
  def spun(profile,mt,ellipse=1.,n=112,caps=True):
   rows=[]
   for y,r in profile:
    rows.append([face.at(r*cos(a*tau/n),y,1.02-ellipse*r*sin(a*tau/n)) for a in range(n)])
   loft(rows,mt,caps)
  spun([(-.012,.0243),(-.0115,.0305),(-.0095,.035),(-.006,.039),(-.0056,.048),
    (-.005,.051),(-.003,.0535),(.001,.055),(.006,.0552),(.010,.054),(.011,.0522),(.013,.0522),(.014,.053),
    (.017,.053),(.019,.052),(.022,.049),(.023,.046)],labInk,1.05)
  spun([(-.0126,.025),(-.0122,.028),(-.0118,.029)],labRubber,1.05)
  spun([(-.013,.0197),(-.0128,.023),(-.0124,.024)],labKey,1.05)
  spun([(-.0066,.043),(-.0064,.0448),(-.0056,.0454),(-.0054,.046)],labSteel,1.05)
  spun([(.0112,.0528),(.0116,.0533),(.0124,.0533),(.0127,.0528)],labKey,1.05)
  spun([(.024,.038),(.035,.038)],labRubber,1.085)
  rows=[]
  for a in np.linspace(0,tau,19):
   row=[]
   for k in range(112):
    u=tau*k/112
    r=.0458+.0146*cos(a)+(.00035*sin(32*u)+.0002*sin(23*u+.719))*sin(a)
    row.append(face.at(r*cos(u),.0361+.0163*sin(a),1.02-r*1.086*sin(u)))
   rows.append(row)
  loft(rows,labSoft,False)
  for h in [.031,.044]:
   spun([(h-.00055,.0597),(h,.0608),(h+.00058,.0597)],labInk,1.084,caps=False)
  # The pivot, adjuster bands and the vent slots in the cap are visible in a close-up.
  for j in range(-5,6):
   half=math.sqrt(.0162**2-(j*.00287)**2)
   face.pipe((-half,-.0131,1.02+j*.00287),(half,-.0131,1.02+j*.00287),.000511,labRubber,10)
  soft_rect(f,t*.0801,0,1.05,.016,.041,.041,.0051,.0044,labWire,6)
  soft_rect(f,t*.0801,0,1.081,.017,.043,.0032,.0051,.0008,labSteel,6)
  roundel(face,0,-.006,1.074,.0045,labSteel,32,.0011)
  for v in (-.0135,.0135):
   labCable(f,[(t*.0801,v,1.079),(t*.0817,v,1.098),(t*.0817,v,1.129),(t*.078,v,1.144)],.00249,labSteel,26,16)
  for v in (-.015,.015):
   labCable(f,[(t*.0801,v,1.081),(t*.0817,v,1.093),(t*.081,v,1.114),(t*.08,v,1.132)],.00321,labWire,23,12)
 # One rounded rectangular section tangent to the top of the 1.197 m partition.
 for inner,outer,mat in [(.060,.0626,labWire),(.059,.0601,labLegend)]:
  hoops=[]
  for j in range(85):
   a=pi*j/84
   hoops.append([f.at((.078+r-inner)*cos(a),v,1.138+r*sin(a))for v,r in [(-.018,outer),(.018,outer),(.018,inner),(-.018,inner)]])
  loft(hoops,mat)
 labCable(f,[(.095,0,1.02),(.087,-.056,1.007),(.092,-.116,.985),(.105,-.133,.956)],.0027,labInk,26,14)
 f.pipe((.105,-.132,.957),(.111,-.151,.94),.0088,labSoft,36)
 labCable(f,[(.082,.0,.965),(.054,.003,.775),(.051,.012,.732),(.122,.114,.763),(.201,.191,.774),(.136,.22,.759),(.109,.255,.746)],.00171,labRubber,19,10)
def labPartition(f):
 # Through-fastened panels with radiused top corners in elevation.
 g=f.off(0,0,pi*.5)
 profile=[(-.323,.027),(.324,.027)]
 for i in range(25):
  a=pi*i/48
  profile.append((.269+.055*cos(a),1.142+.055*sin(a)))
 for i in range(25):
  a=pi/2+pi*i/48
  profile.append((-.265+.058*cos(a),1.139+.058*sin(a)))
 profile.append((-.323,.04))
 shape(g,profile,.012,.024,labRed)
 for v in (-.261,.252):
  f(0,v,.0,.034,.053,.028,labRubber)
  for z in (.113,.652,.869):
   for side in (-1,1):roundel(g.off(0,0,0 if side==1 else pi),v*side,-.012,z,.0067,nickel,28,.0016)
def labLanguage(f):
 soft_rect(f,0,-.004,.719,.909,.61,.031,.005,.003,labOak)
 f(0,.289,.029,.934,.026,.944,labOak)
 soft_rect(f,0,.268,.945,.924,.082,.049,.012,.005,labOak)
 f(0,-.22,.629,.907,.029,.089,labRed)
 for k in (-1,1):
  f(.219*k,.275,.148,.026,.041,.374,labRed)
  roundel(f,.314*k,.276,.813,.013,labKey,20,.007)
 # Silver label with the seat number on the outer side of the low partition.
 f(0,.311,.882,.122,.003,.052,labMark)
 f(.351,-.104,.75,.112,.151,.005,labSteel)
 for k in range(3):
  for j in range(3): f(.321+.027*j,-.137+.024*k,.755,.021,.015,.002,labKey)
 f(.35,-.06,.756,.083,.028,.003,labPanel)
 for k in range(3):f(.332+.017*k,-.043,.756,.011,.003,.002,labCyan if k==0 else labMark)
pcScreen=prefab('计算机 · 显示器与支座',labScreen,True)
langScreen=prefab('语音 · 低位显示器',labScreen,False)
pcDesk=prefab('计算机 · 白架工作位',labAlcove)
pcChair=prefab('计算机 · 蓝灰钢椅',labChair)
pcTower=prefab('计算机 · 机箱',labTower)
pcMouse=prefab('计算机 · 有线鼠标',labMouse)
pcKeyboard=prefab('计算机 · 键盘、键帽与印字',labKeyboard)
langDesk=prefab('语音 · 座位箱体',labLanguage)
langChair=prefab('语音 · 软座',labChair,True)
langSide=prefab('语音 · 侧板',labPartition)
langAudio=prefab('语音 · 头带、耳罩及咪杆',labHeadphones)
for me in (langAudio,pcMouse,pcScreen,langScreen,langSide,pcChair,langChair):
 me.set_sharp_from_angle(angle=radians(52))
 me.polygons.foreach_set("use_smooth",np.array([p.loop_total==4 for p in me.polygons],dtype=bool))
 me.update()
def labRun(f,k,z,pc=True):
 curr=len(B.v)
 top=.750
 d=.278 if pc else .237
 place('计算机 · 终端与支座' if pc else '语音 · 液晶与支座',pcScreen if pc else langScreen,f.off(-.026,.143 if pc else .119,U(-.036,.036)),z+top)
 place('工作位 · 分立键帽与图例',pcKeyboard,f.off(-.051,-.155,U(-.027,.027)),z+top,(1,1,1) if pc else (.87,.911,.91))
 u,v=(U(.231,.295),U(-.179,-.111)) if pc else (U(.196,.241),U(-.17,-.109))
 place('工作位 · 有线鼠标',pcMouse,f.off(u,v,U(-.162,.026)),z+top)
 labCable(f,[(-.056,-.08,top+.01),(-.085,.044,top+.019),(.169,-.01,top+.005),(.185,.111,top+.005),(.201,.145,top+.007),(.179,d-.053,top+.015),(.223,d-.057,top+.006)],.00186)
 labCable(f,[(u,v+.044,.762),(u+.032,-.008,.758),(u+.07,.049,.754),(u+.048,.111,.759),(u+.023,.182,.771),(.231,d-.062,.767),(.223,d-.057,.754)],.0018)
 labCable(f,[(-.05,.181,.756),(.058,.221,.766),(.124,d-.113,.757),(.224,d-.054,.755)],.0026)
 if not pc:
  f(.224,d-.057,.75,.033,.042,.003,labRubber)
 if pc:
  place('计算机 · 机箱散热与接口',pcTower,f.off(.352,-.043),z+.092)
  labCable(f,[(.224,.23,.752),(.24,.228,.579),(.23,.229,.461),(.32,.242,.44)],.003)
  place('机房 · 管架座椅',pcChair,f.off(U(-.109,-.042),U(-.601,-.488),U(-.093,.078)),z)
 else:
  place('语音 · 软包座椅',langChair,f.off(U(-.049,.02),U(-.619,-.53),U(-.046,.052)),z)
 B.v[curr:]=[(x0,y0,z0+z)for x0,y0,z0 in B.v[curr:]]
# Tee profiles make the suspended ceiling grid legible in low-angle views.
def labGrid(a,b,y1,y2,top):
 boxgrid(pMatch,a,b,y1,y2,top,.599,labWall)
 nx=round((b-a)/.599);ny=round((y2-y1)/.599)
 for j in range(1,nx):
  x=a+j*(b-a)/nx
  pMatch(x,(y1+y2)/2,top-.006,.014,y2-y1,.013,labPowder)
  pMatch(x,(y1+y2)/2,top-.0062,.0024,y2-y1,.004,labSteel)
 for k in range(1,ny):
  y=y1+k*(y2-y1)/ny
  pMatch((a+b)/2,y,top-.0065,b-a,.014,.012,labPowder)
  pMatch((a+b)/2,y,top-.0068,b-a,.0022,.005,labSteel)
def labShell(a,b,level,bays):
 z=level*southDz+.239;top=z+3.486
 tilezone(a,b,-170.078,-161.42,z,.024,labStone)
 labGrid(a,b,-170.081,-161.413,top)
 f=Face(0,-170.065)
 holes=[]
 for i in bays:
  u=awx(i);w=.416*aw+.073;h=southDz-1.046
  if i==15:u+=.123;w-=.246
  base=level*southDz+.674
  holes.append((u-w/2,u+w/2,base,base+h))
  radiator(f,u,.126,z+.021,1.195)
  win=fit_lamp('一教 · 南侧间接窗光',f,u,-.52,z+1.829,147 if level==1 else 174,w*.94,2.613,(.876,.938,1.))
  win.rotation_euler=(Vector(f.at(u,4.63,z+.919))-win.location).to_track_quat('-Z','Y').to_euler()
  f(u,.038,base-.076,w+.106,.219,.073,pvc)
  for q in (-1,1):f(u+q*.112,.094,base+.801,.029,.043,.156,iron)
 trimmed_wall(f,a,b,z,top+.14,holes,labWall,.079,-.052)
 f((a+b)*.5,.028,z,b-a,.062,.114,gran)
 if level==2:
  for x in (a,b):
   pMatch(x,-165.743,z,.178,8.68,3.589,labWall)
   pMatch(x,-165.743,z,.208,8.68,.129,gran)
  nu=Face(0,-161.431,pi)
  trimmed_wall(nu,-b,-a,z,top+.22,[(-107.631,-105.919,z,z+3.216),(-99.943,-98.231,z,z+3.216)],labWall,.19)
  for u in (-106.775,-99.087):class_door(nu.off(u,-.057),0,z)
  # Shallow continuation of a real hallway, visible through the transoms.
  tilezone(a-.18,b+.18,-161.43,-157.139,z,.024,pStone)
  boxgrid(pMatch,a-.18,b+.18,-161.43,-157.139,top,.612,labWall)
  pMatch((a+b)/2,-157.099,z,b-a+.362,.197,3.611,redLight)
  for x in (a-.169,b+.169):pMatch(x,-159.247,z,.189,4.312,3.588,warmW)
  for j in range(4):
   x=a+(b-a)*(j+.5)*.25
   ceiling_light(pMatch,x,-159.31,top,.591,.591)
   fit_lamp('语音 · 廊灯',pMatch,x,-159.31,top-.111,95,.665,.673)
 else:
  pMatch(b,-165.724,z,.178,8.696,3.591,labWall)
  pMatch(b,-165.724,z,.194,8.696,.116,gran)
  # The opposite wall is the real wall of the second-floor lobby.
  pMatch(a+.019,-169.844,z,.078,.52,3.671,redLight)
  trimmed_wall(Face(0,-161.44,pi),-b,-a,z,z+.113,[(u-.943,u+.943,z,z+.2)for u in (-135.23,-141.557,-149.92)],gran,.038,.19)
 for row in range(3):
  y=-168.192+row*2.421
  for j in range(8 if level==1 else 4):
   n=8 if level==1 else 4
   x=a+(j+.5)*(b-a)/n
   ceiling_light(pMatch,x,y,top,.613,1.19,labStrip)
   fit_lamp('一教 · 机房与语音照明',pMatch,x,y,top-.103,84 if level==1 else 104,.974,1.34,(.968,.978,1.))
   if row==1 and j%2==0:vent(pMatch,x+.865,y-.96,top-.008,.577,.581)
   if row==2 and j%2==1:ceiling_disc(pMatch,x+.602,y+.741,top-.005,.049)
 for j in range(9 if level==1 else 5):
  x=a+(j+.353)*(b-a)/(9 if level==1 else 5)
  pMatch(x,-170.004,z+.29,.169,.036,.087,pvc)
  for p in (-1,1):pMatch(x+p*.041,-169.983,z+.316,.034,.011,.031,labInk)
 # Corner speaker and recording head in the classroom.
 for t in [-1,1]:
  pMatch(b-.19,-165.78+t*3.45,z+2.79,.21,.29,.37,labPowder)
  for k in range(13):pMatch(b-.297,-165.78+t*3.45,z+2.856+k*.016,.004,.246,.004,labKey)
 return z,top
def installPC():
 z,top=labShell(132.724,155.818,1,range(15,21))
 for j in range(6):
  x=135.578+j*3.487
  for k in range(6):
   y=-168.78+k*1.001
   for sgn in (-1,1):
    q=Face(x+sgn*.331,y,sgn*pi/2)
    place('计算机 · 浅橙木纹板与白钢架',pcDesk,q,z)
    # All working dimensions use the table's local floor.
    labRun(q,j,z)
  f=Face(x,-166.288,pi*.5)
  for h,r in [(z+.153,.012),(z+.213,.016),(z+.238,.008)]:
   f.pipe((-2.821,0,h),(2.819,0,h),r,labRubber)
  f(0,-.002,z+.089,5.783,.015,.041,labSteel)
  for t in (-2.81,-.491,2.81):
   f(t,0,z+.002,.185,.131,.081,labPowder)
   f(t,.0,z+.069,.039,.069,.55,labLeg)
 # Display wall near the rear of the room.
 front=Face(155.691,-165.837,-pi/2)
 green_board(front,4.181,z+1.017,1.41)
 front(0,-.252,z+2.541,4.287,.134,.137,labPowder)
 front(0,-.241,z+2.342,3.757,.032,.223,warmW)
 projector(Face(152.81,-165.741,pi/2),0,0,top,.197)
 report['computer_classroom']=dict(desks=72,bays=6,layout='6 × 2 × 6',floor=z,bounds=[132.724,155.818,-170.065,-161.44])
 flush('一教 · 计算机室线盒、吊顶与网格灯',.0012)
def installLang():
 z,top=labShell(97.159,108.544,2,range(6,9))
 for j in range(8):
  x=98.456+j*1.186
  for k in range(6):
   y=-163.361-.937*k
   q=Face(x,y,-pi/2)
   place('语音 · 胡桃色桌台',langDesk,q,z)
   place('语音 · 折圆边隔板',langSide,q.off(-.4685,0),z)
   if k==5:place('语音 · 折圆边隔板',langSide,q.off(.4685,0),z)
   place('语音 · 话筒与悬挂耳机',langAudio,q.off(-.4685,U(-.088,-.041)),z)
   q.off(0,.313,pi).label('ABCDEFGH'[7-j]+str(k+1),0,0,z+.908,.051,labInk,.00039,'语音 · 座号')
   labRun(q,j,z,False)
  f=Face(x,-165.711,-pi/2)
  f(0,.276,z+.03,5.583,.103,.083,labRed)
  for q in (-2.432,2.432):f(q,.244,z,.221,.118,.143,labRed)
 end=Face(108.446,-165.832,-pi/2)
 end(0,-.103,z+2.978,3.947,.167,.095,labPowder)
 end(0,-.096,z+2.895,3.776,.032,.084,labInk)
 projector(Face(105.193,-165.724,pi/2),0,0,top,.157)
 report['language_classroom']=dict(desks=48,bays=3,layout='8 × 6',floor=z,bounds=[97.159,108.544,-170.065,-161.431])
 flush('一教 · 语音室照明、布线与吊顶',.0012)
installPC()
installLang()
report['classroom_basis']='校基建处教学馆 2017 年图集。窗位依南翼立面，层数、房间及家具数量按场景推算。'
