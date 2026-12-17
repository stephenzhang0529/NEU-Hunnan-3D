"""One return at the west lawn, not a car park on top of 440 square metres of raised paving."""
def wgCut(x,y,z,w,d,h):
 if w>144. or d>144.:return False
 if -205.65<x<-198.296 and 47.914<y<129.681 and .146<z<.278 and (w>6.37 or d>80.):return False
 return True
report['replaced']['文管西院超出车位的地坪及分缝']=filter_parts('文管 · 分色铺地、两院及树池',wgCut)
col('49  文管学馆  |  西院停车口退线及树带')
def wgSlabs():
 m=findmat('场地 · 灰花岗石板');g=findmat('场地 · 地缝')
 l=-209.33;r=-57.72;b=34.63;t=186.86;u=-199.126;v=99.726
 poly([(u,b),(r,b),(r,t),(l,t),(l,v),(u,v)],.074,m,.093)
 for i in range(1,int((r-l)/1.143)+1):
  x=l+i*1.143;y=b if x>u else v
  box(x,(t+y)/2,.1665,.016,t-y,.0028,g)
 for i in range(1,int((t-b)/1.143)+1):
  y=b+i*1.143;x=l if y>=v else u
  box((x+r)/2,y,.167,r-x,.016,.0024,g)
 bed(Face(-197.023,89),0,0,3.975,80.98,.206,lawn,.201,gran)
 flush('文管 · 西院路面收边与乔木带')
wgSlabs()
