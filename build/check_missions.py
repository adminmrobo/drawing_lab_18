# 실전 연습장 미션 판정 점검 (로컬 서버 8765). 조작 전에는 미판정, 정답 조작 뒤에는 모두 판정돼야 한다.
import asyncio, sys
from playwright.async_api import async_playwright
SET = "([sc,n,v])=>{const e=document.querySelector('#'+sc+' [name=\"'+n+'\"]');if(e.type==='checkbox')e.checked=!!v;else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}"
FX = {'guard': dict(hp=9, sh=-8, lean=2, w=18, hf=0, kick=0), 'dash': dict(hp=8, sh=-10, lean=-26, w=30, hf=50, kick=1), 'quiet': dict(hp=3, sh=-3, lean=0, w=6, hf=0, kick=0)}
WS = {'loud': dict(who='haru', tilt='contra', time='mid', pers='fist', weight='step', flow='back', fx='focus'), 'quiet': dict(who='haru', tilt='little', time='post', pers='flat', weight='still', flow='calm', fx='dark')}
async def main():
    ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); pg = await b.new_page(); await pg.route('**/fonts.g*/**', lambda r: r.abort())
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8765/practice/index.html"); await pg.wait_for_timeout(500)
        done = lambda sc: pg.evaluate("sc=>[...document.querySelectorAll('#'+sc+' .missions li')].map(l=>l.classList.contains('done'))", sc)
        for sc, name, D in (('fix', 'target', FX), ('workshop', 'goal', WS)):
            await pg.click(f'.tabs button[data-t={sc}]'); r = await done(sc); ok &= not any(r)
            for g, vals in D.items():
                await pg.evaluate(SET, [sc, name, g])
                for n, v in vals.items(): await pg.evaluate(SET, [sc, n, v])
            r = await done(sc); print(sc, r); ok &= all(r)
        await pg.click('.tabs button[data-t=guess]'); ok &= not any(await done('guess'))
        for _ in range(26):
            a = await pg.get_attribute('#guess .g1', 'data-ans'); await pg.click(f'#guess [data-e={a}]'); await pg.wait_for_timeout(650)
        r = await done('guess'); print('guess', r); ok &= all(r)
        await pg.click('.tabs button[data-t=desk]'); ok &= not any(await done('desk'))
        import re, os
        src = open(os.path.join(os.path.dirname(__file__), 'js_practice.js')).read(); arr = lambda n: re.findall(r"'([^']*)'", re.search(r"var " + n + r"=\[(.*?)\];", src, re.S).group(1))
        S, A = arr('DESK_SYM'), arr('DESK_CA')
        for _ in range(60):
            sy = await pg.text_content('#desk .sym'); k = [i for i, x in enumerate(S) if x in sy][0]; await pg.click(f"#desk .deskopts button:text-is('{A[k]}')"); await pg.wait_for_timeout(540)
        r = await done('desk'); print('desk', r); ok &= all(r); print('errors', errs); ok &= not errs; await b.close()
    print('미션 점검 통과' if ok else '미션 점검 실패'); sys.exit(not ok)
asyncio.run(main())
