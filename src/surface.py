"""Metric masonry and honed stone, with real-world height and modular joints."""
def node(nt,kind,x,y):
 n=nt.nodes.new('ShaderNode'+kind);n.location=(x,y);return n
def shade(name,col,rough=.54,metal=0,noise=0,scale=.5,bump=.0007):
 return make(name,col,rough,metal,noise=(1-noise,1+noise) if noise else None,scale=scale,bump=bump)
def modular(name,col,joint,w,h,mm=.004,offset=.5,tone=.21,vertical=True,metal=0,rough=.7,relief=.0035):
 mat=make(name,col,rough,metal);t=mat.node_tree;link=t.links.new;bs=t.nodes.get('Principled BSDF')
 geo=node(t,'NewGeometry',-1650,360);pos=geo.outputs['Position']
 if vertical:
  xyz=node(t,'SeparateXYZ',-1460,330);link(pos,xyz.inputs[0])
  # Measure horizontal courses in the local tangent plane, also on 45-degree chamfers.
  tangent=node(t,'VectorMath',-1600,87);tangent.operation='CROSS_PRODUCT';tangent.inputs[0].default_value=(0,0,1);link(geo.outputs['True Normal'],tangent.inputs[1])
  total=node(t,'VectorMath',-1252,112);total.operation='DOT_PRODUCT';link(pos,total.inputs[0]);link(tangent.outputs[0],total.inputs[1])
  v=node(t,'CombineXYZ',-1020,310);link(total.outputs['Value'],v.inputs[0]);link(xyz.outputs[2],v.inputs[1]);vec=v.outputs[0]
 else:vec=pos
 tex=node(t,'TexBrick',-790,320);link(vec,tex.inputs[0]);tex.offset=offset;tex.offset_frequency=2
 for key,v in {'Color1':rgba(tuple(q*(1-tone) for q in col)),'Color2':rgba(tuple(q*(1+tone) for q in col)),'Mortar':rgba(joint),'Mortar Size':mm,'Mortar Smooth':.74,'Brick Width':w,'Row Height':h,'Scale':1.0}.items():tex.inputs[key].default_value=v
 base=tex.outputs[0]
 for i,(scale,var)in enumerate([(0.49,.18),(40,.28)]):
  n=node(t,'TexNoise',-1050-260*i,-190);link(pos,n.inputs[0]);n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4.5
  mx=node(t,'MixRGB',-750+i*190,-174);mx.inputs[1].default_value=(1-var,1-var,1-var,1);mx.inputs[2].default_value=(1+var,1+var,1+var,1);link(n.outputs[0],mx.inputs[0])
  m=node(t,'MixRGB',-455+i*190,275);m.blend_type='MULTIPLY';m.inputs[0].default_value=1;link(base,m.inputs[1]);link(mx.outputs[0],m.inputs[2]);base=m.outputs[0]
 link(base,bs.inputs['Base Color'])
 bump=node(t,'Bump',-387,-277);bump.inputs['Distance'].default_value=.0015;bump.inputs['Strength'].default_value=.56;link(n.outputs[0],bump.inputs['Height'])
 r=node(t,'Bump',-145,-170);r.invert=True;r.inputs['Distance'].default_value=relief;r.inputs['Strength'].default_value=.87
 link(tex.outputs['Fac'],r.inputs['Height']);link(bump.outputs[0],r.inputs['Normal']);link(r.outputs[0],bs.inputs['Normal'])
 return mat
