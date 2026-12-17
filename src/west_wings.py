"""West-court return elevation. Registration from the glazed front and the oblique as-built view."""
def single_leaf(f,u,v,z,w,h,split=False):
 f(u,v+.29,z,w+.025,.049,h+.008,pick(behind))
 f.sheet(u,v+.154,z+.024,w-.035,h-.034,skyGlass)
 for sg in (-1,1):
  f(u+sg*(.5*w-.028),v+.153,z,.055,.111,h,pvc)
  f(u+sg*(.5*w-.064),v+.14,z+.048,.017,.049,h-.106,black)
 for h0 in [0,h-.056,h-.468]:f(u,v+.151,z+h0,w,.108,.056,pvc)
 if split:
  for sg in [-1,1]:f(u+sg*w*.194,v+.148,z,.048,.125,h,pvc)
 f(u,v+.053,z-.049,w+.088,.288,.05,cap)
 f(u+.233,v+.088,z+.639,.015,.032,.139,satin)
 report['dorm_window_count']+=1
def pale_pier(f,w,rise,triple=True):
 n=3 if triple else 1;step=w/n;wa=.591 if triple else .552
 first=4.13;dh=(rise-.941-first)/5
 for j in range(n):
  u=(j-(n-1)*.5)*step
  for floor in range(6):
   z=Z+(first+(floor-1)*dh if floor else 0);h=dh if floor else first
   b=.835 if floor else 1.1;hl=2.043 if floor else 1.601
   f(u,.479,z,step-.004,.394,b,limestone)
   f(u,.479,z+b+hl,step-.004,.394,h-b-hl,limestone)
   for sg in [-1,1]:
    f(u+sg*(step+wa)*.25,.363,z,(step-wa)*.5,.631,h,limestone)
    f(u+sg*(step-.061)*.5,.028,z,.077,.212,h-.006,cap)
   single_leaf(f,u,.279,z+b,wa,hl)
   if floor:f(u,.111,z+dh-.037,step,.381,.035,ashlar)
  f(u,.288,-.027,step,.652,.275,dkgran)
 f(0,.262,Z+rise-.945,w,.835,.751,limestone)
 f(0,.293,Z+rise-.198,w,.959,.161,cap)
def pierced_end(f,w,rise):
 first=4.13;dh=(rise-.941-first)/5
 # Stretcher and header alternation in each of the five porous brick screens.
 z=Z;h=first
 f(0,.39,z,w,.779,1.23,ashlar)
 f(0,.39,z+2.944,w,.779,h-2.944,ashlar)
 for sg in (-1,1):f(sg*(w+1.896)*.25,.396,z+1.228,(w-1.896)*.5,.781,1.722,ashlar)
 single_leaf(f,0,.119,z+1.23,1.897,1.714,True)
 f(0,.453,-.07,w,.881,.328,dkgran)
 f(0,.273,z+first-.105,w+.051,.689,.126,cap)
 for lvl in range(5):
  z=Z+first+lvl*dh
  ww=1.729;hh=1.719;bb=.831
  for k in (-1,1):f(k*(w+ww)*.25,.392,z,(w-ww)*.5,.784,dh,red)
  f(0,.392,z,w,.784,bb,red)
  f(0,.392,z+bb+hh,w,.784,dh-bb-hh,red)
  f(0,.592,z+bb,ww,.067,hh,behind[0])
  for j in range(18):
   for i in range(8+(j&1)):
    u=(i-3.5-(j&1)*.5)*ww/8
    f(u,.071,z+bb+j*hh/18,ww*.086,.145,hh/18-.0007,brickColors[(j+i+lvl)%7])
  f(0,-.007,z+dh-.024,w,.031,.019,redCool)
 f(0,.418,Z+rise-.941,w,.836,.92,red)
 f(0,.382,Z+rise-.024,w+.051,.907,.28,limestone)
 f(0,.372,Z+rise+.256,w+.112,1.003,.119,cap)
def screen_bank(f,L,rise):
 # Three recessed window bays, with two narrow fins and two heavier bookends.
 first=4.13;dh=(rise-first-.941)/5
 z=Z+first
 f(0,.448,-.061,L,.881,.32,dkgran)
 pitch=1.307;w=(L-3*pitch-.86)*.5
 for k in (-1,1):
  u=k*(L-w)*.5
  f(u,.414,Z,w,.83,first,ashlar)
  f(u,.477,z,w,.975,rise-first-.231,red)
  f(u,.287,z-.09,w+.036,.726,.129,cap)
  f(u,.439,Z+rise-.248,w+.078,1.097,.427,limestone)
  f(u,.439,Z+rise+.169,w+.131,1.117,.066,cap)
 for j in (-1,0,1):
  u=j*(pitch+.43)
  ww=.777
  for lvl in range(6):
   h=dh if lvl else first;t=z+(lvl-1)*dh if lvl else Z
   mt=red if lvl else ashlar
   for a in (-1,1):f(u+a*(pitch+ww)*.25,1.076,t,(pitch-ww)/2,.538,h,mt)
   f(u,1.076,t,pitch,.538,1.104,mt)
   f(u,1.076,t+2.996,pitch,.538,h-2.996,mt)
   single_leaf(f,u,.811,t+1.104,ww,1.892)
  f(u,.974,Z+rise-.947,pitch,.697,.52,red)
 for j in (-1,1):
  u=j*(pitch+.43)*.5
  f(u,.593,Z,.429,1.246,first,ashlar)
  f(u,.511,z,.43,1.213,rise-first-.714,red)
  f(u,.436,z-.097,.481,1.272,.122,cap)
  f(u,.532,Z+rise-.748,.442,1.307,.188,redLight)
 f(0,.762,Z+rise-.583,L-2*w,.991,.207,limestone)
def west_endwall(f,L,rise):
 # Screen | single | (three slots | pale triple) x3 | three slots | single | screen.
 wd=3.577;ws=1.548;wt=3.21
 panel=(L-2*wd-2*ws-3*wt)*.25
 for sg in (-1,1):
  pierced_end(f.off(sg*(L-wd)*.5),wd,rise)
  pale_pier(f.off(sg*(L*.5-wd-ws*.5)),ws,rise,False)
 for j in range(4):
  screen_bank(f.off((j-1.5)*(panel+wt)),panel,rise)
  if j<3:pale_pier(f.off((j-1)*(panel+wt)),wt,rise)
 report['facades'].append([round(q,3)for q in (f.x,f.y,f.a,L,rise)]+[4,'paired end screens'])
def west_step(a,b,ky,kx,rise):
 # Blind cream wall next to the deep red return behind the vented end panel.
 a(0,.286,-.089,ky,.572,.336,dkgran)
 a(0,.299,Z,ky,.601,rise-.241,limestone)
 a(0,.263,Z+rise-.31,ky,.699,.148,cap)
 for j in range(5):a(0,-.001,Z+4.13+j*(rise-5.071)/5,ky,.015,.027,gran)
 b(0,.292,-.049,kx,.577,.299,dkgran)
 b(0,.283,Z,kx,.562,4.13,ashlar)
 b(0,.281,Z+4.13,kx,.561,rise-4.145,red)
 b(0,.259,Z+4.026,kx,.643,.117,cap)
 b(0,.24,Z+rise-.025,kx,.7,.283,limestone)
 b(0,.25,Z+rise+.255,kx+.021,.732,.117,cap)
