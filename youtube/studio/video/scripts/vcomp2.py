"""Fynovates decor on the 15 s extract, Higgsfield matte. usage: vcomp2.py OUT.mov | vcomp2.py test N1,N2"""
import sys, subprocess, cv2, numpy as np
S='/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
V=S+'vid/'; SRC=S+'yt/raw15.mov'
TEST=sys.argv[1]=='test'; want=set(int(x) for x in sys.argv[2].split(',')) if TEST else set()
P=cv2.imread(V+'plateP.png').astype(np.float32)
med=cv2.imread(S+'yt/med.png').astype(np.float32)
H,W=1080,1920
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
desk=np.clip((yy-(900+xx*8.5/W))/2+.5,0,1)
mic=np.zeros((H,W),np.float32); mic[492:,868:1092]=1; mic=cv2.GaussianBlur(mic,(0,0),2)
REG=(1-desk)*(1-mic)
probe=np.zeros((H,W),bool); probe[650:880,1400:1900]=True
E3=np.ones((3,3),np.uint8)
cap=cv2.VideoCapture(SRC); hcap=cv2.VideoCapture(V+'hf_matte.mp4')
if not TEST:
    enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','25','-i','-',
        '-i',SRC,'-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy',sys.argv[1]],stdin=subprocess.PIPE)
rng=np.random.default_rng(11)
i=0; aprev=None
while True:
    ok,f=cap.read()
    if not ok: break
    okh,h=hcap.read()
    if TEST and i not in want:
        i+=1
        if i>max(want): break
        continue
    ff=f.astype(np.float32); hf=h.astype(np.float32)
    Ys=ff.mean(-1); Yh=hf.mean(-1)
    m=(hf.max(-1)>10).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,E3); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # keep only big components (drop specks)
    n,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    keep=np.zeros(n,np.uint8); keep[1:]=(st[1:,4]>400); m=keep[lab]
    inner=cv2.erode(m,np.ones((5,5),np.uint8)).astype(np.float32)
    outer=cv2.dilate(m,np.ones((5,5),np.uint8)).astype(np.float32)
    ratio=np.clip((Yh-3)/np.maximum(Ys,1),0,1)
    soft=cv2.GaussianBlur(m.astype(np.float32),(0,0),.9)
    a=np.where(Ys>35,ratio,soft)*outer
    a=np.maximum(a,inner)
    # slight erosion + 1-2 px soft edge
    a=cv2.GaussianBlur(a,(0,0),.7); a=np.clip((a-.12)/.86,0,1)
    if aprev is not None:
        st_=np.abs(a-aprev)<.12
        a=np.where(st_,.6*a+.4*aprev,a)
    aprev=a.copy()
    gain=np.median(ff[probe].mean(-1)/np.maximum(med[probe].mean(-1),1))
    bg=P*gain+rng.normal(0,.75,(H,W,1)).astype(np.float32)
    # foreground: source pixels in the solid core (unchanged), HF premultiplied colour on edges (old bg removed)
    core=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),np.uint8)).astype(np.float32),(0,0),1.2)
    prem=np.minimum(hf,ff*a[...,None]+2)  # never brighter than the subject itself -> no light fringe
    comp=prem+(1-a)[...,None]*bg
    comp=core[...,None]*ff+(1-core)[...,None]*comp
    # light wrap (new decor colours on the rim)
    rim=np.clip(cv2.GaussianBlur(1-a,(0,0),3)-(1-a),0,1)*(a>.05)
    rim=(rim*.35)[...,None]
    comp=comp*(1-rim)+cv2.GaussianBlur(bg,(0,0),6)*rim
    o=ff*(1-REG[...,None])+comp*REG[...,None]
    o=np.clip(o+.5,0,255).astype(np.uint8)
    if TEST:
        cv2.imwrite(V+f'u{i}.png',o); cv2.imwrite(V+f'ua{i}.png',(a*255).astype(np.uint8))
    else:
        enc.stdin.write(o.tobytes())
    i+=1
if not TEST:
    enc.stdin.close(); enc.wait()
print('DONE',i)