def brick(n,c):return modular('生活区 · '+n,c,(.156,.11,.093),.247,.076,.0037,.5,.28)
red=brick('铁红烧结砖',(.227,.065,.047))
redCool=brick('背阴红棕砖',(.172,.052,.036))
redLight=brick('暖红面砖',(.276,.072,.045))
redDeep=brick('深赤陶砖',(.193,.043,.026))
clay=brick('天井面砖',(.246,.085,.054))
brickColors=[shade('砖皮 · 窑色 %02d'%i,tuple(x*g for x in (.227,.064,.044)),.717,noise=.38,scale=.056,bump=.00195)for i,g in enumerate((.71,.83,.92,1.,1.08,1.17,1.31))]
joint=shade('灰浆 · 深褐',(.144,.103,.084),.88,noise=.34,scale=.06)
limestone=modular('杏白色石灰岩 · 干挂',(.602,.535,.44),(.205,.17,.135),1.25,.621,.004,0,.077,rough=.555)
ashlar=modular('裙墙 · 灰白石材',(.527,.464,.393),(.153,.12,.101),1.09,.595,.004,0,.086,rough=.588)
cap=shade('象牙白石材 · 压顶',(.622,.548,.468),.497,noise=.184,scale=.092,bump=.00086)
gran=shade('细荔面花岗岩',(.338,.302,.267),.563,noise=.31,scale=.062,bump=.0017)
dkgran=shade('石材 · 深灰踢脚',(.103,.092,.08),.469,noise=.28,scale=.044)
cement=shade('浅灰抹面',(.37,.344,.324),.8,noise=.33,scale=.95,bump=.0021)
roofSkin=modular('灰粒防水面层',(.339,.322,.294),(.147,.138,.128),3.1,2.3,.008,0,.129,False,rough=.86)
zinc=shade('锌灰色包边',(.195,.195,.179),.368,.54,.19,.23)
darkRoof=modular('屋面 · 深色分段带',(.068,.089,.09),(.023,.031,.034),1.18,2.08,.012,0,.11,False,.32,.41)
iron=shade('铁灰色粉末喷涂',(.036,.042,.044),.36,.54,.15,.104,.00029)
pewter=shade('暖灰窗框',(.091,.079,.069),.37,.48)
satin=shade('亚光拉丝钢',(.396,.384,.364),.255,.73,.08,.14,.00012)
bronze=shade('古铜包边',(.38,.216,.111),.302,.65,.12,.131,.0002)
warmW=shade('室内 · 暖白乳胶漆',(.741,.695,.624),.715,noise=.088,scale=.064,bump=.00026)
pvc=shade('内窗 · 白色型材',(.578,.566,.531),.379,.12)
black=shade('窗框胶条',(.008,.009,.011),.697)
white=shade('米白色烤漆',(.67,.659,.62),.312,.145)
metalRed=shade('棕红色铝型材',(.175,.053,.028),.38,.304,.131,.13,.00026)
asphalt=findmat('沥青');lawn=findmat('细叶草坪');green=findmat('秋日草地')
earth=shade('树池 · 黑土',(.05,.029,.015),.914,noise=.72,scale=.11,bump=.006)
sidewalk=modular('路面 · 芝麻灰步石',(.36,.326,.286),(.093,.084,.076),.898,.451,.005,.5,.093,False,rough=.676)
terracotta=modular('路面 · 暖红透水砖',(.283,.095,.061),(.101,.067,.049),.302,.153,.003,0,.166,False,rough=.78)
tread=modular('浅灰花岗石 · 方格',(.42,.385,.342),(.149,.129,.104),.9,.9,.0036,0,.087,False,rough=.6)
ceramic=modular('米色釉面通体砖',(.436,.429,.397),(.103,.099,.074),.8,.8,.0024,0,.053,False,rough=.105,relief=.00071)
cp=ceramic.node_tree.nodes['Principled BSDF']
cp.inputs['IOR'].default_value=1.564;cp.inputs['Coat Weight'].default_value=.381
cp.inputs['Coat Roughness'].default_value=.128
for n in ceramic.node_tree.nodes:
 if n.type=='BUMP' and not n.invert:n.inputs['Distance'].default_value=.000076
def pane(n,c=(.851,.931,.979),depth=.071,rough=.064,factor=1.):
 m=make(n,(.213,.352,.45),rough)
 t=m.node_tree;link=t.links.new
 # Two-sided, thin glazing. Ray length is not scaled by the width of a pane.
 mt=node(t,'BsdfTransparent',-271,-123);mt.inputs[0].default_value=rgba(c)
 b=t.nodes['Principled BSDF'];b.location=(-305,126);b.inputs['Metallic'].default_value=1.0;b.inputs[0].default_value=(.629,.762,.849,1)
 f=node(t,'Fresnel',-858,219);f.inputs['IOR'].default_value=1.525
 # Treat the reverse side of an infinitesimally thin pane as another air-to-glass interface.
 geo=node(t,'NewGeometry',-1463,361)
 ir=node(t,'Math',-1153,371);ir.operation='MULTIPLY_ADD';ir.inputs[1].default_value=1./1.525-1.525;ir.inputs[2].default_value=1.525
 link(geo.outputs['Backfacing'],ir.inputs[0]);link(ir.outputs[0],f.inputs['IOR'])
 gain=node(t,'Math',-659,214);gain.operation='MULTIPLY_ADD';gain.inputs[1].default_value=factor;gain.inputs[2].default_value=depth;link(f.outputs[0],gain.inputs[0])
 mx=node(t,'MixShader',123,98);link(gain.outputs[0],mx.inputs[0]);link(mt.outputs[0],mx.inputs[1]);link(b.outputs[0],mx.inputs[2]);link(mx.outputs[0],t.nodes['Material Output'].inputs[0])
 m.diffuse_color=(.088,.148,.194,.8);return m
clear=pane('建筑薄玻 · 门厅',(.963,.977,.981),.011,.043)
smoke=pane('建筑薄玻 · 烟灰',(.592,.718,.743),.057,.053)
skyGlass=pane('宿舍 · 反射中空玻璃',(.828,.881,.915),.091,.068,1.13)
behind=[shade('室内 · 深浅 %d'%i,tuple(t*x for t in (.062,.073,.086)),.72)for i,x in enumerate((.28,.445,.589,.92,1.19))]
curtain=[shade('窗纱 · %d'%i,c,.81,noise=.21,scale=.039,bump=.00037)for i,c in enumerate(((.382,.328,.275),(.201,.169,.133),(.086,.114,.137),(.189,.195,.184),(.354,.376,.352),(.104,.093,.122)))]
fixture=make('门厅暖光灯罩',(.987,.807,.573),.52,emit=3.17)
stripe=make('校园照明 · 线性灯',(.984,.84,.685),.535,emit=6.25)
timber=shade('清漆白橡木',(.432,.242,.11),.339,noise=.29,scale=.12,bump=.00039)
walnut=shade('木质座板',(.181,.078,.029),.455,noise=.419,scale=.128)
paintY=shade('道路黄线 · 略磨损',(.667,.405,.037),.596,noise=.29,scale=.094)
paintW=shade('道路白线 · 略磨损',(.652,.64,.589),.69,noise=.34,scale=.13)
