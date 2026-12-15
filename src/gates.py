# Site anchors from the athletics approach and the gap between the two western residence courts.
col('05B  沈营大街  |  西门')
brickm=[make('门楼 · 陶砖 %02d'%j,tuple(c*t for c in (.333,.083,.04)),.69,scale=.082,bump=.0018,noise=(.78,1.28))for j,t in enumerate([.77,.894,.953,1.04,1.166])]
joint=make('门楼 · 灰缝',(.315,.28,.25),.83)
blacksteel=make('门楼 · 深灰氟碳铝板',(.057,.066,.072),.322,.47,scale=.36,noise=(.908,1.092),bump=.00025)
polished=make('门楼 · 花岗岩勒脚',(.179,.17,.153),.32,.125,scale=.023,noise=(.27,1.86),bump=.00085)
palegold=make('西侧入口 · 亚光钛金',(.68,.474,.202),.29,.81)
hazard=make('地面暖黄',(.754,.453,.063),.521)
diffuser=make('嵌入灯罩',(.906,.815,.664),.21,emit=.55)
wood=findmat('防腐木')
def brickpost(x,y,w,d,h):
 box(x,y,.121,w-.05,d-.05,h-.127,joint)
 box(x,y,.121,w+.046,d+.05,.32,polished)
 for j in range(int((h-.44)/.076)):
  z=.44+j*.076
  for k in [-1,1]:
   for side,length in [(False,w),(True,d-.059)]:
    a=-length*.5
    while a<length*.5-.012:
     b=min(length*.5,a+(.123 if a==-length*.5 and (j+side)%2 else .246));l=b-a-.007
     if l>.008:
      if side:box(x+k*(w/2-.015),y+(a+b)/2,z,.03,l,.068,pick(brickm))
      else:box(x+(a+b)/2,y+k*(d/2-.015),z,l,.03,.068,pick(brickm))
     a=b
 box(x,y,h-.075,w+.072,d+.064,.106,gran);box(x,y,h+.023,w+.11,d+.091,.036,blacksteel)
def fence(x,a,b,h=1.782):
 n=max(1,round((b-a)/2.72));pitch=(b-a)/n
 box(x,(b+a)/2,-.185,.314,b-a,.571,polished)
 box(x,(b+a)/2,.388,.37,b-a,.052,gran)
 for k in range(n+1):
  y=a+pitch*k;box(x,y,.425,.088,.087,h-.4,blacksteel);box(x,y,h,.113,.113,.041,cap)
  if k==n:continue
  for t in [.552,h-.105]:box(x,y+pitch/2,t,.062,pitch,.042,blacksteel)
  for j in range(1,19):box(x,y+pitch*j/19,.46,.044,.023,h-.474,blacksteel)
def cabin(x,y,d,w,top):
 box(x,y,-.18,d+.187,w+.185,.325,polished);box(x,y,.135,d+.29,w+.29,.158,gran);box(x,y,.292,d,w,.652,dkbr)
 box(x,y,.915,d+.11,w+.13,.105,gran)
 box(x,y,top-.56,d+.148,w+.139,.547,blacksteel)
 box(x,y,top-.628,d+.25,w+.25,.076,zinc)
 box(x,y,top-.014,d+.28,w+.28,.085,cap)
 box(x,y,1.021,d-.263,w-.268,top-1.47,metal)
 for k in [-1,1]:
  for turn,ln,dp in [(0,w,d),(pi/2,d,w)]:
   f=frame(x,y,turn);n=max(3,round(ln/.77));pitch=ln/n
   for j in range(n):
    u=-ln*.5+pitch*(j+.5)
    f(k*(dp*.5-.033),u,1.032,.03,pitch-.027,top-1.627,glasses[(j+1)%4])
    f(k*(dp*.5-.027),u-pitch/2,1,.102,.048,top-1.528,metal)
   for z in (1.031,top-1.013,top-.659):
    f(k*(dp*.5-.006),0,z,.079,ln,.046,blacksteel)
 for j in range(6):box(x-d/2-.096,y,top-.511+.068*j,.07,w+.1,.018,zinc)
 # Side door
 box(x+.12,y-w*.5-.079,.287,.955,.118,top-.765,blacksteel)
 box(x+.12,y-w*.5-.148,1,.849,.022,top-1.811,glasses[1])
 box(x+.407,y-w*.5-.196,1.043,.024,.088,.524,railmat)
