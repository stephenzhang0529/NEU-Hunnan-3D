"""Six buildings with offsets measured in the local grid, not a duplicated apartment asset."""
replace('学生公寓',lambda o:o.type=='MESH' and o.name.startswith('学生公寓 '))
# The v6 footprint had its own paths, in addition to the precisely aligned road layer.
old_walks=next(o for o in s.objects if o.name.startswith("场地 · 六院步道"))
def old_dorm_paths(x,y,z,w,d,h):
 return not (-291<y<-66 and -419<x<-185 or -389<y<-67 and 205<x<326)
report['replaced']['旧穿楼步道']=filter_parts(old_walks,old_dorm_paths)
win_cache={}
def casement(f,style,variant):
 # Canonical 2.0 × 2.08 m opening. Width and height can be scaled with the bay.
 w,h=2.,2.08
 fg=pewter if style==1 else iron
 f(0,.368,-.032,w+.026,.051,h+.067,behind[variant%5])
 f(0,.231,-.025,w+.02,.427,.043,dkgran)
 f(0,.195,h-.008,w+.023,.397,.044,dkgran)
 for side in [-1,1]:
  f(.997*side,.235,-.016,.034,.338,h+.038,dkgran)
  f(.959*side,.152,.005,.083,.103,h-.013,fg)
  f(.911*side,.145,.036,.018,.058,h-.074,black)
  f(.887*side,.17,.058,.022,.03,h-.146,pvc if style==1 else zinc)
 for k in (.006,h-.079,h-.536):
  f(0,.156,k,1.92,.108,.079,fg)
  f(0,.129,k-.011,1.90,.038,.017,black)
  f(0,.100,k+.012,1.914,.012,.017,pewter)
 f(0,.139,.038,.081,.126,h-.082,fg)
 for side in [-1,1]:
  f(side*.061,.148,.08,.029,.055,h-.16,black)
  f(side*.09,.161,.075,.023,.04,1.484,pvc if style==1 else zinc)
  f(side*.145,.079,.755,.039,.068,.124,fg)
  f(side*.145,.052,.754,.021,.035,.175,pvc if style==1 else zinc)
  f(side*.15,.204,.09,.024,.031,.31,pvc)
  if variant in (2,4,5,8) and side==1:
   # Lower leaf tilted in section, with a visible weather strip.
   f.sheet(.48,.158,1.552,.848,.483,skyGlass)
   p=[(.072,.166,.073),(.899,.166,.073),(.899,.316,1.535),(.072,.316,1.535)]
   B.add([f.at(*q)for q in p],[(0,1,2,3)],skyGlass)
   for i in range(4):f.pipe(p[i],p[(i+1)%4],.022,fg,6)
  else:f.sheet(side*.486,.156,.047,.895,1.989,skyGlass)
 # Slightly open, irregular pleated curtains, hidden where a room is unoccupied.
 if variant in (1,3,4,6,8,9,10,11):
  for sign0 in [-1,1]:
   wd=(.33,.56,.89,.19,.68,.42)[(variant+sign0*2)%6]
   strips=ceil(wd/.081);mt=curtain[(variant*11+(sign0==1))%len(curtain)]
   pts=[(sign0*(.943-wd*i/strips),.327-.018*cos(pi*i)) for i in range(strips+1)]
   B.add([f.at(a,b,z) for (z,g)in ((.071,1.),(2.061,1.))for a,b in pts],[(i,i+1,i+strips+2,i+strips+1)for i in range(strips)],mt)
 f(0,.034,-.069,2.142,.363,.075,gran if style else zinc)
 f(0,-.131,-.096,2.129,.029,.033,dkgran)
 for sign0 in [-1,1]:f(sign0*.634,-.044,-.108,.048,.178,.064,pewter)
