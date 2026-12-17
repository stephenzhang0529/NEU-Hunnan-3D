def curtain(x,y,a,w,z,h,n,rows,mat=metal):
 f=frame(x,y,a);dx=w/n;dz=h/rows
 f(0,.16,z,w,.16,h,black)
 for i in range(n):
  u=-w/2+dx*(i+.5)
  for j in range(rows):
   f(u,.061,z+dz*j,dx-.035,.048,dz-.03,pick([glass[0],glass[1],glass[2],glass[1],glass[0]]))
 for i in range(n+1):f(-w/2+dx*i,0,z,.077,.2,h,mat)
 for j in range(rows+1):f(0,-.012,z+dz*j,w,.168,.073,mat)
def stairs(x,y,a,w,d,h,n):
 f=frame(x,y,a)
 for i in range(n):f(0,(i+.5)*d/n,0,w,d/n-.005,(i+1)*h/n,stone)
 for u in [-w/2,w/2]:
  for i in range(n):f(u,(i+.5)*d/n,0,.29,d/n,(i+1)*h/n+.16,gran)
def crest(x,y,z,a,r):
 f=frame(x,y,a)
 f(0,0,z-1.22*r,2.44*r,.3,2.44*r,dkbr)
 for v in [-1.17,1.17]:
  f(v*r,-.18,z-1.21*r,.085*r,.26,2.42*r,bronze);f(0,-.18,z+(v-.04)*r,2.3*r,.26,.085*r,bronze)
def plant(x,y,z,w,d,n=5):
 for i in range(n):
  px=x+U(-w*.39,w*.39);py=y+U(-d*.37,d*.37)
  box(px,py,z,3.25,1.65,1.04,cap);box(px,py,z+1.04,3.1,1.55,.08,white)
  for k in [-.77,.77]:
   tube(px+k,py,z+1.12,.58,.05,metal,18)
   tube(px+k,py,z+1.17,.12,.03,cap)
  for j in range(5):box(px,py-.83,z+.18+.15*j,3,.04,.043,zinc)
def rim(p,z,h,m,th=.35):
 p=p+[p[0]];path(p,z,th,h,m,.13);path(p,z+h,th+.074,.067,cap,.16)
def windows(f,u,z,w,h,quality=False):
 f(u,.55,z,w,.13,h,pane());f(u,.46,z,w,.11,.11,metal);f(u,.46,z+h-.10,w,.11,.10,metal)
 for v in [-w/2+.046,w/2-.046]: f(u+v,.454,z,.085,.136,h,metal)
 f(u,.19,z-.045,w+.12,.69,.095,cap)
 if quality:
  f(u,.466,z+.82,w,.082,.046,metal)
  f(u,.495,z+h-.23,w,.095,.1,cap)
  f(u,.05,z+h-.052,w,.62,.052,stone)
  f(u,.46,z,.057,.13,h,metal)
  if R.random()<.49:f(u,.413,z+h-U(.45,1.1),w-.15,.056,.116,cap)
def libwall(x,y,a,w,cols,z0,levels,hero=True):
 f=frame(x,y,a);step=5.59;dx=w/cols;ww=dx*.746
 for j in range(levels):
  z=z0+j*step
  f(0,.423,z,w,.846,.93,brick);f(0,.423,z+4.87,w,.846,.72,brick)
  for i in range(cols+1):
   u=(i-cols/2)*dx
   f(u+((1 if i==0 else -1)*.25*(dx-ww) if i in (0,cols) else 0),.423,z+.93,(dx-ww)*(.5 if i in (0,cols) else 1),.846,3.94,brick)
  for i in range(cols):
   u=(i+.5-cols/2)*dx
   if j==levels-1:
    f(u,.25,z+.9,ww,.63,.11,cap)
    if i%4!=1:f(u+.2*ww,.465,z+.93,ww*.44,.92,3.94,terra)
   else:windows(f,u,z+.93,ww,3.94,hero)
 f(0,.385,z0+step*levels,w,.96,.135,zinc)
