import os; ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
# 세 수준의 첫 답안을 실제 게임에 제출한다. fix = 반려 한 번에 고칠 수 있는 문장 수(가정)
import asyncio,sys,json
from playwright.async_api import async_playwright
ANS=[dict(b='암실',s1='au4',s2='au3',s3='x_open',s4='gb2',s5=0,s6=0),dict(b='정방실',s1='tr2',s2='x_shift',s3='x_form',s4='un1',s5=0,s6=0),
 dict(b='노순임',s1='x_wear',s2='x_tall',s3='x_left',s4='j2',s5=0,s6=0),dict(b='문밖 복도',s1='p2',s2='a1',s3='a2',s4='a3',s5='a5',s6='x_page',s7='x_lock',s8=0,s9=0),
 dict(b='일산화탄소 중독',s1='dc2',s2='sc3',s3='x_crew',s4='m2',s5=0,s6=0),dict(b='바다',s1='x_dry',s2='x_voice',s3='x_season',s4='x_univ',s5='x_age',s6='x_four',s7='f2',s8=0)]
P={'중학생':(2,[dict(b='물속',s1='w2',s2='nw2',s3='st3',s4='gb2',s5=None,s6='g2'),dict(b='눈밭',s1='t2',s2='un2',s3='rs1',s4='mc2',s5=None,s6=0),dict(b='민해경',s1='n1',s2='v1',s3='b1',s4='r1',s5=None,s6='b3'),dict(b='재떨이',s1='a4',s2='u1',s3='t1',s4='y2',s5='a5',s6='p3',s7='t3',s8=None,s9='n1'),dict(b='노환',s1='dc1',s2='sc3',s3='lc1',s4='m2',s5=None,s6=0),dict(b='지하실',s1='a1',s2='v2',s3='n1',s4='n3',s5='n2',s6='t2',s7='f2',s8=None)]),
 '고등학생':(4,[dict(b='암실',s1='dk3',s2='au3',s3='st3',s4='gb2',s5=0,s6='g2'),dict(b='정방실',s1='sp1',s2='x_shift',s3='rs3',s4='un1',s5=0,s6=0),dict(b='노순임',s1='f1',s2='v2',s3='b2',s4='j2',s5=0,s6='b3'),dict(b='문밖 복도',s1='f2',s2='a1',s3='a2',s4='a3',s5='a5',s6='x_ash',s7='x_key',s8=0,s9='n2'),dict(b='일산화탄소 중독',s1='cb2',s2='sc3',s3='py2',s4='m2',s5=0,s6=0),dict(b='바다',s1='x_dry',s2='x_voice',s3='n1',s4='x_univ',s5='x_age',s6='f3',s7='f2',s8=0)]),
 '대학생':(9,[dict(b='암실',s1='au4',s2='au3',s3='x_open',s4='gb2',s5=0,s6='g2'),dict(b='정방실',s1='tr2',s2='x_shift',s3='x_form',s4='mc2',s5=0,s6=0),dict(b='노순임',s1='f2',s2='x_tall',s3='b2',s4='j2',s5=0,s6=0),dict(b='문밖 복도',s1='p2',s2='a1',s3='a2',s4='a3',s5='a5',s6='x_page',s7='e2',s8=0,s9='x_dead'),ANS[4],ANS[5]])}
