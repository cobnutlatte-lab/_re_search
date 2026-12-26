# 코르크 질감: 알갱이(보로노이)와 부스러기를 코드로 그린다. 이음매 없이 반복된다
import numpy as np
from PIL import Image,ImageFilter
from scipy.spatial import cKDTree
R=np.random.default_rng(21);N=1024;n=26000
P=R.random((n,2))*N;Q=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)])
y,x=np.mgrid[:N,:N];X=np.stack([x,y],-1).reshape(-1,2)+R.normal(0,1.1,(N*N,2))
d,i=cKDTree(Q).query(X,k=2);i=i[:,0]%n
C=np.array([[190,144,92],[202,158,106],[176,128,78],[212,170,118],[158,110,64],[122,80,44]],float);C=C*.62+np.array([192,148,98])*.38;k=R.choice(6,n,p=[.32,.27,.2,.12,.07,.02]);col=C[k]+R.normal(0,7,(n,1))
im=col[i];e=np.clip((d[:,1]-d[:,0])/2.2,0,1)[:,None];im=im*(.8+.2*e)+R.normal(0,5,(N*N,1))
im=Image.fromarray(np.clip(im,0,255).astype('u1').reshape(N,N,3)).resize((512,512),Image.LANCZOS)
im.save('cut/cork.jpg',quality=80);im.save('tex/cork.png')
