# -*- coding: utf-8 -*-
"""2부 1장 카메라 실험의 장면: 위아래 각도 9 × 거리 3 → part2/cam/{각도번호}_{거리번호}.webp, cam.json"""
import asyncio, base64, io, json, os
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "part2", "cam"); os.makedirs(D, exist_ok=True)
PT = [-30, -20, -10, 0, 10, 20, 35, 50, 70]; DS = [1.0, 1.7, 3.2]
JS = """([p,d,W,H])=>{const cv=document.getElementById('c');cv.width=W*2;cv.height=H*2;window.RC=window.RC||TIGHTS3D.gl(cv);const o=POSE3D.solve(POSES.guard),C=POSE3D.cam(o,{asp:W/H,yaw:15,pitch:p,dist:d,pad:1.25});RC(o,C,'x1',{grid:1});const z=k=>POSE3D.proj(C,o.J[k],W,H);const h=z('hd'),a=z('aR'),b=z('aL'),t=z('top');
 return {img:cv.toDataURL('image/png'),m:{pitch:C.pitch,eye:+C.e[1].toFixed(2),head:+h[2].toFixed(3),foot:+((a[2]+b[2])/2).toFixed(3),top:+t[1].toFixed(1),bot:+Math.max(a[1],b[1]).toFixed(1)}}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(); await pg.set_content("<canvas id=c></canvas>"); out = {}
        for f in ("js_pose3d.js", "js_poses.js", "js_tights3d.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        for i, pt in enumerate(PT):
            for j, d in enumerate(DS):
                r = await pg.evaluate(JS, [pt, d, 360, 480]); Image.open(io.BytesIO(base64.b64decode(r["img"].split(",")[1]))).convert("RGB").resize((450, 600), Image.LANCZOS).save(os.path.join(D, f"{i}_{j}.webp"), quality=80, method=6); out[f"{i}_{j}"] = r["m"]
        json.dump(dict(PT=PT, DS=DS, f=out), open(os.path.join(D, "cam.json"), "w"), separators=(",", ":")); await b.close(); print("frames", len(out))
asyncio.run(main())