def window(f,u,v,z,w,h,style=0):
 x,y=f.xy(u,v)
 foyer=abs(x+149.25)<.65 and abs(y+231.32)<6.6 and z<3.4
 room=abs(y+266.31)<.65 and abs(x+178.27)<3 and 5.1<z<6
 if (foyer or room)and 'rooms'in modules:
  # Occupied sample rooms have real interior views, without dark backing.
  g=f.off(u,v)
  g(0,.148,z-.062,w+.184,.564,.067,gran)
  g(0,.465,z-.036,w+.201,.263,.041,cap)
  for t in (-1,1):
   g(t*w*.486,.212,z,.078,.128,h,pewter)
   g(t*w*.48,.277,z,.062,.041,h,pvc)
   g(t*w*.412,.286,z+.749,.026,.07,.156,pewter)
  for k in (0,h-.07,h-.507):
   g(0,.216,z+k,w,.116,.071,iron)
   g(0,.285,z+k,w,.026,.061,pvc)
  g(0,.224,z,.084,.122,h,pewter)
  g(0,.293,z,.075,.041,h,pvc)
  g.sheet(0,.217,z+.036,w-.062,h-.098,clear)
  report['dorm_window_count']+=1
  return
 variant=R.randrange(12);key=(style,variant)
 if key not in win_cache:win_cache[key]=prefab('宿舍窗 · '+str(key),casement,*key)
 place('内开窗 · 密封条与滴水',win_cache[key],f.off(u,v),z,(w/2,1,h/2.08))
 report['dorm_window_count']+=1
def jamb(f,l,r,v,z,h,m):
 if r-l>.004:wall(f,l,r,z,h,m,.461,v)
def stack(f,l,r,v,rise,style=0,treatment='outer',stair=False,no_ground=False):
 w=r-l;u=(l+r)/2;inside=treatment=='court'
 first=4.13 if rise<24.67 else 4.26
 top=Z+rise
 height=(rise-.941-first)/5
 body=ashlar if style==1 else clay if inside else red
 for j in range(6):
  z=Z+(first+(j-1)*height if j else 0)
  rH=height if j else first
  if not j and no_ground:continue
  mt=body if j else ashlar
  b=.899 if j else .929
  ht=min(rH-.62-b,(2.014 if j else 2.39)) if style!=1 or not j else min(2.31,rH-b-.309)
  if stair and j:ht=2.455;b=.633
  width=min(w-.75,(1.899 if j else 1.654)) if not style else min(w-.691,1.999)
  if stair:width=min(w-.616,1.466)
  if width<.68:
   jamb(f,l,r,v,z,rH,mt);continue
  a=u-width/2;c=u+width/2
  jamb(f,l,a,v,z,rH,mt);jamb(f,c,r,v,z,rH,mt)
  jamb(f,a,c,v,z,b,mt);jamb(f,a,c,v,z+b+ht,rH-b-ht,mt)
  window(f,u,v,z+b,width,ht,style)
  if style==1 and j:
   for g in (-1,0,1):f(u+g*width*.488,v-.064,z-.054,.124,.173,rH+.023,limestone)
   if j<5:f(u,v-.062,z+rH-.193,width+.202,.167,.237,limestone)
  elif not inside:
   f(u,v-.011,z+b+ht+.019,width+.13,.066,.083,dkgran if j==0 else redCool)
   f(u,v+.003,z+b-.147,width+.046,.084,.096,cap if j==0 else redLight)
  if not j:
   f(u,v-.012,z+.032,w,.074,.406,dkgran)
   f(u,v-.052,z+.419,w,.029,.016,gran)
  if j and not inside and j<5:
   f(u,v-.011,z+rH-.074,w,.057,.039,redCool if not style else gran)
 if style and not inside:
  # Roof-line cap above the light, paired pier.
  f(u,v-.048,top-1.117,min(w,2.75),.149,.623,cap)
  f(u,v-.073,top-.519,min(w,2.83),.27,.16,limestone)
def cornice(f,l,r,v,rise,tone=red,foot=True,head=True):
 mid=(l+r)/2;w=r-l;top=Z+rise
 if foot:
  f(mid,v+.223,-.055,w,.535,.313,dkgran)
  f(mid,v+.041,Z+(4.13 if rise<24.67 else 4.26)-.267,w,.365,.268,limestone)
  f(mid,v-.062,Z+(4.13 if rise<24.67 else 4.26)-.062,w,.384,.092,cap)
 if head:
  f(mid,v+.27,top-.942,w,.592,.493,tone)
  f(mid,v+.095,top-.482,w,.38,.312,limestone)
  f(mid,v+.119,top-.199,w,.394,.091,gran)
  f(mid,v+.139,top-.116,w,.508,.116,cap)
  f(mid,v-.09,top-.098,w,.084,.036,zinc)
