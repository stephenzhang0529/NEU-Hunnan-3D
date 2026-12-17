"""Northern B-wing garage threshold. The drawing documents an opening, not the basement layout."""
col('62  1号综合实验楼 B 座  |  车库入口与货运口的道路衔接')
def labNorth():
 def removeBase(x,y,z,w,d,h):
  return not(y>368.408 and z<5.185 and z+h*.5<5.216 and d<1.142 and w<36.18)
 report['replaced']['B 座北墙原首层连续带窗']=filter_parts('B 座 · 八层西翼与挑窗',removeBase)
 gateX=366.999
 trim=findmat('实验楼 · 暖灰窗间铝板')
 glass=findmat('实验楼 · 反射幕墙 2')
 trimG=shade('实验楼 · 车库门磨砂铝',(.211,.208,.202),.418,.411,.19,.03,.00016)
 f=Face(gateX,368.961,pi)
 left=362.10;right=398.0;start=371.317
 for x,t in [((left+362.891)*.5,362.891-left),((start+370.967)*.5,start-370.967)]:
  f(gateX-x,.198,.092,t,.581,5.102,dkgran)
 f(0,.154,3.826,8.354,.505,1.368,dkgran)
 f(0,.185,3.916,8.311,.537,1.21,trim)
 for sg in (-1,1):
  f(3.991*sg,.097,.175,.307,.696,3.755,dkgran)
  f(3.745*sg,.093,.181,.18,.217,3.757,iron)
  f(3.633*sg,.068,.188,.071,.219,3.662,zinc)
  f(3.357*sg,-.896,.149,.121,.219,.763,iron)
  for i in range(3):f(3.357*sg,-.896,.381+i*.194,.134,.232,.071,paintY)
 # Roll-up shutter closed. Do not put a second glass elevation across the garage.
 f(0,.294,.173,7.373,.179,3.669,iron)
 for j in range(37):
  f(0,.177,.203+.098*j,7.277,.091,.093,trimG)
  f(0,.128,.223+.098*j,7.276,.016,.014,zinc)
 f(0,.039,3.773,7.653,.533,.279,iron)
 f(0,-.526,4.136,8.701,1.669,.209,trim)
 f(0,-.509,4.331,8.788,1.719,.047,zinc)
 for dx in (-2.087,2.087):lightpanel(f,dx,-.996,4.062,.843,.183)
 # Visible apron at the step-free junction. Connect from the asphalt to the closed roll-up door.
 f(0,-3.697,.138,8.173,7.822,.0283,rdBlack)
 for k in (-1,1):f(3.613*k,-4.51,.166,.111,5.98,.005,paintY)
 f(0,-4.419,.1663,.073,6.221,.004,white)
 for dx in (-2.18,2.18):grate(f,dx,-.376,.17,3.287,.192)
 g=Face((start+right)*.5,368.962,pi);L=right-start
 g(0,.184,.062,L,.473,.581,dkgran)
 g(0,.191,4.973,L,.489,.262,dkgran)
 g(0,.389,.626,L,.11,4.443,iron)
 for i in range(5):
  u=L*((i+.5)/5-.5);w=L/5
  g(u-w/2+.123,.175,.18,.293,.474,5.,dkgran)
  glazed(g,u+.116,.302,.62,w-.318,4.426,glass,iron,1.53,.782)
  g(u+.113,.251,2.036,w-.312,.112,.654,trim)
 # Drainage at the two independent bay mouths.
 for x,dx,z in [(gateX,1.83,.167),(405.9,2.703,.185)]:
  for k in [-1,1]:
   g=Face(x+dx*k,376.283)
   grate(g,0,0,z,2.632,.276)
 flush('B 座 · 北墙车库卷帘、雨蓬、路面接坡与线性排水',.002)
 report['lab_north']={'source':'沈阳市公示 2025 年 8 月 1号综合实验楼 B 座总图','garage':[[362.91,371.088],[368.96,388.205]],'loading':[[398.11,413.693],[376.53,388.205]],'note':'沿用既有四角坐标。北路与基建公示的退界不同，门窗和两段引道为衔接推算，不含地下车库。'}
labNorth()
