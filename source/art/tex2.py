import glob,math,random
from fontTools.ttLib import TTFont
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
f=[x for x in glob.glob('node_modules/@fontsource/nanum-pen-script/files/*korean*.woff2')][0]
t=TTFont(f);t.flavor=None;t.save('pen.ttf')
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
pen=lambda s:ImageFont.truetype('pen.ttf',s);sans=lambda s:ImageFont.truetype(SANS,s,index=1)
R=np.random.default_rng(3)
def grain(im,a=5,blot=5):
  x=np.asarray(im.convert('RGB')).astype('f4');h,w=x.shape[:2]
  n=np.asarray(Image.fromarray((R.random((h//60+2,w//60+2))*255).astype('u1')).resize((w,h),3)).astype('f4')/255-.5
  return Image.fromarray(np.clip(x+R.normal(0,a,(h,w,1))+n[...,None]*blot*3,0,255).astype('u1'))
# watch face 2:21
im=Image.new('RGB',(1000,1000),'#eee9d8');d=ImageDraw.Draw(im)
for i in range(60):
  a=math.radians(i*6);r=440 if i%5 else 400;d.line([500+470*math.sin(a),500-470*math.cos(a),500+r*math.sin(a),500-r*math.cos(a)],fill='#26241f',width=5 if i%5 else 16)
for i in range(1,13):
  a=math.radians(i*30);d.text((500+330*math.sin(a),500-330*math.cos(a)),str(i),font=sans(82),fill='#26241f',anchor='mm')
d.text((500,300+30),'한 빛',font=sans(34),fill='#555',anchor='mm')
grain(im,4,8).save('tex/wface.png')
# ledger
def page(rows,x0,hl=None):
  im=Image.new('RGB',(1000,1440),'#efe8d2');d=ImageDraw.Draw(im)
  for i in range(22):d.line([40,150+i*58,960,150+i*58],fill='#a9bcc0',width=3)
  for x in(250,720):d.line([x,90,x,1400],fill='#c58d86',width=3)
  for i,(a,b,c) in enumerate(rows):
    y=128+i*58
    for x,tx in((55,a),(275,b),(745,c)):d.text((x,y+R.integers(-4,4)),tx,font=pen(58),fill=hl if hl and i>=hlat else '#2b3340',anchor='lm')
  return grain(im,4,8)
hlat=99
L=[('12.%d'%(i+8),random.Random(i).choice(['라면 2','건전지 2','휴지 1','양초 1','공책 3','비누 2','실 1','성냥 1']),random.Random(i*3).choice(['외상','받음','받음'])) for i in range(14)]+[('12.23','건전지 2','받음'),('12.23','양초 1','받음')]
page(L,0).save('tex/la.png');page([],0).save('tex/lb0.png')
im=page([],0);d=ImageDraw.Draw(im)
for y,s in((600,'2020년 12월 24일'),(720,'만년필 1'),(840,'김호준')):d.text((500,y),s,font=pen(130),fill='#10204a',anchor='mm')
im.save('tex/lb1.png')
# card
def card(on):
  im=Image.new('RGB',(620,960),'#e3cf9c');d=ImageDraw.Draw(im);d.ellipse([288,26,332,70],fill='#5c6a6a');d.text((310,115),'출 근 카 드',font=sans(44),fill='#3a3527',anchor='mm')
  d.text((40,175),'성명  서미란',font=sans(30),fill='#3a3527',anchor='lm');d.text((580,175),'2009년 8월',font=sans(30),fill='#3a3527',anchor='rm')
  d.rectangle([30,205,590,800],outline='#8b7440',width=4)
  for x in(130,360):d.line([x,205,x,800],fill='#8b7440',width=3)
  for i in range(12):d.line([30,205+i*50,590,205+i*50],fill='#8b7440',width=2)
  for x,s in((80,'일'),(245,'출근'),(475,'퇴근')):d.text((x,230),s,font=sans(26),fill='#3a3527',anchor='mm')
  D=[('1','13:54','22:01'),('3','13:53','22:01'),('4','13:51','22:06'),('5','13:56','22:03'),('6','13:55','22:04'),('7','13:52','')]
  for i,r in enumerate(D):
    for x,s in zip((80,245,475),r):d.text((x+R.integers(-6,6),280+i*50+R.integers(-5,5)),s,font=sans(31),fill='#33406e',anchor='mm')
  if on:
    l=Image.new('RGBA',im.size,(0,0,0,0));q=ImageDraw.Draw(l);q.text((310,868),'2019.10.31  14:30',font=sans(48),fill=(142,26,20,255),anchor='mm');b=l.filter(ImageFilter.GaussianBlur(5));l=l.rotate(-2,center=(310,868));im.paste(b,(8,6),b);im.paste(l,(0,0),l)
  return grain(im,5,4)
card(0).save('cut/card0.png');card(1).save('cut/card1.png')
# scarf cloth
im=Image.new('RGB',(1200,1200),'#dcdcd0');d=ImageDraw.Draw(im)
for i in range(30):
  for j in range(30):x=i*42+(j%2)*21;y=j*42;d.ellipse([x-7,y-7,x+7,y+7],fill='#4b7280')
st=Image.new('L',im.size,0);q=ImageDraw.Draw(st)
for k in range(40):a=R.uniform(0,6.3);r=R.uniform(0,110);x,y=600+r*math.cos(a)*1.3,640+r*math.sin(a);z=R.uniform(25,70);q.ellipse([x-z,y-z,x+z,y+z],fill=230)
st=st.filter(ImageFilter.GaussianBlur(9));im.paste(Image.new('RGB',im.size,'#5e2f20'),(0,0),st);grain(im,8,6).save('tex/cloth.png')
# phone
im=Image.new('RGB',(560,1120),'#cfdde0');d=ImageDraw.Draw(im);d.rectangle([0,0,560,90],fill='#2d5458');d.text((40,46),'도윤석',font=sans(36),fill='white',anchor='lm')
def bub(y,ls,me=0):
  h=30+len(ls)*44;w=max(d.textlength(s,font=sans(30)) for s in ls)+40;x=530-w if me else 30;d.rounded_rectangle([x,y,x+w,y+h],18,fill='#ffe37a' if me else 'white')
  for i,s in enumerate(ls):d.text((x+20,y+18+i*44),s,font=sans(30),fill='#222')
  return y+h+22
y=bub(130,['선오야 나 어떡하지']);y=bub(y,['연통에 장갑 넣었어','겁만 주려고 했는데','아저씨가 안 나와']);bub(y+20,['괜찮아'],1)
x,y=560,300
for a in(2.5,2.9,2.2,3.3):
  p=[(430,360)]
  for k in range(9):u,v=p[-1];a+=R.uniform(-.4,.4);p.append((u+60*math.cos(a),v+60*math.sin(a)))
  d.line(p,fill='#f7fbfb',width=3)
im.save('tex/phone.png')
# laptop screen
im=Image.new('RGB',(1280,800),'#f4f8f7');d=ImageDraw.Draw(im);d.rectangle([0,0,1280,64],fill='#103a3e');d.text((640,290),'찾음',font=sans(150),fill='#1b6a70',anchor='mm');d.rounded_rectangle([240,420,1040,520],50,outline='#1b6a70',width=8,fill='white');d.line([290,445,290,495],fill='#222',width=6);im.save('tex/scr.png')
im=Image.new('RGB',(1600,240),'#e9e9e2');d=ImageDraw.Draw(im);d.text((800,120),'경로잔치  9월 17일 오후 2시',font=sans(100),fill='#181818',anchor='mm');im.save('tex/banner.png')