run('west_wings')
def dentils(f,l,r,rise):
 # Vertical folded brick window reveals and white cut stone caps. Set below the roof plane.
 base=Z+4.094;top=Z+rise-.347
 for t in (-1,1):
  u=(l+r)*.5+t*1.146
  f(u,-.074,base,.19,1.25,top-base,redCool)
  f(u,-.643,base,.234,.148,top-base,red)
  f(u,-.22,base-.103,.242,1.1,.149,cap)
  f(u,-.189,top-.019,.249,1.106,.181,limestone)
  f(u,-.224,top+.156,.275,1.098,.086,cap)
def facade(f,L,rise,side='outer',group=4,profile=False):
 # Both the ground and roof plans have a shallow saw-tooth in plan.
 count=max(1,round(L/3.54))
 pitch=L/count;inner=side=='court'
 prev=0
 for k in range(count):
  l=-L*.5+pitch*k;r=l+pitch
  key=(k+1)%group
  light=(key==2 and k<count-1 and not inner)
  front=0 if inner else (.457 if key in (0,3)and k not in (0,count-1) else 0)
  if profile and k in (0,count-1):
   pale_pier(f.off((l+r)/2),r-l,rise);prev=0
   continue
  stack(f,l,r,front,rise,int(light),side)
  cornice(f,l,r,front,rise,clay if inner else red)
  if abs(front-prev)>.03:
   f(l,(front+prev)*.5+.199,Z,.158,abs(front-prev)+.348,4.192,ashlar)
   f(l,(front+prev)*.5+.199,Z+4.177,.158,abs(front-prev)+.348,rise-4.648,red)
   f(l,(front+prev)*.5+.161,Z+rise-.467,.184,abs(front-prev)+.51,.434,cap)
  if profile and not light:dentils(f,l,r,rise)
  if light and k%8==1:hopper(f,l+.1,front-.191,.47,rise-.713,metalRed)
  prev=front
 report['facades'].append([round(q,3)for q in (f.x,f.y,f.a,L,rise)]+[count,side])
def blind(f,L,rise,pier=False):
 f(0,.258,-.035,L,.517,Z+.035,dkgran)
 f(0,.26,Z,L,.526,4.14,ashlar)
 f(0,.26,Z+4.14,L,.526,rise-4.709,red)
 cornice(f,-L/2,L/2,0,rise)
 if pier:
  f(0,-.01,Z+4.175,L*.728,.228,rise-4.735,redCool)
  f(0,-.035,Z+rise-.579,L*.771,.366,.417,limestone)
def entry_lobby(f,num,W,rise,sample=False,two=False):
 # Doors in the east and west courtyard walls, plus secondary entrances flanking the north passage.
 H=4.13 if rise<24.67 else 4.26
 w=4.32 if W>6 else W-1.04
 for sig in [-1,1]:
  f(sig*(w+W)*.25,.27,Z,(W-w)*.5,.54,H,ashlar)
  f(sig*(w*.5+.065),.318,Z,.131,.657,3.38,dkgran)
 f(0,.31,Z+3.34,W,.646,H-3.33,ashlar)
 f(0,.008,Z+3.108,w+.828,.824,.205,dkgran)
 f(0,.007,Z+3.298,w+.911,.88,.047,cap)
 entry(f,0,.367,Z+.005,w,3.09)
 if not sample:
  f(0,2.962,Z,W,.217,H-.086,clay)
  f(0,1.672,Z-.006,W,3.167,.015,ceramic)
  for sig in (-1,1):
   f(sig*(W*.5-.034),1.662,Z,.098,3.05,H,warmW)
  f(0,1.67,Z+3.732,W,3.174,.177,warmW)
  lightpanel(f,0,1.872,Z+3.704,1.2,.4)
  f(0,2.723,Z+.688,W*.641,.198,1.762,dkgran)
  glazed(f,0,2.61,Z+.735,W*.612,1.719,smoke,pewter,1.004,.32)
  f(0,2.505,Z+.648,W*.662,.578,.099,cap)
 f(0,-.837,Z+3.31,W+.411,2.415,.222,gran)
 f(0,-.864,Z+3.527,W+.462,2.42,.067,zinc)
 for sign0 in [-1,1]:
  f(sign0*W*.408,-.822,Z+3.215,.133,1.982,.113,dkgran)
  f(sign0*W*.321,-1.11,Z+3.281,.245,.197,.045,fixture)
 f(0,-1.936,Z+3.326,W+.44,.247,.149,metalRed)
 f(0,-1.101,.124,W+.247,2.959,.121,gran)
 for j in range(2):f(0,-2.679-j*.308,.133,W+.224,.306,.074-.028*j,tread)
 if not two:
  platepos=-w/2-.49
  flush('宿舍 · 门廊雨棚与台阶')
  plate_trim(f,platepos,-.096,Z+1.899,.715,.697,redSheet,redSheet,.018,.031,.0,.0091,False,.014)
  plate_label(f,str(num),platepos,-.096,Z+1.981,.218 if num!=1 else .14,.323,white,.007,'宿舍 · 楼号')
  plate_label(f,'学生公寓',platepos,-.096,Z+1.692,.479,.104,cap,.003,'宿舍 · 院内标识')
  flush('宿舍 · 红棕色氧化铝号牌与角钉')
 n=max(1,round(W/3.25))
 for j in range(n): stack(f,-W/2+W*j/n,-W/2+W*(j+1)/n,0,rise,0,'court',True,True)
 cornice(f,-W/2,W/2,0,rise,clay,False)
