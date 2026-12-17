col('11A  图书馆  |  砌体、室内可见层')
fired=[]
for i,factor in enumerate([.68,.81,.92,1,1.05,1.12,1.19,1.3]):
 fired.append(make('页岩面砖 · 窑色 %d'%i,(.319*factor,.093*factor,.059*factor),.71,noise=(.45,1.49),scale=.087,bump=.0018))
def brickmesh(x,y,ang,u0,u1,z,h,v,dep,m):
 c,t=cos(ang),sin(ang)
 def ring(u0,u1,b,t0,d):
  return [(x+u*c-d*t,y+t*u+c*d,g) for u,g in [(u0,b),(u1,b),(u1,t0),(u0,t0)]]
 q=U(.0011,.00292)
 p=ring(u0,u1,z,z+h,v+.001)+ring(u0,u1,z,z+h,v-dep+q)+ring(u0+q,u1-q,z+q,z+h-q,v-dep)
 B.add(p,[(3,2,1,0),(8,9,10,11),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11)],m)
bed=make('勾缝 · 灰白砂浆',(.212,.182,.16),.87,noise=(.19,1.8),scale=.007,bump=.0021)
def cladding(x,y,a,spans,nm):
 # Running bond, retaining mortar at window reveals. Batches keep the individual solids editable.
 f=frame(x,y,a)
 count=0
 for left,right,low,high,v in spans:
  f((left+right)/2,v-.0013,low,right-left,.0028,high-low,bed)
  for j in range(floor(low/.076),ceil(high/.076)):
   z=max(low,j*.076+.0035);h=min(high,(j+1)*.076-.0035)-z
   if h<.013:continue
   l0,r0=left,right
   if abs(abs(left)-41.44)<.023:l0=round((left-.125*(j%2))/.25)*.25+.125*(j%2)
   if abs(abs(right)-41.44)<.023:r0=round((right-.125*(j%2))/.25)*.25+.125*(j%2)
   u=(floor(l0/.25)-1)*.25+.125*(j%2)
   while u<r0:
    a0=max(l0,u+.0042);a1=min(r0,u+.2458)
    if a1-a0>.018:
     depth=U(.008,.014)
     brickmesh(x,y,a,a0,a1,z,h,v,depth,pick(fired[1:7] if R.random()<.83 else fired))
     count+=1
     if count%25000==0:flush(nm)
    u+=.25
 flush(nm);return count
def panels(center,w,n,start,levels):
 spans=[];step=w/n
 for j in range(levels):
  z=start+5.59*j
  spans.extend([(center-.5*w,center+.5*w,z,z+.93,0),(center-.5*w,center+.5*w,z+4.87,z+5.59,0)])
  for i in range(n+1):
   u=center+step*(i-n/2)
   spans.append((max(center-.5*w,u-.127*step),min(center+.5*w,u+.127*step),z+.93,z+4.87,0))
 return spans
total_bricks=0
for side in [-1,1]:
 a=0 if side<0 else pi
 sy=ly+side*46.5;spans=[]
 for k in [-1,1]:
  spans+=panels(k*24.45,34,8,8,4)
  for u,w,minz,maxz,v in [(43.965,5.07,.15,30.36,0),(6.74,1.46,8,30.36,0),(4.09,1.31,8,30.36,0),(26.86,29.17,1,6.71,.495)]:
   spans.append((k*u-w/2,k*u+w/2,minz,maxz,v))
 spans.append((-7.45,7.45,29,30.36,.012))
 total_bricks+=cladding(lx,sy,a,spans,'南北立面 · 逐块砌筑')
 a=side*pi/2;xx=lx+side*46.5;spans=[]
 for k in [-1,1]:
  spans+=panels(k*30.62,24.8,6,2.41,5)
  for u,w,minz,maxz in [(17.05,3.1,.15,30.3),(44.74,3.52,.15,30.31),(31,30.97,.12,2.41),(10.8,9.8,.1,10.74)]:
   spans.append((k*u-w/2,k*u+w/2,minz,maxz,0))
 spans.append((-5.9,5.9,4.89,10.74,0))
 total_bricks+=cladding(xx,ly,a,spans,'东西立面 · 逐块砌筑')
