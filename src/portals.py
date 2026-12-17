"""West portals. Photographic registration of the large gate, conditional reconstruction for the side gate."""
col('28  校园西门  |  门楣、砖石洞口及沈营大街')
X=-410.9;Y=204.04
ivory=shade('西门 · 浅米灰细凿石',(.479,.421,.368),.647,noise=.267,scale=.028,bump=.0011)
weather=shade('西门 · 深缝留影',(.211,.182,.158),.734,noise=.242,scale=.081)
granite2=shade('西门 · 浅灰石材',(.392,.347,.305),.653,noise=.233,scale=.077)
blueSeal=shade('校园校徽 · 靛青釉',(.028,.047,.146),.312,.27)
lacquer=shade('金属门 · 深炭',(.013,.015,.019),.311,.482,noise=.211,scale=.038,bump=.00016)
lampface=make('西门 · 乳白罩',(.977,.815,.531),.241,emit=2.941)
hoopMat=shade('隔离护栏 · 锌白',(.673,.669,.629),.389,.297,noise=.186,scale=.062,bump=.00012)
darkfoot=shade('护栏 · 灰黑铸铁',(.059,.058,.056),.486,.47,noise=.27,scale=.118)
seal_art=getdata('reliefs')[4]
def seal(name,f,u,v,z,r,m=blueSeal):
 cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.004;cu.bevel_depth=.000427;cu.bevel_resolution=2
 for part in seal_art:
  sp=cu.splines.new('POLY');sp.points.add(len(part)-1)
  sp.points.foreach_set('co',np.array([(x*r/122,y*r/122,0,1)for x,y in part],dtype=np.float32).ravel());sp.use_cyclic_u=True
 cu.materials.append(m)
 o=obj(name,cu);o.location=f.at(u,v,z);o.rotation_euler=(pi/2,0,f.a)
def crest(f,u,v,z,r):
 roundel(f,u,v,z,r,iron,72,.034);roundel(f,u,v-.033,z,r*.961,white,72,.011)
 seal('伸缩门 · 校徽',f,u,v-.052,z,r*.911)
def bandstone(f,w,z,dep,h,m=ivory,n=1,a=0,b=.02):
 pitch=w/n
 for j in range(n):
  x=a+(j-(n-1)/2)*pitch
  f(x,b-dep/2,z,pitch-.0065,dep,h,m)
def lintel(f,width,hh,sc,num):
 # Side and central dimensions read from the slide. Seven cap stones over the main opening.
 for off,extra,dep,h,m,ct in [
   (-.024,.056,.099,.102,weather,num),(.046,.163,.164,.12,granite2,num),(.158,.243,.222,.121,ivory,num),
   (.269,.32,.184,.858,granite2,num),(.286,.347,.279,.078,ivory,num),(.491,.59,.332,.113,ivory,num),
   (1.085,.501,.262,.086,granite2,num),(1.15,.636,.335,.087,ivory,num),(1.223,.796,.437,.085,ivory,num+1),
   (1.304,.504,.294,.239,granite2,num+1),(1.537,.238,.271,.093,ivory,num+1)]:
  bandstone(f,width+extra*sc,hh+off*sc,dep*sc,h*sc,m,ct)
 pitch=width/num
 for j in range(num):
  mid=(j-(num-1)/2)*pitch
  def piece(pts,base,dep,m=ivory):
   shape(f,[(mid+t*pitch,hh+r*sc)for t,r in pts],-base*sc,dep*sc,m)
  piece([(-.503,.379),(-.41,.328),(0,.619),(.41,.328),(.503,.379),(.503,.51),(0,.835),(-.503,.51)],.191,.13,weather)
  piece([(-.501,.348),(-.381,.337),(0,.638),(.381,.337),(.501,.348),(.501,.528),(.368,.496),(0,.778),(-.368,.496),(-.501,.528)],.215,.156)
  for k in (-1,1):
   piece([(0,.77),(k*.337,.528),(k*.498,.56),(k*.498,.738),(k*.352,.681),(0,.96)],.22,.137)
   piece([(k*.16,.962),(k*.184,.853),(k*.276,.762),(k*.377,.771),(k*.407,.891),(k*.393,.982),(k*.32,1.014),(k*.277,.913),(k*.218,.994)],.19,.115)
  f(mid,-.26*sc,hh+.928*sc,pitch*.231,.157*sc,.159*sc,ivory)
  f(mid,-.337*sc,hh+.971*sc,pitch*.15,.077*sc,.121*sc,cap)
 for k in (-1,1):
  for j in range(4):
   f(k*(width/2+(.094+.077*j)*sc),-.157*sc,hh+(.405+.134*j)*sc,(.216+.048*j)*sc,.37*sc,.139*sc,ivory if j%2==0 else granite2)
   f(k*(width/2+(.082+.077*j)*sc),-.194*sc,hh+(.398+.134*j)*sc,(.242+.048*j)*sc,.39*sc,.048*sc,ivory)
 for j in range(num+1):
  pitch0=(width-.035*sc)/(num+1)
  mid=(j-num*.5)*pitch0
  f(mid,-.126*sc,hh+1.628*sc,pitch0*.701,.288*sc,.199*sc,ivory)
  f(mid,-.129*sc,hh+1.816*sc,pitch0*.624,.28*sc,.059*sc,granite2)
  f(mid,-.099*sc,hh+1.867*sc,pitch0*.576,.227*sc,.054*sc,ivory)
