"""Exercise rooms in the two wings. Glazed panels follow the actual inclined external faces."""
col('37  风雨操场  |  健身、器械和乒乓球')
gymTrack=shade('健身房 · 暗红耐磨胶',(.352,.074,.041),.452,noise=.261,scale=.018,bump=.00027)
gymMat=shade('健身房 · 黑色橡胶',(.014,.015,.015),.499,noise=.254,scale=.0092,bump=.000214)
vinyl=varnish(shade('健身器材 · 深色皮革',(.016,.014,.012),.446,noise=.348,scale=.0032,bump=.000287),.173,.243)
gymDeck=varnish(shade('乒乓球 · 紫蓝色台面',(.041,.026,.264),.33,noise=.167,scale=.013,bump=.00014),.147,.153)
gymMat3=shade('自由力量区 · 颗粒地胶',(.057,.056,.049),.496,noise=.29,scale=.015,bump=.000422)
gymScreen=make('健身仪表屏',(.051,.248,.312),.16,emit=.716)
trainWing=Face(-307,435,atan2(54,36))
pingWing=Face(-249,435)
zFit=sportFloor+.012
def gymGlazing(f,j,u0,u1):
 ob=view_mask('风雨操场 · 金属折面 %02d'%j);me=ob.data
 me.materials.append(clear);k=len(me.materials)-1;tot=0
 for p in me.polygons:
  x,y,z=p.center
  u=(x-f.x)*f.c+(y-f.y)*f.t
  if u0<u<u1 and 1.38<z<2.726 and me.materials[p.material_index].name.startswith('中空玻璃'):
   p.material_index=k;tot+=1
 report['replaced']['风雨操场沿街透光玻璃'+str(j)]=tot
 assert tot>=5
gymGlazing(trainWing,1,1.,64.)
gymGlazing(pingWing,4,8.5,61.)
gymGlazing(Face(-279,523,atan2(-87,-53)),7,25,87)
run('strength')
def runner(g):
 # Radiused motor cowl, tread, dual bent rails, dashboard, keys, trim and a power lead.
 for t in [-1,1]:
  for j in (-1,1):tube(*g.xy(.357*t,.834*j),0,.044,.074,black,10)
  soft_rect(g,.393*t,.0,.055,.112,2.132,.143,.043,.023,apron,6)
  soft_rect(g,.393*t,.0,.185,.115,2.156,.041,.044,.011,gymMat,6)
  g(.396*t,.647,.133,.137,.221,.038,ringRed)
  for i in range(4):g((.357+.018*i)*t,.199,.223,.007,1.32,.004,iron)
 soft_rect(g,0,0,.061,.752,2.112,.132,.026,.009,black)
 g(0,.192,.174,.702,1.741,.036,gymMat)
 for i in range(96):g(0,-.629+.0175*i,.207,.701,.003,.004,black)
 soft_rect(g,0,-.845,.159,.827,.427,.147,.09,.043,iron,6,dy=-.014,dw=-.131)
 soft_rect(g,0,-.714,.293,.443,.114,.022,.019,.007,black,4)
 for t in (-1,1):
  x=.381*t
  points=[(x,-.635,.168),(x,-.618,.306),(x,-.305,.898),(x,-.28,.963),(x,-.291,1.034),(x,-.34,1.095),(x,-.436,1.131),(x,-.621,1.154),(x,-.735,1.273),(x,-.778,1.306)]
  gymRail(g,[points[0],(x,-.605,.463),(x,-.28,.713),(x,-.28,.963),(x,-.28,1.158),(x,-.459,1.124),(x,-.621,1.154),(x,-.722,1.184),(x,-.762,1.27),points[-1]],.031,nickel,18)
  gymRail(g,[(x,-.564,1.147),(x,-.139,1.124),(x,.05,1.029),(x,.162,1.007)],.028,gymMat,18)
  path3(g,[(x,-.299,1.112),(x,-.202,1.098)],.029,nickel,12)
  for j in range(2):g(.391*t,-.591-.052*j,1.144,.031,.028,.025,ringRed if not j else rubberGreen)
 g.pipe((-.387,-.612,1.139),(.387,-.612,1.139),.038,iron,16)
 soft_rect(g,0,-.601,1.065,.796,.264,.093,.102,.017,pvc)
 soft_rect(g,0,-.739,1.139,.738,.157,.357,.057,.021,iron,5,dy=-.177,dw=-.098)
 soft_rect(g,0,-.672,1.156,.605,.065,.305,.027,.012,black,5,dy=-.151,dw=-.088)
 cardioConsole(g)
 for k in (-1,1):
  tube(*g.xy(k*.298,-.59),1.153,.056,.017,black)
  wire_ring(g,.298*k,-.59,1.168,.053,.007,apron,24,7)
  g(k*.233,-.814,1.423,.058,.042,.025,apron)
 path3(g,[(.21,-1.019,.169),(.212,-1.124,.037),(.292,-1.236,.006),(.362,-1.529,.006),(.452,-1.637,.006),(.49,-1.711,.113)],.005,gymMat,6)
