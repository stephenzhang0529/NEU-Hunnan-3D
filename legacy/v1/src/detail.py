"""Place a temporary photographic camera for the bridge and athletics perimeter. No changes to the saved scene."""
if os.getenv('DETAIL'):
 pose={
 35:((-181.67,-145.551,27.25),(-187.153,-141.18,25.06),41,.00096),
 33:((-483.91,1.42,3.07),(-445.9,4.04,5.49),52,.0009),
 12:((-421.55,-190.73,1.717),(-431.04,-179.2,1.964),41,.0012),
 6:((-322.24,-189.18,1.763),(-425.7,-140.32,2.86),44,.0011),
 16:((5.4,-360.85,2.03),(-2.13,-379.88,1.32),32,.0017),
 }
 at,to,lens,ap=pose[i]
 c.location=Vector((34,200,0))+Vector(at);aim=Vector(to)-Vector(at)
 c.rotation_euler=aim.to_track_quat('-Z','Y').to_euler()
 c.data.lens=lens;c.data.shift_y=c.data.shift_x=0
 c.data.dof.use_dof=True;c.data.dof.focus_distance=aim.length
 c.data.dof.aperture_fstop=lens/(1000*ap)
 c.data.dof.aperture_blades=9
 s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=99
