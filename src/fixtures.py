"""Millimetre-scale secondary parts, local axes U along elevation and V pointing inside."""
class Face:
 def __init__(self,x,y,a=0):
  self.x=x;self.y=y;self.a=a;self.c=cos(a);self.t=sin(a)
 def __call__(self,u,v,z,w,d,h,m):
  if min(w,d,h)<.0001:return
  box(self.x+self.c*u-self.t*v,self.y+self.t*u+self.c*v,z,w,d,h,m,self.a)
 def xy(self,u,v):return self.x+self.c*u-self.t*v,self.y+self.t*u+self.c*v
 def at(self,u,v,z):return (*self.xy(u,v),z)
 def off(self,u=0,v=0,a=0):return Face(*self.xy(u,v),self.a+a)
 def pipe(self,p,q,r,m,n=10):cyl(self.at(*p),self.at(*q),r,m,n)
 def sheet(self,u,v,z,w,h,m):
  B.add([self.at(a,v,b)for a,b in ((u-w*.5,z),(u+w*.5,z),(u+w*.5,z+h),(u-w*.5,z+h))],[(0,1,2,3)],m)
 def label(self,value,u,v,z,ht,m,thick=.004,tag='生活区 · 导视'):
  return sign(tag,value,self.at(u,v,z),self.a,ht,m,thick)
 def plate(self,coords,z,h,m):poly([self.xy(*q) for q in coords],z,m,h)
def strip(f,a,b,v,z,d,h,m):
 if b>a+.001:f((a+b)*.5,v,z,b-a,d,h,m)
def wall(f,a,b,z,h,m,d=.36,v=0):strip(f,a,b,v+d/2,z,d,h,m)
def chain(p,z,w,h,m):
 path(p,z,w,h,m)
 for x,y in p[1:-1]:tube(x,y,z,w/2,h,m,16)
