import glob,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,cv2
R=np.random.default_rng(21)
pen=lambda s:ImageFont.truetype('pen.ttf',s);sans=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',s,index=1)
def grain(im,a=5,b=.03):
  x=np.asarray(im.convert('RGB')).astype('f4');h,w=x.shape[:2];f=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype('f4'),(0,0),24);f/=f.std();return Image.fromarray(np.clip(x*(1+f[...,None]*b)+R.normal(0,a,(h,w,1)),0,255).astype('u1'))
# 모직 코트 천
x=np.ones((1400,1400,3),'f4')*np.float32([142,104,70]);n=R.normal(0,1,(1400,1400)).astype('f4');n=cv2.GaussianBlur(n,(0,0),1.4)*3+cv2.GaussianBlur(n,(0,0),7)*9;x*=(1+n[...,None]*.09);Image.fromarray(np.clip(x,0,255).astype('u1')).save('tex/wool.png')
# 보관증
def ticket(on):
  im=Image.new('RGB',(640,900),'#f0e6c4');d=ImageDraw.Draw(im);d.rectangle([22,22,618,878],outline='#a33a2c',width=5);d.text((320,96),'백조세탁소',font=sans(56),fill='#a33a2c',anchor='mm');d.text((320,158),'보 관 증',font=sans(34),fill='#a33a2c',anchor='mm')
  for i,(a,b) in enumerate((('품목','갈색 코트'),('맡긴 날','11월 2일'),('맡긴 사람','민해경'),('찾은 날',''),('찾은 사람',''))):
    y=240+i*98;d.line([50,y+46,590,y+46],fill='#a33a2c',width=2);d.text((60,y),a,font=sans(30),fill='#a33a2c',anchor='lm');d.text((250,y-2),b,font=pen(66),fill='#22314f',anchor='lm')
  d.text((320,800),'옷을 찾으실 때 이 증을 걷습니다',font=sans(28),fill='#a33a2c',anchor='mm')
  if on:
    l=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(l).text((250,628),'김선오',font=pen(78),fill=(134,18,12,255),anchor='lm');q=l.filter(ImageFilter.GaussianBlur(6));im.paste(q,(0,0),q);im.paste(l,(0,0),l)
  im=grain(im).convert('RGBA');m=Image.new('L',im.size,255);q=ImageDraw.Draw(m)
  for i in range(33):q.ellipse([i*20-6,890,i*20+8,910],fill=0)
  im.putalpha(m);im.resize((440,619),1).save(f'cut/stub{on}.webp',quality=86)
ticket(0);ticket(1)
# 교통카드
im=Image.new('RGBA',(860,540),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,859,539],40,fill='#2f6f8f')
b=Image.new('RGB',(860,540),'#2f6f8f');q=ImageDraw.Draw(b)
for i in range(7):q.arc([-200+i*90,120-i*8,760+i*90,900],180,320,fill=['#77b6c9','#e9c46a','#d8663c'][i%3],width=16)
q.text((54,80),'한내교통',font=sans(58),fill='white',anchor='lm');q.text((54,476),'민해경',font=sans(40),fill='white',anchor='lm');q.rounded_rectangle([650,60,790,164],14,fill='#d9c27a')
for k in(94,128):q.line([650,k,790,k],fill='#8d7a3d',width=4)
for i in range(26):a,c=R.uniform(0,860),R.uniform(0,540);q.line([a,c,a+R.uniform(-120,120),c+R.uniform(-30,30)],fill='#6b9db0',width=1)
m=im.getchannel('A');b=grain(b,4,.02).convert('RGBA');b.putalpha(m);b.thumbnail((600,600),1);b.save('cut/tcard.webp',quality=86)
# 숙박부
def page(rows,on=None):
  im=Image.new('RGB',(1000,1440),'#efe8d2');d=ImageDraw.Draw(im)
  for i in range(22):d.line([40,150+i*58,960,150+i*58],fill='#a9bcc0',width=3)
  for x in(270,640):d.line([x,90,x,1400],fill='#c58d86',width=3)
  for i,(a,b,c) in enumerate(rows):
    for x,t in((60,a),(300,b),(680,c)):d.text((x,128+i*58),t,font=pen(58),fill='#2b3340',anchor='lm')
  if on:
    for y,s in((620,'2014년 8월 21일'),(740,'천기웅'),(860,'명복을 빕니다')):d.text((500,y),s,font=pen(130),fill='#7d1610',anchor='mm')
  return grain(im,4,.02)
nm=['박춘식','이경자','조만호','최덕수','유정란','백승호','허영자','문상철'];rw=[(f'4.{3+i}',random.Random(i).choice(nm),random.Random(i*7).choice(['201호','203호','302호','305호'])) for i in range(10)]+[('4.13','천기웅','304호'),('4.14','신미경','302호')]
page(rw).save('tex/ga.png');page([]).save('tex/gb0.png');page([],1).save('tex/gb1.png')
im=Image.new('RGB',(500,260),'#8f2a20');d=ImageDraw.Draw(im);d.text((250,85),'남천여관',font=sans(66),fill='#f3e3bd',anchor='mm');d.text((250,185),'304',font=sans(100),fill='#f3e3bd',anchor='mm');im.save('tex/tag.png')
