"""상세 화면 점검: 가로 넘침, 오류, 깨진 그림과 링크(로컬 서버 8765). python3 build/check_details.py"""
import asyncio, glob, os, re
from playwright.async_api import async_playwright
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
def links():
    bad = 0
    for f in glob.glob(R + "/*.html") + glob.glob(R + "/img/*.html") + glob.glob(R + "/part2/*.html") + glob.glob(R + "/part2/img/*.html"):
        for h in set(re.findall(r'(?:href|src)="([^"]+)"', open(f).read())):
            if re.match(r"https?:|data:|mailto:|/", h) or "$" in h or "'" in h: continue
            p, _, a = h.partition("#"); t = os.path.normpath(os.path.join(os.path.dirname(f), p)) if p else f; t = os.path.join(t, "index.html") if os.path.isdir(t) else t
            if not os.path.exists(t) or (a and "/img/" in f and f'id="{a}"' not in open(t).read()): bad += 1; print(os.path.relpath(f, R), h)
    return bad
async def main():
    bad = links()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for w in (1280, 390):
            g = await b.new_page(viewport=dict(width=w, height=900)); await g.route("**/fonts.g*/**", lambda r: r.abort()); er = []; g.on("pageerror", lambda e: er.append(str(e)))
            for f in ["gallery.html", "part2/gallery.html"] + sorted(os.path.relpath(x, R) for x in glob.glob(R + "/img/*.html") + glob.glob(R + "/part2/img/*.html")) + ["cast.html", "part2/cast.html", "part2/poses.html", "part2/index.html"]:
                await g.goto("http://localhost:8765/" + f, wait_until="domcontentloaded"); o = await g.evaluate("document.documentElement.scrollWidth-innerWidth")
                if o > 0 or er: bad += 1; print(w, f, o, er[:2]); er.clear()
                if f in ("gallery.html", "img/b3_1_b.html", "img/f5_fixed.html", "img/boss_12.html", "img/match_05.html", "cast.html", "part2/cast.html"):
                    if "img/" in f: await g.check(".tg")
                    await g.wait_for_timeout(600); await g.screenshot(path=f"/tmp/d_{w}_{f.replace("/", "_")[:-5]}.png", full_page="img/" in f)
    print("BAD", bad)
asyncio.run(main())
