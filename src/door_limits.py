"""Freeze contours of ground plates and independent door returns in the built survey.
Run on the second, fully registered pass before clipping the pedestrian layer.
The resulting small coordinate file is included as an input so this command need not be rerun.
"""
import gzip,json,sys
from pathlib import Path
import shapely as sh
folder=Path(__file__).resolve().parents[1]/'info'
tag=sys.argv[1]
survey=json.load(gzip.open(folder/(tag+'-sections.json.gz')))
cuts=[];n=0
for k,ps in survey['panels'].items():
 for m,z,v in ps:
  if z<.18 or z>.897:continue
  if k.startswith(('一教 ·','信息学馆 · B 座','华天楼 ·','学生中心 ·','六号楼 ·','临时运动配房 ·','人才公寓 0')):
   if any(w in m for w in ('土壤','树池','松木','草坪','深绿','细叶','树篦','土层')):continue
   g=sh.Polygon(v)
   if g.is_valid and g.area>4.4 and min(g.bounds[2]-g.bounds[0],g.bounds[3]-g.bounds[1])>.731:
    cuts.append(g.buffer(-.008,join_style=2));n+=1
# The sill and canopy project past the permanent wall. Use the inside face at the threshold.
for name,pts in survey['footprints'].items():
 cuts.append(sh.Polygon(pts).buffer(-.004,join_style=2))
for x1,y1,x2,y2 in [(-102.18,-276.565,-2.311,-255.892),(-102.199,-255.97,-85.514,-201.963),
                     (379.495,398.36,420.417,411.479),(-209.33,99.731,-57.723,186.855),
                     (-199.122,34.638,-57.723,99.731)]:
 cuts.append(sh.box(x1,y1,x2,y2))
for k,ps in survey['panels'].items():
 if not k.startswith('卫生所 · 三翼屋面'):continue
 for m,z,v in ps:
  p=sh.Polygon(v)
  if 4.47<z<4.56 and p.area>1100 and p.is_valid:cuts.append(p.buffer(-.177,join_style=2))
# Quantized to millimetres. Preserve legitimate light wells and courtyards.
combined=sh.set_precision(sh.union_all(cuts,grid_size=.001),.001)
coords=[]
for q in sh.get_parts(combined):
 if q.area>1 and q.geom_type=='Polygon':
  coords.append([list(i.coords[:-1])for i in [q.exterior,*q.interiors]])
(folder/'limits7.json').write_text(json.dumps(coords,separators=(',',':')))
print('GROUND FLOOR MASKS',n,len(coords),round(combined.area,2))