def leaf(f,u,z,w,H=1.468,n=5):
 step=w/n
 for j in range(n):
  m=u+(j-(n-1)*.5)*step
  f(m,0,z+.112,step,.131,.084,lacquer)
  f(m,0,z+.221,step,.113,.043,iron)
  f(m,0,z+H-.211,step,.125,.058,lacquer)
  f(m,0,z+H-.122,step,.159,.085,lacquer)
  for k in range(8):
   q=m+(k-3.5)*step/8
   f(q,0,z+.177,.032,.048,H-.179,lacquer)
   f(q,-.015,z+H-.017,.049,.067,.039,zinc)
  for sig in (-1,1):
   f(m+sig*(step*.5-.041),0,z+.075,.067,.165,H-.017,lacquer)
   f(m+sig*(step*.5-.041),0,z+H+.045,.079,.184,.042,iron)
   if sig<0:
    roundel(f,m+sig*(step*.5-.043),.031,z+.083,.091,black,20,.083)
    roundel(f,m+sig*(step*.5-.043),-.053,z+.083,.043,zinc,16,.009)
  if j in (0,n-1):
   f(m,-.037,z+H*.406,.189,.104,.07,satin)
westSatin=plaque_alloy('西门浅香槟金属字',(.756,.672,.556),.348,.481,.173,False,True)
westNameplate=plaque_alloy('靛蓝覆膜铝牌',(.026,.063,.136),.356,.44,.284,False,True)
def westgate():
 for ob in s.objects:
  if ob.name.startswith(('西门 · 题字','西门 · 英文校名')):
   for slot in ob.material_slots:
    if slot.material and slot.material.name.startswith('西门 · 金属字'):slot.material=westSatin
 replace('西门石刻与门扇',lambda o:o.name.startswith(('西门 · 三组石门楣','西门 · 横移铁门','西门 · 门扇圆饰')))
 for i in range(5):
  m=findmat('西门 · 暗红砖 %d'%i)
  mix=next(a for a in m.node_tree.nodes if a.type=='MIX_RGB')
  for idx in [1,2]:
   p=mix.inputs[idx];q=p.default_value;p.default_value=(q[0]*.82,q[1]*.871,q[2]*1.081,1.)
 n=0
 for front in (-1,1):
  F=Face(X+1.12*front,Y,front*pi/2)
  for offset,width,baseH,scale,ct in [(0,10.694,4.895,1.,6),(-12.945,5.51,4.151,.692,4),(12.945,5.51,4.151,.692,4)]:
   f=F.off(offset,0)
   lintel(f,width,baseH,scale,ct)
   # Smooth stone reveals interrupted by joints and an inner shadow line.
   for side in (-1,1):
    f(side*(width/2-.022),.547,.174,.05,1.171,baseH-.191,granite2)
    f(side*(width/2-.052),.131,.176,.021,.017,baseH-.199,weather)
    for j in range(1,round(baseH/.654)):f(side*(width*.5-.049),.584,.19+j*.639,.015,1.124,.009,weather)
    f(side*(width/2-.061),.164,.183,.08,.311,.336,dkgran)
   f(0,.563,baseH-.067,width-.108,1.126,.046,weather)
   for a in range(ceil(width/.95)):
    q=ceil(width/.95);f((a-(q-1)*.5)*width/q,.542,baseH-.094,width/q-.017,1.11,.032,ivory)
   for p in (-1,1):
    tube(*f.xy(p*width*.276,.483),baseH-.122,.147,.041,iron,32)
    tube(*f.xy(p*width*.276,.483),baseH-.124,.117,.008,lampface,30)
   n+=1
  flush('西门 · '+('正面'if front<0 else'背面')+'石门楣、叠涩与折枝纹',.0054)
 F=Face(X,Y,-pi/2)
 # Narrow white shield, dark gates with two blue-on-ivory badges as photographed.
 for side in (-1,1):
  leaf(F,side*2.831,.186,4.926,1.342,5)
  crest(F,side*1.195,-.102,1.006,.358)
  F(side*.241,0,.18,.223,.404,1.431,lacquer)
  F(side*.241,-.223,.36,.189,.041,1.043,white)
  F(side*.241,-.227,1.389,.156,.035,.147,metalRed)
  F(side*.241,-.244,1.422,.104,.036,.064,lampface)
  F(side*.242,.164,1.585,.259,.292,.063,iron)
  # Lanterns have end caps, bronze trim, warm diffusers and a gap to the bricks.
  u=side*12.946
  F(u,-1.172,6.854,.417,.127,1.361,lacquer)
  F(u,-1.268,6.911,.29,.139,1.219,lampface)
  for ds in (-1,1):F(u+ds*.16,-1.267,6.87,.036,.142,1.321,bronze)
  for h in (6.859,8.135):F(u,-1.29,h,.407,.194,.078,lacquer)
  # Finger joints in the granite plinth stop at the reveals.
  for t in (6.487,7.736,8.941,16.136,17.433,18.664):
   for h in (-1,1):F(t*side,1.164*h,.163,.011,.014,.208,weather)
  # Low fittings along the foot of the two broad piers.
  for d in (7.67,17.912):F(side*d,-1.205,.443,.273,.173,.102,dkgran)
 flush('西门 · 门扇、暖灯与门洞收边',.0033)
 report['west_gate']={'openings_width':[5.51,10.694,5.51],'stone_caps_main':7,'center_m':[-410.9,204.04],'elevation_basis':'2022 年校方师生公开照片的立面比例'}