def lanes(x,y,count,step):
 for j in range(count+1):
  a=y+(j-count/2)*step
  box(x,a,.178,1.465,.221,.092,metal)
  box(x,a,.269,1.4,.182,.799,railmat)
  for g in [-1,1]:
   box(x+.637*g,a,.424,.158,.192,.519,zinc)
   box(x+.707*g,a,.97,.094,.19,.116,blacksteel)
  box(x,a,1.064,1.425,.204,.046,metal)
  if j<count:
   for g in [-1,1]:box(x+.17*g,a+step*.5,.23,.033,.023,.721,cap)
   box(x,a+step*.5,.284,.018,step-.211,.662,glasses[3])
   box(x,a+step*.5,.808,.024,step-.242,.034,linepaint)
def awning(x,y,d,w,h):
 box(x,y,h,d,w,.235,blacksteel);box(x,y,h+.23,d+.06,w+.046,.055,cap)
 box(x,y,h+.285,d-.238,w-.216,.014,zinc)
 n=round(w/.754)
 for j in range(n):
  a=y+(j+.5)*w/n-w/2
  box(x,a,h-.042,d-.182,w/n-.014,.045,cap)
  box(x-d/2-.002,a,h+.009,.016,w/n-.009,.204,blacksteel)
  if j%3==1:
   for dx in [-d*.325,d*.325]:tube(x+dx,a,h-.06,.095,.019,diffuser,24)
 for t in [-1,1]:box(x+t*(d/2-.026),y,h-.074,.063,w+.031,.104,blacksteel)
def grate(x,y,w):
 box(x,y,.159,.164,w,.021,metal)
 for j in range(round(w/.058)):box(x,y-w/2+.058*j,.18,.156,.026,.006,cap)
def pathpad(x,y,d,w,z):
 box(x,y,.034,d,w,z-.034,tile)
 cols=round(d/1.204);rows=round(w/.76)
 for i in range(cols):
  for j in range(rows):
   box(x-d/2+(i+.5)*d/cols,y-w/2+(j+.5)*w/rows,z,d/cols-.007,w/rows-.005,.017,pave if j%7 else gran)
def bollard(x,y):
 tube(x,y,.159,.115,.059,polished,24);tube(x,y,.204,.076,.753,railmat,24)
 tube(x,y,.781,.0765,.082,hazard,24);tube(x,y,.951,.078,.04,cap,24,.065)
# Cut the two curb returns, lamp posts and pavement markings that used to cut through the approach.
remove_parts('路灯、长椅与挡车柱',lambda x,y,z,w,d,h:not(-447<x<-442 and (abs(y-204)<9 or abs(y+166)<7)))
run('westwall')
col('05C  沈营大街  |  小西门')
xg=-448.87;yg=-165.71
box(xg,yg,-.185,20.11,67.69,.209,findmat('细叶草坪'))
box(xg+.793,yg+6.184,.015,4.41,3.79,.126,gran)
pathpad(-443.92,yg,32.81,8.876,.152)
segment((-428.1,yg),(-296.02,-167.57),.047,3.28,.127,pave)
for k in [-1,1]:
 brickpost(xg,yg+k*3.73,.973,.956,3.332)
 fence(xg,*sorted([yg+k*4.11,yg+k*34.4]))
 for j in [-1,1]:
  box(xg+1.465*j,yg+3.42*k,.17,.141,.142,2.914,blacksteel)
  box(xg+1.465*j,yg+3.42*k,.165,.206,.208,.162,cap)
 bollard(xg-3.04,yg+k*3.084)
 for j in range(3):box(xg-6.706,yg+k*(2.29+.184*j),.174,6.133,.071,.009,gran)
awning(xg,yg,3.51,8.832,3.093)
lanes(xg+.01,yg-.68,4,1.187)
for a in [1.867,3.031]:box(xg,yg+a,.176,.108,.107,1.324,metal)
for z in [.395,1.24]:box(xg,yg+2.45,z,.062,1.14,.066,cap)
for j in range(10):box(xg,yg+1.93+j*.116,.416,.019,.02,.827,cap)
cabin(xg+.793,yg+6.184,3.761,3.37,2.915)
grate(xg-2.42,yg,6.845)
textmesh('小西门 · 导视','小西门',xg-.524,yg+3.73,1.71,-pi/2,.309,palegold)
flush('小西门 · 人行雨棚、金属格栅、值班室与宿舍步道',.0042)
camera(34,'小西门 · 宿舍区步行入口',(-460.55,-169.50,1.78),(-448.14,-164.39,1.82),27,-154,26,.023)
report['gates']={'west':[X,Y],'small_west':[xg,yg],'small_west_basis':'用户确认在西侧两排宿舍间，沿沈营大街。精确位置及立面推估。'}

