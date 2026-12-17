"""Second pass, derived from the campus plan and checked against built forms in the aerial.
This file runs before surface differences, planting, kerb cuts, paint QA, and tile tessellation.
"""
# Wider apron at the south gate and separate walks at either side of the duty rooms.
for x0,x1 in [(119.812,135.4),(145.491,161.114)]:
 flag('stone',box(x0,-549.842,x1,-521.052))
 side0=-1 if x0<140 else 1
 a=140.441+side0*11.41
 join([(a,-531.162),(a,-519.178),(140.441+side0*15.823,-507.318),(140.441+side0*14.894,-492.64)],3.276,'brick',2.842)
flag('stone',box(119.26,-526.293,161.86,-522.53))
# The second pair of pale diagonal lines leads to the untitled eastern enclosure.
join([(342.551,-190.711),(351.449,-191.427),(367.07,-195.121)],5.941,'mill',2.38)
# Outside the two campus gates: old land parcels and the concrete pads under three low roofs.
flag('stone',box(-411.431,220.436,-401.095,237.341))
for signE,xe,ye in [(1,406.472,228.469),(-1,407.27,170.281)]:
 flag('stone',qbox(xe,ye,0,7.92,7.787))
 join([(xe+.267,ye),(xe+.267,200+signE*17.361)],2.214,'stone',0,False)
# The strip of grey roof just north of the sports courts is present in the official site plan.
flag('stone',box(-391.001,401.884,-353.171,415.496))
join([(-366.247,403.53),(-348.491,403.527),(-344.324,405.641)],3.237,'stone',1.111)
path('stone',[(-348.371,421.913),(-350.55,415.249),(-353.842,414.148)],3.64,1.827)
# Tree rows visible on the aerial along both sides of the residence entrance walks.
# Keep low trees near the windows, deciduous trunks with a longer clear stem farther out.
groveRng=random.Random(82251)
def foregarden(xa,xb,ya,n,spread,lo,hi,offset):
 for i in range(n):
  u=xa+(xb-xa)*((i+offset)/n)+groveRng.uniform(-.417,.417)
  v=ya+groveRng.uniform(-spread,spread)
  groves.append([u,v,groveRng.uniform(lo,hi),int(groveRng.random()>.36)])
for xa,xb in [(-424.813,-371.776),(-358.692,-304.814)]:
 foregarden(xa,xb,-64.66,9,.506,5.881,8.241,.55)
 foregarden(xa,xb,-72.849,8,1.35,5.879,9.116,.24)
 foregarden(xa,xb,-79.169,6,.861,3.491,5.233,.52)
for xa,xb in [(202.694,261.089),(274.906,332.297)]:
 foregarden(xa,xb,-166.71,9,1.117,4.164,6.855,.5)
 foregarden(xa,xb,-176.39,10,.713,5.516,8.651,.52)
 foregarden(xa,xb,-192.675,10,.803,4.465,7.426,.63)
for xa,xb in [(-420.016,-372.461),(-357.143,-306.318),(-270.63,-217.625),(-203.57,-150.881)]:
 foregarden(xa,xb,-278.962,8,.691,4.691,6.417,.43)
for xa,xb in [(214.361,259.751),(275.823,323.672)]:foregarden(xa,xb,-69.091,8,.793,4.387,6.506,.44)
# Narrow staggered row flanking the approach, beyond the opening in the building.
for u in [119.189,161.036]:
 foregarden(u-1.631,u+1.631,-511.337,1,.269,5.331,7.661,.5)
