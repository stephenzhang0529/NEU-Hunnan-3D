"""West side of the athletic grounds, with unmarked ground and the blue-roofed service hut.
This is a summer model. No winter fencing or spurious basketball paint on the permanent surface.
"""
col('51.1  运动区  |  西门内侧的旱季场地')
def seasonService():
 # Gate threshold, tiles, and the small blue roof can all be aligned in plan.
 steel=shade('运动配房 · 烤漆蓝',(.037,.14,.302),.373,.387,.12,.11,.00019)
 skin=shade('运动配房 · 彩涂钢墙',(.57,.562,.519),.38,.32,.227,.138)
 board=shade('运动配房 · 板壁木纹',(.286,.164,.085),.641,noise=.61,scale=.077,bump=.0012)
 seam=shade('运动配房 · 斑驳包角',(.147,.065,.034),.553,.277,.62,.1,.00134)
 # The roof runs north to south. Ground apron sits just below the surrounding sidewalk.
 f=Face(-397.632,165.823,pi/2)
 half=13.309;wide=2.206
 f(0,0,.102,2*half+.318,4.61,.165,rdKerb[3])
 f(0,0,.265,2*half,2*wide,2.463,skin)
 for u in (-half,half):
  j=1 if u>0 else -1
  v=[f.at(u+a*j,b,h)for a in (-.006,.032)for b,h in [(-wide,2.721),(wide,2.721),(0,3.436)]]
  B.add(v,[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],skin)
  f(u+j*.049,0,2.587,.086,4.409,.083,seam)
  for k in range(31):
   z=.269+k*.0747
   f(u+j*.05,0,z,.058,3.519,.071,pvc if k%5 else rdKerb[4])
  f(u+.111*j,0,2.49,.253,3.752,.309,rdKerb[5])
  for g in [-1,1]:f(u+.086*j,1.788*g,.246,.138,.112,2.321,zinc)
 for k in [-1,1]:
  v=k*(wide+.005)
  f(0,v,.227,half*2,.071,1.182,seam)
  for q in range(13):
   for r in range(11):
    l=-half+q*2*half/13;span=2*half/13
    f(l+span*.5,v+k*.047,.244+r*.104,span-.005,.037,.099,board if (q+r)%3 else walnut)
  for q in range(101):
   f((q/100-.5)*half*2,v+k*.011,1.428,.016,.026,1.298,skin)
  for q in range(10):
   x=(-.5+q/9)*2*half
   f(x,v+k*.038,.247,.112,.121,2.486,seam)
  f(0,v+k*.04,2.67,half*2,.121,.084,seam)
  un=(-half-.325,half+.325)
  yz=[(0,3.437),(k*2.535,2.64)]
  vs=[f.at(x,b,z+t)for t in (0,.058)for x,b,z in ((un[0],*yz[0]),(un[1],*yz[0]),(un[1],*yz[1]),(un[0],*yz[1]))]
  B.add(vs,cube if k==1 else [p[::-1]for p in cube],steel)
  for i in range(115):
   u=un[0]+(un[1]-un[0])*i/114
   f.pipe((u,0.,3.497),(u,k*2.535,2.699),.023,steel,7)
  f(0,k*2.54,2.61,2*half+.701,.089,.116,steel)
 for l in [-10.92,-6.385,-.42,6.917,11.26]:
  g=f.off(l,-wide-.158)
  g(0,0,2.339,.215,.11,.126,iron)
  g(0,-.056,2.349,.173,.012,.082,rdLamp)
  path3(g,[(j*.234,0,2.397-.176*sin(pi*j/10))for j in range(11)],.009,black,6)
 for j in [-10.473,-6.189,-2.913,2.152,6.252,10.67]:
  g=f.off(j,-3.198)
  for k in [-.898,.898]:
   for u in [-.163,.163]:
    g.pipe((k,u,.158),(k,-u,.559),.0183,zinc,9)
   g(k,0,.533,.074,.421,.038,iron)
  for k in [-.141,0,.141]:
   g(0,k,.561,2.193,.126,.038,timber)
 f(0,0,3.464,2*half+.668,.249,.092,steel)
 flush('临时运动配房 · 蓝色双坡板、木护墙与卷帘',.0023)
 # Keep the north margin natural and the western cabin on its own paved margin.
 for k in [-1,1]:
  for j in range(55):
   x=-392.71+1.542*j;y=166.923+k*15.934
   box(x,y,.018,1.536,.184,.113,pick(rdKerb))
 for j in range(23):box(-307.73,151.576+1.382*j,.037,.152,1.376,.099,pick(rdKerb))
 for x in [-393.566,-307.68]:
  for y in [149.766,183.81]:
   box(x,y,.1,.193,.155,.059,rdCast)
 flush('旱地场沿 · 混凝土挡边与排水口',.0031)
 report['seasonal_court']={'centre':[-350.731,166.923],'approximate_m':[85.528,31.102],'site':'西门南侧','evidence':'航片浅色空场、滑冰照片内的蓝屋和隔路网球场，地表材料与开间推定'}
seasonService()