westgate()
def arch_unit(f,span=3.04):
 # White median barrier with repeating round shoulders and cast bolted feet.
 z=.113
 for yy in (.258,.576,.886):f(0,0,z+yy-.017,span-.093,.028,.033,hoopMat)
 n=10;step=(span-.149)/n
 for j in range(n):
  cen=(j+.5-n/2)*step
  w=step*.389
  p=[(cen-w,0,z+.26)]+[(cen+w*cos(pi-i*pi/12),0,z+.921+w*sin(pi-i*pi/12))for i in range(13)]+[(cen+w,0,z+.256)]
  countour(f,p,.0113,hoopMat,9)
 f(-span*.5,0,.057,.301,.345,.111,darkfoot)
 f(-span*.5,0,.165,.26,.301,.074,darkfoot)
 f(-span*.5,0,.237,.169,.157,.071,zinc)
 f(-span*.5,0,.29,.092,.089,.936,hoopMat)
 f(-span*.5,0,1.218,.122,.121,.037,hoopMat)
 f(-span*.5,0,1.253,.091,.089,.048,ivory)
 for v in (-.049,.049):f(-span/2,v,.833,.046,.011,.205,metalRed)
def city_barriers():
 panel=prefab('沈营大街 · 白色护栏模数',arch_unit)
 for j in range(-13,16):
  y=Y+j*3.029
  x=-461.202+(y-Y)*.0831
  place('街心护栏 · 圆顶钢管',panel,Face(x,y,pi/2-.0831))
 for s0 in (-1,1):
  x=-461.202+s0*.312
  for i in range(-15,16):
   y=Y+2.955*i
   box(x+(y-Y)*.0831,y,.0994,2.977,.121,.0047,paintY,pi/2-.0831)
 for i in (-1,1):
  # Street frontage. Keep the existing yellow cross-hatched box and a clear lane to the middle arch.
  xx=-432.7
  bed(Face(xx,Y+22.734*i),0,0,28.397,6.481,.163,lawn,.93)
  for j in range(8):
   x=xx-12.556+j*3.582
   plant(x,Y+21.921*i,U(5.47,8.36),.163,.843,pick([1,0,0]))
   for k in range(4):plant(x+U(-1.153,1.153),Y+(20.467+1.383*(k%2))*i,U(.564,1.072),.161,1.131,3)
  f=Face(-415.75,Y+i*17.468)
  f(0,0,.107,6.622,2.881,.073,tread)
  f(0,i*1.442,.078,6.64,.106,.151,gran)
  for j in (-1,1):bench(f.off(j*1.82,i*.856,pi if i<0 else 0),.18,1.98)
  bin2(f.off(0,i*.853),.18)
  for x in (-412.933,-419.048):
   f=Face(x,Y+i*7.63,pi/2)
   for k in (-1,1):
    tube(*f.xy(k*1.087,0),.163,.091,.031,dkgran,20)
    tube(*f.xy(k*1.087,0),.189,.071,.52,iron,18)
    tube(*f.xy(k*1.087,0),.706,.074,.048,white,18)
    tube(*f.xy(k*1.087,0),.752,.065,.151,iron,18,.077)
    tube(*f.xy(k*1.087,0),.899,.082,.025,satin,18)
  f=Face(-411.74,Y+i*12.945,-pi/2)
  for j in range(5):
   u=(j-2)*1.208
   f(u,.671,1.103,.208,.464,.021,lacquer)
   f(u,.493,1.126,.176,.087,.009,white)
   f(u,.558,1.125,.156,.021,.011,cap)
   for side in [-1,1]:f(u+side*.099,.833,.404,.016,.685,.561,zinc)
 flush('西门 · 候行带和沿街路缘',.002)
