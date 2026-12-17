"""Small rippled emergent leaf clusters, modelled on radial rings with distinct leaf ribs."""
lotusMat=tints('叶盘 · 荷青',[(.074,.184,.059),(.061,.143,.039),(.123,.232,.087),(.081,.177,.089),(.102,.166,.051)],.423,.195)
lotusRib=shade('叶筋 · 叶脉',(.152,.267,.086),.546)
lotusPetal=tints('花 · 软红',[(.816,.271,.345),(.931,.601,.642),(.652,.126,.245),(.854,.407,.49)],.489,.31)
def openLotus(f,x,y,h,open0):
 a0=U(0,tau)
 cyl((x+.073*cos(a0),y+.073*sin(a0),-.16),(x,y,h),.0049,ripGreens[1],9)
 for j in range(17 if open0 else 8):
  a=j*2.4+a0
  r=U(.088,.102)
  k=1-j*.0278
  c,d=cos(a),sin(a)
  v=[]
  for i in range(10):
   t=i/9
   w=r*(sin(t*pi)**.68*.308+.005)
   u=.012+r*(t*(.337 if not open0 else k)+sin(t*pi)*(.162 if open0 else .23))
   z=h-.008+r*t*(.339+.056*j if open0 else .936)
   for l in range(5):
    q=(l-2)*.5;e=u-(q*q)*w*.419
    v.append((x+c*e-d*w*q,y+d*e+c*w*q,z+w*q*q*.313))
  ma=lotusPetal[2 if j<4 else 0 if j<8 else 3 if j<14 else 1]
  B.add(v,[(k,k+5,k+6,k+1)for i in range(9)for k in range(i*5,i*5+4)],ma)
 tube(x,y,h,.009,.051,ripYellow,16,.017)
 for i in range(26):
  a=tau*i/26
  q=x+.024*cos(a);v=y+.024*sin(a)
  tube(q,v,h+.003,.00168,U(.025,.043),ripYellow,5)
def pads(f,mode):
 for k in range(7):
  x,y=(0.,0.) if k==0 else (.568*cos(k*tau/6)+U(-.051,.032),.568*sin(k*tau/6)+U(-.021,.032))
  a=U(0,tau);n=44;w=U(.187,.328)
  z=U(.137,.346) if R.random()>.643 else U(.0044,.022)
  lip=U(.033,.129)if z>.061 else U(.009,.026)
  h=U(-.317,.316) if z>.061 else U(-.022,.024)
  def pt(t,u):
   e=u*w*(1+.093*sin(t*3)+u*.061*sin(t*7+1.2))
   return(x+cos(t+a)*e,y+sin(t+a)*e,z+h*e*cos(t)+lip*u**1.69+.0045*u*sin(t*9)+lip*u**6*.17*sin(t*6))
  v=[(x,y,z)]
  ff=[]
  for j in range(7):
   for i in range(n):
    t=i*tau/n
    v.append(pt(t,(j+1)/7))
    a1=j*n+i+1;b1=j*n+(i+1)%n+1
    if not j:ff.append((0,a1,b1))
    else:ff.append((a1-n,a1,b1,b1-n))
  B.add(v,ff,pick(lotusMat))
  cyl((x+.063*cos(a),y+.063*sin(a),-.163),(x,y,z),.00372,lotusRib,7)
  if k%2==0 or z>.061:
   for j in range(0,n,4):
    p=[pt(tau*j/n,d/7)for d in range(7)]
    for v0,v1 in zip(p,p[1:]):cyl(v0,v1,.00073,lotusRib,3)
 if mode in (0,1,2):openLotus(f,.073,.296,U(.283,.468),mode!=0)
def waterPlots():
 pool=R7['waterside']
 report['waterside']={k:len(v) for k,v in pool.items()}
 for key,label,fn,n,h in [('rock','溪畔 · 毛面岩块',bankBoulder,9,.042),('grass','河岸 · 细叶草',rushGroup,5,.007),
      ('rush','浅水 · 香蒲',rushGroup,5,.034),('willow','湿地 · 垂柳',willow,3,.014),
      ('iris','小南湖 · 马蔺与鸢尾',rushGroup,6,.013),('pads','水边 · 叶盘与花苞',pads,11,.058)]:
  plants=[]
  for j in range(n):
   args=(key,) if fn==rushGroup else (j,) if fn==pads else ()
   m=prefab(label,fn,*args)
   if fn in (pads,willow,bankBoulder):
    smooth=np.ones(len(m.polygons),np.bool_)
    m.polygons.foreach_set('use_smooth',smooth);m.update()
   plants.append(m)
  for i,(x,y,a,w) in enumerate(pool.get(key,[])):
   zf=1. if key=='pads' else w*U(.83,1.122)
   data=pick(plants)
   o=place(label,data,Face(x,y,a),h,(w,w*U(.911,1.069),zf))
   o.display_type='BOUNDS'
   o['plant_family']=key
waterPlots()
