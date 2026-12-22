import os; ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
import asyncio
from playwright.async_api import async_playwright
SOL=[dict(pins=['au4','au3','st3','p1','gb2'],cmp=[('st3','p1')],q=['붉은 물','한빛사진관'],src=dict(s1='au4',s2='au3',s3='x_open',s4='gb2'),cut=['s5','s6'],ans='암실'),
dict(pins=['tr2','fm2','c1','rs1','rs3','un1'],cmp=[('fm2','c1'),('rs3','rs1')],q=['하얀 박수','낙원방직'],src=dict(s1='tr2',s2='x_shift',s3='x_form',s4='un1'),cut=['s5','s6'],ans='정방실'),
dict(pins=['t2','f1','h1','v2','t1','b2','j2'],cmp=[('t2','f1'),('h1','v2'),('t1','b2')],q=['백조세탁소','민해경','막차','무릎','낙원빌라'],src=dict(s1='x_wear',s2='x_tall',s3='x_left',s4='j2'),cut=['s5','s6'],ans='노순임'),
dict(pins=['a4','p1','p2','e2','y2'],cmp=[('a4','p1'),('e2','y2')],q=['감식','남천여관','천기웅','결재','월천해변'],src=dict(s1='p2',s6='x_page',s7='x_lock'),cut=['s8','s9'],ans='문밖 복도'),
dict(pins=['dc2','sc3','co2','py2','m2'],cmp=[('co2','py2')],q=['졸음 난로'],src=dict(s1='dc2',s2='sc3',s3='x_crew',s4='m2'),cut=['s5','s6'],ans='일산화탄소 중독'),
dict(pins=['r2','a1','c1','v2','v3','n1','r3','n3','v1','n2','r1','t2','f2'],cmp=[('r2','a1'),('c1','v2'),('v3','n1'),('r3','n3'),('v1','n2'),('r1','t2')],q=['영생교','8월 21일','매미','미술','호준','낙원빌라','2시 21분'],src=dict(s1='x_dry',s2='x_voice',s3='x_season',s4='x_univ',s5='x_age',s6='x_four',s7='f2'),cut=['s8'],ans='바다')]
async def run(b,vw,vh,tag,shots):
    pg=await b.new_page(viewport=dict(width=vw,height=vh)); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file://'+ROOT+'/index.html#dev')
    async def c(a,v=None,root=''): await pg.click(f'{root} button[data-a={a}]'+(f'[data-v="{v}"]' if v is not None else '')+':visible')
    async def shot(n):
        if shots: await pg.screenshot(path=f'/tmp/s_{tag}_{n}.png')
        w=await pg.evaluate('document.documentElement.scrollWidth'); assert w<=vw,(n,w); y=await pg.evaluate('scrollY+document.body.scrollTop+(document.querySelector("#app").scrollTop||0)'); assert y==0,(n,y)
    small=vw<980
    async def go(v): await c('open',v)
    await shot('title'); await c('new'); await shot('brief')
    for i,s in enumerate(SOL):
        await c('tear'); await shot(f'room{i}')
        evs=await pg.evaluate(f'CASES[{i}].ev.map(e=>[e.id,Object.keys(e.touch),e.look.map(l=>l[0])])')
        await go('ev:'); await shot(f'box{i}')
        for eid,conds,look in evs:
            await go('ev:'+eid)
            for k in conds: await c('touch',k)
            if eid=='coat':
                await shot('split0')
                for q,x in (('b','장부 잉크 냄새'),('b','난간을 짚는 걸음'),('b','다림질 풀 냄새'),('a','빠르고 가벼운 걸음')): await c('who',f'{q}|{x}')
                await c('divide'); assert not await pg.evaluate("JSON.parse(localStorage.getItem('no-source-v1')).c.split"); await c('who','a|장부 잉크 냄새'); await c('divide')
                await pg.evaluate("document.querySelector('.two').scrollIntoView()"); await shot('split1')
            for p in s['pins']:
                if p in look: await pg.click(f'.pb[data-v={p}]')
            await pg.wait_for_timeout(1500 if shots else 0); await shot(f'ev{i}_{eid}'); await pg.click('.back')
        await go('doc:'); await shot(f'pile{i}')
        for pid,ls in await pg.evaluate(f'CASES[{i}].papers.map(e=>[e.id,e.lines.map(l=>l[0])])'):
            await go('doc:'+pid); await pg.wait_for_timeout(250 if shots else 0); await shot('doc_'+pid)
            for p in s['pins']:
                if p in ls: await pg.click(f'.pb[data-v={p}]')
            await pg.click('.back')
        await c('open','web:','nav'); await pg.wait_for_timeout(200)
        for q in s['q']:
            await pg.fill('#q',q); await pg.press('#q','Enter'); await shot(f'web{i}')
            res=[await e.get_attribute('data-v') for e in await pg.query_selector_all('.res')]; assert res,q
            for r in res:
                await go(r); await shot('site_'+str(i)+r[4:])
                subs=len(await pg.query_selector_all('[data-a=sub]'))
                for z in range(subs):
                    await pg.click(f'[data-a=sub][data-v="{z}"]')
                    if r=='web:gb': await shot(f'gb{z}')
                    if r=='web:el' and z==1: await shot('el1')
                    for p in s['pins']:
                        if await pg.query_selector(f'#focus .pb[data-v={p}][aria-pressed=false]'): await pg.click(f'.pb[data-v={p}]')
                for p in s['pins']:
                    if await pg.query_selector(f'#focus .pb[data-v={p}][aria-pressed=false]'): await pg.click(f'.pb[data-v={p}]')
                await c('open','web:','nav')
        if i==5:
            for w in await pg.evaluate('CASES[5].kw'):
                await pg.evaluate("w=>{const d=JSON.parse(localStorage.getItem('no-source-v1'));}",w)
            ch=await pg.query_selector_all('.wds .chips button'); print(tag,'단어 칸',len(ch)); await shot('words3')
        await c('open','board:','nav')
        for a,d in s['cmp']:
            await pg.click(f'[data-card={a}]',timeout=5000); await pg.click(f'[data-card={d}]',timeout=5000); await c('cmp')
        await pg.wait_for_timeout(700 if shots else 0); await shot(f'board{i}')
        await c('close'); await pg.wait_for_timeout(300); await shot(f'full{i}'); await c('hint'); await c('ok'); await go('rep:')
        if i==0:
            await c('send'); await shot('return'); await c('ok'); await shot('returned')
        await pg.select_option('#blank',s['ans'])
        for k,v in s['src'].items():
            await c('src',k); await c('setsrc',f'{k}|{v}')
            if v=='m2': await c('own')
        for k in s['cut']: await c('cut',k)
        await shot(f'rep{i}'); await c('send'); await shot(f'close{i}')
        if i<5: await c('odd'); await c('excuse','2')
    await c('final'); await pg.wait_for_timeout(2200 if shots else 100); await shot('last')
    for v in ('yes','no'):
        await pg.click(f'[data-a=last][data-v={v}]'); await pg.wait_for_timeout(11500 if shots else 100); await shot('end_'+v)
        if v=='yes': await c('relast')
    await c('home'); await shot('title2'); print(tag,'done',errs, await pg.inner_text('.ti small')); await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        await run(b,1280,720,'d',True); await run(b,390,780,'m',True); await run(b,720,800,'t',False)
        # 3회 반려
        pg=await b.new_page(); await pg.goto('file://'+ROOT+'/index.html#dev'); await pg.click('[data-a=new]'); await pg.click('[data-a=tear]')
        for e,cs in [('watch',['bare','glove','dark']),('print',['bare']),('group',['bare'])]:
            await pg.click('[data-v="ev:"]:visible'); await pg.click(f'[data-v="ev:{e}"]')
            for k in cs: await pg.click(f'[data-a=touch][data-v={k}]')
            await pg.click('[data-a=close]')
        await pg.click('[data-v="rep:"]')
        for i in range(3):
            await pg.click('[data-a=send]')
            await pg.click('[data-a=ok]' if i<2 else '[data-a=retry]')
        await pg.click('[data-a=tear]'); print('retry', await pg.inner_text('.plate small'))
        await pg.reload(); await pg.click('[data-a=cont]'); print('cont', await pg.inner_text('.plate b'))
        await b.close()
