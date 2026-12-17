col('15  修订摄影机  |  景观与场馆')
cam(16,'中轴 · 曲岸与水面',(9,-117,15.8),(33,-146,1),32,-32,29)
cam(17,'风雨操场 · 南侧入口',(-290,404,2.68),(-230,458,2.68),26,-132,28,.089)
cam(18,'室外球场 · 绿色围网',(-281,238,3.76),(-316,269,3.5),32,-43,31,.028)
cam(19,'南门 · 浅灰铺装',(11,87,2.56),(41,152,2.56),25,-42,29,.081)
cam(20,'南侧湿地 · 林间岸线',(65,-429,4),(33,-393,1.4),31,-38,26)
for c1 in [o for o in s.objects if o.type=='CAMERA' and o.name.startswith('06')]:
 c1.location=(-479,-140,197);c1.rotation_euler=(Vector((-314,80,0))-c1.location).to_track_quat('-Z','Y').to_euler();c1.data.lens=30
for i,n,x,y in [(29,'一号教学楼 · 正射',128,-129),(30,'学生活动中心 · 正射',-49,-239)]:
 cam(i,n,(x,y,325),(x,y,0),45,-48,49)
 co=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(str(i)))
 co.data.type='ORTHO';co.data.ortho_scale=152;co.rotation_euler=(0,0,0)
cam(31,'一号教学楼 · 西北侧',(30,-49,93),(126,-128,9),26,146,38)
cam(32,'学生活动中心 · 西北侧',(-147,-135,101),(-47,-239,9),30,128,39)
