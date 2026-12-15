# OSM way 1110541733. Continuous footprint includes the narrow return by the southern lab.
def life_sciences():
 p=point(1110541733)[:-1]
 if area(p)<0:p=p[::-1]
 h=4.28
 poly(p,.03,brick,h*4-.03);poly(p,h*4,glass[1],h*2);poly(p,h*6,roof,.105)
 rim(p,h*6+.1,.61,white,.205)
 for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
  l=hypot(u-x,v-y);a=atan2(v-y,u-x)
  f=frame((x+u)/2,(y+v)/2,a);n=max(1,round(l/3.72));d=l/n
  f(0,-.089,.025,l,.181,.453,gran)
  f(0,-.144,h*4-.058,l,.307,.281,white)
  f(0,-.144,h*6-.168,l,.307,.312,white)
  for i in range(n):
   b=(i+.5)*d-l/2
   riser=(y<49 and v<49 and x+cos(a)*(b+l/2)>247)
   if riser:f(b,-.135,.114,d+.013,.271,4*h-.11,white)
   for j in range(6):
    if j==0 and l>42 and i in (n//2-1,n//2):
     f(b,-.16,.22,d,.246,h-.29,glass[1]);f(b,-1.421,.026,d,2.83,.198,gran)
     f(b,-1.427,h-.603,d,2.85,.234,stone)
     for g in [-1,0,1]:f(b+g*d/2,-.31,.22,.084,.143,h-.34,metal)
     continue
    upper=j>=4 or riser
    w=d-(.382 if upper else 1.252);t=j*h+(.262 if upper else 1.163);z=3.758 if upper else 2.411
    off=-.292 if riser else -.044
    f(b,off,t,w,.087,z,pane())
    f(b,off-.091,t,w+.086,.355,.079,cap);f(b,off-.07,t+z-.043,w+.096,.22,.076,metal)
    for k in [-1,0,1]:
     f(b+k*w/2,off-.092,t,.069,.134,z,metal)
    f(b,off-.083,t+z-.68,w,.13,.068,metal)
    if upper:f(b-d/2,-.246,h*j,.412,.722,h-.008,white)
    else:
     for k in [-1,1]:f(b+k*(w*.5+.133),-.127,t-.081,.263,.344,z+.16,brick)
     f(b,-.119,t+z+.037,w+.526,.272,.165,brick)
 for x,y,w,d in [(166,161,59,12),(142,136,10,24),(166,112,54,11),(191,82,9,30),(218,56,56,10),(250,100,12,34)]:
  plant(x,y,6*h+.106,w,d,4)
  for j in [-1,1]:box(x,y+j*d*.371,6*h+.111,w,.145,.076,zinc)
 flush('生命学馆 · 双开口庭院、红砖实验楼与白色竖肋')
life_sciences()