col('01  图书馆  |  主体与天窗')
lx,ly=34,200
for side in [-1,1]:
 cy=ly+side*31
 box(lx,cy,.07,91.25,29.24,24.72,dkbr)
 box(lx,cy,24.79,91.4,29.4,.21,roof)
 for k in [-1,1]:
  box(lx+k*15,cy,25,1.15,29,3.62,brick)
  box(lx+k*20,cy,25,7.4,18,2.54,stone);box(lx+k*20,cy,27.54,7.8,18.3,.16,cap)
  plant(lx+k*33,cy,25,17,25,7)
 for j in range(12):box(lx,cy-13+j*2.33,25,91,.044,.018,cap)
 a=0 if side==-1 else pi;yy=ly+side*46.5;f=frame(lx,yy,a)
 for k in [-1,1]:
  f(k*43.965,.435,.09,5.07,.87,30.27,brick)
  f(k*43.965,.435,30.36,5.12,1.09,.135,zinc)
  libwall(*localpt(lx,yy,a,k*24.45,0),a,34,8,8,4)
  f(k*6.74,.446,8,1.46,.892,22.36,brick)
  f(k*4.09,.4,8,1.31,.8,22.36,brick)
  f(k*26.86,1.03,.12,29.17,1.07,6.92,brick)
  f(k*26.86,.42,6.97,29.17,1.15,1.04,brick)
  for v in [-8,-3,3,8]:
   for h in range(11):f(k*26.86+v,.476,1+h*.32,1.5,.07,.08,dkbr)
 f(0,.4,29,15,.8,1.36,brick);f(0,.42,30.36,15,1.05,.135,zinc)
 for j in [8,13.58,24.76]:f(0,.49,j,14.95,.89,1.52,brick)
 f(0,.756,8,13,.18,16.7,glass[3])
 f(0,1.07,7.53,83.02,2,.463,terra)
 f(0,-1.2,6.72,82.6,4.62,.801,stone)
 f(0,-3.519,6.8,82.64,.084,.64,cap)
 f(0,.343,.05,82,7.254,.948,pave)
 curtain(*localpt(lx,yy,a,0,.33),a,24.54,.99,5.8,16,2)
 for k in range(-5,6):
  f(k*1.49,.163,1,.064,.16,3.48,cap);f(k*1.49+.17,.04,1.95,.054,.05,1.29,cap)
 f(0,.14,4.45,15.4,.25,.14,cap)
 for k in [-1,1]:f(k*10.9,-.55,1,.67,2.2,5.8,brick)
 crest(*localpt(lx,yy,a,0,.11),19.93,a,2.15)
 stairs(*localpt(lx,yy,a,0,-6.65),a,55,3.35,.998,7)
 for k in [-1,1]:
  for side2 in [-1,1]:
   f(k*17+side2*.45,-5.4,1.52,.059,2.39,.074,cap)
   for g in [-1,0,1]:f(k*17+side2*.45,-5.4+g*.99,.49,.051,.051,1.07,cap)
 flush('南北阅览楼与飞檐 '+('南' if side<0 else '北'),.022)
 a=pi/2 if side==1 else -pi/2;xx=lx+side*46.5;f=frame(xx,ly,a)
 for k in [-1,1]:
  libwall(*localpt(xx,ly,a,k*30.62,0),a,24.8,6,2.41,5)
  for u,w in [(17.05,3.1),(44.74,3.52)]:f(k*u,.39,.06,w,.78,30.30,brick)
  f(k*31,.42,30.36,31,.96,.135,zinc)
  f(k*31,.434,.08,31,.868,2.34,brick)
  f(k*31,5.4,25,30,.28,3.42,brick)
  f(k*15.91,18,.12,.82,36,30.2,brick)
  f(k*15.91,18,30.32,.89,36,.143,zinc)
  for j in range(4):
   for i in range(14):
    f(k*15.485,4.2+i*.174,4.05+j*5.59,.047,.086,2.62,dkbr)
  f(k*10.8,.41,.1,9.92,.81,10.67,brick)
 f(0,.42,4.16,12,.84,6.63,brick);f(0,5.8,10.79,31,11.6,.13,cap)
 curtain(*localpt(xx,ly,a,0,.08),a,11.61,.1,4.15,9,1)
 curtain(*localpt(xx,ly,a,0,11.48),a,31,10.88,17.6,16,5)
 f(0,-.83,4.21,27,3.44,.74,stone);f(0,-2.61,4.29,27,.12,.62,cap)
 f(0,.27,11.85,31,.08,.079,metal)
 for j in range(29):f(j-14,.27,10.92,.032,.032,.95,metal)
 crest(*localpt(xx,ly,a,0,-.041),7.8,a,1.57)
 flush('东西玻璃中庭 '+('东' if side==1 else '西'),.019)
