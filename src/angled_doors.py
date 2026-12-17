"""Two actual splayed acoustic walls, cut through behind the transoms. The front wall is only as wide as the greenboard surround."""
def door_view(g,z,width,depth=1.32,skirt=.224):
 # A lit circulation strip. No opaque rectangle behind the glazing. Thin, double-sided glass sees return and ceiling.
 g(0,depth+.147,z,width,.127,3.794,warmW)
 g(0,depth+.082,z,width,.023,.131,dkgran)
 g(0,(depth+skirt)/2,z+3.642,width,depth-skirt+.432,.086,fuzzy)
 g(0,(depth+skirt)/2,z-.025,width,depth-skirt+.341,.029,pStone)
 # Real inner frame, framed return, vertical flat pilasters and a ceiling panel visible through glass.
 for sg in (-1,1):
  g(sg*(width*.5-.058),depth*.5+.149,z,.114,depth-.002,3.649,ashlar)
  g(sg*.829,depth+.072,z,.099,.087,3.59,cap)
 g(0,depth+.061,z+3.332,width,.105,.068,pvc)
 g(-.684,depth+.013,z+2.638,.358,.092,.36,nickel)
 g(-.684,depth-.035,z+2.655,.311,.023,.316,blueInk)
 for j in range(4):g(-.69,depth-.049,z+2.729+j*.056,.17,.008,.012,white)
 ceiling_light(g,.157,depth-.392,z+3.641,.963,.373,ceilingW)
 g(.103,depth-.023,z+3.426,1.328,.073,.046,nickel)
 g(.103,depth-.039,z+3.417,1.228,.059,.028,swingWhite)
 g(-.366,depth-.023,z+1.298,.081,.158,2.061,apron)
 g(.452,depth+.041,z+2.271,.316,.073,.628,cap)
 fit_lamp('一教 · 门外过厅',g,.015,depth-.468,z+3.505,28,.964,.357,(.866,.939,1.))
def splayed_front(f,z,ceiling):
 # In local section the door faces inward along the long clipped sides. Their two planes are oblique to the board.
 V=6.451;L=3.214;reach=9.844;end_v=2.229
 ang=atan2(V-end_v,reach-L);run=hypot(V-end_v,reach-L)
 stage=f.off(0,V)
 stage(0,.111,z,L*2+.021,.221,ceiling-z,soundWall)
 panelled(stage,2*L,z,ceiling-z)
 stage(0,-.059,z,2*L+.012,.074,.104,teak)
 stage(0,-.924,z,6.324,1.857,.179,elm)
 stage(0,-1.853,z+.114,6.33,.039,.072,teak)
 stage(0,-.921,z+.178,6.341,1.914,.029,maple)
 green_board(stage,5.826,z+1.282,2.377,True)
 podium_teacher(stage.off(-.027,-1.224),z+.211)
 def fascia(q,length):
  q(0,-.064,ceiling-.596,length+.054,.179,.61,warmW)
  q(0,-.094,ceiling-.653,length+.052,.188,.064,soundGap)
  n=max(1,round(length/1.056))
  for i in range(n):
   x=(i+.5-.5*n)*length/n
   roundel(q,x,-.156,ceiling-.31,.123,apron,24,.013)
   roundel(q,x,-.171,ceiling-.31,.092,iron,24,.018)
   roundel(q,x,-.189,ceiling-.31,.058,black,24,.012)
 fascia(stage,2*L)
 details=[]
 w=1.598
 for k in [-1,1]:
  plane=stage.off(k*L,0,-k*ang)
  q=plane.off(k*1.266)
  fascia(plane.off(k*run/2),run)
  # Left and right jambs, side spandrels and the casing above, with a continuous opening to 3.23m.
  a,b=sorted([k*.015,k*run])
  hole=k*1.266
  trimmed_wall(plane,a,b,z,ceiling,[(hole-w/2-.01,hole+w/2+.01,z,z+3.242)],soundWall,.167,.012)
  for left,right in [(0,.327),(2.209,run)]:panelled(plane.off(k*(left+right)*.5),right-left,z,ceiling-z)
  for sign1 in [-1,1]:
   q(sign1*(w/2+.076),-.023,z,.136,.142,ceiling-z-.592,graphite)
   q(sign1*(w/2+.013),.09,z+2.663,.063,.322,.582,graphite)
  q(0,-.009,z+3.236,1.843,.11,ceiling-z-3.819,graphite)
  class_door(q.off(0,-.06),0,z+.006,w)
  door_view(q,z,3.023,1.171)
  # The lower side wall has a slotted, darker air return in the photographs.
  r=plane.off(k*5.783)
  louver(r,0,-.11,z+.059,3.965,.817,soundGap,14)
  r(0,-.213,z+.919,4.012,.26,.104,teak)
  r(-k*1.714,-.192,z+3.315,.24,.357,.164,iron)
  r(-k*1.714,-.339,z+3.044,.331,.252,.697,pvc)
  r(-k*1.714,-.478,z+3.095,.257,.044,.592,apron)
  for j in range(11):r(-k*1.714,-.501,z+3.131+.048*j,.204,.009,.009,zinc)
  details.append({'center':[round(a,4)for a in q.at(0,-.06,z)],'signed_angle_vs_board':round(degrees(-k*ang),3),'fanlight_center':[round(a,5)for a in q.at(0,.024,z+2.967)],'out':[round(q.t,6),round(-q.c,6),0.]})
 report['splayed_doors']={'wall_end':reach,'depth':V,'front_width':2*L,'doors':details,'corridor_depth':1.171}
 return lambda y:reach-max(0,y-end_v)/tan(ang)-.182
