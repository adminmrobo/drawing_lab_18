# 몬스터 전투 판정 점검 (로컬 서버 8765). 처음에는 승리 화면이 숨어 있고, 오답을 거듭해도 끝나지 않으며, 정답을 모두 고르면 이긴다.
import asyncio, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from boss import BOSS
from make_requests import PARTS
from playwright.async_api import async_playwright
async def main():
    ok = True
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); pg = await b.new_page(viewport={"width": 390, "height": 900}); await pg.route('**/fonts.g*/**', lambda r: r.abort())
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        for n, d in BOSS.items():
            await pg.goto(f"http://localhost:8765/{PARTS[n-1]['file']}"); r = not await pg.is_visible('.bwin')
            for i, o in enumerate(d["rounds"]):
                bt = await pg.query_selector_all('.boss .opts button')
                for k in range(3):
                    if k != o["ans"]: await bt[k].click()
                r &= not await pg.is_visible('.bwin'); await bt[o["ans"]].click()
                if i < len(d["rounds"]) - 1: await pg.click('.bnext')
            r &= await pg.is_visible('.bwin'); await pg.click('.bnext'); r &= not await pg.is_visible('.bwin'); print(n, r); ok &= r
        ok &= not errs; print(errs); await b.close()
    print('전투 점검 통과' if ok else '전투 점검 실패'); sys.exit(not ok)
asyncio.run(main())