PAIR=[[('g1','g2'),('nw2','au3'),('st2','na1')],[('fm3','un1'),('fm3','tr1'),('fm2','un2'),('rs1','c1')],[('t2','v3'),('h1','v2'),('t1','g2'),('t1','n1'),('h2','d2'),('g1','ne') if 0 else ('t3','v1'),('n3','r1'),('r1','r3'),('v2','r1'),('t2','w2'),('v3','h3')],[('a4','p3'),('a4','p1'),('t2','q1'),('t3','a3'),('e2','y1'),('n2','u1'),('t1','e1'),('p2','a4'),('s92','p3'),('t3','e2'),('g2','a4')],[('dc1','dc2'),('l1','l3'),('co2','lc1')],[('c1','r3'),('ho1','ho2'),('v3','v4'),('c3','r1'),('r1','f2'),('q1','c1'),('t3','t2')]]
async def main(f):
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page(viewport=dict(width=1280,height=800)); url='file://'+f
    await pg.goto(url); await pg.click('[data-a=new]'); await pg.click('[data-a=tear]'); base=await pg.evaluate("JSON.parse(localStorage.getItem('no-source-v1'))")
    async def load(ci,pins,x):
      d=json.loads(json.dumps(base)); d['ci']=ci
      ev=await pg.evaluate(f"[CASES[{ci}].ev.map(e=>[e.id,Object.keys(e.touch)]),CASES[{ci}].sents.map(s=>s.id),CASES[{ci}].interp]")
      d['c'].update(touched=dict(ev[0]),sents=ev[1],interp=ev[2]['start']+[ev[2]['answer']],blank=ev[2]['start'][0],pins=pins,x=x,open=dict(t='board',id=''))
      await pg.goto('about:blank'); await pg.goto(url); await pg.evaluate("d=>localStorage.setItem('no-source-v1',JSON.stringify(d))",d); await pg.reload(); await pg.click('[data-a=cont]')
    for n,(fix,tr) in P.items():
      print('==',n)
      for ci in range(6):
        a,t=ANS[ci],dict(tr[ci]); ids=[v for q in(a,t) for k,v in q.items() if k!='b' and v]; await load(ci,list(dict.fromkeys(v for v in ids if v[:2]!='x_')),list(dict.fromkeys(v for v in ids if v[:2]=='x_')))
        ret=0; boxes=0; soft=0; log=[]
        for turn in range(12):
          await pg.select_option('#blank',t['b'])
          for k,v in t.items():
            if k=='b': continue
            cut=await pg.inner_text(f'[data-a=cut][data-v={k}]')=='되살리기'
            if cut!=(v==0): await pg.click(f'[data-a=cut][data-v={k}]')
            if v:
              await pg.click(f'[data-a=src][data-v={k}]'); await pg.click(f'[data-a=setsrc][data-v="{k}|{v}"]')
              if v=='m2': await pg.click('[data-a=own]')
          await pg.click('[data-a=send]'); h=await pg.inner_text('dialog'); 
          if '종결' in h or '접수' in h: break
          m=await pg.evaluate("Object.entries(JSON.parse(localStorage.getItem('no-source-v1')).c.moon)")
          if '반려로 치지' in h: soft+=1
          else: ret+=1
          log.append(m); order=[k for k,_ in m]
          if await pg.query_selector('dialog [data-a=retry]'): boxes+=1; await pg.click('[data-a=retry]'); await pg.click('[data-a=tear]'); await pg.click('[data-v="rep:"]:visible') 
          else: await pg.click('[data-a=ok]')
          for k in order[:fix]:
            t[k]=a[k]
            if k=='s1': t['b']=a['b']
        print(f' 사건{ci+1}: 반려 {ret}, 봐준 것 {soft}, 재봉인 {boxes}')
        if '-v' in sys.argv:
          for x in log[:1]:
            for k,m in x: print('    ',k,tr[ci].get(k),'→',m)
    print('== 자연스러운 모순을 이었을 때')
    for ci,L in enumerate(PAIR):
      for u,v in L:
        await load(ci,[u,v],[]); await pg.click(f'[data-card={u}]'); await pg.click(f'[data-card={v}]'); await pg.click('[data-a=cmp]'); print(' ',ci+1,u,v,await pg.inner_text('#toast'))
    n=await pg.evaluate("CASES.map(c=>[c.ev.flatMap(e=>e.look),c.papers.flatMap(d=>d.lines),c.web.flatMap(d=>d.lines)].map(a=>a.map(l=>l[1]).join('').length))"); print('글자 수(증거물,서류,검색)',n)
    await b.close()
asyncio.run(main(ROOT+'/index.html'))