city_barriers()

col('29  小西门  |  露天通道与宿舍街')
replace('旧小西门、雨棚和旧步道',lambda o:o.name.startswith('小西门 ·'))
Xg=-448.87;Yg=-165.71
Tg=Face(Xg,Yg,-pi/2)
darkBlue=shade('值班亭 · 深蓝金属',(.027,.061,.106),.303,.479,.135,.154,.00012)
blueLine=shade('值班亭 · 蓝色腰线',(.041,.167,.319),.353,.274)
amber=shade('车挡 · 黄色反光漆',(.816,.453,.009),.407,.143,.194,.039)
pineGreen=shade('站牌 · 松绿喷漆',(.024,.103,.088),.333,.315)
def curbpost(f,u,v,z,sz=1):
 for a,r,b,m in ((0,.127,.064,iron),(.059,.098,.107,lacquer),(.154,.081,.567,lacquer),(.431,.082,.086,amber),(.595,.082,.087,amber),(.719,.086,.032,iron),(.75,.069,.021,zinc)):
  tube(*f.xy(u,v),z+a*sz,r*sz,b*sz,m,20)
def lamp(f,z=.19,H=4.029):
 # Dark flared pedestrian lamp, warm diffuser and thin rim
 for dz,rr,dh,mt,r2 in ((0,.202,.046,iron,.202),(.046,.135,.17,lacquer,.123),(.216,.121,.256,lacquer,.099),(.472,.1,.049,zinc,.098),(.521,.073,H-.575,lacquer,.054),(H-.054,.097,.052,lacquer,.097),(H-.005,.129,.079,lacquer,.156),(H+.072,.156,.301,white,.311),(H+.372,.343,.04,iron,.343),(H+.41,.337,.109,lacquer,.063),(H+.51,.062,.057,lacquer,.035)):
  tube(f.x,f.y,z+dz,rr,dh,mt,28,r2)
 for j in range(4):
  co,si=cos(pi*j/2),sin(pi*j/2)
  f.pipe((co*.148,si*.148,z+H+.032),(co*.31,si*.31,z+H+.399),.0112,iron)