def north_gallery(f,num,g,t,H):
 # Over the open ground-level passage is the deep, screened recess in the photograph.
 first=4.13 if H<24.67 else 4.26
 v=t*.438
 z=Z+first;top=Z+H
 f(0,(v+t)*.5,z-.397,g+.019,t-v,.417,limestone)
 for j in range(3):
  f(0,v+.237+(t-v-.474)*j/2,z-.547,g,.25,.2,cap)
  lightpanel(f,0,v+1.26+(t-v-2.52)*j/2,z-.421,.758,.289)
 for sig in [-1,1]:
  xx=sig*(g/2-1.14)
  f(xx,v+.267,Z,.342,.493,first-.383,limestone)
  f(xx,t-.29,Z,.342,.519,first-.383,limestone)
  f(sig*(g/2-1.106),(v+t)*.5,z-.754,.349,t-v,.346,ashlar)
  f(sig*(g/2-1.131),v+.271,Z-.069,.551,.619,.546,dkgran)
  f(sig*(g/2-1.131),t-.285,Z-.069,.551,.619,.546,dkgran)
 f(0,t*.5,.078,g+.341,t+.18,.104,tread)
 f(0,t*.5,.18,3.104,t+.185,.013,sidewalk)
 f(0,v-.047,z+.022,g+.046,.388,.478,dkgran)
 for i in range(5):
  pitch=(H-first-.941)/5
  h=z+i*pitch
  f(0,(v+t)*.5,h,g,t-v,.194,cement)
  f(0,(v+t)*.5,h+.199,g,.26,pitch-.196,behind[1])
  f(0,v+.15,h,g,.287,.639,redCool)
  f(0,v+.14,h+pitch-.294,g,.286,.294,red)
  glazed(f,0,v+.311,h+.621,g-.438,pitch-.85,smoke,pewter,1.09,.659)
  f(0,t-.225,h,g,.382,.88,clay)
  glazed(f,0,t-.298,h+.838,g-.345,pitch-.813,skyGlass,iron,1.23,.566)
  f(0,t-.105,h+.821,g,.344,.081,gran)
  for sign0 in (-1,1):
   f(sign0*(g*.5-.04),(v+t)*.5,h,.086,t-v,pitch,red)
 for sig in [-1,1]:
  f(sig*(g*.5-.812),v+.125,z,1.668,.675,H-first-.413,red)
  f(sig*(g*.5-1.612),v+.11,z,.267,.871,H-first-1.27,redCool)
 f(0,v+.011,top-2.721,g,.498,2.319,red)
 n=10
 for j in range(n+1):
  x=(j/n-.5)*(g-3.536)
  f(x,v-.338,z+.37,.147,.714,H-first-2.592,red)
  f(x,v-.686,z+.37,.072,.044,H-first-2.592,metalRed)
  f(x,v-.286,top-2.544,.198,.732,.155,zinc)
 f(0,v+.139,z+.14,g-.438,.594,.345,gran)
 f(0,v-.003,top-2.35,g-.371,.737,.496,red)
 # Slab across the attic, copings and roof seams are distinct from the opening below.
 cornice(f,-g/2,g/2,v,H,red,False)
 cornice(f.off(0,t,pi),-g/2,g/2,0,H,clay,False)
 f(0,(t+v)*.5,top-1.145,g,t-v,.44,roofSkin)
 f(0,(t+v)*.5,top-.711,g,t-v-1.09,.023,darkRoof)
 for j in range(8):f((j-3.5)*g/8,(t+v)*.5,top-.688,.041,t-v-.893,.049,zinc)
 f(0,v+.42,top-.672,g-.169,.424,.59,cement)
