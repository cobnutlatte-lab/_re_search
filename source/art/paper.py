"""Seamless pale paper texture, 2000 px wide. usage: python3 paper.py out.png [height=5200] [seed=31]"""
import cv2,numpy as np,sys
out=sys.argv[1];H=int(sys.argv[2]) if len(sys.argv)>2 else 5200;W=2000
r=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 31)
def nz(s):
  q=max(1,int(s//3));z=cv2.GaussianBlur(r.normal(0,1,(H//q+3,W//q+3)).astype('f4'),(0,0),s/q);return cv2.resize(z/z.std(),(W,H),interpolation=cv2.INTER_CUBIC)
h=nz(2.2)*.55+nz(5)*.9+nz(13)*1.3+nz(40)*2.2
rel=cv2.GaussianBlur(h,(0,0),1.1);rel=rel-cv2.warpAffine(rel,np.float32([[1,0,2],[0,1,3]]),(W,H),borderMode=cv2.BORDER_REFLECT);rel/=rel.std()
g=240+rel*3+nz(260)*2.2+np.minimum(nz(70)+.6,0)*4+r.normal(0,2.2,(H,W))
m=np.zeros((H,W),'u1')
for k in range(int(260*H/5200)):   # stray fibres
  x,y,a,l=r.uniform(0,W),r.uniform(0,H),r.uniform(0,6.28),r.uniform(6,34);t=np.linspace(0,1,8);b=r.uniform(-1.2,1.2)
  P=np.stack([x+l*t*np.cos(a+b*t),y+l*t*np.sin(a+b*t)],1);cv2.polylines(m,[np.int32(P*16)],False,int(r.uniform(50,150)),1,cv2.LINE_AA,4)
g-=m*.28
cv2.imwrite(out,np.clip(g,170,252).astype('u1'))
