"""Common survey adjustment for the southern end of the northern stream.
Map the original banks, gravel and sedges as one shallow valley, keeping the smooth irregular
shoulder away from the stone approach. Sub-metre band junctions remain inferred from imagery.
"""
import numpy as np
def bank_y(x,y):
 x=np.asarray(x);y=np.asarray(y)
 # Observed nose of the stone bay, centred on (30.55, -255.55). Banks resume to either side.
 rise=np.interp(x,[16.,18.,19.25,20.,21.,22.,23.,24.,25.,26.,27.,28.,29.,30.,30.55,31.,32.,33.,34.,35.,36.,37.,38.,39.,40.,41.,42.,43.,45.],
        [0.,.45,1.18,2.3,4.5,6.8,8.04,9.387,10.82,11.824,12.532,13.114,13.691,14.23,14.28,14.122,13.682,12.837,11.679,10.654,9.57,8.626,7.785,6.69,5.367,4.11,2.221,.583,0.])
 return y+rise*np.clip((-y-218.5)/48.6,0.,1.)
def water7(old):
 a=np.asarray(old['water'][0],float)
 a[:,1]=bank_y(a[:,0],a[:,1])
 return [a]+old['water'][1:]
