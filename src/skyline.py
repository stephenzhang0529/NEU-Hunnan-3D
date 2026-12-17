"""Near silhouettes across Shenying Avenue. Derived from the user's aerial and sport-07 / sport-08.
Keep the distant unverified blocks separate. These façades are only a photographic backdrop.
"""
col('63  校外街景  |  沈营大街西侧可见的住宅轮廓')
report['replaced']['运动区旧住宅与西南空地的八张重叠草皮']=filter_parts('沈阳浑南远景 · 示意',lambda x,y,z,w,d,h:not(-704<x<-485 and -22<y<551 and z>-.22) and not(abs(y+407)<.002 and abs(w-107)<.002 and abs(d-209)<.002 and h<.001 and abs(z-.017)<.001))
def sjStrip(x,y,z,w,d,h):
 if abs(x+493.)<12 and d>1804 and w<27:return False
 if min(abs(y+586),abs(y-627))<13.15:
  if w>2200:return False
  if h<.026 and z<0 and -827<x<828:return False
 if abs(x+493.)<1.58 and -774.<y<712. and -0.15<z<0. and d<6.:return False
 return True
report['replaced']['西侧示意道路穿过住宅底层的部分']=filter_parts('校外示意 · 公园与街道',sjStrip)
def sjPaint(tag,value):
 return shade('西侧背景 · '+tag,value,.66,0,.186,.133,.0017)
sjMats=[sjPaint('浅麦色',(.411,.265,.154)),sjPaint('赭褐',(.296,.17,.098)),sjPaint('米灰',(.422,.33,.254)),sjPaint('暗面',(.237,.136,.078))]
sjEnds=shade('西侧背景 · 咖啡色金属压边',(.091,.054,.039),.442,.302,.139,.065)
sjParapet=shade('西侧背景 · 砂岩压顶',(.261,.153,.101),.633,.117,.234,.254)
sjAlu=shade('西侧背景 · 窗框',(.025,.023,.022),.348,.317,.231,.054)
sjPane=[shade('西侧背景 · 双玻层 %d'%i,c,.141,.437)for i,c in enumerate([(.028,.044,.064),(.048,.081,.139),(.014,.025,.039),(.069,.061,.052),(.043,.043,.038)])]
sjEvening=[]
for i,color in enumerate([(.985,.638,.354),(.694,.786,.957),(.982,.884,.796),(1.,.478,.194)]):
 p=sjPane[i].copy();p.name='校外住宅 · 黄昏窗光 %d'%i
 bs=p.node_tree.nodes['Principled BSDF'];bs.inputs['Emission Color'].default_value=(*color,1.)
 bs.inputs['Emission Strength'].default_value=0.
 sjEvening.append(p)