def roofstrip(f,L,T,rise,sd,wide=True,tank=None):
 # Recessed membrane, parallel dark strip and segmented pale roof. No generic HVAC array.
 H=Z+rise;z=H-.651
 f(0,T/2,H-1.213,L-.009,T-.006,.556,cement)
 f(0,T/2,z-.013,L-.039,T-.037,.017,roofSkin)
 lo=.412;dw=T*(.393 if wide else .206)
 if sd:lo=T-dw-.492
 f(0,lo+dw/2,z+.008,L-.916,dw,.041,darkRoof)
 for v in (lo,lo+dw):f(0,v,z+.047,L-.954,.075,.072,zinc)
 step=3.46;cnt=max(2,round((L-1.2)/step));step=(L-1.2)/cnt
 for j in range(cnt+1):
  u=(j-cnt*.5)*step
  f(u,lo+dw*.5,z+.048,.059,dw,.044,zinc)
  if j%2==0 and j<cnt:
   t=T-.739 if not sd else .74
   f(u+.31,t,z+.003,.748,.502,.619,limestone)
   f(u+.31,t,z+.609,.827,.579,.074,zinc)
   f(u+.31,t,z+.679,.786,.515,.029,cap)
  if j in (1,cnt//2+1,cnt-2):
   t=T*.64 if not sd else T*.336
   f(u,t,z+.004,.954,.927,.15,cement)
   tube(*f.xy(u,t),z+.154,.174,.417,zinc,14)
   tube(*f.xy(u,t),z+.536,.232,.132,iron,16,.347)
   tube(*f.xy(u,t),z+.658,.35,.055,zinc,16,.188)
 for k in (-1,1):
  f(k*(L/2-.096),T/2,z-.08,.19,T-.781,.627,limestone)
  f(k*(L/2-.128),T/2,H-.116,.279,T-.62,.109,cap)
  f(k*(L/2-.41),T/2,z+.013,.076,T-.868,.049,zinc)
 f(0,T*.521,z+.018,L-.841,.123,.055,dkgran)
 if tank:
  u,v,w,d,t=tank
  f(u,v,z+.005,w+.42,d+.411,.131,gran)
  f(u,v,z+.127,w,d,t-z-.389,limestone)
  f(u,v,t-.275,w+.184,d+.194,.233,gran)
  f(u,v,t-.043,w+.046,d+.038,.043,roofSkin)
  louver(f,u,v-d*.5-.038,t-1.604,w*.496,.947,zinc,11)
  f(u+w*.293,v-d*.5-.019,z+.165,.871,.069,min(1.814,t-z-.523),pewter)
  f(u,v,t-.049,w-.27,d-.23,.028,dkgran)
  for k in (-1,1):f(u+k*(w/2-.11),v,t-.134,.16,d,.134,zinc)
def podium6(cx,cy,A,S):
 # Ground-only west projection and two inner entrance vestibules in the 2022 plan.
 y=cy;xx=cx-A;H=Z+6.30
 f=Face(xx-11.96,y,-pi/2)
 p=[(-10.17,0),(10.17,0),(10.17,3.77),(17.86,3.77),(17.86,11.99),(-17.86,11.99),(-17.86,3.77),(-10.17,3.77)]
 f.plate(p,-.03,Z+.03,dkgran);f.plate(p,Z,5.92,red);f.plate(p,H-.391,.292,limestone);f.plate(p,H-.1,.1,roofSkin)
 for u,v,w in [(0,0,20.34),(-14.015,3.77,7.69),(14.015,3.77,7.69)]:
  f(u,v-.026,Z,w,.135,.477,dkgran)
  f(u,v-.023,5.62,w,.24,.363,cap)
  f(u,v+.041,H-.143,w,.221,.111,zinc)
  for i in [-1,1]:
   f(u+i*(w/2-.41),v-.146,Z,.77,.377,5.774,ashlar)
  if not u:
   for k in [-1,1]:
    glazed(f,6.23*k,v-.105,.931,5.426,3.61,smoke,iron,1.078)
   f(0,-.162,Z,6.047,.369,4.861,dkgran)
   entry(f,0,-.412,Z+.059,4.984,3.723)
   f(0,-.69,4.07,6.381,2.38,.261,zinc)
   for j in (-1,1):f(j*2.831,-1.674,Z,.178,.178,3.841,iron)
   f(0,-1.129,.066,6.991,2.599,.238,tread)
   for j in range(2):f(0,-2.617-j*.34,.058,7.248+j*.25,.357,.159-.06*j,gran)
  else:louver(f,u,v-.081,1.18,w-2.16,3.26,zinc)
 for v in (4.71,8.43):f(0,v,H-.007,35.33,.106,.013,dkgran)
 for sign0 in [-1,1]:
  f(17.81*sign0,7.96,H-.144,.13,8.18,.133,zinc)
  g=Face(cx+sign0*(A-S-3.87),cy,-sign0*pi/2)
  g(0,2.078,.17,11.76,4.156,5.716,red)
  g(0,2.009,H-.735,12.177,4.382,.628,ashlar)
  g(0,1.964,H-.117,12.216,4.462,.117,roofSkin)
  g(0,-.122,Z,9.472,.236,4.78,dkgran)
  entry(g,0,-.305,Z,5.317,3.677)
  for k in [-1,1]:g(k*3.749,-.26,Z,1.622,.132,3.63,behind[4])
  g(0,-.707,Z+3.67,8.64,1.855,.206,cap)
  g(0,-.89,.083,9.18,2.49,.159,tread)
 flush('六号楼 · 低层西附楼与院内门廊')
def dorm_build(n,cx,cy,width,depth,S,T,gs,gn,rise,hi):
 A=width*.5;D0=depth*.5
 kx=4.62 if n!=6 else 4.98;ky=6.37 if n<6 else 6.49
 z=Z+rise;w=A-S;d=D0-T
 col('25.%02d  学生公寓  |  %d 号楼 · %s'%(n,n,'西区'if n<4 else '东区'))
 region(cx-A-(13.82 if n==6 else 3.13),cx+A+3.36,cy-D0-2.947,cy+D0+4.991)
 nm='学生公寓 %02d'%n
 report['dorms'].append({'id':n,'center':[cx,cy],'outer':[width,depth],'heights_above_entrance':[rise,hi],'west_or_east':'west'if n<=3 else'east','u_ground_gaps':[gn,gs]})
 for side in [-1,1]:
  hgap=(gn if side==1 else gs)*.5
  L=A-kx-hgap
  for wing in [-1,1]:
   x=cx+wing*(A-kx+hgap)*.5;y=cy+side*D0
   outer=Face(x,y,pi if side>0 else 0)
   # Room wings, outward-facing window rhythm and their courtyard returns.
   outer(0,T/2,-.126,L,T,.375,cement)
   for j in range(1,6):outer(0,T/2,Z+(4.13 if n!=6 else 4.26)+(j-1)*((rise-(4.13 if n!=6 else 4.26)-.941)/5)-.19,L-.571,T-1.031,.192,cement)
   facade(outer,L,rise,profile=n<=3 and side<0)
   L2=w-hgap
   inner=Face(cx+wing*(w+hgap)*.5,cy+side*d,0 if side>0 else pi)
   facade(inner,L2,rise,'court')
   a=Face(cx+wing*(A-kx),cy+side*(D0-ky*.5),wing*pi/2)
   b=Face(cx+wing*(A-kx*.5),cy+side*(D0-ky),pi if side>0 else 0)
   if n<=3 and side<0:
    west_step(a,b,ky,kx,rise)
   else:
    blind(a,ky,rise);blind(b,kx,rise)
   # The section at the outer corner steps in at both axes.
   outer((-1 if side>0 else 1)*wing*(L+kx)*.5,(T+ky)*.5,-.146,kx,T-ky,.397,dkgran)
   outer((-1 if side>0 else 1)*wing*(L+kx)*.5,(T+ky)*.5,z-1.255,kx,T-ky,.587,roofSkin)
   ga=Face(cx+wing*hgap,cy+side*(D0-T*.5),-wing*pi*.5)
   if side>0:
    # Entry doors at ground level along the gallery. The sides are solid above them.
    for sy in [-1,1]:
     sw=(T-4.5)/2
     ga(sy*(sw+4.5)*.5,.27,.005,sw,.54,Z+4.236,ashlar)
    ga(0,.161,3.437,4.501,.437,1.054,ashlar)
    entry(ga,0,.151,Z,4.488,3.189)
    ga(0,2.857,Z,4.632,.193,3.585,redCool)
    for sg in [-1,1]:ga(sg*2.255,1.497,Z,.162,2.884,3.319,warmW)
    ga(0,1.419,Z-.004,4.55,2.904,.014,ceramic)
    lightpanel(ga,0,.879,3.506)
    ga(0,-.123,.147,4.714,1.123,.111,tread)
    ga(0,.24,Z+4.195,T,.471,rise-4.628,red)
    cornice(ga,-T/2,T/2,0,rise,red,False)
    for sg in [-1,1]:
     ga(sg*2.528,-.056,Z,.232,.223,3.501,dkgran)
   else:
    # South opening remains full-height.
    e=(T-5.99)*.5
    for sg in [-1,1]:blind(ga.off(sg*(T-e)/2,0),e,rise)
    entry_lobby(ga,n,5.99,rise,two=True)
   service=None
   if side<0 and (wing==1 or n==2):
    service=((.5*L-6.96)*wing,T-4.045,6.02,6.849,Z+hi)
   roofstrip(outer,L,T,rise,side<0,True,service)
   flush(nm+' · '+('北'if side>0 else'南')+('西翼'if wing<0 else '东翼')+'与屋面')
 for k in (-1,1):
  f=Face(cx+k*A,cy,k*pi/2)
  L=2*(D0-ky);Linside=2*d
  f(0,S/2,-.123,Linside,S,Z+.124,cement)
  for j in range(1,6):f(0,S/2,Z+(4.13 if n!=6 else 4.26)+(j-1)*((rise-(4.13 if n!=6 else 4.26)-.941)/5)-.191,Linside-.08,S-.942,.192,cement)
  if n<=3 and not (n==1 and k>0):west_endwall(f,L,rise)
  else:facade(f,L,rise,group=4,profile=n<=3)
  cf=Face(cx+k*w,cy,-k*pi/2)
  entrance=8.392 if n!=6 else 9.94
  for sign0 in [-1,1]:
   length=(Linside-entrance)*.5
   facade(cf.off(sign0*(Linside+entrance)*.25,0),length,rise,'court')
  entry_lobby(cf,n,entrance,rise,n==1 and k==1)
  roofstrip(f,Linside,S,rise,False,False)
  flush(nm+' · '+('西侧' if k<0 else'东侧')+'门厅与侧翼')
 north_gallery(Face(cx,cy+D0,pi),n,gn,T,rise)
 ob=flush(nm+' · 北侧架空通道与五层竖向格栅')
 if ob:
  ob['层数']=6;ob['女儿墙相对高度']=rise;ob['顶点相对高度']=hi
  ob['定位依据']='总平图与卫星屋脊估读，西区檐高依立面照片与东区类推。'
 if n==6:podium6(cx,cy,A,S)
 for sign0 in [-1,1]:
  box(cx+sign0*(w-1.35),cy,.054,2.72,2*d,.119,sidewalk)
  box(cx,cy+sign0*(d-1.36),.051,2*w-5.357,2.745,.12,sidewalk)
  box(cx,cy+sign0*(d+T/2),.054,(gs if sign0<0 else gn)-.283,T+.193,.12,sidewalk)
 box(cx,cy,.038,2*w-5.23,2*d-5.23,.112,lawn)
 box(cx,cy,.151,6.063,2*d+.025,.024,tread)
 box(cx,cy,.153,2*w-.556,4.913,.024,sidewalk)
 for i in range(4):
  sx=(-1,1)[i%2];sy=(-1,1)[i//2]
  hw=(w-6.06)*.5;hd=(d-5.47)*.5
  hcx=cx+sx*(hw+3.132);hcy=cy+sy*(hd+2.57)
  bed(Face(hcx,hcy),0,0,hw*2,hd*2,.191,green,1.81)
  for r in range(4):
   px=hcx+(r-1.5)*hw*.459;py=hcy+U(-.56,.56)*hd
   if n==1 and sx==-1 and sy==1 and r>1:continue
   plant(px,py,U(4.04,7.663),.186,.749,0 if r%2 else 1)
   for j in range(3):plant(px+U(-1.99,1.98),py+U(-.86,.86),U(.381,.818),.189,.891)
  for r in (-1,1):
   bench(Face(hcx+hw*.512*r,cy+sy*1.961),.176,2.34)
  if i%2==0:bin2(Face(cx+sx*(w-2.011),cy+sy*4.995,sx*pi/2),.168)
 flush(nm+' · 内院树池、长凳及门厅铺装')
for row in site['dorms']:dorm_build(*row)
