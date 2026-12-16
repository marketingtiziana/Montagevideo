import sys;sys.path.insert(0,'scripts')
from devlib import *
specs={'iphone_stand':[(580,600)],'flatlay':[(670,500),(360,500)],'imac':[(580,500)],'ipad':[(450,580)],'macbook':[(450,470)],'iphone_hand':[(460,500)],'watch':[(580,560),(224,530)],'trio':[(300,350),(530,650),(720,770)]}
import cv2
for name,pts in specs.items():
    im=load(name); vis=im.copy()
    for p in pts:
        m=comp_at(im,p); q=quad_from_mask(m)
        cv2.polylines(vis,[q.astype(int).reshape(-1,1,2)],True,(0,0,255),2)
        for c in q: cv2.circle(vis,tuple(int(v) for v in c),6,(255,0,0),-1)
        print(name,q.round(1).tolist())
    cv2.imwrite(f'q_{name}.jpg',cv2.resize(vis,None,fx=0.35,fy=0.35))
