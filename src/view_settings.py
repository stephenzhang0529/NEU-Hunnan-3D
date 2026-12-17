"""切换机位时同时匹配采光、雾效、曝光、楼内照度和画幅。
将 VIEW 换成相机编号后在文本编辑器中运行。0 表示读取当前活动相机编号。
本文件仅供手动调用，无开机执行和外部文件依赖。
"""
VIEW=0
import bpy
from mathutils import Vector
from math import sin,cos,radians

def saved(item,key,value):
    if key not in item:item[key]=value
    return item[key]

def show(number=0,sc=None,extra_ev=0.):
    sc=sc or bpy.context.scene
    i=int(number or sc.camera.name.split(' ·')[0])
    cam=next(o for o in sc.objects if o.type=='CAMERA' and o.name.startswith('%02d ·'%i))
    sc.camera=cam
    sc.render.resolution_y=round(sc.render.resolution_x*{29:132/152,30:132/152,40:1,41:1,66:.676,67:1.773,213:.893,239:.849,414:1}.get(i,9/16))
    comp=sc.node_tree.nodes
    fog=comp['透视起点'].inputs[1]
    sky=sc.world.node_tree.nodes
    sun=bpy.data.objects['九月 · 太阳']
    az,el=cam['az'],cam['el']
    x=radians(az);z=radians(el)
    sun.rotation_euler=(-Vector((cos(x)*cos(z),sin(x)*cos(z),sin(z)))).to_track_quat('-Z','Y').to_euler()
    sky['天光方位'].inputs['Rotation'].default_value[2]=radians(-34-az)
    standard=saved(sun.data,'day_rgb',tuple(sun.data.color))
    sun.data.color=(1,.749,.524) if el<26 else standard[:]
    fog.default_value=cam.get("fog",{3:1020,5:303,6:168,7:275,29:700,30:700,39:540,40:540,41:540}.get(i,saved(sc,'day_fog',fog.default_value)))
    sc.view_settings.exposure=cam.get('ev',.04)+extra_ev
    night=i==14
    light_group=bpy.data.collections.get('48  田径场  |  夜场辅灯与窗光')
    if light_group:
        light_group.hide_render=not night
        light_group.hide_viewport=not night
    bg=sky['Background'].inputs[1]
    air=comp['空气透视'].inputs[1]
    haze=comp['薄霭'].inputs[2]
    lum=bpy.data.materials['赛场 · 灯芯'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for state,key,val in ((bg,'day_world',.032),(air,'day_dust',-.00091),(lum,'day_court',1.1)):
        v=saved(sc,key,state.default_value)
        state.default_value=val if night else v
    dayhaze=saved(sc,'day_haze',tuple(haze.default_value))
    haze.default_value=(.035,.049,.108,1) if night else dayhaze[:]
    day_sun=saved(sun.data,'day_power',sun.data.energy)
    sun.data.energy=.014 if night else day_sun
    if night:
        sun.data.color=(.336,.479,1)
        sc.view_settings.exposure=cam.get('ev',.17)+extra_ev
    lib=21<=i<=28
    rooms={'26 ':i==64 or 72<=i<=75, '31 ':i==65 or 92<=i<=99, '33 ':100<=i<=119,'34 ':100<=i<=119 or 225<=i<=244 or 415<=i<=426,'34.2 ':415<=i<=426,'34.1 ':100<=i<=119 or 225<=i<=244,
           '35 ':120<=i<=126,'35.1 ':120<=i<=126 or 257<=i<=272,'35.2 ':257<=i<=264,'35.3 ':265<=i<=272,
           '36 ':127<=i<=135 or 142<=i<=143,'37 ':127<=i<=135 or 142<=i<=143,'38 ':144<=i<=151,'41 ':136<=i<=141 or 168<=i<=191,
           '42 ':136<=i<=141 or 168<=i<=192 or 245<=i<=248,'45 ':203<=i<=206,'46 ':i in (217,218,219,221,222),'47.1 ':284<=i<=289,'47.2 ':290<=i<=296,'49 ':301<=i<=305}
    lamp_rooms={o:c.name.split(' ')[0]+' ' for c in sc.collection.children if c.name.split(' ')[0]+' ' in rooms for o in c.objects if o.type=='LIGHT'}
    for o in sc.objects:
        if o.type!='LIGHT' or o==sun:continue
        if o.name.startswith('馆内'):strength=1 if lib else .152
        elif o.name.startswith(('文管 · 门楣洗墙灯','文管 · 门廊筒灯')):strength=1 if 297<=i<=308 else .232
        elif o.name.startswith(('华天馆 ·','华天楼 ·')):strength=1 if 144<=i<=151 else .146
        else:
            group=lamp_rooms.get(o)
            if group not in rooms:continue
            strength=1 if rooms[group] else .232
        o.data.energy=saved(o.data,'study_luminaire_watts',o.data.energy)*strength
    for m in bpy.data.materials:
        if m.name.startswith('校外住宅 · 黄昏窗光'):
            m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(.41,.175,.29,.76)[int(m.name.split()[-1])] if night else 0.
        if m.name.startswith(('暖白色筒灯','暖白线形灯','白光格栅灯','屏幕 · 暖白')):
            emission=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
            emission.default_value=saved(m,'study_emission',emission.default_value)*(1 if lib else .177)
    return cam

if __name__=='__main__':
    show(VIEW)