def booth(f,z=.171):
 # Compact separate pavilion, door in its south flank. No spanning roof.
 w,d=3.379,3.016
 f(0,0,z-.089,w+.403,d+.348,.139,gran)
 f(0,0,z+.047,w+.171,d+.134,.095,dkgran)
 f(0,0,z+.122,w+.065,d+.062,.047,ashlar)
 for i in range(4):
  L,R0=(w,d)if i%2==0 else (d,w)
  a=f.off(0,0,i*pi/2).off(0,-R0/2)
  door=i==1
  st=.974 if door else 0
  j=R0
  a(-st/2,.028,z+.158,L-st,.076,.864,pvc)
  for h,dx,mt in ((.196,.159,darkBlue),(.361,.053,satin),(.621,.064,blueLine),(.695,.192,darkBlue),(.9,.043,satin)):
   a(-st/2,-.019,z+h,L-st,.046,dx,mt)
  for t in range(1,3):
   a(-st/2+(L-st)*(t/3-.5),-.04,z+.205,.007,.004,.79,iron)
  a(-st/2,-.037,z+.993,L-st,.18,.039,zinc)
  glazed(a,-st/2,0,z+1.029,L-st,1.192,clear,darkBlue,.947,.248)
  if door:
   u=L/2-st/2
   a(u,0,z+.147,st-.012,.07,.903,darkBlue)
   a(u,-.041,z+.214,st-.193,.015,.737,blueLine)
   a(u,-.073,z+.972,.834,.103,.044,satin)
   a(u-st*.321,-.117,z+.853,.029,.034,.465,satin)
   glazed(a,u,0,z+1.031,st,1.19,skyGlass,darkBlue,1.33,.249)
   a(u,-.228,z-.019,1.067,.479,.086,tread)
  a(0,.02,z+2.216,L,.082,.399,darkBlue)
  a(0,-.036,z+2.264,L,.024,.035,blueLine)
  a(0,-.043,z+2.562,L,.033,.025,satin)
  a(L/2,0,z+.148,.133,.13,2.512,darkBlue)
  a(L/2,-.071,z+.163,.072,.011,2.427,zinc)
  if i==0:
   a.label('值  班  室',0,-.039,z+2.413,.194,white)
   a.label('东北大学',0,-.049,z+.792,.145,white)
  if i==2:notice(a,.013,-.089,z+.241,1.846,.751,4,'校 园 公 告')
 f(0,0,z+2.599,w+.433,d+.436,.105,satin)
 f(0,0,z+2.689,w+.388,d+.388,.179,darkBlue)
 f(0,0,z+2.854,w+.246,d+.246,.035,zinc)
 slab_edges(f,0,0,z+2.854,w+.373,d+.367,satin,.067)
 for k in [-1,1]:lightpanel(f,k*.791,0,z+2.509,.62,.22)
 f(0,-1.084,z+.977,2.917,.728,.069,soft)
 f(-.914,-1.041,z+.184,.697,.615,.786,pvc)
 f(.902,-1.041,z+.182,.436,.618,.795,pvc)
 f(.16,-.952,z+1.048,.319,.209,.029,iron)
 f(.16,-1.013,z+1.069,.063,.079,.245,iron)
 f(.16,-1.097,z+1.167,.572,.053,.337,iron)
 f(.16,-1.063,z+1.194,.535,.021,.296,glassblack)
 f(.16,-.811,z+1.051,.437,.17,.027,iron)
 f(.125,-.313,z+.598,.481,.457,.087,black)
 f(.125,-.104,z+.651,.481,.084,.491,iron)
 tube(*f.xy(.125,-.313),z+.181,.043,.432,zinc)
 for j in range(5):
  a=tau*j/5
  f.pipe((.125,-.313,z+.28),(.125+cos(a)*.301,-.313+sin(a)*.301,z+.195),.024,zinc)
 pot(f,.975,-1.08,z+1.046,.358)

def small_fence(f,u1,u2):
 n=max(1,round((u2-u1)/2.848));du=(u2-u1)/n
 wall(f,u1,u2,-.189,.361,dkgran,.36,-.18)
 wall(f,u1,u2,.167,.084,gran,.398,-.199)
 for j in range(n):
  a=u1+du*j
  for i in (0,1)if j==n-1 else (0,):
   u=a+i*du
   f(u,0,.229,.098,.109,1.649,lacquer)
   f(u,0,1.874,.136,.166,.069,iron)
  for z in (.338,1.443,1.657):f(a+.5*du,0,z,du,.054,.044,lacquer)
  for t in range(17):
   u=a+(t+.5)*du/17
   f(u,0,.265,.022,.026,1.526,lacquer)
   f(u,0,1.79,.033,.034,.038,lacquer)
def ramp(f,u,a,b,w,h0,h1,m):
 vs=[f.at(u+du,v,z)for dh in (-.114,0)for du,v,z in ((-w/2,a,h0+dh),(w/2,a,h0+dh),(w/2,b,h1+dh),(-w/2,b,h1+dh))]
 B.add(vs,cube,m)
def street_kerb():
 # Drop just the segment at the crossing, leave the campus road and its painted markings unchanged.
 o=bpy.data.objects['校内路网 · 花岗岩路缘']
 bm=bmesh.new();bm.from_mesh(o.data)
 for y in [Yg-4.373,Yg-3.133,Yg+3.133,Yg+4.373]:
  fs=[f for f in bm.faces if all(-444.07<v.co.x<-441.153 for v in f.verts) and min(v.co.y for v in f.verts)<y<max(v.co.y for v in f.verts)]
  es={e for f in fs for e in f.edges};vs={v for e in es for v in e.verts}
  bmesh.ops.bisect_plane(bm,geom=fs+list(es)+list(vs),plane_co=(-442.51,y,0),plane_no=(0,1,0),dist=.00003)
 changed=0
 for v in bm.verts:
  if -442.98<v.co.x<-442.08 and abs(v.co.y-Yg)<3.14 and v.co.z>.107:
   v.co.z=.107;changed+=1
 bm.normal_update();bm.to_mesh(o.data);bm.free();o.data.update()
 report['small_gate_dropped_kerb']=changed
