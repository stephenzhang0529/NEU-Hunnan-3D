"""A short reconstructed visitor path in the Safety Education hall.
Wall layouts reference photos published on the university news site. The signage is editable."""
col('47.2  智慧安全教育实训馆  |  入口与互动展示样段')
nsTile=varnish(shade('实训馆 · 浅灰亚光自流平',(.343,.368,.379),.316,.054,.074,.017,.000069),.146,.217)
nsRed=shade('展陈 · 枣红',(.426,.008,.016),.447,noise=.124,scale=.227)
nsBlue=shade('展陈 · 宝蓝',(.018,.119,.526),.389,noise=.104,scale=.112)
nsOrg=shade('展陈 · 橘黄',(.747,.217,.028),.426)
nsPurple=shade('展陈 · 紫色',(.301,.047,.319),.437)
nsGreen=shade('展陈 · 翡翠绿',(.017,.292,.105),.431)
nsBand=[nsRed,nsPurple,nsOrg,nsBlue,nsGreen]
nsLume=make('实训馆 · 照明',(.998,.951,.892),.431,emit=4.837)
nsDark=shade('实训馆 · 展台台面',(.049,.054,.061),.307,.086,.093,.091,.00015)
nsStage=shade('实训馆 · 室外标题',(.009,.041,.411),.282,.365,.123,.024,.00014)
nsLetter=shade('实训馆 · 冷蓝标题',(.009,.087,.281),.282,.363)
def nsTitle(f,x,y,z,w,h,mt,title):
 plate_label(f,title,x,y,z,w,h,mt,.0021,'实训馆 · 分区文字')
def nsFlash(f,z):
 # Demountable exhibition sign on a tapered white base.
 shape(f,[(-3.137,z),(-2.847,z+.788),(2.847,z+.788),(3.137,z)],.22,.439,nxW)
 f(0,0,z+.78,5.696,.421,.018,nxW)
 g=f.off(0,-.23)
 plate_neu(g,-.806,-.002,z+.417,.994,inkBlue,.0024,'实训馆 · 校名')
 plate_art(g,4,0,-.002,z+.395,.001848,nsBlue,.0019,'实训馆 · 校徽')
 plate_label(g,'NORTHEASTERN',.751,-.002,z+.476,.911,.121,inkBlue,.002,'实训馆 · 英文',plateSerif)
 plate_label(g,'U N I V E R S I T Y',.76,-.002,z+.312,.916,.101,inkBlue,.002,'实训馆 · 英文',plateSerif)
 for j,t in enumerate('智慧安全教育实训馆'):
  x=(j-4)*.622
  for u in (-.124,.124):f(x+u,.079,z+.788,.029,.029,.123,steelTurn)
  plate_label(f,t,x,-.073,z+1.105,.594,.569,nsStage,.138,'实训馆 · 立体蓝色标题')
 for x in (-3.011,3.011):
  f(x,-.748,z,.235,.253,.042,nxDark)
  f.pipe((x,-.717,z+.113),(x,-.64,z+.228),.097,nxDark,24)
  f.pipe((x,-.638,z+.227),(x,-.629,z+.238),.089,nxSkirt,24)
def nsBackdrop(f,z):
 f(0,.082,z,6.785,.217,2.839,nxW)
 f(0,.058,z+.01,6.862,.277,.112,nbSlate)
 f(0,.071,z+2.796,6.906,.279,.088,nxPlaster)
 for j in (-1,1):
  for k in range(3):
   sz=.131 if k!=1 else .039
   u=j*(2.358+.212*k)
   for v0,h0,v1,h1 in [(.0,.0,.371,.521),(.371,.519,.371,2.343),(.371,2.34,.0,2.851)]:
    shape(f,[(u+j*v0-sz*.5,z+h0),(u+j*v0+sz*.5,z+h0),(u+j*v1+sz*.5,z+h1),(u+j*v1-sz*.5,z+h1)],-.031,.009,nsBlue)
  f(j*3.322,-.038,z+.013,.032,.019,2.847,nxWhite)
 plate_neu(f,-1.042,-.038,z+2.174,1.112,nbBlue,.012,'实训馆 · 题名墙')
 plate_art(f,4,-.066,-.036,z+2.131,.001829,nsBlue,.011,'实训馆 · 题名墙校徽')
 plate_label(f,'NORTHEASTERN',.921,-.038,z+2.217,1.364,.156,inkBlue,.008,'实训馆 · 英文题名',plateSerif)
 plate_label(f,'UNIVERSITY',.921,-.039,z+2.021,1.341,.118,inkBlue,.008,'实训馆 · 英文题名',plateSerif)
 for j,t in enumerate('智慧安全教育实训馆'):
  plate_label(f,t,(j-4)*.445,-.054,z+1.194,.377,.392,nsLetter,.035,'实训馆 · 展墙正题')
 for k in range(6):
  g=f.off((k-2.5)*1.042,-.471)
  g.pipe((0,0,z+3.029),(0,0,z+3.138),.016,nbMetal)
  g.pipe((0,0,z+3.111),(0,.117,z+2.983),.051,pvc,20)
  g.pipe((0,.117,z+2.983),(0,.129,z+2.969),.044,nsLume,18)
