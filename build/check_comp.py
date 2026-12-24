"""구도 구조도 점검: 30단계를 모두 눌러 보고 오류·빈 그림·가로 넘침을 본다(로컬 서버 8765). 화면 몇 장을 /tmp 에 남긴다."""
import asyncio
from playwright.async_api import async_playwright
async def main():
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for w in (1280, 390):
            g = await b.new_page(viewport=dict(width=w, height=900)); g.set_default_timeout(120000); await g.route("**/fonts.g*/**", lambda r: r.abort()); er = []; g.on("pageerror", lambda e: er.append(str(e)))
            await g.goto("http://localhost:8765/part2/poses.html#s2_1", wait_until="domcontentloaded"); ids = await g.evaluate("[].map.call(document.querySelectorAll('.cvpick button'),b=>b.dataset.k)")
            for k in ids if w == 1280 else ids[::7]:
                r = await g.evaluate("""async k=>{document.querySelector('[data-k='+k+']').click();await new Promise(r=>setTimeout(r,60));const c=document.getElementById('cv-c'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let n=0;for(let i=0;i<d.length;i+=16)if(d[i]<120)n++;return [n,document.getElementById('cv-o').innerHTML.includes('NaN'),document.getElementById('cv-all').textContent.length,document.documentElement.scrollWidth-innerWidth,document.getElementById('cv-info').textContent]}""", k)
                if r[0] < 40 or r[1] or r[2] < 900 or r[3] > 0 or er or "달라짐" in r[4]: bad += 1; print(w, k, r, er[:1]); er.clear()
                if k in ("s4_1", "s7_2", "s1_1") and (w == 1280 or k == "s1_1"):
                    await g.wait_for_timeout(9000); e = g.locator("#cv"); await e.screenshot(path=f"/tmp/cv_{w}_{k}.png")
            await g.evaluate("()=>{const e=document.querySelector('[name=yaw]');e.value=60;e.dispatchEvent(new Event('input'))}"); await g.wait_for_timeout(100)
            if "달라짐" not in await g.inner_text("#cv-info"): bad += 1; print("카메라 변경이 반영 안 됨")
            await g.close()
    print("BAD", bad)
asyncio.run(main())
