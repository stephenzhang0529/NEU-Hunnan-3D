"""Field study. Builds from the unedited v6 master. Never save over the input file."""
import bpy,bmesh,os,sys,random as R,json,math,time,collections
import numpy as np
from math import *
from mathutils import Vector, Matrix
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent;sys.path.insert(0,str(here))
def getdata(name):return json.loads((root/'info'/(name+'.json')).read_text())
def run(f):
 print('START',f,round(time.monotonic()-start,2),flush=True)
 exec(compile((here/(f+'.py')).read_text(),f+'.py','exec'),globals())
start=time.monotonic();s=bpy.context.scene;D=getdata('controls');site=getdata('footprints')
assert not s.get('field_study'), 'Open the original v6 file'
s['field_study']='浑南校区 · 实拍与规划图对照 | 校园修订 v2'
bpy.context.preferences.filepaths.save_version=0
R.seed(119077);U=R.uniform;pick=R.choice
origin=Vector((0,0,0));Z=site['floor']
findmat=lambda name:bpy.data.materials[name]
report={'units':'m','base':'NEU-Hunnan v6','replaced':{},'dorms':[],'facades':[],'doors':[],'dorm_window_count':0,'bricks':0}
def replace(tag,predicate):
 old=[o for o in s.objects if predicate(o)]
 if old:bpy.data.batch_remove(ids=old)
 report['replaced'][tag]=len(old)
 print('REPLACED',tag,len(old),flush=True)
def filter_parts(ob,keep):
 if type(ob)==str:ob=bpy.data.objects[ob]
 m=bmesh.new();m.from_mesh(ob.data);pool=set(m.verts);kill=[];n=0
 while pool:
  g=[pool.pop()]
  for v in g:
   for e in v.link_edges:
    u=e.other_vert(v)
    if u in pool:pool.remove(u);g.append(u)
  # Component axis aligned bounds. All siting batches use absolute coordinates.
  q=np.array([v.co[:]for v in g]);a,b=q.min(0),q.max(0)
  if not keep(*((a+b)*.5),*(b-a)):kill.extend(g);n+=1
 if kill:
  bmesh.ops.delete(m,geom=kill,context='VERTS');m.to_mesh(ob.data);ob.data.update()
 m.free()
 return n
run('common')
run('surface')
run('fixtures')
run('planting')
modules=os.getenv('PARTS','dorms rooms faculty living dining portals teaching student assembly student_dining gym fitness harea huatian information sculpture museum east health life landscape twin computing learning wenguan roads motors center').split()
run('interior_kit')
run('signmetal')
run('campus_kit')
for task in modules:
 R.seed({'dorms':1211,'rooms':299,'faculty':508,'living':4421,'dining':3192,'portals':547,'landscape':852,'center':8191}.get(task,717))
 run(task)
 assert len(B.v)==0,task+' contains uncommitted meshes'
if 'twin'in modules:
 from registration import refit
 refit(s,report)