def small_entry():
 f=Tg
 region(-461.1,-442.603,Yg-41,Yg+40)
 street_kerb()
 f(0,-5.001,-.192,82.71,7.462,.209,lawn)
 # Sidewalk tie-in, central level granite zone, then a 1:36 drop to the crossing.
 f(0,-.303,-.054,8.184,5.55,.227,tread)
 ramp(f,0,-8.772,-3.071,8.182,.069,.173,tread)
 ramp(f,0,2.466,6.289,8.182,.173,.108,tread)
 for u in (-3.863,3.863):
  f(u,-.313,.171,.154,5.546,.008,dkgran)
  ramp(f,u,-8.771,-3.071,.151,.071,.178,dkgran)
  ramp(f,u,2.466,6.275,.151,.178,.111,dkgran)
 # An accessible open passage and three pedestrian lanes. Model inferred, not as-built.
 for u in [-3.1,-1.898,-.705,.501]:
  f(u,0,.174,.252,1.482,.109,iron)
  f(u,0,.274,.198,1.421,.748,satin)
  f(u,0,1.018,.231,1.46,.076,zinc)
  for t in (-1,1):
   f(u,t*.465,1.089,.185,.472,.018,glassblack)
   f(u,t*.516,1.108,.089,.078,.004,pvc)
   f(u,t*.692,1.109,.136,.02,.004,blueLine)
   f(u,t*.714,.437,.064,.015,.439,black)
   f(u,t*.727,.768,.038,.017,.082,blueLine)
  if u<.5:
   f(u+.355,0,.332,.482,.034,.629,skyGlass)
   f(u+.35,-.019,.888,.467,.023,.021,darkBlue)
   f(u+.35,-.019,.438,.467,.023,.021,darkBlue)
   for z in (.406,.83):f(u+.17,0,z,.125,.056,.07,zinc)
 for k in [-1,1]:
  u=k*3.741
  a=f.off(u,0)
  a(0,0,.053,.851,.842,.364,dkgran)
  a(0,0,.398,.738,.722,2.021,redCool)
  for b0 in (0,pi):physical_skin(a.off(0,0,b0),-.366,.366,.413,2.415,-.362)
  a(0,0,2.401,.765,.773,.089,gran)
  a(0,0,2.486,.842,.863,.084,cap)
  a(0,0,2.564,.779,.789,.043,dkgran)
  if k<0:
   plate_trim(a,0,-.427,1.492,.634,.424,westNameplate,steelTurn,-.354,.024,0.,.0081,False,.006)
   plate_label(a,'小西门',0,-.427,1.494,.488,.141,white,.0026,'小西门 · 入口牌（示意）')
   crest(a,0,-.381,2.027,.253)
  else:
   a(0,-.405,1.772,.246,.121,.406,iron)
   a(0,-.475,1.81,.192,.034,.335,white)
  curbpost(f,k*3.086,-2.819,.17)
  lamp(f.off(k*5.396,-2.744),.027,3.615)
 # Paired metal gate leaves folded against the side, opening to the campus, with exposed hinge pins.
 for u,k in ((3.306,-1),(.737,1)):
  f(u,0,.171,.107,.121,1.589,iron)
  f(u,0,1.75,.14,.159,.052,zinc)
  for dz in (.328,1.409):
   tube(*f.xy(u,.083),dz,.037,.169,zinc)
  q=f.off(u,.102,pi*.5-k*.067)
  leaf(q,.634,.173,1.265,1.453,1)
 grate(f.off(0,-1.812,pi/2),0,0,.178,.183,7.676)
 small_fence(f,-42,-7.334);small_fence(f,4.105,42)
 booth(f.off(-5.832,.821))
 f(-5.876,.826,.008,4.038,3.971,.17,tread)
 for k in [-1,1]:
  for i in range(6):
   u=(8.867+i*5.6)*k
   plant(*f.xy(u,-2.591+U(-.74,.59)),U(5.926,10.15),.013,.844,pick([0,1]))
   if i:plant(*f.xy(u+.718,1.996),U(4.022,7.56),.002,.752,pick([0,1]))
   for r in range(9):plant(*f.xy(u-2.413+r*.567,U(-1.391,-.596)),U(.584,1.13),.017,1.148,3)
 bin2(f.off(4.704,1.873,pi),.017)
 flush('小西门 · 露天闸机、侧向铁门与独立值班亭',.0026)
 report['small_gate']={'center_m':[Xg,Yg],'clear_sky':True,'booth':'北侧独立值班亭，台面、值班窗和南侧门','basis':'宿舍间位置、露天通道和旁侧岗亭来自使用者回忆，具体位置、间距、色彩及通道数量为估算'}
small_entry()

