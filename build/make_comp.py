# -*- coding: utf-8 -*-
"""구도 장면 자료 → part2/comp/{id}_{body,x1,x2,x3}.webp · {id}.svg(겹친 선) · {id}.png(안내 그림) · comp.json. python3 build/make_comp.py [id,id] · QUICK=1 이면 x1까지만"""
import asyncio, base64, io, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from comp30 import S
from cast2 import CAST2
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "part2", "comp"); os.makedirs(D, exist_ok=True); C2 = {c["id"]: c for c in CAST2}
JS = """([sc,c,W,H,ws,big])=>{if(c){sc.v=COMP.conv(c,W,H);sc.figs=[{p:c.pose,x:0,z:0,ry:0}];}const o={v:sc.v,figs:sc.figs,img:{}};const cv=document.createElement('canvas');cv.width=W*big;cv.height=H*big;const g=cv.getContext('2d',{willReadFrequently:true});for(const w of ws){COMP.paint(g,cv.width,cv.height,sc,sc.v,w,{});o.img[w]=cv.toDataURL('image/png');}
 o.svg=COMP.over(sc,sc.v,W,H,{});o.kp=COMP.kp(sc,sc.v,W,H);return o;}"""
async def main():
    only = sys.argv[1].split(",") if len(sys.argv) > 1 else None; fj = os.path.join(D, "comp.json"); out = json.load(open(fj)) if os.path.exists(fj) else {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(); pg.on("pageerror", lambda e: print("오류", e)); await pg.set_content("<p>")
        for f in ("js_pose3d.js", "js_poses.js", "js_poses2.js", "js_tights3d.js", "js_comp.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        for s in S:
            if only and s["id"] not in only: continue
            c = C2.get(s.get("d")); W, H = (1536, 1024) if (c or s)["ar"] == "3/2" else (1024, 1536); q = bool(os.environ.get("QUICK")); ws = ["body"] if c else ["body", "x1"] if q else ["body", "x1", "x2", "x3"]
            r = await pg.evaluate(JS, [s, c, W, H, [] if (c and not only) or os.environ.get("SVG") else ws, 1 if q else 1.5]); O = (W * 25 // 32, H * 25 // 32)
            for w, u in r["img"].items():
                m = Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGB")
                if not c: m.resize(O, Image.LANCZOS).save(os.path.join(D, f"{s['id']}_{w}.webp"), quality=86, method=6)
                if w == "body" and not c: m.resize((W, H), Image.LANCZOS).quantize(160).save(os.path.join(D, s["id"] + ".png"))
            open(os.path.join(D, s["id"] + ".svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{r["svg"]}</svg>')
            out[s["id"]] = dict(v=r["v"], figs=r["figs"], size=[W, H], kp=r["kp"]); print(s["id"], end=" ", flush=True)
        json.dump(out, open(fj, "w"), ensure_ascii=False, separators=(",", ":")); await b.close(); print("comp", len(out))
if __name__ == "__main__": asyncio.run(main())
