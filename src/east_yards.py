"""Service courts. Each footprint follows a readable roof in the eastern strip.
No functional attribution is inferred from roof colour. Window modules, finish and height are estimates.
"""
col('57  东侧配套  |  两院、折角群楼与东南浅色场地')
replace('东侧三处占道的旧体块及独立屋顶',lambda o:o.name.split(' · ')[0] in ('东侧配套','物管中心','服务用房'))
yardSlate=shade('配套 · 灰钢瓦',(.237,.251,.248),.538,.46,.284,.09,.00071)
yardLight=shade('配套 · 淡灰屋顶',(.438,.441,.398),.421,.34,.215,.081,.00061)
yardBlue=shade('配套 · 褪蓝彩板',(.086,.226,.411),.376,.437,.259,.222,.000413)
yardDark=shade('配套 · 暗蓝包边',(.034,.108,.219),.317,.631,.154,.122)
yardWall=shade('配套 · 水泥抹灰',(.432,.399,.353),.816,0,.357,.839,.0027)
yardDust=shade('配套 · 浅砂石',(.383,.324,.239),.922,0,.561,.337,.007)
yardBase=modular('配套 · 浅色水泥分格',(.346,.315,.271),(.139,.118,.092),4.377,4.883,.009,0,.126,False,rough=.802,relief=.0021)
yardFrame=shade('配套 · 蓝灰粉末喷涂',(.095,.141,.161),.372,.341,.167,.043)
yardGlass=pane('配套 · 浅烟色玻璃',(.732,.802,.862),.079,.071)
yardRoofs=[]
def yPitch(f,w,d,h,dz,m,e=.301):
 # Centre ridge along local X. Cut the verges and ribs to the two roof slopes.
 span=d/2+e;lip=h-e*dz/(d/2)
 for k in (-1,1):
  def at(u,v,hadd=0):return f.at(u,k*v,h+dz-v*(h+dz-lip)/span+hadd)
  def stripY(a,b,c,t,depth,delta,mt):
   vv=[at(a,c,delta),at(b,c,delta),at(b,t,delta),at(a,t,delta)]
   solid_xy(vv if k>0 else vv[::-1],depth,mt)
  L=w*.5+e
  stripY(-L,L,0,span,.069,-.061,m)
  stripY(-L-.016,L+.016,0,.164,.022,.027,yardLight if m==yardLight else m)
  n=max(3,round(2*L/.411))
  for i in range(n+1):
   x=-L+i*(2*L/n)
   stripY(x-.014,x+.014,.112,span-.006,.028,.004,m)
  for sign0 in (-1,1):
   x=(L-.034)*sign0
   stripY(x-.042,x+.042,0.,span+.022,.173,-.149,m)
  f(0,k*span,lip-.169,L*2+.063,.064,.191,m)
  f(0,k*(span+.081),lip-.197,L*2+.036,.183,.044,zinc)
  f(0,k*(span+.161),lip-.183,L*2+.036,.027,.124,zinc)
  for j in range(ceil(w/11.74)+1):
   x=(w-.683)*(j/ceil(w/11.74)-.5)
   y=k*(d*.5+.089)
   f.pipe((x,y,.277),(x,y,lip-.366),.052,zinc,16)
   f.pipe((x,y,lip-.371),(x,k*(span+.078),lip-.178),.051,zinc,16)
   f.pipe((x,y,.281),(x,y+k*.157,.148),.052,zinc,16)
   for z in np.arange(.612,lip-.375,1.664):
    f(x,y,z,.126,.125,.034,satin);f(x,y-k*.058,z,.031,.091,.029,iron)
  g=f.off(k*(w/2-.024),0,k*pi*.5)
  shape(g,[(-d/2,h-.113),(d/2,h-.113),(0,h+dz-.018)],0,.048,yardWall)
