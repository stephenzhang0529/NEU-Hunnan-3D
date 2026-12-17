col('03C  学生活动中心  |  学生中心')
# Change notice, plan after amendment, Dec 2026. NW reference (-102.24,-201.0).
# Roof deck over podium 7.60 m, 15.75 / 19.75 / 27.0 m parapets.
X=-102.24;Y=-201.93;E=X+105.24;S=Y-74.64
A=X+99.99;J=X+66.13;K=X+16.72;T=Y-53.93;H=Y-16.8
def deck(a,b,z,w,d,m):box(a+w/2,b-d/2,z,w,d,.037,m)
wingshell([(X,S),(A,S),(A,T),(X,T)],27,5,klass=1,entries=(0,2))
wingshell([(J,Y-49.25),(A,Y-49.25),(A,Y),(J,Y)],19.75,4,klass=2,blind=(3,),entries=(1,),rooftop=roof)
wingshell([(K,H),(X+58,H),(X+58,Y-26),(X+63.25,Y-26),(X+63.25,T),(J,T),(J,Y),(K,Y)],15.75,3,klass=2,entries=(0,6))
# 1F cap over functional rooms and the roof garden below the upper wings
wingshell([(X,T),(X+63.23,T),(X+63.23,Y-26),(X+58,Y-26),(X+58,H),(K,H),(K,Y-5),(X,Y-5)],7.6,1,klass=1,entries=(7,),rooftop=tile)
roofgrid(X+50,S+10.4,99,19.6,27)
roofgrid((K+J)/2,Y-8.4,J-K-1,15.6,15.75)
roofgrid((J+A)/2,Y-24.6,A-J-1,48,19.75)
for a,b in [(X+5,S+13),(X+39,S+15),(X+74,S+12),(X+92,S+9),(K+5,Y-7)]:plant(a,b,27.067 if b<T else 15.8,9,6,3)
for a in [X+3.5,A-3.5]:crown(a,S+5,5,7.9,27)
for i in range(3):
 for j in range(4):
  box(X+9.5+i*11.52,Y-26-j*5.689,7.628,11.346,5.517,.103,gran if i!=1 else edgegrass)
for i in range(4):
 for j in range(4):
  box(X+46.8+2*i,Y-30.3-2*j,7.612,1.949,1.949,.449,bluegray)
  box(X+46.8+2*i,Y-30.3-2*j,8.061,1.992,.063,.059,metal)
# north-west open frame, covered gallery; leave sky visible between the trusses
for a,b,l,ang in [(X+2.468,Y-27.1,53.84,pi/2),(X+8.32,Y-2.44,16.64,0)]:
 f=frame(a,b,ang);n=round(l/3.77)
 for u in [-2.23,2.23]:
  for t in [7.66,10.53]:f(0,u,t,l,.174,.22,zinc)
  for j in range(n+1):f(j*l/n-l/2,u,7.65,.18,.214,2.956,zinc)
 for j in range(n*3):f((j+.5)*l/(3*n)-l/2,0,10.48,.261,4.69,.231,cap)
 for d in range(2):
  for j in range(n):
   p=localpt(a,b,ang,(j-.5*n)*l/n,-2.13+d*4.26);q=localpt(a,b,ang,(j+1-.5*n)*l/n,2.13-d*4.26)
   segment(p,q,10.703,.122,.118,zinc)
for j in range(14):
 box(X+2.41,Y-3.88*j-1.79,.093,4.619,.39,7.626,brick)
for i in range(4):
 for j in range(6):
  box(A+2.6,S+2.6+j*5.09,.2+i*.034,5.11-i*.11,4.86-i*.11,.069,gran)
for x,y,w,d in [(E-2.6,S+12.91,5.12,24),(A-17.1,T+2.34,34.2,4.55)]:
 box(x,y,7.06,w,d,.56,stone)
 for k in [-1,1]:box(x+k*(w/2-.31),y,.055,.52,.52,7.05,brick)
for j in range(8):box(A-2.44-j*4.16,T+2.34,.055,.51,.52,7.05,brick)
# Parapet and rail around the roof garden
for P,Q,Z0 in [((X,S),(A,S),27),((X,T),(A,T),27),((A,T),(A,S),27),((X,S),(X,T),27),((J,Y-49.25),(A,Y-49.25),19.75),((A,Y-49.25),(A,Y),19.75),((J,Y),(A,Y),19.75),((J,Y),(J,Y-49.25),19.75),((K,Y),(J,Y),15.75),((K,H),(K,Y),15.75),((K,H),(X+58,H),15.75)]:
 segment(P,Q,Z0,.277,.494,stone,.207)
 segment(P,Q,Z0+.494,.365,.055,cap,.286)
for q in range(8):
 for p0 in range(3):
  box(A-6.28-q*1.92,S+4+p0*2.18,27.648,1.775,2.101,.079,bluegray)
  box(A-6.28-q*1.92,S+4+p0*2.18,27.021,.1,.112,.627,cap)
for j in range(11):
 x0=X+9.31+4.79*j
 for y0 in [T+2.19,H-3.52]:
  box(x0,y0,7.639,3.152,.932,.408,stone)
  box(x0,y0,8.047,3.066,.857,.067,wood)
for x0,y0 in [(X+7,Y-28),(X+36,Y-22),(X+39,Y-43),(X+28,Y-44)]:
 tube(x0,y0,7.632,.928,.551,stone,28);tube(x0,y0,8.178,.89,.054,edgegrass,28)
flush('学生中心 · 分级屋面、露台、四格天窗与西北桁架')

