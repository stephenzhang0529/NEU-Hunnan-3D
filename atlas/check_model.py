"""Summarize tests on the saved 07R model. All counts come from the current reports."""
import json,gzip,sys
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parents[1];info=root/'info'
tag=sys.argv[1] if len(sys.argv)>1 else 'NEU-Hunnan-07R'
def get(name):return json.loads((info/(tag+'-'+name+'.json')).read_text())
def check_model():
    b,c,r,g,a,t,u,street,door,cls,tw,files,lab,fin,front,car,w,dist=[get(k) for k in 'build checks routes gates audit treecheck overlap streets entries class twins package labs finishes frontage cars surface clearance'.split()]
    mesh=c['geometry'];mark=r['markings'];plant=r['planting'];fix=r['fixtures']
    drainage=r['hydrology'];turn=r['south_turn'];zebra=r['crossings'];rides=r['profiles']
    layers=fin['paint'];signs=fin['plates'];metals=fin['metal']
    checks={}
    def verdict(key,condition):checks[key]=bool(condition)
    verdict('external_resources',not any(files['dependencies'].values())and not files['autostart'] and files['relative_output'] and not mesh['unpacked'])
    verdict('cameras',files['cameras']==dict(n=426,missing=[],duplicates=[]) and mesh['cameras']==426 and files['round_trip'] and len(get('cameras'))==426)
    verdict('equipment_supports',all(not v['bad'] for v in c['machines'].values()) and all(v[2] is None for v in c['rooflight']))
    verdict('lecture_hall',all(v['samples']==v['glass_first']==v['behind_clear']for v in cls['transoms'])and cls['bench']['gap_at_722mm']<8)
    verdict('lab_and_gym',not lab['issues'] and sum(v['count']for v in lab['sports'].values())>100)
    verdict('north_halls',all(v[0]>0 and not v[1]for v in tw.values()))
    verdict('door_rays',len(door)==14 and all(hit[3] for sections in door.values()for group in sections for ray in group['hits']for hit in ray))
    verdict('brushed_coatings',len(metals)>=15 and all(v['aniso']>0 and all(v['links'].values()) for v in metals.values()))
    verdict('metal_assemblies',len(signs)==len(b['metal_plates']) and all(len(p['samples'])==5 and all(any(hit[1]==p['name'] for hit in ray)for ray in p['samples'])for p in signs))
    verdict('pedestrian_gates',len(g['gates'])==22 and not(g['obstacles'] or g['grade_issues'] or g['aprons']))
    verdict('parking',not(fix['misplaced'] or fix['wheel_gaps'] or car['issues'])and car['vehicles']==fix['vehicle_count']==car['sides']//2==fix['wheels']//4)
    verdict('bridge_ends',all(not(v['missing']or v['steps'])for v in drainage['bridges'])and not drainage['shore_failures'])
    verdict('trees',not(plant['hits']or plant['tree_edges']or plant['kerbs']or t['overlaps'])and b['stem_replanting']['matched']==b['stem_replanting']['pairs'])
    verdict('footprint_projection',all(not area and not tree for area,tree in a['roofs'].values()) and not any(a['contacts'].values()))
    verdict('road_walls',not a['walls']['parking']and all(k.startswith('东门 · 伸缩扇')for k in a['walls']['road']))
    verdict('road_boundaries',len(u['vehicle_parts_m2'])==1 and not any(u[k]for k in ['wet_walk_m2','wet_drive_m2','walk_drive_m2']))
    verdict('road_surface',not(street['edge_intrusions']or street['pole_issues']or street['steps']or street['unseated']))
    verdict('crossings',not zebra['issues'] and zebra['profiles']==zebra['sites']*6==192 and zebra['bars']==365)
    verdict('profiles',len(rides['heights_mm'])==32 and all(len(q)==6 and all(len(t)>45 and None not in t for t in q) for q in rides['heights_mm']))
    verdict('turn',not turn['issues'] and len(turn['paths'])==6)
    verdict('paint',not front['issues'] and all(not(v['fails'] or v['inverted'])for v in layers.values())and len(layers)==6)
    verdict('gaps_between_bars',not mark['errors']and all(n==6 for n in mark['bands']))
    verdict('planar_connectivity',len(w['zones'])==1 and len(w['zones'][0]['crossings'])==32)
    verdict('rolling_disc',all(len(q['groups'])==1 and len(q['groups'][0]['approaches'])==64 and len(q['groups'][0]['crossings'])==32 and not q['outside']for q in dist['profiles']))
    metrics=dict(triangles=mesh['base_triangle_count'],meshes=mesh['visible_meshes'],packed=files['packed_image_count'],cameras=mesh['cameras'],
     doors=len(door),sightlines=sum(len(i['hits'])for rr in door.values()for i in rr),
     dormWindows=b['dorm_window_count'],dorms=len(b['dorms']),bricks=b['bricks'],
     supports=len(c['machines']),supportSamples=sum(t['checks']for t in c['machines'].values()),skylight=len(c['rooflight']),
     transoms=sum(v['samples']for v in cls['transoms']),benches=cls['bench']['paired_instances'],clearanceMm=cls['bench']['gap_at_722mm'],
     labGlass=sum(len(q['detail'])for v in lab['rooms'].values()for q in v['bay_checks']),chairSamples=sum(v['chair_floor_samples']for v in lab['rooms'].values()),
     headsets=lab['rooms']['language_classroom']['headset_supports'],gym=sum(v['count']for v in lab['sports'].values()),gymFeet=sum(v['tested']for v in lab['sports'].values()),
     metal=len(metals),plaques=len(signs),signSamples=sum(len(v['samples'])for v in signs),north=tw,
     footprintCount=len(a['roofs']),gateCount=len(g['gates']),gateRays=sum(t['rays']for t in g['gates']),
     streetProfiles=len(street['profiles']),roadsKm=b['routes']['length_km'],driveM2=b['routes']['surface_m2'],walkM2=b['routes']['geocheck']['walk_area'],
     kerbs=b['routes']['geocheck']['kerb_stones'],streetLights=street['lamps'],parking=b['routes']['parking']['spaces'],
     cars=car['vehicles'],axles=fix['wheels'],mockSides=car['sides'],plateErrorMm=car['max_offset_mm'],
     lamp=fix['lamps'],drain=fix['gully'],cover=fix['lid'],origins=plant['origins'],hulls=t['instances'],moved=b['stem_replanting']['matched'],
     zebra=zebra['sites'],stripes=zebra['bars'],west=b['routes']['gateway_bars'],profiles=zebra['profiles'],combs=len(mark['bands']),rumble=sum(mark['bands']),
     paint=sum(t['tested'] for t in layers.values()),localPaint=sum(t['samples']for t in front['measurements'].values()),combChecks=mark['tested'],
     turnRays=sum(p['samples']for p in turn['paths']),turnMaxMm=max(p['max_mm']for p in turn['paths']),jointMm=dist['joint_mm'],approachCount=dist['approaches'],
     wallsAtHeight=dist['walls'],discDiameter=max(p['diameter']for p in dist['profiles']),projectedWalks=len(a['walls']['pedestrians']),
     dropSamples=sum(len(h)for s in rides['heights_mm']for h in s),bridges=len(drainage['bridges']),bridgeSamples=sum(q['samples']for q in drainage['bridges']))
    report=dict(project=tag,checks=checks,metrics=metrics,paint=layers,frontage=front['measurements'],reflectors=front['reflectors'],
        surface_projection={k:u[k]for k in ['wet_walk_m2','wet_drive_m2','walk_drive_m2']},junctions=turn,approaches=dist,bridges=drainage['bridges'],
        materials=metals,geometry=mesh,packed_files=files,flags=[k for k,v in checks.items()if not v])
    (info/(tag+'-review.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('CHECKED',len(checks),'REVIEW',report['flags'])
    print(metrics)
    return report
if __name__=='__main__':
    result=check_model()
    if result['flags']:raise SystemExit(1)