font=bpy.data.fonts.load(str(here/'Han.ttf'))
textcache={}
def sign(name,words,position,a,size,mat,extrude=.006,facefont=None):
 key=(words,size,mat.name,extrude,facefont)
 if key not in textcache:
  cu=bpy.data.curves.new(name,'FONT');cu.font=facefont or (font if not words.isascii() else cu.font)
  cu.body=words
  if not words.isascii():
   for idx,char in enumerate(words):
    if char.isascii():cu.body_format[idx].use_bold=True
  cu.align_x='CENTER';cu.align_y='CENTER';cu.size=size;cu.extrude=extrude
  cu.bevel_depth=extrude*.108;cu.bevel_resolution=2;cu.resolution_u=8
  cu.materials.append(mat)
  temp=obj(name,cu)
  me=bpy.data.meshes.new_from_object(temp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
  bpy.data.objects.remove(temp,do_unlink=True);textcache[key]=me
 o=obj(name,textcache[key]);o.rotation_euler=(pi/2,0,a);o.location=position;return o
def physical_skin(f,a,b,base,top,v=0,colors=brickColors):
 # Cut each course against the neighbouring jamb, alternate the half bond.
 wall(f,a,b,base,top-base,joint,.042,v)
 step=.247;h=.076
 for row in range(ceil((top-base)/h)):
  z=base+h*row;dh=min(top-z-.001,h-.0068)
  if dh<.005:continue
  start=a-.5*step*(row%2)
  for j in range(ceil((b-start)/step)):
   u=max(a,start+step*j);r=min(b,start+step*(j+1))
   if r-u<.015:continue
   brickmesh(f.x,f.y,f.a,u+.0035,r-.0035,z,dh,v,.013+U(.0002,.004),pick(colors))
   report['bricks']+=1
def glazed(f,c,v,z,w,h,mt=clear,bar=iron,pitch=1.26,rail=.72):
 n=max(1,round(w/pitch));step=w/n;a=c-w/2
 f.sheet(c,v,z+.021,w-.024,h-.046,mt)
 for j in range(n+1):
  f(a+j*step,v,z,.064,.128,h,bar)
  f(a+j*step,v-.067,z,.048,.013,h,zinc if bar==satin else bar)
 for t in (z+.012,z+h-.079,z+h-rail if rail else z):
  f(c,v,t,w,.132,.067,bar)
def entry(f,u,v,z,w,h=3.45,metal=iron,glass=clear,stop=2.38):
 # Door leaves, clerestory, kick rails, accessible double handles and contrasting film.
 leaves=max(2,2*round(w/2.54));step=w/leaves
 f.sheet(u,v,z+.021,w-.046,h-.066,glass)
 f(u,v,z-.025,w+.13,.39,.04,satin)
 for side in (-1,1):f(u+side*w*.5,v,z,.106,.152,h,metal)
 for j in range(leaves):
  c=u+(j+.5)*step-w/2
  for side in (-1,1):
   t=c+side*(step*.5-.026)
   f(t,v,z+.005,.052,.103,stop-.005,metal)
   f(t,v-.054,z+.01,.026,.012,stop-.01,metal)
  f(c,v,z+.025,step-.02,.11,.13,metal)
  f(c,v-.021,z+.159,step-.098,.021,.014,satin)
  f(c,v,z+stop-.068,step-.021,.125,.068,metal)
  f(c,v,z+stop,step,.169,.085,metal)
  f(c,v,z+h-.081,step,.141,.081,metal)
  f(c,v-.012,z+.979,step-.128,.005,.037,white)
  f(c,v-.015,z+1.041,step-.128,.005,.016,white)
  u0=c+(1 if j%2==0 else -1)*(step*.5-.156)
  for side in (-1,1):
   for z0 in (.742,1.472):f.pipe((u0,v+side*.006,z+z0),(u0,v+side*.102,z+z0),.014,satin,9)
   tube(*f.xy(u0,v+side*.102),z+.674,.0175,.868,satin,12)
  if j:f(c-step*.5,v,z+stop,.063,.15,h-stop,metal)
  f(c,v+.066,z+stop-.207,.207,.078,.118,zinc)
 report['doors'].append([*[round(x,3)for x in f.at(u,v,z)],round(w,2)])
def louver(f,u,v,z,w,h,m=iron,n=None):
 f(u,v,z,w,.063,h,black);n=n or max(3,round(h/.082))
 for j in range(n):
  f(u,v-.035,z+(j+.33)*h/n,w-.051,.058,h/n*.488,m)
 for k in [-1,1]:f(u+k*(w/2-.026),v-.03,z,.052,.108,h,m)
 for dz in (0,h-.039):f(u,v-.031,z+dz,w,.1,.039,m)
def hopper(f,u,v,z,h,m=zinc):
 f(u,v+.089,z,.089,.17,h,m)
 for y in (-.054,.054):f(u+y,v+.045,z,.023,.117,h,m)
 for j in range(max(1,int(h/2))):f(u,v+.082,z+.243+j*2,.14,.207,.032,iron)
 f(u,v+.04,z-.105,.145,.273,.114,m)
 f(u,v+.04,z+h-.162,.22,.233,.174,m)
def trunk(f,u,v,z,L,ma=zinc):
 f(u,v,z,.41,.418,L,ma)
 for off in (0,L-.058):f(u,v,z+off,.47,.476,.066,iron)
def lightpanel(f,u,v,z,w=.64,d=.28):
 f(u,v,z,w,d,.084,iron);f(u,v,z-.008,w-.05,d-.044,.013,fixture)
def area_light(name,point,energy,width,length,color=(1.,.848,.673)):
 light=bpy.data.lights.new(name,'AREA');light.energy=energy;light.shape='RECTANGLE'
 light.size=width;light.size_y=length;light.color=color;light.use_shadow=True
 o=obj(name,light);o.location=point;return o
def slab_edges(f,u,v,z,w,d,m,h=.172):
 for j in (-1,1):
  f(u+j*(w-.074)/2,v,z,.076,d,h,m);f(u,v+j*(d-.076)/2,z,w-.154,.076,h,m)
def grate(f,u,v,z,w,l):
 f(u,v,z-.044,w,l,.044,iron)
 for i in (-1,1):f(u+i*w*.477,v,z-.006,.019,l,.012,satin)
 for j in range(round(l/.065)):f(u,v-l*.5+j*.065,z-.001,w-.018,.019,.009,zinc)
def bench(f,z=.178,w=2.1):
 for j in [-1,1]:
  f(j*w*.381,0,z,.104,.516,.362,dkgran)
  f(j*w*.381,0,z+.342,.111,.559,.047,iron)
 for j in range(5):
  f(0,(j-2)*.11,z+.386,w,.1,.064,walnut)
  for sg in (-1,1):tube(*f.xy(sg*w*.381,(j-2)*.11),z+.45,.006,.002,zinc,8)
def bin2(f,z):
 f(0,0,z,.824,.458,.048,dkgran)
 for k in [-1,1]:
  f(k*.19,0,z+.051,.347,.375,.631,zinc if k==1 else iron)
  f(k*.19,-.196,z+.391,.108,.024,.068,satin)
  f(k*.363,0,z+.048,.046,.392,.813,iron)
 f(0,0,z+.849,.865,.474,.068,iron)
def prefab(partname,fn,*args):
 global B
 prev=B;B=Batch();fn(Face(0,0),*args)
 o=B.flush(partname)
 data=o.data
 bpy.data.objects.remove(o,do_unlink=True)
 B=prev;return data
def place(partname,data,f,z=0,sc=(1,1,1)):
 o=obj(partname,data);o.location=(f.x,f.y,z);o.rotation_euler.z=f.a;o.scale=sc;return o
def roundel(f,u,v,z,r,mat,sides=56,d=.025):
 vs=[f.at(u+r*cos(j*tau/sides),y,z+r*sin(j*tau/sides))for y in (v,v-d)for j in range(sides)]
 fs=[tuple(reversed(range(sides))),tuple(range(sides,2*sides))]
 fs.extend((j,(j+1)%sides,(j+1)%sides+sides,j+sides)for j in range(sides))
 B.add(vs,fs,mat)
def shape(f,pts,v,d,m):
 if area(pts)<0:pts=pts[::-1]
 x=[f.at(a,v1,z)for v1 in (v,v-d) for a,z in pts];n=len(pts)
 B.add(x,[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(j,(j+1)%n,(j+1)%n+n,j+n)for j in range(n)],m)

def plank(f,u1,u2,v1,v2,z,h,m):
 if u2-u1>.0001 and v2-v1>.0001:f((u2+u1)/2,(v1+v2)/2,z,u2-u1,v2-v1,h,m)
def solid_xy(pts,h,m):
 n=len(pts)
 B.add(pts+[(x,y,z+h)for x,y,z in pts],[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,n+(i+1)%n,n+i)for i in range(n)],m)
def tilezone(xmin,xmax,ymin,ymax,z,depth,m):
 if xmax-xmin>.0001 and ymax-ymin>.0001:box((xmin+xmax)*.5,(ymax+ymin)*.5,z-depth,xmax-xmin,ymax-ymin,depth,m)
def ceiling_disc(f,u,v,z,r=.087):
 tube(*f.xy(u,v),z-.016,r,.022,zinc,24)
 tube(*f.xy(u,v),z-.018,r*.859,.019,black,24)
 tube(*f.xy(u,v),z-.019,r*.738,.014,stripe,24)
