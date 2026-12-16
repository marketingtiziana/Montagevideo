import cv2,numpy as np
SC=2
def load(name):
    im=cv2.imread(f'dl/dev/{name}.png')
    return cv2.resize(im,None,fx=SC,fy=SC,interpolation=cv2.INTER_LANCZOS4)
def white_comps(im):
    mn=im.min(2); rng=im.max(2).astype(int)-mn
    m=((mn>236)&(rng<12)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(m)
    return lab,st
def comp_at(im,pt):
    lab,st=white_comps(im)
    i=lab[int(pt[1]*SC),int(pt[0]*SC)]
    assert i>0,('no screen at',pt)
    return (lab==i).astype(np.uint8)
def line_intersect(l1,l2):
    (vx1,vy1,x1,y1),(vx2,vy2,x2,y2)=l1,l2
    A=np.array([[vx1,-vx2],[vy1,-vy2]]);b=np.array([x2-x1,y2-y1])
    t=np.linalg.solve(A,b)[0]; return np.array([x1+t*vx1,y1+t*vy1])
def quad_from_mask(m):
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea); hull=cv2.convexHull(c)
    hp=cv2.approxPolyDP(hull,1.5,True).reshape(-1,2).astype(float)
    n=len(hp)
    def area(q):
        x=q[:,0];y=q[:,1];return 0.5*abs(np.dot(x,np.roll(y,1))-np.dot(y,np.roll(x,1)))
    best=(0,None)
    for i in range(n):
        for k in range(i+2,n):
            a,c2=hp[i],hp[k]; d=c2-a
            cr=lambda P:(d[0]*(P[:,1]-a[1])-d[1]*(P[:,0]-a[0]))
            mid=hp[i+1:k]; rest=np.concatenate([hp[k+1:],hp[:i]])
            if len(mid)==0 or len(rest)==0: continue
            A=np.abs(cr(mid)).max()/2+np.abs(cr(rest)).max()/2
            if A>best[0]: best=(A,(i,int(np.argmax(np.abs(cr(mid))))+i+1,k,rest[np.argmax(np.abs(cr(rest)))]))
    i,j,k,lp=best[1]
    ap=np.array([hp[i],hp[j],hp[k],lp])
    cen=ap.mean(0); ang=np.arctan2(ap[:,1]-cen[1],ap[:,0]-cen[0]); ap=ap[np.argsort(ang)]
    # start at top-left-most (min x+y)
    st=np.argmin(ap.sum(1)); corners=[ap[(st+t)%4] for t in range(4)]
    H=hull.reshape(-1,2).astype(float); samp=[];tang=[]
    for t in range(len(H)):
        p0,p1=H[t],H[(t+1)%len(H)]; L=np.linalg.norm(p1-p0)
        if L<1e-6: continue
        u=(p1-p0)/L
        for f in np.arange(0,L,1.5): samp.append(p0+u*f); tang.append(u)
    samp=np.array(samp);tang=np.array(tang)
    lines=[]
    dists=[];dirs=[]
    for k in range(4):
        a_,b_=corners[k],corners[(k+1)%4]; u=(b_-a_)/np.linalg.norm(b_-a_); nrm=np.array([-u[1],u[0]])
        dists.append(np.abs((samp-a_)@nrm)); dirs.append(u)
    dists=np.array(dists); near=np.argmin(dists,0)
    for k in range(4):
        u=dirs[k]; cr=np.abs(tang[:,0]*u[1]-tang[:,1]*u[0]); dot=tang@u
        sel=samp[(near==k)&(cr<0.06)&(dot>0)]
        if len(sel)<10: a_=corners[k]; lines.append(np.array([u[0],u[1],a_[0],a_[1]]))
        else: lines.append(cv2.fitLine(sel.astype(np.float32),cv2.DIST_L2,0,0.01,0.01).ravel())
    q=[line_intersect(lines[(k-1)%4],lines[k]) for k in range(4)]
    return np.array(q,np.float32)
def screen_mask(m,grow=6,img=None):
    mm=cv2.dilate(m,np.ones((2*grow+1,2*grow+1),np.uint8)).astype(np.float32)
    if img is None: return cv2.GaussianBlur(mm,(3,3),0)
    mn=img.min(2).astype(np.float32)
    soft=np.clip((mn-70)/(225-70),0,1)
    return soft*mm
def apply_screen(dev,quad,mask,content_rgb,reflect=0.10):
    h,w=content_rgb.shape[:2]
    src=np.float32([[0,0],[w,0],[w,h],[0,h]])
    M=cv2.getPerspectiveTransform(src,quad)
    warped=cv2.warpPerspective(content_rgb,M,(dev.shape[1],dev.shape[0]),flags=cv2.INTER_AREA if False else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # glass reflection: diagonal soft band
    H,W=dev.shape[:2]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    x0,y0=quad[:,0].min(),quad[:,1].min();x1,y1=quad[:,0].max(),quad[:,1].max()
    u=((xx-x0)/(x1-x0+1e-6))+((yy-y0)/(y1-y0+1e-6))*0.6
    refl=np.clip(1-np.abs(u-0.35)/0.35,0,1)**2*reflect + np.clip((0.55-u)/0.55,0,1)*reflect*0.4
    out=warped.astype(np.float32)
    out=out+(255-out)*refl[...,None]
    m=mask[...,None]
    res=dev.astype(np.float32)*(1-m)+out*m
    return np.clip(res,0,255).astype(np.uint8)
