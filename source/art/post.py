import cv2,numpy as np,glob,os
R=np.random.default_rng(2)
# 실제 골무 사진(NPS, 퍼블릭 도메인) 따내기
p='/tmp/claude-tool-results/6e0c4389-0889-5b89-a66b-4eda77fc965b/mcp-remote-browser-blob-1797894034501-pfsx1g-d4d0695c.jpg'
i=cv2.imread(p)[515:755,535:735];i=cv2.resize(i,None,fx=4,fy=4,interpolation=cv2.INTER_LANCZOS4)
m=np.full(i.shape[:2],cv2.GC_BGD,'u1');m[70:890,80:720]=cv2.GC_PR_FGD
poly=np.array([[210,140],[600,140],[640,560],[680,700],[560,840],[260,840],[110,700],[160,560]]);cv2.fillPoly(m,[poly],cv2.GC_FGD)
cv2.grabCut(i,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
a=((m==1)|(m==3)).astype('u1')*255;n,l,s,_=cv2.connectedComponentsWithStats(a);a=(l==1+s[1:,4].argmax()).astype('u1')*255
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((41,41)));a=cv2.erode(cv2.GaussianBlur(a,(0,0),14),np.ones((15,15)));a=np.clip((a.astype('f4')-128)*4+128,0,255).astype('u1')
j=cv2.addWeighted(i,1.9,cv2.GaussianBlur(i,(0,0),5),-.75,14);cv2.imwrite('ren/thimble.png',cv2.merge([*cv2.split(j),a]))
def trim(n,o,w):
  i=cv2.imread(f'ren/{n}.png',-1);y,x=np.where(i[...,3]>10);i=i[y.min():y.max()+1,x.min():x.max()+1];k=w/max(i.shape[:2]);i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);cv2.imwrite(f'cut/{o}.webp',i,[cv2.IMWRITE_WEBP_QUALITY,84])
for n in 'watch glasses scarf phone ledger0 ledger1 thimble'.split():trim(n,n,620)
trim('laptop','laptop',900)
for o in(0,1):c=cv2.imread(f'cut/card{o}.png');cv2.imwrite(f'cut/card{o}.webp',cv2.resize(c,(420,650),interpolation=cv2.INTER_AREA),[1,84]) if 0 else cv2.imwrite(f'cut/card{o}.webp',cv2.resize(c,(420,650),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
def photo(n,o,sm=None):
  g=cv2.cvtColor(cv2.imread(f'ren/{n}.png')[...,:3],cv2.COLOR_BGR2GRAY).astype('f4');h,w=g.shape
  if sm:
    x,y=int(sm[0]*w),int(sm[1]*h);k=np.zeros((61,61),'f4');cv2.line(k,(6,38),(54,22),1,5);k/=k.sum();b=cv2.GaussianBlur(cv2.filter2D(g,-1,k),(0,0),3)
    M=np.zeros((h,w),'f4');cv2.ellipse(M,(x,y),(46,42),0,0,360,1,-1);M=cv2.GaussianBlur(M,(0,0),9);g=g*(1-M)+b*M
  g=cv2.GaussianBlur(g,(0,0),1.7);g=(g-np.percentile(g,1))/(np.percentile(g,99.3)-np.percentile(g,1))
  g=np.clip(g,0,1)**.95;nz=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype('f4'),(0,0),.9);g+=nz/nz.std()*.05
  yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];g*=1-.3*(xx**2+yy**2)/2;g=20+g*212
  B=34;f=np.full((h+2*B,w+2*B),238,'f4');f[B:-B,B:-B]=np.clip(g,14,236);f+=R.normal(0,1.6,f.shape);f=cv2.merge([f*.965,f*.99,f]);cv2.imwrite(f'cut/{o}.webp',np.clip(f,0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,80])

def cphoto(n,o,sm=None):
  g=cv2.imread(f'ren/{n}.png')[...,:3].astype('f4');h,w=g.shape[:2]
  if sm:
    x,y=int(sm[0]*w),int(sm[1]*h);k=np.zeros((61,61),'f4');cv2.line(k,(6,38),(54,22),1,5);k/=k.sum();b=cv2.GaussianBlur(cv2.filter2D(g,-1,k),(0,0),3)
    M=np.zeros((h,w),'f4');cv2.ellipse(M,(x,y),(46,42),0,0,360,1,-1);M=cv2.GaussianBlur(M,(0,0),9)[...,None];g=g*(1-M)+b*M
  g=cv2.GaussianBlur(g,(0,0),3.6);a,c=np.percentile(g,1),np.percentile(g,99.5);g=np.clip((g-a)/(c-a),0,1)
  l=g.mean(2,keepdims=True);g=l*.82+(g-l)*.34;g=g**1.12;g=g*np.float32([.74,.86,.93])+np.float32([.12,.10,.11])   # 바랜 필름 색
  nz=cv2.GaussianBlur(R.normal(0,1,(h,w,3)).astype('f4'),(0,0),.8);g+=nz/nz.std()*.045
  yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];g*=(1-.42*(xx**2+yy**2)/2)[...,None];g=np.clip(g,0,1)*242
  t=np.full((46,300),0,'u1');cv2.putText(t,"'04  8 21",(4,34),cv2.FONT_HERSHEY_DUPLEX,.95,255,2,cv2.LINE_AA);m=cv2.GaussianBlur(t,(0,0),1)[...,None]/255.;Y,X=h-66,w-215;p=g[Y:Y+46,X:X+205];m=m[:,:205];g[Y:Y+46,X:X+205]=p*(1-m)+np.float32([40,130,250])*m
  B=30;f=np.full((h+2*B,w+2*B,3),(232,238,240),'f4');f[B:-B,B:-B]=g;cv2.imwrite(f'cut/{o}.webp',np.clip(f,0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,82])
cphoto('group0','group0');cphoto('group1','group1',[float(q) for q in open('smear.txt').read().split()]);photo('stage','print0')
