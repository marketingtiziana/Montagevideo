import json,subprocess,os,sys,cv2,numpy as np
sys.path.insert(0,os.path.dirname(__file__))
from devlib import *
S='/tmp/claude-0/s/098873126789/scratchpad'
def render(jobs):
    """jobs: list of dict(html=str content, out=path, w,h,dpr,transparent)"""
    js=[]
    for j in jobs:
        os.makedirs(S+'/html',exist_ok=True); hp=S+'/html/'+j['out'].replace('/','_').rsplit('.',1)[0]+'.html'
        open(hp,'w').write('<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"></head><body>'+j['html']+'</body></html>' if '<body' not in j['html'] else j['html'])
        js.append(dict(html=hp,out=j['out'],w=j['w'],h=j['h'],dpr=j.get('dpr',1),transparent=j.get('transparent',False)))
    jf=S+'/jobs.json'; json.dump(js,open(jf,'w'))
    subprocess.run(['node',S+'/scripts/render.js',jf],check=True)
SCREEN_SIZES={'phoneL':(320,693,3.65),'ipadL':(500,667,3.3),'macL':(860,538,2.6),'phone':(390,844,3),'ipad':(640,853,2.6),'mac':(1100,688,2),'watch':(198,242,2)}
def device(name,screens,out,cutout=False,reflect=0.10):
    """screens: list of (seed_pt, content_png_path). writes RGBA png (alpha=1 unless cutout)."""
    dev=load(name); res=dev.copy(); masks=[]
    for pt,png in screens:
        m=comp_at(dev,pt); q=quad_from_mask(m); mk=screen_mask(m,img=dev)
        c=cv2.imread(png)
        res=apply_screen(res,q,mk,c,reflect); masks.append(mk)
    if cutout:
        a=cv2.imread(f'{S}/devcut/{name}.png',cv2.IMREAD_UNCHANGED)[...,3]
        a=cv2.resize(a,(dev.shape[1],dev.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255
        n,lab,st,_=cv2.connectedComponentsWithStats((a>0.3).astype(np.uint8))
        if n>2:
            big=1+int(np.argmax(st[1:,4])); keep=cv2.dilate((lab==big).astype(np.uint8),np.ones((9,9),np.uint8))
            a=a*keep
        for mk in masks: a=np.maximum(a,mk)
        a=(a*255).astype(np.uint8)
    else: a=np.full(dev.shape[:2],255,np.uint8)
    cv2.imwrite(out,np.dstack([res,a]))
