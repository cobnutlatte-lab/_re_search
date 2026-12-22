from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
R=np.random.default_rng(5)
S='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';F='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
sa=lambda s:ImageFont.truetype(S,s,index=1);se=lambda s:ImageFont.truetype(F,s,index=1);pen=lambda s:ImageFont.truetype('pen.ttf',s)
def noise(im,a=5):x=np.asarray(im).astype('f4');return Image.fromarray(np.clip(x+R.normal(0,a,x.shape[:2]+(1,)),0,255).astype('u1'))
def bars(d,x0,y0,x1,y1,st=22,c='#8a8a86',h=9):
  for y in range(y0,y1,st):d.rectangle([x0,y,x1-int(R.integers(0,40)),y+h],fill=c)
im=Image.new('RGB',(900,1240),'#f6f5ee');d=ImageDraw.Draw(im);d.text((450,130),'감 정 서',font=se(92),fill='#1a2022',anchor='mm');d.line([80,215,820,215],fill='#1a2022',width=5)
for i in range(6):y=300+i*135;bars(d,80,y,700,y+30,60,'#2e3638',14);d.rectangle([80,y+38,650,y+92],outline='#b72d24',width=5)
noise(im,3).save('tex/report.png')
im=Image.new('RGB',(900,1240),'#efeee6');d=ImageDraw.Draw(im);d.text((450,120),'진술조서',font=se(80),fill='#1a2022',anchor='mm')
for i in range(5):d.rectangle([80,210+i*50,820,260+i*50],outline='#333',width=3)
bars(d,80,520,820,1100,40,'#77797a',10);noise(im,3).save('tex/form.png')
def news(n,h,seed):
  im=Image.new('RGB',(900,1200),'#c9c4b2');d=ImageDraw.Draw(im);d.text((40,60),['월천신문','한강일보','골목신문'][seed],font=se(74),fill='#191919',anchor='lm');d.line([40,115,860,115],fill='#111',width=6)
  for i,t in enumerate(h):d.text((40,185+i*98),t,font=se(84),fill='#151515',anchor='lm')
  d.rectangle([330,400,860,800],fill='#1b1b1b');g=Image.fromarray((np.clip(R.normal(60,26,(20,26)),0,160)).astype('u1')).resize((490,360),3).convert('RGB');im.paste(g,(350,420))
  bars(d,40,400,300,1160,19,'#7d7a6e',7);bars(d,330,830,585,1160,19,'#7d7a6e',7);bars(d,610,830,860,1160,19,'#7d7a6e',7);noise(im,7).save(f'tex/{n}.png')
news('n0',['사람을','찾습니다'],0);news('n1',['일터가 곧','예배당'],1);news('n2',['불 켜 둔 채','떠난 골목'],2)
im=Image.new('RGB',(800,360),'#f3f1e8');d=ImageDraw.Draw(im);d.rectangle([0,0,800,84],fill='#b72d24');d.text((400,42),'증 거 물',font=sa(58),fill='white',anchor='mm')
for i,t in enumerate(('사건','봉인','담당')):d.text((40,132+i*78),t,font=sa(40),fill='#333',anchor='lm');d.line([150,160+i*78,760,160+i*78],fill='#555',width=3)
d.text((170,132),'미제 재감정',font=pen(62),fill='#1c2f5a',anchor='lm');d.text((170,288),'김선오',font=pen(62),fill='#1c2f5a',anchor='lm');im.save('tex/label2.png')
im=Image.new('RGB',(640,240),'#120404');d=ImageDraw.Draw(im);d.text((320,112),'2:21',font=sa(190),fill='#ff3b22',anchor='mm');b=im.filter(ImageFilter.GaussianBlur(14));im=Image.fromarray(np.clip(np.asarray(im).astype(int)+np.asarray(b),0,255).astype('u1'));im.save('tex/led.png')
Image.open('cut/cork.jpg').resize((512,512)).save('tex/cork.png')
im=Image.new('RGB',(700,900),'#f1eede');d=ImageDraw.Draw(im)
for i in range(16):d.line([0,90+i*50,700,90+i*50],fill='#9fb4bb',width=3)
for i,t in enumerate(('붉은 어둠','물, 숫자','그건 내 거야','2시 21분')):d.text((60,110+i*100),t,font=pen(92),fill='#1d3a66',anchor='lm')
im.save('tex/memo.png')