def sjBlock(g,storeys,style):
 # Projecting stacks, narrower rear core and a stepped cornice. Never use a remote photo as a facade.
 rng=R.Random(41675+137*storeys+style)
 stone=sjMats[style];shadow=sjMats[3]
 floor=3.018;H=floor*storeys;W=25.46;D=14.35
 def corn(x,y,h,w,d,k=1):
  g(x,y,h-.066*k,w+.326*k,d+.326*k,.182*k,sjEnds)
  g(x,y,h+.064*k,w+.639*k,d+.639*k,.273*k,sjParapet)
  g(x,y,h+.313*k,w+.848*k,d+.848*k,.131*k,sjEnds)
 def lights(f,u,v,z,w=1.657,h=1.759):
  g0=rng.choice(sjEvening)if rng.random()<.133 else rng.choice(sjPane)
  f(u,v,z,w,.111,h,sjAlu)
  f(u,v-.056,z+.081,w-.136,.056,h-.153,g0)
  if w>1.287:f(u,v-.103,z,.063,.071,h,sjAlu)
  f(u,v-.057,z-.044,w+.224,.318,.092,sjParapet)
 def bay(f,u,w,L,shade):
  f(u,-L*.5+.031,0,w,L+.168,H-.247,shade)
  for k in (-1,1):
   f(u+k*(w-.208)*.5,-L-.084,2.451,.242,.243,H-5.018,sjParapet)
  for z,rise in [(1.194,.214),(H-13.22,.531),(H-4.272,.597),(H-.94,.761)]:
   f(u,-L/2,z,w+.47,L+.818,rise,sjEnds)
   f(u,-L/2,z+.113,w+.413,L+.911,rise*.37,sjParapet)
 g(0,0,-.285,W,D,H+.285,stone)
 g(0,0,-.207,W+.168,D+.147,3.611,shadow)
 corn(0,0,H,W,D)
 for side in (1,-1):
  f=g.off(0,-side*D/2,0 if side>0 else pi)
  for u in (-9.257,0.,9.257):bay(f,u,5.116 if u else 5.612,1.442 if u else 1.836,stone if u else shadow)
  for u in (-4.648,4.648):
   f(u,0,0,3.058,.213,H-.28,shadow)
   f(u,-.204,0,.487,.34,H,stone)
  for j in range(storeys):
   z=j*floor
   for u in (-9.257,0,9.257):
    for k in (-1,1):lights(f,u+k*1.088,-1.571 if u else -1.979,z+.677,1.662,1.853)
   for u in (-4.648,4.648):
    for k in (-1,1):lights(f,u+k*.948,-.184,z+.856,1.098,1.638)
  f=g.off(side*W/2,0,side*pi/2)
  bay(f,-3.847,4.486,.882,stone)
  bay(f,4.311,4.291,1.147,stone)
  for j in range(storeys):
   z=j*floor+.783
   for u in (-3.847,4.311):
    for k in (-1,1):lights(f,u+k*.899,-1.022 if u<0 else -1.273,z,1.341,1.724)
   lights(f,.887,-.073,z+.119,.872,1.521)
   f(-1.149,-.078,z-.443,.238,.217,3.073,sjParapet)
  for k in (-1,1):
   f(k*6.854,-.121,.135,.59,.43,H-1.235,sjParapet)
 for z,k in [(3.231,.744),(H-12.862,1.),(H-3.978,1.31)]:corn(0,0,z,W+.642,D+.614,k)
 # Two small projecting upper stages and the penthouse have separate grey roof caps.
 for x0,y0,w,d,h in [(-7.281,-.527,8.626,12.184,2.691),(6.967,.548,9.186,11.931,2.854),(.101,.416,5.591,8.651,4.66)]:
  g(x0,y0,H+.166,w,d,h,stone)
  for k in (-1,1):
   for t in (-1,0,1):
    g(x0+t*w*.287,y0+k*d*.503,H+.748,w*.171,.163,h*.581,sjAlu)
   for t in (-1,0,1):g(x0+k*w*.504,y0+t*d*.281,H+.824,.149,d*.143,h*.547,sjAlu)
  corn(x0,y0,H+h,w,d,.976)
  g(x0,y0,H+h+.441,w+.693,d+.691,.081,yardSlate)
 for k in (-1,1):
  g(k*W*.501,0,H+.413,.195,D+.151,.687,sjMats[2])
  g(0,k*D*.502,H+.413,W+.193,.187,.687,sjMats[2])
def sjBuild():
 # Rectified roof centroids. Occluded floors and secondary detailing are deliberately estimated.
 row=[(-542.16,448.67,0),(-604.169,420.19,2),(-493.16,393.23,0),(-553.47,362.17,1),(-498.431,332.49,1),
      (-581.112,293.577,2),(-501.148,266.591,0),(-563.187,232.76,1),(-504.21,201.086,2),(-620.581,183.712,1),
      (-579.82,118.14,2),(-513.92,135.109,1),(-667.136,475.92,2),(-642.414,315.21,1),(-657.419,222.739,0)]
 # Three profiles break up the old repeated white slabs in the two court views.
 units=[prefab('沈营大街 · 背景层 %d'%j,sjBlock,n,k)for j,(n,k)in enumerate([(27,0),(24,0),(21,1)])]
 for j,(x,y,n) in enumerate(row):
  region(x-16.2,x+16.2,y-11.744,y+11.744)
  o=place('沈营大街西侧住宅 · 轮廓推定',units[n],Face(x,y,-.018 if j%2 else -.042),-.018,(1.04 if j%3==0 else 1.,1.013,1+(.023 if j%3==2 else 0.)))
  o['scope']='影像背景，数量、层数与立面是外观近似'
 for a,b in [(-1769.,-773.4),(711.61,1881.)]:
  box(-493,(a+b)*.5,-.163,18.,b-a,.058,asphalt)
 for x,y,n in row:
  box(x,y,-.148,38.132,33.123,.176,lawn)
  box(x,y,.028,29.482,20.984,.033,cement)
 for j in range(55):
  y=71.93+j*7.759
  x=-483.52+(y-210)*.056
  if any(abs(u-x)<17 and abs(v-y)<12.6 for u,v,n in row):continue
  plant(x+U(-.441,.616),y,U(7.361,11.423),.021,.721,j%2)
 flush('沈营大街西侧背景 · 基座和行道树')
 report['street_skyline']={'near':len(row),'source':'运动场照片及原始全校航片','note':'校外住宅仅作背景，层数估计'}
sjBuild()