box(lx,ly,.06,67.8,31.8,26.31,glass[3])
for j in range(23):
 x=lx-34.5+j*3
 box(x,ly,26.36,.46,31,2.14,stone);box(x,ly,28.42,2.59,31,.25,white)
 box(x+1.5,ly,27.74,.5,31,.26,glass[1])
for j in [-1,1]:box(lx,ly+j*14,27.4,70,1.2,1.4,cap)
flush('Y 型梁与连续天窗')
col('02  四大学馆  |  庭院与连廊')
def faculty(p,z,kind):
 if area(p)<0:p=p[::-1]
 center=(sum(x for x,y in p)/len(p),sum(y for x,y in p)/len(p))
 name=['文管','信息','建筑','生命'][kind]
 for i,((x,y),(X,Y)) in enumerate(zip(p,p[1:]+p[:1])):
  w=hypot(x-X,y-Y);a=atan2(Y-y,X-x);x,y=(x+X)/2,(y+Y)/2
  f=frame(x,y,a);d=15.75
  f(0,d/2+.74,.1,w-1.86,d,z-.2,glass[3])
  f(-w*.5+.42,.1,.1,.85,.94,z,white if kind in [2,3] else dkbr);f(0,d/2+.16,z-.11,w+.32,d+.5,.25,roof)
  for v in [.24,d]:
   f(0,v,z,w+.28,.32,.76,cap);f(0,v,z+.76,w+.42,.51,.07,zinc)
  for side in [0,1]:
   v=0 if side==0 else d+.82
   g=frame(*localpt(x,y,a,0,v),a+side*pi)
   n=max(2,round(w/4.16));step=w/n;floors=[5,5,5,6][kind];h=z/floors
   for j in range(floors):
    zz=h*j
    for k in range(n):
     u=(k+.5)*step-w/2;g(u,.49,zz+.09,step-.025,.22,h-.09,pane())
     g(u-step/2,.21,zz,.083,.49,h,metal);g(u,.187,zz,.059,.38,h,metal)
    g(0,.21,zz+.87,w,.25,.073,metal)
    if kind==0:
     g(0,.04,zz,w+.4,.91,.65,white if j>0 else zinc)
     g(0,.07,zz+.65,w+.48,.98,.11,cap)
    elif kind==1:
     for q in [-1,1]:g(q*(w*.378),.044,zz+.08,w*.25,.91,2.69,dkbr)
     g(0,.12,zz+.11,w*.51,.69,2.15,stone)
     g(0,-.06,zz+.017,w+.43,1.13,.194,cap)
     g(0,.12,zz+2.8,w,.41,.119,zinc)
    else:
     m=white if kind==2 or j>=4 else brick
     if j==0 and kind==2:
      for k in range(n//2):g((2*k+1)*step-w/2,0,0,.94,1.67,h,brick)
     else:
      g(0,.09,zz,w+.23,.7,1.16,m);g(0,.09,zz+h-.83,w+.23,.7,.84,m)
      for k in range(n):
       u=(k+.5)*step-w/2
       g(u-step*.5,.085,zz+1.16,1.08 if kind==2 else 1.28,.71,h-1.99,m)
       g(u,.04,zz+1.124,step-1,.85,.091,cap)
       if kind==2 and k%5==1:
        g(u,-.48,zz+1.19,step*.63,1.26,.22,terra);g(u,-.49,zz+h-1,step*.63,1.27,.21,terra)
        g(u-.285*step,-.48,zz+1.24,.21,1.27,h-2.12,terra)
   if kind in [0,3]:
    count=max(2,round(w/(1.67 if kind==0 else 2.4)))
    for k in range(count):
     u=(k+.5)*w/count-w/2
     if kind==0:g(u,-.35,0 if k%2 else 4.1,.36,.93,z if k%2 else z-4.1,terra)
     else:g(u,-.08,4*h,.71,.59,2*h+.36,white)
   g(0,0,z-.46,w+.26,.93,.67,[dkbr,dkbr,white,white][kind])
  if w>19:
   plant(*localpt(x,y,a,0,7.8),z+.14,max(w-18,5),8,max(2,int(w/10)))
   for k in range(1,4):f(0,3.8*k,z+.17,w,.11,.09,cap)
 flush(name+'学馆 · 围合庭院')
def court(x,y,w,d,z,k,a=0):faculty(rect(x,y,w,d,a),z,k)
faculty([(-194,46),(-122,46),(-122,102),(-146,132),(-168,122),(-194,117)],23,0)
faculty([(-144,172),(-125,148),(-108,102),(-64,102),(-64,172)],19.7,0)
court(160.5,263.5,65,65,22.4,1);court(207.6,313,67,67,25.6,1)
court(-164,316,59,65,25,2,-.34);court(-94,272,60,60,20,2)
exec(compile(open('life.py').read(),'life.py','exec'))
for x,y,w,d,h in [(-125,118,10,19,15),(-128,299,24,19,19),(181,293,22,19,23)]:
 box(x,y,4,w,d,h-4,glass[1]);box(x,y,h,w,d,.38,cap)
 for j in range(4):box(x,y,4+j*(h-4)/4,w+.3,d+.3,.21,zinc)
flush('连廊')
col('03  生活区  |  宿舍、食堂与教学楼')
def block(x,y,w,d,z,levels,m,name,style=0):
 box(x,y,.01,w-1.3,d-1.3,z-.16,m)
 box(x,y,z-.16,w-.48,d-.48,.19,roof);rim(rect(x,y,w-.2,d-.2),z,.86,m)
 for a,l,v in [(0,w,d),(pi,w,d),(pi/2,d,w),(-pi/2,d,w)]:
  f=frame(*localpt(x,y,a,0,-v*.5),a)
  n=max(2,round(l/3.62));dx=l/n;h=z/levels
  for j in range(levels):
   zz=j*h;mat=stone if j==0 and style!=2 else m
   f(0,.365,zz,l,.73,1.1,mat);f(0,.365,zz+h-.57,l,.73,.57,mat)
   f(0,0,zz+.059,l+.06,.064,.046,cap)
   for i in range(n):
    u=(i+.5-n/2)*dx;ww=dx*(.35 if style==2 else .542)
    f(u,.48,zz+.96,ww+.07,.19,h-1.47,pane())
    f(u,.33,zz+1.1,.065,.16,h-1.67,metal)
    f(u,.33,zz+h-1.12,ww,.16,.073,metal)
    f(u,.12,zz+1.08,ww+.1,.77,.09,cap)
    for k in [-1,1]:f(u+k*(ww+dx)*.25,.365,zz+1.1,(dx-ww)*.5,.73,h-1.67,mat)
    if style==1 and i%4==2 and j:
     f(u+dx*.415,-.07,zz,1,.42,h,stone)
     f(u+dx*.415,-.29,zz+1.3,.75,.11,.76,zinc)
     for g in range(4):f(u+dx*.415,-.36,zz+1.31+g*.18,.8,.075,.07,white)
  if l>28 and a in (0,pi):
   f(0,-.082,.16,5,.3,h-.7,glass[0]);f(0,-1.29,h-.53,7.47,2.76,.28,cap)
   for q in [-2,-1,0,1,2]:f(q,-.28,.16,.1,.12,h-.71,metal)
   for j in range(3):f(0,-1,.01,7,2.42-j*.42,.09+.112*j,gran)
 if w>24:
  for k in [-1,1]:
   box(x+k*w*.289,y,z,5.57,5.79,2.38,m);box(x+k*w*.289,y,z+2.38,5.72,5.95,.174,cap)
  plant(x,y,z+.04,w*.8,d*.6,3)
 flush(name)
dorms=[(-220,-230,126,72),(-374,-232,126,72),(-373,-123,126,72),(277,-129,113,86),(277,-246,113,78),(275,-354,118,70)]
for ii,(x,y,w,d) in enumerate(dorms):
 nm='学生公寓 %02d'%(ii+1)
 for k in [-1,1]:
  if k>0:block(x,y+d/2-8,w,16,21.4,6,brick,nm+' · 北翼',1)
  else:
   gap=11.8
   for q in [-1,1]:
    block(x+q*(w+gap)/4,y-d/2+8,(w-gap)/2,16,21.4,6,brick,nm+' · 南翼分座',1)
    for i in range(7):box(x+q*(gap/2+.12),y-d/2+1.14+i*2.308,.1,.63,.261,21.45,terra)
  block(x+k*(w/2-8),y,16,d-32,21.4,6,dkbr,nm+' · 侧翼',1)
  for q in [-1,1]:box(x+q*11,y+k*(d/2-5),.08,7,15,22,terra)
 box(x,y,0,w-31,d-31,.039,pave);box(x,y,.04,w-47,d-46,.06,lawn)
 flush(nm+' · 内院')
for j in range(3):
 for k in range(2):block(214+k*101,-422-46*j,66,19,34,10,dkbr,'人才公寓 %d'%(2*j+k+1),1)
def gable(x,y,w,d,z,r,m,a=0):
 B.add([(*localpt(x,y,a,u,v),z+h) for u in [-w*.5,w*.5] for v,h in [(-d/2,0),(d/2,0),(0,r)]],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],m)
