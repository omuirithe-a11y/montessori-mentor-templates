#!/usr/bin/env python3
"""Children's portraits, names and birthdays on the printed cards in images 105 and 037, blurred (his "Yes", 2 Jan 2027 04:26, for this page). cards.py IMAGES_DIR - run ONCE on unblurred cards."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as G
D=sys.argv[1]
q=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
P={'105':[[(0,15),(44,5),(50,114),(0,112)],[(50,0),(163,0),(173,137),(52,114)],[(0,122),(182,148),(191,260),(0,244)],
 [(348,46),(412,32),(448,150),(382,168)],[(422,48),(464,22),(501,142),(446,154)],[(393,176),(517,148),(538,243),(434,275)],
 [(494,262),(543,245),(554,338),(500,328)],[(545,240),(594,235),(606,352),(553,340)],[(501,340),(608,357),(622,452),(516,438)],
 [(101,533),(233,520),(240,654),(121,670)],[(236,522),(327,511),(350,640),(241,654)],[(124,674),(357,646),(380,750),(148,787)],
 [(524,666),(622,660),(629,767),(534,770)],[(626,655),(702,648),(714,762),(631,767)],[(531,778),(720,766),(729,852),(556,870)],[(873,395),(942,545),(938,645),(872,490)]],
'037':[q(318,106,425,232),q(610,128,706,238),q(860,143,940,244),q(1119,153,1190,251),q(1298,163,1358,254),q(1458,170,1512,256),
 q(203,135,314,190),q(520,145,607,195),q(777,160,857,210),q(1050,170,1118,218),q(1238,180,1296,225),q(1403,185,1456,225)]}
for n,polys in P.items():
    f='%s/%s.jpg'%(D,n); i=Image.open(f).convert('RGB'); A=np.asarray(i).astype(float)
    for p in polys:
        x0=max(0,min(x for x,_ in p)-8); y0=max(0,min(y for _,y in p)-8); x1=max(x for x,_ in p)+9; y1=max(y for _,y in p)+9
        m=Image.new('L',(x1-x0,y1-y0),0); ImageDraw.Draw(m).polygon([(x-x0,y-y0) for x,y in p],fill=255)
        M=(np.asarray(m)>0).astype(float); s=A[y0:y1,x0:x1]; w=G(M,22)+1e-6; B=np.stack([G(s[...,c]*M,22)/w for c in range(3)],-1)
        a=(np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)))/255.)[...,None]; a=np.maximum(a,0); A[y0:y1,x0:x1]=s*(1-a)+B*a
    o=Image.fromarray(A.clip(0,255).astype('uint8')); o.save(f,quality=92,optimize=True); t=o.copy(); t.thumbnail((480,480),Image.LANCZOS); t.save('%s/%s-480.jpg'%(D,n),quality=88,optimize=True); print(n,o.size,t.size)
