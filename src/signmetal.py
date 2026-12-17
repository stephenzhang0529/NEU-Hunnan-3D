"""Brushed sheet, etched alloys and cast brass. Surface coordinates are metric, never UV per face.
Grazing reflections come from the campus and the same sky used by the rest of the scene."""
def plaque_alloy(title,col,rough,aniso,clearcoat=0.,cast=False,coated=False):
 m=make('标牌工艺 · '+title,col,rough,.79 if coated else .977)
 nt=m.node_tree;ln=nt.links.new;bs=nt.nodes['Principled BSDF'];bs.location=(430,180)
 nt.nodes['Material Output'].location=(812,173)
 def effect(key,val):
  # The 4.5 RNA input identifier is Anisotropic. A missing socket is a build error.
  if key not in bs.inputs:raise KeyError('Principled BSDF: '+key)
  bs.inputs[key].default_value=val
 effect('Anisotropic' if 'Anisotropic'in bs.inputs else 'Anisotropic IOR Level',aniso)
 # The groove direction is horizontal. The reflection spreads across the grooves.
 effect('Anisotropic Rotation',.25)
 effect('Coat Weight',clearcoat);effect('Coat Roughness',.147 if not cast else .226)
 src=node(nt,'NewGeometry',-1610,99)
 tangent=node(nt,'VectorMath',-253,-923);tangent.operation='CROSS_PRODUCT'
 tangent.inputs[0].default_value=(0,0,1);ln(src.outputs['Normal'],tangent.inputs[1]);ln(tangent.outputs[0],bs.inputs['Tangent'])
 def stock(name,xyz,y):
  scl=node(nt,'VectorMath',-1334,y);scl.operation='MULTIPLY';scl.inputs[1].default_value=xyz
  ln(src.outputs['Position'],scl.inputs[0])
  n=node(nt,'TexNoise',-1128,y);n.label=name;ln(scl.outputs[0],n.inputs[0])
  n.inputs['Scale'].default_value=1.;n.inputs['Detail'].default_value=3.2;n.inputs['Roughness'].default_value=.561
  return n.outputs['Fac']
 def affine(source,k,b,x,y):
  n=node(nt,'Math',x,y);n.operation='MULTIPLY_ADD';n.inputs[1].default_value=k;n.inputs[2].default_value=b
  ln(source,n.inputs[0]);return n.outputs[0]
 def mix(a,b,g,x,y):
  n=node(nt,'MixRGB',x,y);ln(a,n.inputs[1]);ln(b,n.inputs[2]);n.inputs[0].default_value=g;return n.outputs[0]
 def bump(data,strength,distance,a,x,y):
  b=node(nt,'Bump',x,y);b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=distance
  ln(data,b.inputs['Height'])
  if a is not None:ln(a,b.inputs['Normal'])
  return b.outputs[0]
 slow=stock('轻微板面起伏',(5.2,5.2,6.6),790)
 satinPass=stock('砂带交叠' if not cast else '翻砂凹凸',(16,16,575) if not cast else (231,231,231),380)
 lines=stock('横向抛磨' if not cast else '砂粒',(14.,14.,2806.) if not cast else (789.,789.,789.),-37)
 dust=stock('微小氧化斑点',(221.,221.,209.),-443)
 albedo=mix(mix(lines,dust,.211,-691,-114),mix(slow,satinPass,.816,-692,504),.52,-446,427)
 tint=node(nt,'MixRGB',-141,534);ln(albedo,tint.inputs[0])
 for k,shift in enumerate([-.86 if cast else -.109,.96 if cast else .118]):
  tint.inputs[k+1].default_value=rgba(tuple(min(1.,x*(1+shift))for x in col))
 ln(tint.outputs[0],bs.inputs['Base Color'])
 r=mix(mix(satinPass,lines,.588,-378,135),dust,.153,-149,61)
 fac=.181 if not cast else .461
 ln(affine(r,fac,rough-.5*fac,83,39),bs.inputs['Roughness'])
 n=bump(slow,.32,.00091 if cast else .00085,None,-675,-448)
 n=bump(satinPass,.33,.00287 if cast else .000048,n,-402,-388)
 n=bump(lines,.366,.000503 if cast else .000022,n,-139,-389)
 n=bump(dust,.156,.000437 if cast else .000044,n,118,-339)
 ln(n,bs.inputs['Normal'])
 return m