runData=prefab('器械区 · 商用跑步机',runner)

def spinner(f):
 for t in (-1,1):
  f(0,t*.414,.053,.559,.074,.063,apron)
  for i in (-1,1):tube(*f.xy(t*.241,i*.417),0,.027,.056,gymMat)
 g=f.off(.059,-.279,pi/2)
 for i in (1,-1):roundel(g,0,.109*i,.349,.212,iron,36,.036)
 lathe(f,0,.273,.132,[(.071,0),(.061,.621),(.034,.671),(.033,.742)],apron,14)
 soft_rect(f,0,.251,.866,.226,.293,.065,.069,.025,gymMat,6,dw=-.017)
 f.pipe((0,-.411,.117),(0,.449,.117),.061,sliverGym)
 f.pipe((0,.276,.59),(0,-.274,.551),.034,apron)
 f.pipe((0,-.348,.139),(0,-.527,1.176),.056,apron)
 f.pipe((-.221,-.479,1.119),(.221,-.479,1.119),.021,gymMat)
 f(0,-.517,1.203,.209,.147,.144,gymMat)
 f(0,-.427,1.233,.16,.034,.081,reflect)
 for k in (-1,1):
  f(k*.141,k*.126,.289+.084*k,.081,.144,.029,gymMat)
  f.pipe((k*.121,0,.298),(k*.126,k*.126,.292+.081*k),.018,apron)
  path3(f,[(k*.186,-.394,1.097),(k*.201,-.546,1.136),(k*.193,-.63,1.25)],.023,gymMat)
sliverGym=shade('器械区 · 浅灰车架',(.408,.391,.372),.279,.548,.173,.124)
bikeIndoor=prefab('健身单车',spinner)
def benchpress(f):
 soft_rect(f,0,0,.409,.349,1.369,.083,.038,.021,vinyl,6)
 for j in (-1,1):
  f(0,.472*j,.027,.557,.147,.068,apron)
  f(0,.472*j,.087,.097,.136,.333,nickel)
  for i in [-1,1]:f(.246*i,.47*j,0,.076,.137,.052,iron)
 f(0,0,.341,.144,1.042,.067,sliverGym)
 for t in (-1,1):
  f(t*.174,0,.442,.003,1.233,.006,apron)
  f(t*.155,0,.49,.002,1.251,.003,iron)