finish_gardens()
from shots import setup_views
setup_views(s)
s['tree_instances']=len(forest.objects);s['brick_count']=int(s.get('brick_count',0))+report['bricks']
s['study_reconstruction']='小西门按使用者描述及卫星道路定位，造型待现场核实。室内按照片局部复原。'
s['study_views']='01–46 原始视角，47–99 公寓与生活，100–135 教学与运动，136–192 院馆与艺术，193–224 东门、卫生所及生命学馆，225–272 一教与学生活动中心，273–308 北广场与文管学馆，309–360 校园道路和滨水步道，361–388 南门、体育区与配套，389–400 街道和林带，401–414 正射核对，415–426 计算机与语音教室。打开文本 01 可匹配机位光照。'
s.render.use_stamp=False
cam=next((o for o in s.objects if o.name.startswith('60 · ')),s.camera)
s.camera=cam
s.render.resolution_x=2560;s.render.resolution_y=1440;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.filepath='//renders/campus_'
s.cycles.samples=192;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_min_samples=56;s.cycles.adaptive_threshold=.0065
s.cycles.use_denoising=True
from view_settings import show
from floodlights import install
install(s)
s.cycles.transparent_max_bounces=16;s.cycles.transmission_bounces=7;s.cycles.max_bounces=10
viewtext=bpy.data.texts.new('01 · 选择机位和光照.py')
viewtext.write((here/'view_settings.py').read_text(encoding='utf-8'))
viewtext.use_module=False
show(60,s)
s.name='东北大学 · 浑南校区  |  实景复原 v2'
guide=bpy.data.texts.new('00 · 打开与浏览.txt')
guide.write("""东北大学  /  浑南校区                         v2    实景复原
──────────────────────────────────────────
本工程在第六版基础上制作。坐标单位为米，正北沿 Y 轴正方向。打开后默认看向生活服务中心北入口。
在 Text Editor 中选择「01 · 选择机位和光照.py」，将开头的 VIEW 改为机位数字，按 Alt + P 执行。
VIEW = 0 将使用当前活动相机。脚本同时切换日照、室内与夜场灯光、空气透视和画幅。
F12 渲染当前画面。无需允许打开时自动执行脚本。完整机位表见文本 02。
树木在视口使用简化外形，Cycles 最终渲染采用枝叶模型。
──────────────────────────────────────────
从东门进校    193   314   312    01    24    27
宿舍与生活     47    49    64    73    60    92
教室与展厅    100   116   117   146   136   168
计算机与语音  415   417   418   421   423   425
门牌与砖面    184   186   188   241   242   304
运动与西门     12    14   367   390    56   395
树影与河岸    309   316   341   344   349   352
南门与总图    361   399   401   408   413   414
──────────────────────────────────────────
本作是校园建筑的视觉重建。以公开图文、项目影像和规划资料为依据，室内只建有可见样段。
小西门的形式来自现场回忆。东侧配套院落、临街建筑和局部设施的尺寸及外观含估计。
展示内容仅作空间表达。原始依据、许可和使用限制详见随附资料。
地图数据 © OpenStreetMap contributors · ODbL 1.0
https://www.openstreetmap.org/copyright
""")
list0=bpy.data.texts.new('02 · 机位索引.txt')
list0.write(s['study_views']+'\n\n'+'\n'.join(sorted(o.name for o in s.objects if o.type=='CAMERA')))
for t in (guide,viewtext,list0):
 t.use_fake_user=True;t.use_module=False
 t.cursor_set(0,character=0)
for screen in bpy.data.screens:
 for a in screen.areas:
  if a.type=='TEXT_EDITOR':
   a.spaces.active.text=guide
   a.spaces.active.show_word_wrap=True
   a.spaces.active.top=0
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.clip_end=6000;v.clip_start=.075
   if screen.name.startswith('Layout'):
    v.region_3d.view_perspective='CAMERA'
    v.region_3d.view_camera_zoom=1;v.region_3d.view_camera_offset=(0,0)
s.node_tree.nodes['透视起点'].inputs[1].default_value=cam['fog']
bpy.context.view_layer.update()
bpy.data.orphans_purge(do_recursive=True)
stats={}
for c in s.collection.children:
 if c.name[:2].isdigit() and int(c.name[:2])>=25:
  obs=[o for o in c.objects if o.type=='MESH'and not o.hide_render]
  stats[c.name]=[len(obs),sum(len(o.data.loops)-2*len(o.data.polygons)for o in obs)]
report.update(stage=modules,objects=len(s.objects),cameras=sum(o.type=='CAMERA' for o in s.objects),collections=stats,trees=len(forest.objects),packed=sum(bool(im.packed_file) for im in bpy.data.images),render_triangles_added=sum(v[1]for v in stats.values()))
s['study_triangles']=report['render_triangles_added']
out=(root/os.environ.get('SAVE','delivery/NEU-Hunnan-v2.blend')).resolve()
assert out!=Path(bpy.data.filepath).resolve()
out.parent.mkdir(exist_ok=True,parents=True)
(root/'info'/(out.stem+'-build.json')).write_text(json.dumps(report,ensure_ascii=False,indent=2))
print('BUILT',stats,report['objects'],round(time.monotonic()-start,2),flush=True)
# Keep only portable names for packed resources and embedded notes.
for block in [*bpy.data.images, *bpy.data.fonts, *bpy.data.texts]:
 if block.filepath and block.filepath != '<builtin>':
  if isinstance(block, bpy.types.Text):
   block.filepath = ""
  elif block.packed_file:
   block.filepath = "//assets/" + Path(block.filepath).name
bpy.ops.wm.save_as_mainfile(relative_remap=False,filepath=str(out),compress=os.getenv('FAST','')!='1')
print('SAVED',out.name,round(time.monotonic()-start,2),flush=True)