steelSheet=plaque_alloy('细拉丝不锈钢',(.584,.601,.614),.29,.671,.044)
steelTurn=plaque_alloy('磨光折边',(.647,.657,.661),.182,.31,.045)
brassSheet=plaque_alloy('缎面黄铜',(.731,.451,.183),.323,.618,.107)
brassTurn=plaque_alloy('黄铜抛光阳角',(.819,.536,.197),.218,.174,.147)
antiqueSheet=plaque_alloy('古铜喷砂底',(.183,.143,.081),.594,.088,.048,True)
raisedGold=plaque_alloy('铸铜字面',(.834,.589,.248),.394,.394,.094)
brassDark=plaque_alloy('古铜回折边',(.257,.133,.046),.282,.419,.117)
redSheet=plaque_alloy('氧化着色的红棕铝板',(.358,.08,.043),.392,.464,.21,False,True)
inkBlue=varnish(shade('标牌工艺 · 靛蓝填漆',(.006,.019,.058),.351,.125,.096,.001,.000024),.208,.242)
inkBrown=varnish(shade('标牌工艺 · 棕黑填漆',(.028,.01,.004),.341,.197,.113,.002,.000037),.179,.181)
platePad=shade('标牌工艺 · 退进垫片',(.027,.019,.015),.569,.182,noise=.134,scale=.003,bump=.00016)

_idLineArt=getdata('reliefs')
def plate_art(f,idx,u,v,z,scale,m,depth,tag):
 cu=bpy.data.curves.new(tag,'CURVE')
 cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.502*depth;cu.bevel_depth=min(.000076,depth*.066,scale*.087);cu.bevel_resolution=2
 for path0 in _idLineArt[idx]:
  sp=cu.splines.new('POLY');sp.points.add(len(path0)-1)
  sp.points.foreach_set('co',np.array([(x*scale,y*scale,0,1)for x,y in path0],dtype=np.float32).ravel());sp.use_cyclic_u=True
 cu.materials.append(m)
 o=obj(tag,cu);o.location=f.at(u,v-.462*depth,z);o.rotation_euler=(pi/2,0,f.a)
 return o
def plate_neu(f,u,v,z,w,m,depth,tag):
 for k,c in enumerate('东北大学'):
  plate_art(f,k,u+w*.256*(k-1.5),v,z,w/298,m,depth,tag+' · '+c)
plateSerif=bpy.data.fonts.load(str(here/'LiberationSerif-Bold.ttf'))
jText=varnish(shade('标牌工艺 · 近黑蓝珐琅',(.004,.006,.012),.35,.183,.074,.003,.000018),.168,.207)
def plate_label(f,txt,u,v,z,w,h,m,depth,tag,ff=None):
 # Match the actual inked bounding box, independent of the typeface em square.
 ob=sign(tag,txt,f.at(u,v,z),f.a,h/.703,m,.498*depth,ff)
 p=np.asarray([tuple(p0.co)for p0 in ob.data.vertices])
 mid=(p.min(axis=0)+p.max(axis=0))*.5
 sc=np.array((w,h,depth))/(p.max(axis=0)-p.min(axis=0))
 dx,dz,dv=mid*sc
 ob.scale=tuple(sc);ob.location=f.at(u-dx,v+dv-depth*.452,z-dz)
 return ob