run('cycles')
def roadside(f):
 # A simple canopy local to the stop on the public sidewalk, separate from the open gate.
 z=.087
 f(0,.282,-.193,10.854,3.043,z+.193,sidewalk)
 f(0,-1.202,z-.04,10.909,.143,.094,gran)
 n=3;du=2.387
 for j in range(n+1):
  x=du*(j-.5*n)
  f(x,.879,z,.173,.153,2.606,pineGreen)
  f(x,.871,z,.291,.298,.22,dkgran)
  for h in (2.231,2.377):f.pipe((x,.879,z+h),(x,-.893,z+2.638),.034,satin)
  f(x,0,z+2.625,.091,2.331,.114,pineGreen)
  if j==n:continue
  f.sheet(x+du/2,.864,z+.256,du-.154,1.974,skyGlass)
  f(x+du/2,.846,z+.863,du-.209,.031,.129,pvc)
  f(x+du/2,.835,z+.927,du-.209,.025,.029,pineGreen)
  f(x+du/2,.855,z+.231,du,.118,.077,pineGreen)
  f(x+du/2,.855,z+2.228,du,.118,.068,pineGreen)
  if j:bench(f.off(x+du/2,.476),z,2.025)
  else:
   f(x+du/2,.795,z+.446,2.189,.187,1.649,pineGreen)
   f(x+du/2,.703,z+.494,2.077,.027,1.558,white)
   f(x+du/2,.68,z+1.767,2.048,.021,.267,pineGreen)
   f.label('东北大学浑南校区西门',x+du/2,.663,z+1.907,.153,white)
   for a in range(3):
    h=z+.721+a*.354
    f(x+du/2,.677,h,1.772,.019,.018,blueLine)
    for b in range(12):
     q=x+.314+1.76*b/11
     roundel(f,q,.665,h,.051 if b==4 else .033,metalRed if b==4 else pineGreen,18,.006)
     for d in range(4):f(q,.661,h+.063+d*.033,.018,.005,.022,iron)
   f.sheet(x+du/2,.631,z+.491,2.084,1.559,clear)
 f(0,0,z+2.715,7.891,2.312,.099,pineGreen)
 f(0,0,z+2.805,7.936,2.379,.065,iron)
 f(0,-1.143,z+2.427,7.866,.14,.317,pineGreen)
 f.label('东北大学浑南校区西门',.003,-1.23,z+2.601,.199,white)
 f(0,-1.217,z+2.438,7.866,.02,.027,white)
 for k in [-1,1]:
  f(k*1.797,-.312,z+2.692,2.06,.121,.037,white)
 bin2(f.off(4.411,.451),z)
 flush('沈营大街 · 公交候车位与站名牌（推定）',.004)
def pickup(f,n=3):
 # Unbranded removable parcel modules on the inner edge of the north footway.
 f(0,0,-.03,n*1.479+.223,1.651,.199,sidewalk)
 for j in range(n):
  u=(j-(n-1)/2)*1.476
  f(u,.291,.154,1.452,.672,1.978,iron)
  f(u,.271,.181,1.449,.73,.204,zinc)
  f(u,.262,.371,1.451,.699,1.697,blueInk)
  f(u,.207,2.119,1.476,1.031,.082,darkBlue)
  f(u,-.318,2.019,1.479,.047,.159,blueLine)
  for r in range(4):
   for t in range(4):
    a=u+(t-1.5)*.361
    if t==1 and r in (1,2)and j==1:continue
    f(a,-.103,.391+r*.395,.351,.052,.384,white if j%2==0 else pvc)
    f(a+.125,-.136,.622+r*.395,.051,.033,.047,iron)
    f(a-.114,-.131,.687+r*.395,.059,.008,.032,blueInk)
  if j==1:
   f(u-.18,-.134,1.082,.281,.039,.409,glassblack)
   f(u-.18,-.156,1.166,.237,.014,.295,blueLine)
   f(u-.18,-.186,1.121,.121,.044,.039,zinc)
def curb_tree(f,z=.08,H=6.951):
 # Street tree grate in four quadrants, with lime-washed lower trunk and occasional stakes.
 f(0,0,z-.103,1.414,1.414,.106,earth)
 slab_edges(f,0,0,z-.006,1.401,1.401,gran,.061)
 for k in [-1,1]:
  for j in range(11):
   c=k*(j*.055+.053)
   d=.216 if j<4 else .012
   for sg in (-1,1):f(c,sg*(d+.606)/2,z+.012,.043,.606-d,.024,darkfoot)
 plant(*f.xy(0,0),H,z,.771,pick([0,1]))
 tube(f.x,f.y,z+.012,.126*H/7,.885,white,12,.117*H/7)