def nsPic(f,z,title,band,n=3):
 f(0,0,z,6.66,.093,2.821,nxW)
 f(0,-.052,z+2.515,6.663,.018,.305,band)
 nsTitle(f,0,-.068,z+2.663,1.47,.123,white,title)
 f(0,-.071,z+.026,6.665,.076,.127,nxSkirt)
 for k in range(n):
  x=6.616*((k+.5)/n-.5)
  w=6.616/n-.271
  f(x,-.071,z+.598,w,.055,1.544,band)
  f(x,-.102,z+.663,w-.095,.017,1.425,nxW)
  f(x,-.119,z+1.712,w-.104,.008,.297,band)
  f(x,-.128,z+1.831,w*.641,.004,.066,nxW)
  for a in range(8):
   for j in range(3):
    f(x+(j-1)*w*.256,-.124,z+.863+a*.088,U(.142,.24)*w,.004,.019,inkBlue)
  for x0 in (-.142,.142):f(x+x0,-.121,z+2.204,.053,.047,.072,iron)
def nsConsole(f,z):
 f(0,-.053,z+.938,2.643,.115,1.334,black)
 f(0,-.111,z+.985,2.578,.023,1.228,nxPanel)
 f(0,-.135,z+1.07,2.482,.011,.219,nsRed)
 nsTitle(f,0,-.143,z+1.677,1.514,.127,nxText,'安全知识问答')
 for k in [-1,0,1]:
  x=k*.861
  f(x,-.696,z,.688,.455,.061,nxW)
  f(x,-.736,z+.049,.413,.327,.877,nxW)
  f(x,-.793,z+.901,.743,.58,.091,nxW)
  f(x,-1.082,z+.884,.747,.026,.039,nxCyan)
  for h in range(4):
   u=x+(h-1.5)*.146
   tube(*f.xy(u,-.886),z+.983,.055,.03,iron,20)
   tube(*f.xy(u,-.886),z+1.012,.048,.037,[nsRed,nsGreen,nsBlue,nsOrg][h],24,.041)
  for sg in (-1,1):
   f.pipe((x+sg*.159,-.898,z+.061),(x+sg*.177,-.902,z+.875),.007,nxWhite)
