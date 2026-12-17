"""2025 public drawing, B only. u east, v south. All levels relative to 45.05."""
col('03D  1号综合实验楼 B 座  |  体块、门廊与表皮')
bx=362.10;by=368.96;datum=.52
def lab_ground(x,y):return 352.2<x<433.6 and 269<y<378.6
terra=findmat('清水陶砖 · 红棕')
rmem=make('实验楼 · 浅灰防水保护层',(.43,.425,.4),.709,scale=.91,bump=.0023,noise=(.836,1.196))
reveal=make('实验楼 · 暖灰窗间铝板',(.192,.165,.129),.32,.43,scale=.41,noise=(.88,1.13),bump=.00074)
ceramic=make('实验楼 · 银灰格栅',(.432,.448,.431),.36,.48)
labglass=[greyglass('实验楼 · 反射幕墙 %d'%j,tuple(c*v for c in (.107,.14,.164)),.38)for j,v in enumerate((.72,.89,1,1.11))]
def slab(a,b,c,d,low,high,m):
 assert min(b-a,d-c,high-low)>.0001,(a,b,c,d,low,high)
 box(bx+(a+b)/2,by-(c+d)/2,datum+low,b-a,d-c,high-low,m)
def outside(u,v,a):
 ff=frame(bx+u,by-v,a)
 return lambda x,y,z,w,d,h,m:ff(x,y,z+datum,w,d,h,m)
# X caps at the head of the long slots, cast returns, separate sealed bronze lights.
def glassband(f,start,end,z,top,n,rows,deep=.31,veil=False):
 dx=(end-start)/n;dy=(top-z)/rows
 f((end+start)/2,deep+.083,z,end-start,.087,top-z,metal)
 for j in range(n):
  a=start+(j+.5)*dx
  for k in range(rows):
   b=z+k*dy
   f(a,deep,b+.024,dx-.032,.058,dy-.046,pick(labglass))
   f(a,deep-.033,b+dy*.715,dx,.084,.034,blacksteel)
   if not veil and rows>1:f(a,deep-.026,b+dy-.85,dx,.082,.808,reveal)
  if veil:
   for h in range(8):f(a+(h-3.5)*dx/8,.009,z,.021,.091,top-z,ceramic)
 for j in range(n+1):
  f(start+dx*j,deep-.055,z,.057,.158,top-z,blacksteel)
  if veil:f(start+dx*j,.027,z,.081,.259,top-z,ceramic)
 for k in range(rows+1):
  f((start+end)/2,deep-.058,z+k*dy-.031,end-start,.166,.067,blacksteel)
  if veil:f((start+end)/2,.012,z+k*dy-.04,end-start,.258,.088,ceramic)
def punched(x,y,a,width,h,spans,base=4.66):
 f=outside(x,y,a)
 glassband(f,.065,width-.065,0,base-.03,round(width/1.53),2,.335)
 f(width/2,.197,-.428,width,.484,.719,polished)
 for j in range(0,int(width),6):f(j+.221,.21,0,.444,.573,base,polished)
 z=base
 for lo,hi,n,l,r,rows in spans:
  if lo>z:f(width/2,.277,z,width,.553,lo-z,terra)
  for u,t in [(0,l),(width-r,width)]:f((u+t)/2,.276,lo,t-u,.551,hi-lo,terra)
  step=(width-l-r)/n;ww=step*.703
  for j in range(n):
   mid=l+(j+.5)*step
   f(mid-step/2+.071*step,.276,lo,.144*step,.552,hi-lo,terra)
   f(mid+step/2-.071*step,.276,lo,.144*step,.552,hi-lo,terra)
   glassband(f,mid-ww/2,mid+ww/2,lo,hi,1,rows,.344)
   f(mid,.132,lo,ww,.391,.054,zinc)
   for k in [-1,1]:f(mid+k*ww*.485,.132,lo,.05,.385,hi-lo,blacksteel)
  z=hi
 f(width/2,.278,z,width,.554,h-z,terra)
def roofplate(a,b,c,d,z,ends=(1,1,1,1),m=terra):
 slab(a+.024,b-.024,c+.024,d-.024,z-1.138,z-.747,rmem)
 for l,(x,y,ang,w) in zip(ends,[(a,d,0,b-a),(b,d,pi/2,d-c),(b,c,pi,b-a),(a,c,-pi/2,d-c)]):
  if not l:continue
  f=outside(x,y,ang)
  f(w/2,.109,z-.787,w,.216,.717,m)
  f(w/2,.121,z-.071,w+.069,.326,.071,zinc)
  for j in range(1,round(w/1.6)):f(j*w/round(w/1.6),.121,z,.019,.326,.007,blacksteel)
