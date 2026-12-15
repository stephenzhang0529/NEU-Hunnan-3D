Z=[1,5.85,10.94,15.53,20.12,24.79]
def pat(n,c,r=.4,s=.19,b=.001,k=.26,metal=0):
 return make(n,c,r,metal,noise=(1-k,1+k),scale=s,bump=b)
con=pat('馆内 · 清水混凝土',(.491,.478,.454),.64,.46,.004,.26)
plaster=pat('馆内 · 矿棉吸声板',(.765,.745,.69),.79,.021,.00047,.14)
stone=pat('米灰花岗石 · 细磨',(.389,.37,.328),.21,.013,.00036,.38)
joint=make('深色地缝',(.146,.129,.11),.53)
mats=[pat('磨光暖灰石材 '+str(i),(.435*k,.417*k,.366*k),.121+.018*(i%3),.031,.00032,.28)for i,k in enumerate([.928,.967,.983,1,1.01,1.035,1.064])]
rim=pat('古铜棕色镶条',(.177,.151,.123),.19,.047,.00057,.23)
marble=pat('浅色大理石',(.662,.631,.532),.226,.182,.00037,.261)
black=make('暗缝 · 深色',(.008,.009,.011),.441)
gray=make('香槟色框料',(.319,.326,.309),.33,.53)
steel=make('不锈钢拉丝',(.48,.48,.441),.24,.84)
brass=make('黄铜收边',(.55,.305,.103),.223,.71)
steelD=make('深灰喷涂',(.044,.049,.055),.34,.52)
inox=make('粉末喷涂钢制书架',(.49,.51,.487),.33,.38)
ceramic=make('白色陶器',(.799,.763,.705),.213)
paper=pat('浅米纸张',(.824,.786,.672),.71,.008,.00009,.08)
red=make('深红',(.29,.023,.019),.4)
blue=make('藏青',(.023,.073,.125),.44)
mint=make('青玉绿',(.036,.167,.116),.45)
brown=make('深棕皮革',(.099,.038,.017),.4)
pblue=pat('天青色织物',(.018,.249,.368),.71,.005,.00093,.302)
pred=pat('莓红织物',(.348,.026,.049),.78,.005,.00096,.37)
sand=pat('灰褐色布艺',(.24,.206,.158),.74,.005,.00081,.391)
soil=pat('深色栽培土',(.039,.023,.011),.97,.018,.007,.75)
grass=pat('室内草坪',(.042,.129,.016),.85,.035,.008,.77)
leaves=[pat('绿叶 '+str(i),c,.39,.024,.00051,.55) for i,c in enumerate([(.023,.096,.012),(.079,.192,.032),(.12,.21,.031),(.019,.106,.047),(.116,.236,.079),(.185,.264,.04)])]
def oak(n,c,a):
 m=pat(n,c,.345,.07,.00039,.39)
 nt=m.node_tree
 v=next(n for n in nt.nodes if n.type=='VECT_MATH')
 v.operation='MULTIPLY';v.inputs[1].default_value=a
 noise=next(n for n in nt.nodes if n.type=='TEX_NOISE')
 noise.inputs['Distortion'].default_value=.14;noise.inputs['Detail'].default_value=3.1
 return m