print('BRICKS',total_bricks,flush=True)
# Extra outer low-e glass with true ray reflections, visible blinds, rails and reading shelves
def glazing():
 m=bpy.data.materials.new('图书馆 · 镀膜反射层');m.use_nodes=True
 m.diffuse_color=(.16,.27,.31,1)
 nt=m.node_tree;nt.nodes.clear()
 def n(k,x,y):
  v=nt.nodes.new('ShaderNode'+k);v.location=(x,y);return v
 glassnode=n('BsdfAnisotropic',-120,40);glassnode.inputs[0].default_value=(.77,.88,.95,1);glassnode.inputs['Roughness'].default_value=.068
 tn=n('BsdfTransparent',-115,250);tn.inputs[0].default_value=(.72,.84,.89,1)
 mx=n('MixShader',189,119);mx.inputs[0].default_value=.29
 out=n('OutputMaterial',430,119)
 noise=n('TexNoise',-700,35);noise.inputs['Scale'].default_value=.44;noise.inputs['Detail'].default_value=2
 pos=n('NewGeometry',-940,0);bump=n('Bump',-398,5);bump.inputs[0].default_value=.6;bump.inputs['Distance'].default_value=.031
 for a,i,b,j in [(pos,0,noise,0),(noise,0,bump,'Height'),(bump,0,glassnode,'Normal'),(tn,0,mx,1),(glassnode,0,mx,2),(mx,0,out,0)]:nt.links.new(a.outputs[i],b.inputs[j])
 return m
outer=glazing()
lit=make('阅读灯',(.96,.78,.58),.24,emit=2.7)
blinds=make('半落卷帘',(.239,.207,.181),.8)
books=[make('书脊 %d'%i,c,.8) for i,c in enumerate([(.24,.131,.082),(.31,.265,.179),(.14,.218,.249),(.23,.142,.12),(.14,.16,.12)])]
def readroom(x,y,a,w,n,levels,z0):
 f=frame(x,y,a);dx=w/n;ww=dx*.746
 for j in range(levels):
  for k in range(n):
   u=dx*(k+.5-n*.5);z=z0+j*5.59+.93
   f(u,.288,z+.068,ww-.101,.019,3.8,outer)
   f(u,.287,z+.09,.05,.11,3.79,metal)
   for t in [-1,1]:f(u+t*ww*.477,.272,z,.053,.204,3.9,metal)
   f(u,.301,z+.88,ww-.14,.11,.065,metal)
   if R.random()<.49:
    h=U(.157,1.76);f(u,.41,z+3.81-h,ww-.27,.021,h,blinds)
    f(u,.396,z+3.82-h,ww-.25,.055,.043,cap)
   else:
    f(u,.436,z+3.368,ww*.65,.026,.052,lit if R.random()<.43 else stone)
   if R.random()<.76:
    f(u,.395,z+.842,ww-.19,.082,.074,wood)
    for g in [-1,1]:f(u+ww*.31*g,.397,z,.092,.099,.849,metal)
    xx=u+U(-.89,.11)
    for b in range(R.randint(4,14)):
     bw=U(.037,.138)
     f(xx,.43,z+.916,bw,.093,U(.198,.4),pick(books));xx+=bw+.008
   f(u,.32,z+1.01,ww-.108,.042,.045,zinc)
for k in [-1,1]:
 for j in [-1,1]:
  readroom(lx+24.45*j,ly+46.5*k,0 if k==-1 else pi,34,8,3,8)
  readroom(lx+46.5*k,ly+30.62*j,k*pi/2,24.8,6,4,2.41)
 f=frame(lx,ly+46.5*k,0 if k==-1 else pi)
 f(0,.109,1.02,23.99,.021,5.64,outer)
 for i in range(-7,8):f(i*1.5,.075,1.09,.066,.128,5.54,metal)
 for t in [-1,1]:
  f(t*8.55,-1.17,1.01,.49,3.3,5.7,dkbr)
  for h in range(5):f(t*6.96,.2,2.9+h*.24,.558,.031,.063,bronze)
 for i in range(-18,19):f(i*2.16,-1.49,6.684,.043,3.9,.034,zinc)
 for i in range(-8,9):f(i*4.45,-3,6.66,.27,.136,.06,lit)
 for t in [-1,1]:
  for i in range(8):
   f(t*(12.92+i*3.85),-.21,1.03,.033,.076,5.66,zinc)
 f=frame(lx+46.5*k,ly,k*pi/2)
 f(0,-.064,.17,11.42,.021,3.96,outer)
 for i in range(17):
  f((i-8)*31/16,11.33,10.86,.083,.25,17.61,zinc)
  if i!=16:f((i-7.5)*31/16,11.35,10.9,1.877,.03,17.46,outer)
 for j in range(5):
  f(0,11.31,10.93+j*3.52,31,.21,.112,zinc)
  for i in range(6):
   f((i-2.5)*4.96,11.47,11.3+j*3.52,3.74,.03,.072,cap if R.random()<.88 else lit)
flush('镀膜隔热玻璃 · 窗帘与阅览陈设')