benchPress=prefab('力量训练凳',benchpress)
def weight_frame(g):
 soft_rect(g,0,0,0,1.628,1.497,.079,.082,.021,black)
 for k in (-1,1):
  g(k*.631,0,.059,.099,1.478,.123,sliverGym)
  for h in (-1,1):
   g(k*.626,h*.651,.076,.095,.093,2.017,gymEnamel)
   gymRail(g,[(k*.626,h*.651,2.084),(k*.626,h*.651,2.278),(k*.556,h*.651,2.339),(k*.404,h*.651,2.339)],.049,gymEnamel)
   g(.55*k,h*.601,.113,.061,.156,.211,gymEnamel)
   roundel(g,k*.547,h*.601-.079,.226,.019,nickel,8,.009)
   g(k*.631,h*.647,.095,.109,.11,.116,iron)
   for j in range(14):roundel(g,k*.626,h*.651-.048,.562+j*.105,.014,iron,10,.004)
  g(k*.541,0,2.277,.073,1.333,.085,gymEnamel)
  g.pipe((.638*k,.612,.21),(.638*k,-.14,1.583),.031,sliverGym)
  g(k*.611,.549,1.3,.11,.228,.077,iron)
  g.pipe((.626*k,-.663,.571),(.627*k,-.663,2.124),.022,nickel)
  for j in [0,1,2]:
   h=.421+j*.552
   r=.163+.028*j
   g.pipe((k*.621,.511,h),(k*.936,.511,h),.023,nickel)
   for i in range(3):
    q=g.off(k*(.793+.043*i),.513,k*pi/2)
    roundel(q,0,-.012,h,r,gymMat,32,.036)
    roundel(q,0,-.041,h,r*.639,iron,27,.013)
    roundel(q,0,-.054,h,r*.177,apron,19,.01)
 g.pipe((-.972,.498,1.421),(.972,.498,1.421),.025,nickel)
 for y in (-.651,.651):
  g.pipe((-.412,y,2.339),(.412,y,2.339),.049,gymEnamel,24)
  for k in (-1,1):
   g(k*.406,y,2.177,.043,.107,.163,gymEnamel)
   g.pipe((k*.291,y,2.219),(k*.513,y,2.219),.025,gymGrit,20)
 g.pipe((-.551,-.65,2.22),(.551,-.65,2.22),.019,iron,18)
 for i in (-1,1):
  g.pipe((i*.303,-.652,2.326),(i*.303,.652,2.326),.015,gymGrit,18)
  q=g.off(.3*i,-.647,pi)
  roundel(q,.0,-.042,2.338,.017,nickel,7,.012)
 g(0,0,.176,1.311,.155,.083,sliverGym)