wood=oak('白橡 · 直纹',(.525,.267,.094),(37,29,.84))
oakx=oak('白橡 · 横纹',(.586,.337,.134),(.86,37,23))
oaky=oak('白橡 · 桌面',(.57,.33,.122),(41,1.16,33))
walnut=oak('胡桃木',(.263,.093,.036),(.86,33,24))
wood2=oak('椅架 · 蜂蜜色',(.387,.162,.046),(27,40,1.06))
oak3=oak('桦木曲板',(.58,.324,.126),(9,13,1.2))
fac=pat('勾缝 · 石灰砂浆',(.241,.215,.185),.793,.006,.00162,.52)
fired=[pat('室内页岩陶砖 · '+str(i),(.272*k,.079*k,.053*k),.71,.055,.0015,.47) for i,k in enumerate([.61,.76,.83,.87,.93,.98,1,1.05,1.11,1.2,1.28])]
masonry=bpy.data.materials['清水陶砖 · 红棕']
lamp=make('暖白色筒灯 · 透光罩',(1,.714,.443),.14,emit=9.4)
tape=make('暖白线形灯',(.995,.79,.516),.18,emit=2.87)
neon=make('白光格栅灯',(.971,.942,.856),.18,emit=2.87)
sign=make('屏幕 · 暖白',(.893,.932,1),.238,emit=1.2)
screen=make('屏幕 · 冷蓝',(.076,.17,.235),.231,emit=.51)
dirgreen=make('指示灯 · 绿',(.01,.283,.162),.33,emit=1)
ink=make('铅灰',(.035,.037,.04),.61)
spines=[pat('书脊 · %02d'%i,c,.51,.029,.00018,.2) for i,c in enumerate([(.62,.579,.477),(.675,.671,.642),(.7,.646,.613),(.473,.446,.377),(.228,.32,.349),(.015,.06,.103),(.031,.098,.218),(.034,.207,.186),(.29,.081,.019),(.359,.018,.01),(.082,.147,.149),(.014,.021,.024),(.442,.281,.113),(.399,.479,.474),(.55,.571,.586),(.443,.244,.19)])]
Han=bpy.data.fonts.load(str(base/'Han.ttf'))
def label(x,y,z,t,sz,m,a=0):
 d=bpy.data.curves.new('字 · '+t,'FONT')
 if not t.isascii():d.font=Han
 d.body=t;d.size=sz;d.align_x='CENTER';d.align_y='CENTER';d.extrude=.0014;d.resolution_u=4
 d.materials.append(m);o=obj('导视 · '+t,d);o.location=origin+Vector((x,y,z));o.rotation_euler=(pi/2,0,a);return o
def areaL(x,y,z,p,w,h=None,c=(1,.803,.61),aim=None):
 d=bpy.data.lights.new('室内间接布光','AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h or w;d.energy=p;d.color=c
 d.specular_factor=.24
 t=obj('馆内 · 区域光',d);t.location=origin+Vector((x,y,z))
 if aim:t.rotation_euler=(Vector(aim)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
 return t
bricks=0
def face(x,y,a,w,z0,z1):
 global bricks
 if z1-z0<.005 or w<.02:return
 f=frame(x,y,a)
 f(0,.003,z0,w,.012,z1-z0,fac)
 for j in range(floor(z0/.076),math.ceil(z1/.076)):
  z=max(z0,.076*j+.0034);top=min(z1,.076*(j+1)-.0034)
  if top-z<.009:continue
  u=-w/2-(j%2)*.125
  while u<w/2:
   l=max(u+.004,-w*.5);r=min(w*.5,u+.246)
   if r-l>.012:
    brickmesh(x,y,a,l,r,z,top-z,0,U(.0104,.0169),pick(fired));bricks+=1
    if len(B.v)>184000:flush('中庭陶砖 · 纹理错缝')
   u+=.25
def down(x,y,z,r=.111):
 tube(x,y,z-.011,r,.013,gray,20);tube(x,y,z-.016,r*.803,.009,lamp,24)
def vent(x,y,z,w,d):
 box(x,y,z-.015,w,d,.019,gray)
 for i in range(4):box(x,y,z-.02-i*.003,w-i*.064-.027,d-i*.064-.027,.005,plaster if i%2 else steelD)
def spot(x,y,z):
 tube(x,y,z-.038,.144,.042,steelD,16);tube(x,y,z-.042,.113,.009,lamp,24)
def spans(x0,x1,d):
 n=max(1,round(abs(x1-x0)/d));return [x0+(x1-x0)*(i+.5)/n for i in range(n)]
def block(x0,x1,y0,y1,z,h,m):box((x0+x1)/2,(y0+y1)/2,z,abs(x1-x0),abs(y1-y0),h,m)
def repeat(o,x,y,z,a=0,name=None):
 i=obj(name or o.name,o.data);i.location=origin+Vector((x,y,z));i.rotation_euler[2]=a;return i
def proto(n,bevel=0):
 o=flush(n,bevel)
 if bevel:
  deps=bpy.context.evaluated_depsgraph_get()
  data=bpy.data.meshes.new_from_object(o.evaluated_get(deps))
  o.modifiers.clear();o.data=data
 C.objects.unlink(o);return o
