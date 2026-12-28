import cv2,numpy as np,sys
i=sys.argv[1]
A=cv2.imread('finalA_3840.png').astype(np.float32)
G=cv2.imread(f'chair/g{i}.png').astype(np.float32)
def chairness(I):
  b,g,r=I[...,0],I[...,1],I[...,2]; v=I.max(2)
  neutral=np.clip(1-(b-r-6)/10,0,1)   # navy wall has b>>r
  dark=np.clip((165-v)/30,0,1)
  warm=np.clip(1-(r-b-14)/10,0,1)     # exclude hair/skin (r>>b)
  return neutral*dark*warm
C=np.maximum(chairness(A),chairness(G))
roi=np.zeros(C.shape,np.float32); roi[300:1840,1250:2950]=1
C=cv2.GaussianBlur(C*roi,(0,0),2)
Mb=(C>0.5).astype(np.uint8)
Mb=cv2.morphologyEx(Mb,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(Mb)
keep=np.zeros_like(Mb)
for k in range(1,n):
  if st[k,4]>3000: keep[l==k]=1
keep=cv2.dilate(keep,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
Mg=cv2.GaussianBlur(keep.astype(np.float32),(0,0),1.5)
d=cv2.GaussianBlur(np.abs(G-A).max(2),(0,0),2)
M=Mg*np.clip((d-3)/6,0,1)
al=cv2.resize(cv2.imread('alpha_dbg.png',0),(3840,2160),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
P=((al>0.5)&(chairness(A)<0.3)).astype(np.uint8)
P=cv2.erode(P,np.ones((5,5),np.uint8))
bx=(slice(480,590),slice(2150,2290))
Ab=A[bx]; neu=(np.abs(Ab[...,2]-Ab[...,0])<12)&(Ab.max(2)<175)
P[bx][neu]=0
P[1000:,1700:2220]=1   # microphone + stand
P=cv2.GaussianBlur(P.astype(np.float32),(0,0),1.2)
M=M*(1-P)
fx=np.zeros_like(M); fx[505:552,2200:2300]=1; fx=cv2.GaussianBlur(fx,(0,0),3)
Ab=A; warm=np.clip(((Ab[...,2]-Ab[...,0])-10)/10,0,1)
M=np.maximum(M,fx*(1-warm))

M=cv2.GaussianBlur(M,(0,0),1.0)
Pw=((al>0.5)&((A[...,2]-A[...,0])>8)).astype(np.float32)
Pw=cv2.GaussianBlur(Pw,(0,0),0.8)
M=M*(1-Pw)
O=G*M[...,None]+A*(1-M[...,None])
y0,y1,x0,x1=700,860,2290,2386
blk=O[y0:y1,x0:x1]; bm=(((blk[...,0]-blk[...,2])>6)|(blk.mean(2)-cv2.medianBlur(blk.astype(np.uint8),15).mean(2)>9)).astype(np.uint8)*255
O8=O.astype(np.uint8); sub=O8[y0:y1,x0:x1].copy()
O8[y0:y1,x0:x1]=cv2.inpaint(sub,cv2.dilate(bm,np.ones((3,3),np.uint8)),5,cv2.INPAINT_TELEA)
O=O8.astype(np.float32)
cv2.imwrite(f'chair/m{i}_3840.png',O.astype(np.uint8))
cv2.imwrite(f'chair/M{i}.jpg',cv2.resize((M*255).astype(np.uint8),(960,540)))
O1=cv2.resize(O,(1920,1080),interpolation=cv2.INTER_AREA).astype(np.uint8)
cv2.imwrite(f'chair/full{i}.jpg',O1[80:980,420:1580],[cv2.IMWRITE_JPEG_QUALITY,85])
def c(x,y,w,h):return cv2.resize(O1[y:y+h,x:x+w],(w*2,h*2),interpolation=cv2.INTER_NEAREST)
cv2.imwrite(f'chair/z{i}.jpg',np.vstack([np.hstack([c(640,200,350,260),c(1000,200,350,260)]),np.hstack([c(560,600,350,260),c(1100,600,350,260)])]),[cv2.IMWRITE_JPEG_QUALITY,85])