for j in range(4):
 x=[-227,-225,-215,-238][j];y=-144+21*j;w=[124,139,119,111][j]
 f=frame(x,y)
 box(x,y,0,w,20.4,15.6,terra);gable(x,y,w+.82,21.2,15.6,2.9,terra)
 for side in [-1,1]:
  a=pi/2*side;g=frame(x+w*.5*side,y,a)
  for k in range(7):
   g(k*3-9,-.12,0,2.52,.38,16-.43*abs(k-3),glass[0])
   g(k*3-9,-.63,0,.48,1.27,15.85-.39*abs(k-3),brick)
  for k in range(int(w/4)):
   f(k*4-w/2+2,side*10.22,.1,3.75,.21,3.72,pane())
   f(k*4-w/2+2,side*10.4,0,.31,.66,15.78,brick)
  for k in range(4):box(x,y+side*(2+2.2*k),18.53-.27*(2+2.2*k),w,.068,.105,dkbr)
flush('学生生活服务中心 · 四列折坡屋面')
for part in ['academic','center']:exec(compile(open(part+'.py').read(),part+'.py','exec'))
for x,y,w,d,h,n,nm in [(403,430,45,59,12,3,'校医院 · 实验楼'),(411,-308,27,37,9,2,'物管中心'),(409,-356,14,16,8,2,'服务用房'),(401,-153,42,66,10,2,'东侧配套')]:block(x,y,w,d,h,n,stone,nm)
col('05  东门  |  校名石与砖柱')
for dy in [-18.75,-8.2,8.2,18.75]:
 x,y=414,200+dy;h=7.85 if abs(dy)<10 else 6.26
 box(x,y,.08,2.37,2.37,h,oldbr)
 for t,w,hh,m in [(.02,3,.35,gran),(.37,2.81,.89,stone),(1.26,2.93,.13,gran),(1.39,2.69,.17,stone),(h-.28,2.5,.16,dkbr),(h-.12,2.84,.13,stone),(h,3.03,.12,gran),(h+.12,2.63,.48,stone),(h+.6,2.84,.12,gran),(h+.72,3.14,.13,stone),(h+.85,3.19,.087,cap),(h+.937,2.74,.32,dkbr),(h+1.26,2.87,.09,gran)]:box(x,y,t,w,w,hh,m)
 for a in [0,pi/2,pi,pi*1.5]:
  f=frame(x,y,a)
  for g in [-1,1]:
   for u,v,w in [(.98,-1.20,.289),(.75,-1.24,.127),(.59,-1.201,.083)]:f(u*g,v,1.57,w,.23,h-1.9,terra if u==.75 else dkbr)
  for t in [1.71,h-.57,h-.77]:f(0,-1.24,t,1.66,.22,.143,dkbr)
  for k in range(8):
   f((k-3.5)*.34,-1.37,h+.135,.147,.228,.34,gran);f((k-3.5)*.34,-1.47,h+.42,.228,.213,.171,stone)
  for k in [-1,0,1]:f(.98*k,-1.27,h+1.35,.45,.26,.17,gran)
box(427,200,.03,4.1,15,.21,stone);box(427,200,.24,3.69,14.56,.095,edgegrass)
box(427,200,.31,1.53,10.78,1.92,gran)
for side in [-1,1]:
 for i in range(19):
  y=200+side*(9.7+i*.205)
  box(413,y,.17,.072,.079,1.93,cap)
 for j in range(3):box(413,200+side*11.57,.24+j*.86,.084,3.85,.107,zinc)
 box(414,200+side*30.7,.01,1.8,21,1.32,dkbr);box(414,200+side*30.7,1.33,1.92,21,.1,gran)
 for i in range(84):box(414,200+side*(20.2+.25*i),1.42,.053,.053,1.25,metal)
 box(414,200+side*30.7,2.47,.07,21,.063,metal)
flush('东门 · 校名石与砖柱',.018)
for side in [-1,1]:
 x=34+side*63
 box(x,451,.08,67,11,4.92,dkbr);box(x,451,5,68,12,.32,gran)
 curtain(x,445.35,0,61,.15,4.44,25,2)
 flush('北门 · 门房')