def yUnit(name,x,y,w,d,h,dz,m,a=0,plan='shed',z=.105):
 f=Face(x,y,a)
 edge=yardDark if m==yardBlue else yardFrame
 f(0,0,-.05,w+.088,d+.088,z+.281,dkgran)
 f(0,0,z,w,d,.131,cement)
 f(0,0,h-.183,w+.014,d+.014,.159,zinc)
 f(0,0,z+.091,w-.584,d-.588,h-z-.21,shadeInner)
 for k in (-1,1):
  face=f.off(0,-k*d/2,0 if k==1 else pi)
  n=max(1,round(w/(4.451 if plan=='shed' else 3.651)))
  step=w/n
  for j in range(n):
   u=(j+.5-n*.5)*step
   ww=step*.629
   door=(j==n//2 and k==1) or (j==1 and n>6 and k==-1)
   sill=z if door else min(1.537,h*.351)+.06
   top=min(h-.481,2.741 if door else sill+1.286)
   l=u-ww*.5;r=u+ww*.5
   for u1 in [u-(step+ww)*.25,u+(step+ww)*.25]:
    face(u1,.12,z,(step-ww)*.5,.24,h-z-.037,yardWall)
   face(u,.121,z,ww,.242,sill-z,yardWall)
   face(u,.121,top,ww,.242,h-top-.028,yardWall)
   face(u,0,h-.243,step,.062,.119,edge)
   if door:
    face(u,.099,z,ww,.073,top-z,edge)
    for sg in (-1,1):
     face(u+sg*(ww/2-.032),.056,z,.056,.14,top-z,zinc)
     face(u+sg*.036,.051,z,.051,.076,top-z,zinc)
     face(u+sg*.119,.008,z+.783,.026,.056,.356,satin)
    for i in range(1,6):face(u,.045,z+.368*i,ww-.106,.033,.019,iron)
    face(u,-.322,top+.136,ww+.728,1.112,.108,m)
    for sg in (-1,1):face.pipe((u+sg*.394*ww,0,top-.042),(u+sg*.381*ww,-.678,top+.155),.031,edge,8)
   elif plan=='power' and j%3:
    louver(face,u,.059,sill-.001,ww,top-sill,edge)
   else:
    glazed(face,u,.113,sill,ww,top-sill,yardGlass,pvc,.844,.386)
    face(u,.012,sill-.071,ww+.164,.257,.071,gran)
   if m==yardBlue:
    for t in (-1,1):face(u+t*(step-.042)*.5,-.019,z,.027,.051,h-z-.059,pvc)
  face=f.off(w*.5*k,0,k*pi*.5)
  face(0,.121,z,d,.241,h-z-.025,yardWall)
  if d>4.2:
   for j in [-1,1]:louver(face,j*d*.214,-.033,h-1.143,min(1.261,d*.261),.643,edge,9)
  for sg in (-1,1):face(sg*(d/2-.015),.008,z,.163,.091,h-z,edge)
 yPitch(f,w,d,h,dz,m,.226 if w<14.3 else .342)
 o=flush(name,.0028)
 o['survey_basis']='航片辨认屋顶。高度与立面细部为推定。' if plan!='power' else '规划公示标高及竣工轮廓。窗格推定。'
 o['site_footprint']=json.dumps(rect(x,y,w,d,a))
 yardRoofs.append([name,x,y,w,d,round(h+dz+.049-z,3)])
def yWall(p,h=1.962,floor=.105):
 for (x,y),(u,v) in zip(p,p[1:]):
  L=hypot(u-x,v-y);g=Face(x,y,atan2(v-y,u-x))
  g(L/2,0,-.027,L,.282,.381,dkgran)
  g(L/2,0,.352,L,.183,h+floor-.391,yardWall)
  g(L/2,0,h+floor-.052,L,.258,.091,zinc)
  n=max(1,round(L/4.32))
  for i in range(n+1):
   g(i*L/n,0,floor,.326,.316,h+.035,cement)
   g(i*L/n,0,h+floor+.018,.379,.381,.1,gran)
def yEnd(f,z=.11,w=6.42):
 for j in (-1,1):
  g=f.off(j*w/2)
  g(0,0,-.022,.478,.56,2.273,cement)
  g(0,0,.137,.551,.616,.354,dkgran)
  g(0,0,2.23,.594,.68,.139,gran)
  # Two leaves are open against the inside of the perimeter wall.
  u=g.off(-j*.349,.16,-j*.052)
  for i in range(19):u(0,.089+i*w*.026,.166,.022,.031,1.682,yardFrame)
  for t in (.166,.61,1.64):u(0,w*.244,t,.071,w*.481,.079,iron)
  for i in (.063,.48*w):u(0,i,.13,.061,.069,1.762,iron)
def yEast():
 for a,b,c,d in [(366.55,432.1,-214.19,-76.33),(390.66,438.191,-368.93,-275.33),(365.12,414.1,-530.681,-407.193)]:region(a,b,c,d)
 # North court and south blue-roof enclosure. Different aggregate and wall returns at both entrances.
 poly([(368.721,-144.117),(368.721,-131.511),(392.482,-131.511),(392.482,-98.371),(429.083,-98.371),(429.083,-144.117)],.019,yardBase,.084)
 tilezone(369.841,392.478,-131.508,-98.412,.092,.081,earth)
 tilezone(368.28,429.03,-209.397,-145.623,.103,.083,yardDust)
 tilezone(366.835,368.52,-209.4,-189.564,.102,.074,yardBase)
 tilezone(368.31,429.277,-190.778,-158.82,.104,.083,yardBase)
 yWall([(368.413,-140.891),(368.413,-79.574),(391.73,-79.574),(391.73,-98.111),(429.238,-98.111),(429.238,-208.919),(366.776,-208.919),(366.776,-198.903)])
 yWall([(366.776,-191.203),(366.776,-149.536)])
 yWall([(377.786,-144.705),(429.08,-144.705)],1.434)
 yEnd(Face(369.321,-145.312,-pi/2),w=9.763)
 yEnd(Face(366.874,-195.053,-pi/2),w=7.64)
 tilezone(367.731,378.74,-150.021,-139.89,.1035,.086,yardBase)
 # Narrow ground features along the visible traces in the northern yard.
 for off in [-.46,.46]:
  path([(398.81+off,-108.62),(403.215+off,-116.961),(402.79+off,-135.79)],.095,.234,.442,cement)
 flush('东侧 · 两组独立围院与三处通口',.004)
 for n,x,y,l,d,h,m in [(1,376.848,-93.53,5.83,3.47,2.812,yardLight),(2,383.17,-90.56,7.37,4.71,2.932,yardLight),(3,373.046,-151.411,5.68,3.22,2.67,yardLight),(4,380.531,-156.322,15.276,6.55,3.04,yardLight),(5,374.361,-160.673,6.442,2.676,2.546,yardBlue),(6,393.485,-154.516,9.263,9.114,3.318,yardBlue),(7,416.05,-153.542,24.3,5.387,3.136,yardLight),(8,396.542,-168.981,42.118,7.583,3.612,yardLight),(9,426.325,-169.236,5.168,6.953,3.436,yardLight),(10,398.025,-183.411,29.071,10.237,3.876,yardBlue)]:
  yUnit('东侧北院与蓝顶院 · %02d'%n,x,y,l,d,h,min(.958,d*.104),m)
 # The other compound is not a continuous multistorey block. Keep both the elbow and its notch.
 tilezone(396.123,435.343,-365.216,-275.151,.103,.09,yardBase)
 tilezone(393.714,396.123,-314.137,-275.151,.102,.084,yardDust)
 tilezone(393.714,396.123,-365.241,-327.551,.102,.084,yardDust)
 yWall([(392.585,-315.848),(392.585,-276.001),(435.341,-276.001),(435.341,-366.127),(392.585,-366.127),(392.585,-325.788)],1.663)
 yEnd(Face(395.641,-320.75,-pi/2),w=10.244)
 flush('东侧 · 灰顶院围墙与通口',.004)
 for n,x,y,w,d,h,dz,m in [(1,407.124,-299.517,13.359,14.289,4.147,.885,yardSlate),(2,422.935,-299.214,15.407,13.898,4.392,.831,yardSlate),(3,407.061,-317.799,13.324,19.411,4.149,.913,yardSlate),(4,407.615,-354.511,13.491,14.135,3.772,.847,yardSlate),(5,429.777,-363.496,9.853,4.411,2.886,.435,yardBlue),(6,422.187,-277.69,12.473,2.719,2.621,.298,yardLight)]:
  turn=pi/2 if d>w+1 else 0
  yUnit('东侧灰顶院 · %02d'%n,x,y,*((d,w)if turn else (w,d)),h,dz,m,turn)
 # Only two blue roofs at the extreme south-east can be read with any confidence.
 tilezone(365.462,409.133,-529.164,-409.617,.083,.063,yardDust)
 tilezone(367.833,398.117,-461.819,-410.156,.094,.058,yardBase)
 yWall([(365.644,-409.494),(365.644,-529.081),(396.201,-529.081),(396.201,-508.612)],1.462)
 yWall([(374.822,-409.494),(398.677,-409.494),(398.677,-464.172),(365.983,-464.172)],1.861)
 for x in (368.714,380.094,391.318):
  tilezone(x-2.7,x+2.7,-498.97,-468.75,.128,.041,yardBase)
 flush('东南浅色场地 · 现状轮廓推定')
 yUnit('东南 · 蓝顶低房长段',394.3,-426.891,24.471,7.055,3.394,.706,yardBlue,pi/2)
 yUnit('东南 · 蓝顶低房短段',394.281,-447.33,13.683,7.092,3.337,.671,yardBlue,pi/2)
 yUnit('东南 · 蓝顶小间',373.994,-414.77,6.919,7.518,2.817,.41,yardBlue)
shadeInner=shade('配套 · 室内背阴灰墙',(.041,.038,.035),.898,noise=.351,scale=.64)
yEast()
report['outbuilding_roofs']=yardRoofs