def nsArea():
 f=Face(0,0);z=nxZ
 poly([(-31.202,442.125),(-24.103,438.433),(-14.114,441.338),(-7.017,444.971),(-7.017,449.417),(-31.202,449.417)],.158,nsTile,z-.158)
 for lo,hi in [(-31.293,-24.814),(-24.814,-18.344),(-18.344,-11.072),(-11.072,-7.031)]:
  nxRoof(f,442.017,446.511,3.28,4.063,nxPlaster,lo,hi)
  nxRoof(f,446.511,449.473,4.063,3.272,nxPlaster,lo,hi)
 nxRoof(f,438.617,442.017,2.981,3.28,nxPlaster,-25.334,-15.916)
 for x in (-31.266,-7.213):
  shape(Face(x,0,pi/2),[(442.211,z),(449.518,z),(449.518,3.46),(446.508,4.17),(442.211,3.291)],.092,.21,nxPlaster)
 f(-29.074,442.015,z,3.743,.203,3.093,nxPlaster)
 f(-9.118,442.113,z,3.898,.203,3.097,nxPlaster)
 f(-17.971,441.854,z,4.387,.231,3.088,nxPlaster)
 f(-6.82,442.879,z,.981,1.063,3.17,nxPlaster)
 f(-13.477,441.968,3.018,5.777,.397,.296,nxPlaster)
 f(-13.487,441.138,3.106,5.491,1.909,.122,nxPlaster)
 f(-11.075,441.733,z,.169,1.689,3.09,nxPlaster)
 f(-16.079,441.207,z,.19,1.877,3.091,nxPlaster)
 for x in (-11.057,-15.959):
  f(x,442.053,z,.333,.41,3.015,nxW)
  f(x,442.272,z+1.97,.321,.021,.21,nsRed)
 f(-19.184,449.497,z,24.347,.291,3.129,nxPlaster)
 f(-24.528,441.779,z,10.216,.151,3.095,nxPlaster)
 for k in range(5):
  x=-28.897+k*4.827
  for y in [443.741,448.151]:
   fit_lamp('实训馆 · 展陈灯',f,x,y,3.255,285,3.141,1.182,(1.,.953,.917))
   f(x,y,3.36,4.838,.05,.082,nxW)
   for u in range(3):
    f(x+1.655*(u-1),y,3.411,.073,.041,.511,nxSkirt)
    tube(x+1.655*(u-1),y,3.227,.066,.131,white,12)
    tube(x+1.655*(u-1),y,3.222,.055,.011,nsLume,15)
  f(x,446.454,3.827,1.495,1.224,.142,nbMetal)
  airgrid(f,x,446.454,3.831,1.021,.763)
 for j,x in enumerate([-27.847,-21.173,-14.491]):
  nsPic(Face(x,449.241),z,['交通安全','应急救护','安全教育'][j],[nsBlue,nsRed,nsRed][j],4 if j==1 else 3)
 nsPic(Face(-31.124,445.909,pi/2),z,'醉酒行走体验',nsBlue,4)
 nsPic(Face(-25.846,441.891,pi),z,'互动体验',nsPurple,3)
 nsBackdrop(Face(-18.641,446.145),z)
 nsConsole(Face(-7.381,446.191,-pi*.5),z)
 for k in range(5):
  x=-21.708-.237*k;y=445.378-k*.241
  f((x-7.653)/2,y,z+.0007,-7.653-x,.231,.0016,nsBand[k])
  f(x,(449.101+y+.119)/2,z+.0007,.223,449.101-y-.119,.0017,nsBand[k])
 f(-27.422,445.986,z,4.861,3.058,.013,nsDark)
 sg=Face(-27.422,445.986)
 for v in (-1,1):
  for k in range(13):sg((k-6)*.32,v*.989,z+.013,.206,.029,.003,white)
  sg(0,v*1.365,z+.013,4.698,.069,.004,nsOrg)
  for k in range(4):
   x=(k-1.5)*1.279
   sg(x,v*1.004,z+.016,.24,.246,.031,[nsRed,nsOrg,nsBlue,nsOrg][k])
   tube(*sg.xy(x,v*1.004),z+.043,.101,.378,[nsRed,nsOrg,nsBlue,nsOrg][k],24,.019)
   tube(*sg.xy(x,v*1.004),z+.236,.061,.043,white,24,.052)
  for i in range(3):sg((i-1)*1.375,v*.454,z+.012,1.276,.04,.003,nsGreen)
 for j in range(6):
  f(-28.834+j*1.471,441.988,z+2.973,1.383,.05,.049,nsLume)
 flush('智慧安全教育实训馆 · 立体标题、分区导览线、互动台与体验区',.0019)
nsArea()

# The grass sign appears in the official opening group shot. It is retained in its own collection.
col('47.3  智慧安全教育实训馆  |  活动合影背景牌')
nsFace=Face(-24.953,429.871,.161)
nsFace(0,0,.135,7.102,2.284,.049,nbGrass)
nsFlash(nsFace,.184)
flush('智慧安全教育实训馆 · 校名、蓝色字和梯形白色基座',.001)
report['safety_showroom']={'floor_m':nxZ,'south_lawn_sign':'校方实拍中使用，是否长期陈列待核实','displays':'按照片分区选做，展板为示意。'}