def solid(a,b,c,d,h):slab(a+.445,b-.445,c+.445,d-.445,-.46,h-1.058,blacksteel)
solid(0,35.9,0,54,39.15)
punched(0,54,0,20.4,39.15,[(5.72,9.03,10,2.57,1.55,1),(10.87,18.97,10,2.57,1.55,2),(20.51,37.16,10,2.57,1.55,4)])
punched(0,0,-pi/2,54,39.15,[(5.78,9.11,19,9.78,2.76,1),(11.2,18.99,19,9.78,2.76,2),(20.59,37.08,21,3.55,6.23,4)])
punched(35.9,0,pi,35.9,39.15,[(5.55,18.81,16,1.98,3.36,3),(20.56,37.18,16,1.98,3.36,4)])
punched(35.9,54,pi/2,54,39.15,[(5.46,18.91,23,1.78,5.29,3),(20.73,37.02,23,1.78,5.29,4)])
glassband(outside(0,54,0),20.4,35.9,0,38.47,10,16,.283)
roofplate(0,35.9,0,54,39.15)
# Projecting red bay over the recessed entrance.
slab(20.40,32.60,53.87,56.514,9.79,38.26,terra)
slab(20.40,32.60,54.001,57,9.79,10.718,terra)
slab(20.40,32.60,54.001,57,37.482,39.08,terra)
for l,r in [(20.4,21.497),(31.51,32.6)]:slab(l,r,56.496,57,10.718,37.482,terra)
f=outside(0,57,0);glassband(f,21.497,31.51,10.717,37.486,8,6,.253)
for j in range(9):f(21.497+j*1.2516,.091,10.718,.124,.287,26.764,ceramic)
roofplate(20.4,32.6,54,57,39.15,(1,1,0,1))
textmesh('实验楼 · 西南角楼号','B',bx-.043,by-51.36,datum+35.69,-pi/2,2.28,snow,.038)
textmesh('实验楼 · 西南角座号','座',bx-.028,by-52.61,datum+35.57,-pi/2,.94,snow,.027)
flush('B 座 · 八层西翼与挑窗',.003)
solid(51.7,66.5,0,76.6,29.55)
for x,y,a in [(51.7,0,-pi/2),(66.5,76.6,pi/2)]:
 punched(x,y,a,76.6,29.55,[(5.95,13.277,35,4.5,1.73,2),(15.44,27.116,39,1.99,1.73,3)])
for x,y,a in [(51.7,76.6,0),(66.5,0,pi)]:
 punched(x,y,a,14.8,29.55,[(6.073,13.37,2,8.49,2.629,2),(15.35,27.119,2,8.49,2.629,3)])
roofplate(51.7,66.5,0,76.6,29.55)
flush('B 座 · 六层东翼与竖向深窗',.003)
# North loading recess and central tiered atrium. Step roofs have their own membranes and rooflights.
def skylight(a,b,v,h):
 slab(a,b,v-.896,v+.896,h-.747,h-.464,ceramic)
 def line(x):return [(bx+x,by-v-t,datum+h+z)for t,z in [(-.89,-.466),(-.46,.87),(.885,-.466)]]
 B.add(line(a)+line(b),[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2)],labglass[3])
 for j in range(12):
  p=line(a+j*(b-a)/11)
  for q,r in zip(p,p[1:]):cyl(q,r,.035,ceramic,8)
 for q,r in zip(line(a),line(b)):cyl(q,r,.041,ceramic,8)
for v,t,h,low,rows in [(8.9,27.4,29.55,.0,10),(27.4,44.51,24.1,0,9),(44.51,53.21,19.60,0,7),(53.21,68.05,15.1,5.04,4)]:
 slab(36.283,51.724,v+.336,t-.431,low,h-.969,metal)
 glassband(outside(35.9,t,0),.022,15.8,low,h-.55,11,rows,.25,True)
 glassband(outside(35.9,v,-pi/2),.011,t-v,low,h-.55,round((t-v)/1.38),rows,.24,True)
 roofplate(35.9,51.7,v,t,h,(1,0,0,1),ceramic)
 if t==27.4:glassband(outside(51.7,v,pi),0,15.8,.06,h-.65,12,10,.27)
 else:
  for vv in ([v+4.45]if t<65 else [v+3.93,v+7.19,v+10.45]):skylight(38.11,49.514,vv,h)
slab(30.65,51.7,53.21,68.05,-.331,4.99,blacksteel)
for u,v,a,length in [(30.65,54,-pi/2,14.05),(30.65,68.05,0,21.05)]:
 f=outside(u,v,a);glassband(f,0,length,0,4.96,round(length/1.31),2,-.158)
 for j in range(4):
  mid=length*.5+(j-1.5)*1.221
  f(mid,-.261,.009,1.204,.069,2.891,blacksteel)
  f(mid,-.302,.116,1.113,.026,2.644,labglass[2])
  f(mid+(-1)**j*.467,-.383,.73,.039,.071,1.169,railmat)
slab(23.95,51.7,57,71.8,5.014,5.4,blacksteel)
slab(24.168,51.501,57.09,71.61,5.4,5.411,zinc)
for j in range(38):
 u=24.325+j*.73;slab(u-.361,u+.361,57.02,71.77,4.96,5.017,reveal)
 if j%3==0:slab(u-.033,u+.033,68.512,71.27,4.946,4.961,diffuser)
for x in [25.35,31.72,40.95,50.21]:
 tube(bx+x,by-70.39,.163,.136,datum+4.835,blacksteel,26)
 tube(bx+x,by-70.39,.163,.195,.379,gran,26)
# Small enclosed link at the east wing; floors 1-2 open below.
slab(46.437,51.7,68.05,76.59,9.71,10.086,ceramic)
slab(46.437,51.7,68.05,76.59,14.363,14.80,ceramic)
for x,v,a,l in [(46.437,68.05,-pi/2,8.54),(46.437,76.59,0,5.263)]:
 glassband(outside(x,v,a),0,l,10.06,14.395,round(l/1.185),2,.169)
flush('B 座 · 三级采光厅、架空连廊、雨篷与入口',.004)

run('labfinish')
