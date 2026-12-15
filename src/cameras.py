col('19  图书馆 · 室内摄影')
def shoot(i,n,p,q,lens,ev,shift=0):
 c=obj(str(i)+' · '+n,bpy.data.cameras.new(n));c.location=origin+Vector(p)
 c.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 c.data.lens=lens;c.data.shift_y=shift;c.data.clip_start=.024;c.data.clip_end=8500
 c['ev']=ev;c['az']=-21;c['el']=29
 if i==21:s.camera=c
shoot(21,'中庭 · 长轴',(-23.8,0,15.71),(7,0,15.71),16.98,.372,-.049)
shoot(22,'三层 · 临空读书台',(21.91,7.74,12.48),(16.25,-7.85,12.51),19,.22,.063)
shoot(23,'中庭 · 二层大厅',(-14.714,-4.78,7.49),(3.88,2.02,7.49),17,.31,.159)
shoot(24,'三层 · 玻璃幕墙和卡座',(31.31,8.39,12.586),(29.46,-2.37,12.58),19,.17,.041)
shoot(25,'四层 · 科技藏书区',(15.04,-26.39,17.03),(25.37,-30.91,17.04),26,.44,.027)
shoot(26,'南门 · 大台阶',(-1.82,-37.113,2.624),(.915,-14.59,2.624),25,.077,.068)
shoot(27,'五层 · 阅览室',(-43.7,37.59,21.67),(-38.76,20.27,21.67),22,.325,.041)
shoot(28,'一层 · 报告厅',(4.97,-9.18,4.06),(0,8,3.06),21,.324,.021)
sun=bpy.data.objects['九月 · 太阳']
az,el=map(radians,(-21,29))
sun.rotation_euler=(-Vector((cos(az)*cos(el),sin(az)*cos(el),sin(el)))).to_track_quat('-Z','Y').to_euler()
s.world.node_tree.nodes['天光方位'].inputs['Rotation'].default_value[2]=radians(-13)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.68
s.view_settings.look='AgX - Medium High Contrast'