def dorm_avenue():
 # Ground-level spacing obtained from the orthogonal satellite control lines.
 region(-435,-302.43,-193.95,-156.56)
 region(-290.42,-139.287,-194.76,-168.99)
 edges=getdata('roads')['axes']
 _,width,points=next(r for r in edges if r[0]=='宿舍东西支路')
 for idx,(p,q)in enumerate(zip(points,points[1:])):
  L=math.dist(p,q);f=Face(*p,atan2(q[1]-p[1],q[0]-p[0]))
  a,b=(10.43,L-11.04) if idx==0 else (8.76,L-10.458)
  for k in [-1,1]:
   strip(f,a,b,k*2.897,.1047,.087,.0045,paintY)
   strip(f,a,b,k*4.323,.055,1.811,.038,terracotta)
   strip(f,a,b,k*5.242,.057,.128,.058,gran)
   for i in range(ceil((b-a)/12.36)):
    u=a+i*12.36
    if u>b-.7:continue
    if (k>0 and abs(f.xy(u,0)[0]+365)<8)or(k<0 and any(abs(f.xy(u,0)[0]-x)<9 for x in (-364.51,-210.45))):continue
    if k<0 or idx==1:lamp(f.off(u,k*5.85),.016,U(3.816,4.211))
    if int((u-a)/12.36+.5)%3==0:
     for j in [0,1,2]:curbpost(f,u+j*1.721,k*3.598,.093,.852)
   for u in (a+1.831,b-1.831):curbpost(f,u,k*4.124,.093,1.01)
  for x in [(-418,-393,-344,-319),(-274,-252,-223,-193,-166,-149)][idx]:
   n=14 if idx==0 else 10
   u=(x-f.x)/f.c
   p=f.off(u,6.719)
   # 2.6 m parking bays behind the red walk, avoiding the arcade.
   p(0,0,-.004,n*.89+.247,2.681,.109,sidewalk)
   rack(p,n,.105,.871);rowbikes(p,n,.106,.871,.907)
   for k in [-1,1]:
    offset=(n*.871+.849)*k*.5
    p(offset,0,-.012,.119,2.741,.185,gran)
    if idx==0 or x<-225:curb_tree(p.off(offset+k*1.207,0),.061,U(4.21,6.177))
  for ux in np.arange(a+2.18,b-1.041,6.667):
   x=f.xy(ux,0)[0]
   if any(abs(x-u)<9.13 for u in (-364.51,-210.45)):continue
   q=f.off(ux,-7.12)
   curb_tree(q,.056,U(6.571,10.39))
   for j in range(10):plant(*q.xy((j-4.5)*.618,-1.17+U(-.091,.091)),U(.591,.92),.012,1.062,3)
   if int(ux)%3==0:bench(q.off(1.681,-.465,pi),.007,1.923)
  for x in np.arange(a+5,b-3,8.63):
   if any(abs(f.xy(x,0)[0]-u)<9.89 for u in (-364.51,-210.45)):continue
   for j in range(2):
    q=f.off(x+U(-1.421,1.427),(-14.217 if idx==0 else -12.027)-j*4.492)
    plant(*q.xy(0,0),U(5.62,9.63),.0,.816,pick([0,1,2]))
    for k in [-1,1]:plant(*q.xy(k*1.368,.513),U(.748,1.63),.0,1.143,3)
 for x,yn,ys in ((-365.22,-161.269,-156.324),(-364.51,-195.334,-171.37),(-210.45,-196.356,-175.08)):
  y=(yn+ys)/2
  box(x,y,.043,8.354,ys-yn+.171,.081,sidewalk)
  for k in (-1,1):
   box(x+k*4.118,y,.104,.133,ys-yn,.068,gran)
   if ys-yn>7:
    for j in range(3):
     sy=yn+(j+.5)*(ys-yn)/3
     q=Face(x+k*6.363,sy)
     bed(q,0,0,3.945,(ys-yn)/3-.032,.152,lawn,.337)
     plant(x+k*6.513,sy,U(3.38,6.76),.15,.791,0)
     for p in range(5):plant(x+k*4.972,sy+(p-2)*1.25,U(.516,.934),.145,1.164,3)
    for sy in (ys-2.312,yn+1.64):lamp(Face(x+k*3.753,sy),.124,3.636)
    bench(Face(x+k*3.583,y,k*pi/2),.124,2.277)
   for i in range(2):curbpost(Face(x,ys-1.021),k*(3.382-1.397*i),0,.124,.877)
 flush('宿舍街 · 车位、步道、树池与黑黄车挡',.0017)
roadside(Face(-458.767,-178.864,-pi*.5-.0054))
pickup(Face(-446.996,-148.101,pi*.5))
dorm_avenue()
