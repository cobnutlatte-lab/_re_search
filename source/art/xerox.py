"""Turn a transparent render into a high-contrast photocopy cut-out.
usage: python3 xerox.py in.png out.png [--th 0.55 | --pct 45] [--noise 0.02] [--no-outline]
  --th   fixed threshold on 0..1 brightness (white objects: .5-.8, dark metal: .4-.55)
  --pct  percent of the object's pixels that turn black (good start for metal/glass: 35-52)
  --noise grain amount (0.02 clean, 0.055 gritty)
The object keeps a soft white halo and a thin black outline so it reads on light paper."""
import cv2,numpy as np,argparse
p=argparse.ArgumentParser();p.add_argument('i');p.add_argument('o');p.add_argument('--th',type=float);p.add_argument('--pct',type=float)
p.add_argument('--noise',type=float,default=.02);p.add_argument('--no-outline',action='store_true');p.add_argument('--seed',type=int,default=5)
A=p.parse_args();rng=np.random.default_rng(A.seed)
i=cv2.imread(A.i,-1);i=cv2.copyMakeBorder(i,16,16,16,16,cv2.BORDER_CONSTANT,value=(0,0,0,0))
g=cv2.cvtColor(i[...,:3],cv2.COLOR_BGR2GRAY);a=i[...,3]
loc=cv2.GaussianBlur(g,(0,0),40);nz=cv2.GaussianBlur(rng.normal(0,1,g.shape).astype('f4'),(0,0),1.1);nz/=nz.std()
v=g/255.+(g.astype('f4')-loc)/255*.35+nz*A.noise
th=A.th if A.th is not None else np.percentile(v[a>200],A.pct if A.pct is not None else 45)
b=np.clip((v-th)/.07+.5,0,1)
o=cv2.GaussianBlur(cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),(0,0),.8)
al=a/255.;L=(b*235+12)*al+250*(1-al)
if not A.no_outline:
  ed=(a>128).astype('u1')*255;ed=cv2.subtract(ed,cv2.erode(ed,np.ones((5,5),'u1')));L=np.where(ed>0,14,L)
ys,xs=np.where(o>8);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]
L=L.astype('u1')[s];cv2.imwrite(A.o,cv2.merge([L,L,L,o[s]]));print(A.o,L.shape)
