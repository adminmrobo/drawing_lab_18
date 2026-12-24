# -*- coding: utf-8 -*-
"""포즈 구조도(각 장 본문)용 그림: 자세 28개 × 타이즈를 입은 X1·X2·X3 → assets/pose/{키}_{x1|x2|x3}.webp, 겹치는 뼈대 {키}.svg (로컬 서버 필요 없음)"""
import asyncio, base64, io, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from poses import POSES
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "assets", "pose"); W, H = 600, 800
JS = """([k,W,H,w])=>{const cv=window.CV||(window.CV=document.createElement('canvas'));cv.width=W*2;cv.height=H*2;window.RC=window.RC||TIGHTS3D.gl(cv);const q=POSES[k],o=POSE3D.solve(q),C=POSE3D.cam(o,Object.assign({asp:W/H},q.v||{},{pad:1.16}));RC(o,C,w,{});return [cv.toDataURL('image/png'),POSE3D.skel(o,C,W,H,{w:.008})]}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); g = await b.new_page(); await g.set_content("<p></p>")
        for f in ("js_pose3d.js", "js_poses.js", "js_tights3d.js"): await g.add_script_tag(path=os.path.join(ROOT, "build", f))
        ks = sys.argv[1:] or list(POSES)
        for k in ks:
            for w in ("x1", "x2", "x3"):
                u, sk = await g.evaluate(JS, [k, W, H, w]); im = Image.open(io.BytesIO(base64.b64decode(u.split(",")[1]))).convert("RGBA"); z = Image.new("RGB", im.size, "white"); z.paste(im, (0, 0), im)
                z.resize((W, H), Image.LANCZOS).save(os.path.join(D, f"{k}_{w}.webp"), quality=84, method=6)
            open(os.path.join(D, k + ".svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{sk}</svg>')
        await b.close(); print("posex", len(ks))
asyncio.run(main())