rackData=prefab('力量区 · 训练架、杠铃与配重片',weight_frame)
def cardio():
 f=trainWing;z=zFit
 f(32.501,5.713,z-.015,61.022,11.397,.015,gymTrack)
 f(32.501,16.581,z-.013,61.022,10.336,.013,gymMat3)
 f(32.531,11.342,z,61.043,.29,8.311,poolBlue)
 f(32.501,10.643,z+4.161,61.011,1.491,.42,structBlue)
 f(32.501,11.157,z,.106,.293,4.477,structBlue)
 f(32.501,21.718,z,61.022,.285,7.461,poolBlue)
 f(32.501,5.703,z+8.172,61.022,11.824,.285,roofBlack)
 f(32.501,16.617,z+7.179,61.022,10.493,.297,roofBlack)
 gymEndLight(f,z)
 gymAccessory(f,z)
 for k in (2.014,):
  f(k,10.764,z,.269,21.613,8.253,poolBlue)
  security_door(f.off(k,5.724,pi/2 if k<10 else -pi/2),0,-.137,z,1.877,2.698,apron,False)
  security_door(f.off(k,15.613,pi/2 if k<10 else -pi/2),0,-.137,z,1.877,2.698,iron,False)
 for j in range(10):
  x=4.161+6.184*j
  o=fit_lamp('风雨操场 · 南面窗光',f,x+.257,-.411,2.232,711,4.563,2.193,(.79,.892,1.))
  o.rotation_euler=(Vector(f.at(x+.257,3.311,1.369))-o.location).to_track_quat('-Z','Y').to_euler()
  # Inclined inner steel mullions with light-coloured oval openings.
  tapered(f,x,.164,z,.307,.526,8.141,0,1.381,structBlue,1.18)
  for i in range(6):
   for side in (-1,1):
    q=f.off(x+side*(.156+.0043*i),.164+(.711+1.31*i)*1.381/8.141,side*pi/2)
    for ratio,mat,v in [(1.,gymMetal,.004),(.918,iron,-.008),(.805,gymWhite,-.012)]:
     pts=[((cos(t)*.086+side*.041*sin(t))*ratio,z+.711+1.31*i+.214*sin(t)*ratio)for t in np.linspace(0,2*pi,46,endpoint=False)]
     shape(q,pts,v,.014,mat)
  f(x,11.142,z,.318,.274,4.261,poolBlue)
  for k in range(10):
   f(x,.899,z+2.926+k*.202,6.148,.126,.038,structBlue)
  tube(*f.xy(x,9.31),z+6.909,.083,1.394,structBlue,14)
  f(x,5.922,z+7.481,.118,10.296,.338,apron)
  tube(*f.xy(x,5.692),z+7.16,.293,.372,iron,15,.098)
  tube(*f.xy(x,5.692),z+7.153,.258,.013,gymBulb,32)
  fit_lamp('风雨操场 · 健身区',f,x,5.631,z+7.071,501,1.342,.494,(1,.823,.631))
  fit_lamp('风雨操场 · 力量区',f,x+.8,16.371,z+5.779,475,1.759,1.728,(.996,.911,.761))
  ceiling_light(f,x+.8,16.371,z+7.188,1.172,.291,gymH)
  for a in (0,1):
   f(x+a*1.431,11.164,z+1.307,.915,.087,1.343,apron)
   f(x+a*1.431,11.112,z+1.352,.857,.028,1.261,gymBlue if not a else structBlue)
   for k in range(5):f(x+a*1.431,11.093,z+1.694+.111*k,.588,.01,.023,pvc)
 for y in (3.824,6.998):
  f.pipe((2.092,y,z+7.067),(62.876,y,z+7.067),.176,gymBeam,40)
  for k in range(31):
   x=2.174+2.013*k
   f.pipe((x,y,z+7.067),(x+.038,y,z+7.067),.197,iron,32)
   if k%3==1:
    for t in (-1,1):
     f(x,y+t*.199,z+6.867,.027,.031,.853,gymBeam)
    f(x,y,z+6.841,.051,.452,.041,iron)
 f(32.501,.227,z+3.174,61.058,.419,1.87,poolBlue)
 f(32.501,.301,z+5.036,61.058,.621,3.294,structBlue)
 f(32.501,10.039,z+5.576,61.016,.066,.067,nickel)
 for i in range(51):
  x=2.61+i*1.187
  f(x,10.023,z+4.521,.074,.071,1.086,nickel)
  f.sheet(x+.586,10.023,z+4.569,1.163,.994,guardGlass)
  f(x,11.031,z+3.986,1.082,.07,.054,iron)
 for j in range(31):
  x=4.732+j*1.774
  if j not in (7,15,23):
   place('器械区 · 带仪表盘和电缆的跑步机',runData,f.off(x,1.89),z)
  if j%5!=0:place('器械区 · 动感单车',bikeIndoor,f.off(x,9.921,0),z)
 for j in range(14):
  x=4.781+4.238*j
  place('器械区 · 负重架',rackData,f.off(x,19.812),z)
  if 7<=j<=10:
   for offset in (-.891,.781):
    place('力量区 · 罗马椅',romanData,f.off(x+offset,17.491,-.844-.09*(j%2)),z)
  elif j>=11:
   for offset in (-1.111,.741):
    place('力量区 · 可调训练凳',inclineData[1 if j==13 else 0],f.off(x+offset,17.304,-1.068),z)
  else:
   place('器械区 · 皮革训练凳',benchPress,f.off(x,17.375,.086),z)
  if j<12:place('力量区 · 软垫训练凳',inclineData[0 if j in (9,10,11) else (j+1)%3],f.off(x+.841,13.546,(-.362 if j%3==0 else -.471)),z)
  if j in (3,6,9,12):place('力量区 · 倾角辅助凳',inclineData[2],f.off(x+2.062,19.677,.018),z)
  f(x,21.556,z+.128,4.232,.096,2.884,nickel)
  f(x,21.485,z+.201,4.146,.059,2.766,mirrorGym)
 flush('风雨操场 · 健身器械长廊、斜柱、平台栏板和训练镜',.004)
mirrorGym=shade('风雨操场 · 墙面镜',(.84,.856,.886),.032,1)
cardio()

def pingpong(g):
 for side in (-1,1):
  y=side*.688
  g(0,y,.728,1.525,1.369,.032,gymDeck)
  g(0,y,.679,1.504,1.345,.049,iron)
  g(0,y,.76,.003,1.359,.001,white)
  g(0,side*1.359,.76,1.519,.02,.001,white)
  for sg in (-1,1):
   g(sg*.7525,y,.760,.02,1.371,.001,white)
   for yy in [.336,1.101]:
    g(.598*sg,yy*side,.066,.039,.04,.627,black)
    q=g.off(sg*.596,yy*side,pi/2)
    roundel(q,0,.014,.047,.047,iron,40,.028)
    q(0,.011,.078,.106,.048,.055,apron)
    roundel(q,0,.018,.047,.025,apron,24,.036)
    roundel(q,0,.021,.047,.009,nickel,10,.042)
   g.pipe((sg*.59,side*.344,.14),(sg*.59,side*1.133,.669),.011,iron,8)
   g(sg*.589,y,.146,.031,.802,.046,black)
  g(0,side*.482,.139,1.183,.039,.044,iron)
  g(side*.834,0,.698,.017,.022,.224,black)
  g(side*.779,0,.7,.12,.032,.029,iron)
 for j in range(182):g(-.823+j*.0091,0,.76,.0011,.0011,.152,black)
 for j in range(17):g(0,0,.76+j*.0091,1.662,.001,.001,black)
 g(0,0,.905,1.685,.006,.011,white)
 soft_rect(g,0,0,0,.396,.339,.363,.029,.012,gymBlue,4,dw=.062,dd=.049)
 soft_rect(g,0,0,.356,.487,.404,.029,.023,.006,poolBlue)
