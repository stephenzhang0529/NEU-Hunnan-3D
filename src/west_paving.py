"""Regrade the existing three western portal pads. Keep local joints below 3 mm, and set the paint back on the paving."""
import bpy,bmesh
from mathutils import Vector
def correct_apron():
    changes={}
    for obname in ('西门 · 三孔墙体与洞内石材','西门 · 网状禁停线'):
        ob=bpy.data.objects[obname]
        geo=ob.data
        if geo.users>1:
            geo=geo.copy();ob.data=geo
        T=ob.matrix_world.copy();Ti=T.inverted_safe()
        groups={'沥青':set(),'冷白反光漆':set(),'地面暖黄':set()}
        for p in geo.polygons:
            name=geo.materials[p.material_index].name
            if name in groups:groups[name].update(p.vertices)
        kill=set();changed=0
        # The original mesh groups vehicle paint, reflectors on turnstiles and reflective
        # rings around the posts under two materials. Only edit the paint in the roadbed.
        if '禁停线' not in obname:
            for m in ('冷白反光漆','地面暖黄'):
                groups[m]={i for i in groups[m] if .179<(T@geo.vertices[i].co).z<.196}
            assert len(groups['地面暖黄'])==24 and len(groups['冷白反光漆'])==16
            # Extend the metal plinths of the 5+5 pedestrian lane readers to the tiles.
            feet=[]
            for v in geo.vertices:
                pt=T@v.co
                if abs(pt.z-.178)<.0001 and abs(abs(pt.x+410.41)-.7325)<.001 and 9.7<abs(pt.y-204.04)<16.0:
                    feet.append(v.index)
                    pt.z=.1667;v.co=Ti@pt
            changes['pedestal_vertices']=len(feet)
        for name,ids in groups.items():
            if not ids:continue
            points=[(i,T@geo.vertices[i].co)for i in ids]
            high=max(pt.z for i,pt in points)
            for idx,pt in points:
                if name=='沥青':
                    if abs(pt.x+434.04)<.002:
                        pt.x=-448.826
                        if abs(pt.z-.152)<.0001:pt.z=.17895
                    elif abs(pt.z-.168)<.0001:pt.z=.179
                    else:continue
                else:
                    # Remove the old final yellow dash under the new pedestrian crossing.
                    if name=='地面暖黄'and pt.x>-400.:
                        kill.add(idx);continue
                    if '禁停线'in obname:
                        pt.z=.1842 if pt.z>high-.0001 else .1779
                    else:
                        pt.z=.1852 if pt.z>high-.0001 else .1801
                        if name=='冷白反光漆':
                            if abs(pt.x+391.365)<.004:pt.x=-391.31
                            pt.y+=.002 if pt.y>204.04 else -.002
                geo.vertices[idx].co=Ti@pt;changed+=1
        if kill:
            bm=bmesh.new();bm.from_mesh(geo);bm.verts.ensure_lookup_table()
            bmesh.ops.delete(bm,geom=[bm.verts[i]for i in kill],context='VERTS')
            bm.to_mesh(geo);bm.free()
        geo.update()
        changes[obname]=[changed,len(kill)]
    return changes
report['west_joint']=correct_apron()
