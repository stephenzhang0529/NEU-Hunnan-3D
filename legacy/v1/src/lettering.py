cnfont=bpy.data.fonts.load(str(here/'Han.ttf'))
def textmesh(name,words,x,y,z,angle,size,mat,thick=.009):
 t=bpy.data.curves.new(name,'FONT');t.body=words;t.font=cnfont if not words.isascii() else t.font;t.size=size;t.extrude=thick;t.bevel_depth=thick*.14;t.bevel_resolution=2
 t.align_x='CENTER';t.align_y='CENTER';t.materials.append(mat)
 o=obj(name,t);o.location=(x,y,z);o.rotation_euler=(pi/2,0,angle)
 me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
 p=obj(name,me);p.location=o.location;p.rotation_euler=o.rotation_euler
 bpy.data.objects.remove(o,do_unlink=True);return p
