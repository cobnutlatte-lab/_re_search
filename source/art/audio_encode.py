import subprocess,numpy as np,glob,json
U='originals/';sr=44100
T=dict(room=(U+'5b1aaef8-apartment_loop.flac',0),alley=(U+'fc88977c-streets_loop.flac',0),think=(U+'d2553d39-Unsolved-Investigation-isaiah658.wav',0),villa=(U+'c67a6faa-Insistent.ogg',10),yes=(U+'4f3c7f49-remembrance_in_game.ogg',0),no=(U+'fcba81a8-Long_Winter.mp3',8))
CUT=dict(no=124)  # 앞부분만 쓴다(초)
PLAIN={'yes','no'}  # 선율이 있는 곡은 음색을 건드리지 않는다
EQ='highpass=f=40,lowshelf=f=140:g=-5,equalizer=f=750:t=q:w=0.6:g=5'
def dec(f,af=None):
    r=subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,'f4').reshape(-1,2).copy()
def hi(x):
    m=x.mean(1);S=np.abs(np.fft.rfft(m))**2;f=np.fft.rfftfreq(len(m),1/sr);return 100*S[f>300].sum()/S.sum()
def lufs(p):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(e.split('I:')[-1].split('LUFS')[0])
out={}
for k,(f,cf) in T.items():
    a=dec(f)
    if k in CUT:a=a[:CUT[k]*sr]
    # 이음매가 안 생기게 먼저 한 바퀴 이어 붙이고 필터를 건다
    if cf:
        v=np.abs(a).max(1);n=np.nonzero(v>3e-3)[0];a=a[n[0]:n[-1]+1];c=cf*sr;t=np.linspace(0,np.pi/2,c)[:,None].astype('f4')
        h=a[:c]*np.sin(t)+a[-c:]*np.cos(t);a=np.concatenate([h,a[c:-c]])
    L=len(a);tri=np.concatenate([a[-3*sr:],a,a[:3*sr]]);tri.astype('f4').tofile('t.raw')
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(sr),'-i','t.raw','-af','anull' if k in PLAIN else EQ,'-f','f32le','-'],capture_output=True,check=True).stdout
    b=np.frombuffer(r,'f4').reshape(-1,2);p=int(.5*sr);b=b[3*sr-p:3*sr+L+p]
    b.tofile('t.raw');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(sr),'-i','t.raw','-c:a','pcm_f32le','t.wav'],check=True)
    g=-20-lufs('t.wav');pk=20*np.log10(np.abs(b).max());g=min(g,-1.5-pk)
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-af',f'volume={g}dB','-c:a','libmp3lame','-b:a','96k',f'../dist/audio/{k}.mp3'],check=True)
    d=dec(f'../dist/audio/{k}.mp3');s=int(.25*sr);j=np.abs(d[s:s+400]-d[s+L:s+L+400]).max()
    out[k]=round(L/sr,5);print(k,'%.1f초'%(L/sr),'LUFS %.1f'%lufs(f'../dist/audio/{k}.mp3'),'300Hz 이상 %.0f%% → %.0f%%'%(hi(a),hi(d)),'이음 차이 %.4f'%j)
print(json.dumps(out))
