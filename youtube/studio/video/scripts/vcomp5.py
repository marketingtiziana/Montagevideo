"""Fynovates decor on the 15 s extract, Higgsfield matte. usage: vcomp2.py OUT.mov | vcomp2.py test N1,N2"""
import sys, subprocess, cv2, numpy as np
S='/tmp/claude-0/-home-user-Montagevideo/c23a969a-4b44-5e26-b3c0-97a3dc6e6851/scratchpad/'
V=S+'vid/'; SRC=S+'yt/raw15.mov'
TEST=sys.argv[1]=='test'; want=set(int(x) for x in sys.argv[2].split(',')) if TEST else set()
P=cv2.imread(V+'plateP.png').astype(np.float32)
Pdof=cv2.GaussianBlur(P,(0,0),1.1)
Cp=np.zeros((1080,1920,3),np.float32); Cp[60:910,400:1520]=cv2.imread(V+'chairplate.png').astype(np.float32)
CBo=np.zeros((1080,1920),np.uint8); CBo[60:910,400:1520]=np.load(V+'cbm.npy')
CBo=cv2.dilate(CBo,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
# where the new chair is (dark leather behind her) the shadow is stronger
_pl=P.mean(-1); CHR=cv2.GaussianBlur(((_pl<45)).astype(np.float32),(0,0),6); CHR[:60]=0; CHR[920:]=0
med=cv2.imread(S+'yt/med.png').astype(np.float32)
bold=cv2.imread(S+'yt/bold2.png').astype(np.float32)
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
i=0; aprev=None; fprev=None
while True:
    ok,f=cap.read()
    if not ok: break
    okh,h=hcap.read()
    fcur=f.astype(np.float32)
    if TEST and i not in want:
        fprev=fcur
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
    outer=cv2.dilate(m,np.ones((7,7),np.uint8)).astype(np.float32)
    ratio=np.clip((Yh-3)/np.maximum(Ys,1),0,1)
    soft=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)
    a0=np.where(Ys>35,ratio,soft)*outer
    a0=np.maximum(a0,cv2.erode(m,np.ones((5,5),np.uint8)).astype(np.float32))
    # smooth the cut line (no stair steps), then pull it ~1 px inward with a 2 px soft ramp
    a1=cv2.GaussianBlur(a0,(0,0),1.3); a1=np.clip((a1-.30)/.62,0,1)
    a2=cv2.GaussianBlur(a0,(0,0),2.2); a2=np.clip((a2-.40)/.55,0,1)
    hairz=cv2.GaussianBlur(((ff[...,2]-ff[...,0]>25)&(Ys<170)&(yy<560)).astype(np.float32),(0,0),3)
    a=a1*(1-hairz)+np.minimum(a1,a2+.0)*0+a2*hairz
    a=a*a*(3-2*a)
    # moving hands: edge as soft as the motion blur in the picture
    motA=cv2.GaussianBlur(np.abs(ff-fprev).mean(-1),(0,0),4) if fprev is not None else np.zeros_like(Ys)
    wm=cv2.GaussianBlur(np.clip((motA-4)/8,0,1),(0,0),4)
    # motion-blurred hands/shoulders: un-mix the known OLD background so the blur becomes see-through
    g1=np.median(ff[probe].mean(-1)/np.maximum(med[probe].mean(-1),1))
    Bo=np.where(CBo[...,None]>0,Cp*g1,bold*g1)
    corem=cv2.erode(m,np.ones((15,15),np.uint8)).astype(np.float32)
    wc=cv2.GaussianBlur(corem,(0,0),6)
    Fc=cv2.GaussianBlur(ff*corem[...,None],(0,0),6)/np.maximum(wc,1e-4)[...,None]
    Fc8=cv2.GaussianBlur(ff*corem[...,None],(0,0),16)/np.maximum(cv2.GaussianBlur(corem,(0,0),16),1e-4)[...,None]
    Fc=np.where((wc>.03)[...,None],Fc,Fc8)
    dv=Fc-Bo; nn=(dv*dv).sum(-1)
    au=np.clip(((ff-Bo)*dv).sum(-1)/np.maximum(nn,1),0,1)
    au=cv2.GaussianBlur(au,(0,0),1.2)
    res=np.abs(ff-(au[...,None]*Fc+(1-au)[...,None]*Bo)).mean(-1)
    fit=cv2.GaussianBlur(np.clip(1-(res-12)/18,0,1),(0,0),2)
    rel=np.clip((np.sqrt(nn)-45)/60,0,1)
    distm=cv2.distanceTransform(m,cv2.DIST_L2,3)
    band=(cv2.dilate(m,np.ones((19,19),np.uint8))>0)&(distm<16)
    gx=cv2.Sobel(Ys,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(Ys,cv2.CV_32F,0,1,ksize=3)
    gm=cv2.dilate(np.sqrt(gx*gx+gy*gy)/4,np.ones((9,9),np.uint8))
    blurry=cv2.GaussianBlur(np.clip((30-gm)/15,0,1),(0,0),3)
    U=(wm*rel*fit*blurry*band).astype(np.float32); U=cv2.GaussianBlur(U,(0,0),1.5)
    a=a*(1-U)+au*U
    # outermost pixels that are bright and colourless over the old window = leftover window light -> background
    g0=np.median(ff[probe].mean(-1)/np.maximum(med[probe].mean(-1),1))
    Bl=(bold*g0).mean(-1)
    dist=cv2.distanceTransform(m,cv2.DIST_L2,3)
    warm=ff[...,2]-ff[...,0]
    bn=((Ys>165)&(warm<18)&(m>0)).astype(np.uint8)
    nb,lb=cv2.connectedComponents(bn,connectivity=8)
    deep=np.zeros(nb,bool); deep[np.unique(lb[(dist>9)&(bn>0)])]=True; deep[0]=True
    mot=cv2.GaussianBlur(np.abs(ff-fprev).mean(-1),(0,0),3) if fprev is not None else np.zeros_like(Ys)
    kill=((dist<7)&(Bl>140)&(bn>0)&~deep[lb]&(mot>5)).astype(np.uint8)   # thin leftovers on moving hands only
    kill=cv2.dilate(kill,E3).astype(np.float32)
    a=a*(1-cv2.GaussianBlur(kill,(0,0),1.0))
    if aprev is not None:
        st_=(np.abs(a-aprev)<.12)&(wm<.2)
        a=np.where(st_,.6*a+.4*aprev,a)
    aprev=a.copy(); fprev=fcur
    gain=np.median(ff[probe].mean(-1)/np.maximum(med[probe].mean(-1),1))
    sh=cv2.GaussianBlur(a,(0,0),16); M=np.float32([[1,0,7],[0,1,12]])
    sh=cv2.warpAffine(sh,M,(W,H))
    bg=Pdof*gain*(1-.30*sh*CHR-.12*sh*(1-CHR))[...,None]+rng.normal(0,.75,(H,W,1)).astype(np.float32)
    # foreground: source pixels in the solid core (unchanged), HF premultiplied colour on edges (old bg removed)
    # edge colour: subject colour pushed outward from the solid core -> no old window / old chair in the fringe
    hard=cv2.erode((a>.985).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32)
    def ext(sig):
        w=cv2.GaussianBlur(hard,(0,0),sig); return cv2.GaussianBlur(ff*hard[...,None],(0,0),sig)/np.maximum(w,1e-4)[...,None], w
    Fe,w3=ext(3); Fe8,w8=ext(9)
    Fe=np.where((w3>.02)[...,None],Fe,Fe8)
    # keep the source texture where it is darker than the extension (hair strands), never brighter (fringe)
    Fx=np.minimum(ff,Fe+8)
    k=cv2.GaussianBlur(hard,(0,0),1.0)
    fg=k[...,None]*ff+(1-k)[...,None]*(.5*Fx+.5*Fe)
    Fu=np.clip((ff-(1-a)[...,None]*Bo)/np.maximum(a,.2)[...,None],Fc*.8,Fc*1.2+8)
    fg=fg*(1-U)[...,None]+Fu*U[...,None]
    comp=a[...,None]*fg+(1-a)[...,None]*bg
    comp=np.where((a>.999)[...,None]&(hard>0)[...,None]&(U<.05)[...,None],ff,comp)
    # light wrap (new decor colours on the rim)
    rim=np.clip(cv2.GaussianBlur(1-a,(0,0),3)-(1-a),0,1)*(a>.05)
    rim=(rim*.45)[...,None]
    comp=comp*(1-rim)+cv2.GaussianBlur(bg,(0,0),6)*rim
    o=ff*(1-REG[...,None])+comp*REG[...,None]
    o=np.clip(o+.5,0,255).astype(np.uint8)
    if TEST:
        cv2.imwrite(V+f'y{i}.png',o); cv2.imwrite(V+f'ya{i}.png',(a*255).astype(np.uint8))
    else:
        enc.stdin.write(o.tobytes())
    i+=1
if not TEST:
    enc.stdin.close(); enc.wait()
print('DONE',i)