async def sites():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for vw,vh,tag in((1280,800,'d'),(390,780,'m')):
            pg=await b.new_page(viewport=dict(width=vw,height=vh)); pg.on('pageerror',lambda e:print('ERR',e)); await pg.goto('file://'+ROOT+'/index.html#dev'); await pg.click('[data-a=new]'); await pg.click('[data-a=tear]')
            for ci in range(6):
                for w in await pg.evaluate(f'CASES[{ci}].web.map(w=>w.id)'):
                    d=await pg.evaluate("JSON.parse(localStorage.getItem('no-source-v1'))"); d['ci']=ci; d['c'].update(open=dict(t='web',id=w),sub=0,qd=None,ghost=True,interp=['a'],blank='a',pins=[],x=[],sents=[])
                    await pg.goto('about:blank'); await pg.goto('file://'+ROOT+'/index.html#dev'); await pg.evaluate("d=>localStorage.setItem('no-source-v1',JSON.stringify(d))",d); await pg.reload(); await pg.click('[data-a=cont]'); await pg.screenshot(path=f'/tmp/w_{tag}_{ci}{w}.png')
                    o=await pg.evaluate("[document.querySelector('#focus').scrollWidth,document.querySelector('#focus').clientWidth]"); 
                    if o[0]>o[1]: print('넘침',tag,w,o)
        await b.close()
import sys
asyncio.run(sites() if 'sites' in sys.argv else main())