def plate_profile(f,u,v,z,rings,m,front,back):
 # Profile runs from rear to front and follows the polished lip back to the textured field.
 n=len(rings[0]);p=[f.at(u+x,v+y,z+a)for ring in rings for x,y,a in ring];nf=len(rings)-1
 faces=[tuple(reversed(range(n)))];mats=[back]
 for j,k in enumerate(m):
  for a in range(n):
   i=j*n+a;b=j*n+(a+1)%n
   faces.append((i,b,b+n,i+n));mats.append(k)
 faces.append(tuple(range(nf*n,(nf+1)*n)));mats.append(front)
 start=len(B.mi);B.add(p,faces,front);B.mi[start:]=[B.mat.setdefault(k,len(B.mat))for k in mats]
def plate_bolt(f,u,v,z,r,metal,slot=False):
 def circle(rr,a):return [(r*rr*cos(tau*j/48),a*r,r*rr*sin(tau*j/48))for j in range(48)]
 profile=[(1.12,.057),(1.12,-.075),(1.061,-.135),(.968,-.135),(.927,-.098),(.901,-.098),(.901,-.362),(.888,-.41),(.807,-.499),(.675,-.558),(.394,-.588)]
 plate_profile(f,u,v,z,[circle(a,b)for a,b in profile],[platePad,metal,metal,platePad,platePad]+[metal]*5,metal,platePad)
 if slot:
  a=(z*21.69+u*14.832)%pi
  shape(f,[(u+x*r*cos(a)-y*r*sin(a),z+y*r*cos(a)+x*r*sin(a))for x,y in ringbox(1.27,.139,.048)],v-.535*r,r*.076,platePad)
def plate_trim(f,u,v,z,w,h,mat,edge,back,thick=.023,lip=0,bolts=0,slot=False,rad=None):
 # v is the outside of the central face. Connect the back to masonry via a recessed spacer.
 r=rad if rad else min(.008,w*.024,h*.022)
 b=min(r*.53,.0041,thick*.166)
 f(u,(v+thick+back)/2,z-h*.455,w-.045,back-v-thick+.002,h*.91,platePad)
 profile=[(.002,thick),(.00063,thick-.00042),(0.,thick-.00164)]
 if lip:
  o=min(.007,lip*.5)
  profile+=[(b*(1-cos(pi/2*t/7)),b*(1-sin(pi/2*t/7))-o)for t in range(8)]
  profile+=[(lip-b,-o)]+[(lip-b+b*sin(pi/2*t/6),-o+b*(1-cos(pi/2*t/6))) for t in range(1,7)]
  if o-b>.00031:profile+=[(lip,0.)]
 else:
  profile+=[(b*(1-cos(pi/2*t/8)),b*(1-sin(pi/2*t/8)))for t in range(9)]
 rings=[[(x,y,a)for x,a in ringbox(w-2*b0,h-2*b0,max(.0011,r-b0),9)]for b0,y in profile]
 plate_profile(f,u,v,z,rings,[edge,edge,mat]+[edge]*(len(profile)-4),mat,edge)
 if bolts:
  inset=lip+bolts*(1.79 if slot else 2.338)
  for q in (-1,1):
   for j in (-1,1):plate_bolt(f,u+q*(w*.5-inset),v,z+j*(h*.5-inset),bolts,edge,slot)
 report.setdefault('metal_plates',[]).append(dict(p=f.at(u,v,z),angle=f.a,size=[w,h,thick],lip=lip,bolts=int(bool(bolts))*4,material=mat.name))
def plate_border(f,u,v,z,w,h,width,m):
 # Hairline ink border, 0.12 mm proud of the surface.
 p=ringbox(w,h,.006,8);q=ringbox(w-2*width,h-2*width,.006-width,8)
 B.add([f.at(u+x,v-.00013,z+a)for x,a in p+q],[(i,(i+1)%len(p),(i+1)%len(p)+len(p),i+len(p)) for i in range(len(p))],m)
