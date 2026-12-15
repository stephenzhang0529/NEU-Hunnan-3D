# Slip-cast brick veneer, broken edges and a second scale of pores over ceramic grain
def detailmat(m):
 nt=m.node_tree;L=nt.links.new
 def n(k,x,y):
  a=nt.nodes.new('ShaderNode'+k);a.location=(x,y);return a
 bs=next(j for j in nt.nodes if j.type=='BSDF_PRINCIPLED')
 src=bs.inputs[0].links[0].from_socket
 normal=bs.inputs['Normal'].links[0].from_socket
 geo=n('NewGeometry',-1290,-623)
 noise=n('TexNoise',-1029,-688);noise.inputs['Scale'].default_value=228;noise.inputs['Detail'].default_value=4;noise.inputs['Roughness'].default_value=.69
 L(geo.outputs['Position'],noise.inputs[0])
 bp=n('Bump',-278,-423);bp.inputs['Strength'].default_value=.67;bp.inputs['Distance'].default_value=.00174
 L(noise.outputs[0],bp.inputs['Height']);L(normal,bp.inputs['Normal']);L(bp.outputs[0],bs.inputs['Normal'])
 ramp=n('ValToRGB',-709,-680);ramp.color_ramp.elements[0].position=.32;ramp.color_ramp.elements[0].color=(.20,.17,.16,1)
 ramp.color_ramp.elements[1].position=.57;ramp.color_ramp.elements[1].color=(1.31,1.23,1.19,1)
 ramp.color_ramp.elements.new(.426).color=(.77,.72,.7,1)
 L(noise.outputs['Fac'],ramp.inputs[0])
 mix=n('MixRGB',-257,459);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.61;L(src,mix.inputs[1]);L(ramp.outputs[0],mix.inputs[2]);L(mix.outputs[0],bs.inputs[0])
 L(noise.outputs[0],bs.inputs['Roughness'])
for m in fired+[oldbr,dkbr,gran]:detailmat(m)
def cutbrick(f,u,v,z,w,h,depth,m):
 # Rounded-off arris: a recessed bed, four sides and four bevel strips
 f(u,v-depth/2+.001,z,w,depth,h,m)
mortar=make('砂浆 · 亚灰',(.176,.148,.123),.86,noise=(.28,1.7),scale=.005,bump=.0022)
def brickface(x,y,a,spans,name,dim=1):
 f=frame(x,y,a);ct=0
 for l,r,z,h,v in spans:
  f((l+r)/2,v-.0035,z,r-l,.008,h,mortar)
  for j in range(ceil(h/.076)):
   t=z+j*.076+.004;hh=min(h+z-t,.068)
   if hh<.011:continue
   u=l-.125*(j%2)
   while u<r:
    u0=max(l,u+.004);u1=min(r,u+.245)
    if u1-u0>.013:
     dep=U(.014,.021)
     f((u0+u1)*.5,v-dep*.5-.005,t,u1-u0,dep,hh,pick(fired[0:dim]))
     ct+=1
    u+=.25
 flush(name,.0017)
 return ct
col('11B  近景砌筑  |  校门与文管')
extra=0
for dy in [-18.75,-8.2,8.2,18.75]:
 h=7.85 if abs(dy)<10 else 6.26
 for a in [0,pi,pi/2,-pi/2]:
  extra+=brickface(414,200+dy,a,[(-.547,.547,1.874,h-2.66,-1.185)],'门柱 · 内凹砖面',3)
for u in [i*72/43-194+36/43 for i in range(43)]:
 extra+=brickface(u,46,0,[(-.18,.18,.16 if round((u+194)*43/72-.5)%2 else 4.11,22.77 if round((u+194)*43/72-.5)%2 else 18.87,-.815)],'文管学馆 · 竖向陶砖',7)
for u in [i*56/34+46+28/34 for i in range(34)]:
 extra+=brickface(-122,u,pi/2,[(-.18,.18,.16 if round((u-46)*34/56-.5)%2 else 4.11,22.77 if round((u-46)*34/56-.5)%2 else 18.87,-.815)],'文管学馆 · 东面陶砖',7)
print('EXTRA BRICKS',extra,flush=True)
# On the return faces of the narrow terracotta piers the bond continues around the corner.
wrap=0
for i in range(34):
 y=46+(i+.5)*56/34;lo=.16 if i%2 else 4.11
 if i<23:
  wrap+=brickface(-122,y-.18,0,[(.047,.818,lo,22.77 if i%2 else 18.87,0)],'文管 · 砖肋转角',7)
print('PIER RETURNS',wrap,flush=True)