pingData=prefab('训练区 · 双折球桌、脚轮和球网',pingpong)
def tableAisle():
 f=pingWing;z=zFit
 f(34,3.971,z-.017,51.402,7.663,.018,gymTrack)
 f(34,7.851,z,51.402,.31,5.519,warmWall)
 f(34,3.782,z+5.391,51.402,8.582,.226,warmWall)
 for u in (8.392,59.621):
  f(u,3.948,z,.291,8.141,5.511,warmWall)
  security_door(f.off(u,4.284,pi/2 if u<20 else -pi/2),0,-.161,z,1.541,2.453,apron,False)
 for j in range(10):
  u=9.903+j*5.331
  g=f.off(u,0)
  g(0,.426,z,.641,.927,5.384,warmWall)
  g(0,.821,z,.68,.138,.129,dkgran)
  g(0,4.129,z+5.203,.413,7.506,.218,ashlar)
  for k in range(30):g((k-14.5)*.178,.259,z,.014,.019,1.167,iron)
  g(0,.26,z+1.187,5.315,.054,.055,iron)
  for k in range(16):g(0,.216,z+1.314+k*.187,5.327,.192,.083,structBlue)
  g(0,7.699,z,.669,.311,5.469,pvc)
  g(0,7.536,z,.69,.065,.14,dkgran)
  if j<9:
   x=u+2.666
   light=fit_lamp('乒乓球 · 侧窗漫射',f,x,-.614,2.865,686,4.43,2.709,(.713,.813,1.))
   light.rotation_euler=(Vector(f.at(x,3.286,1.408))-light.location).to_track_quat('-Z','Y').to_euler()
   place('乒乓球练习室 · 蓝色折叠桌',pingData,f.off(x,3.736,pi/2),z+.001)
   tube(*f.xy(x,4.073),z+4.57,.197,.14,apron,22,.071)
   tube(*f.xy(x,4.073),z+4.559,.181,.013,gymBulb,22)
   tube(*f.xy(x,4.073),z+4.646,.018,.792,iron,9)
   fit_lamp('风雨操场 · 蓝色球桌',f,x,4.139,z+4.488,244,.914,.328,(1.,.804,.562))
 for y in (2.783,5.829):
  f.pipe((8.512,y,z+4.664),(59.614,y,z+4.664),.422,nickel,40)
  for j in range(37):
   u=8.717+j*1.391
   f.pipe((u,y,z+4.664),(u+.049,y,z+4.664),.464,iron,32)
   if not j%3:
    for h in (-1,1):tube(*f.xy(u,y+.415*h),z+4.603,.015,.799,apron,7)
    f(u,y,z+4.142,.052,1.122,.041,iron)
 f(34,.199,z+4.002,51.44,.721,1.445,warmWall)
 f(34,7.664,z,51.318,.083,.128,dkgran)
 flush('风雨操场 · 乒乓球室、窗格、空调风管与灯具',.003)
warmWall=shade('球馆 · 暖灰色乳胶漆',(.564,.504,.422),.722,noise=.139,scale=.039,bump=.000351)
tableAisle()

for equipment in [romanData,weightsData,*inclineData,benchPress,rackData,pingData,runData,bikeIndoor]:
 equipmentNormals(equipment)
report['gym'].update(treadmills=28,table_tennis=9,strength_bays=14,roman_benches=8,dumbbell_racks=6,medial_gallery='按校方室内图补高侧窗和后方采光带，实际相邻空间待核')
