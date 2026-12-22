# -*- coding: utf-8 -*-
"""여러 자세를 한 화면에 놓은 구조도 참고 그림(로컬 서버 필요 없음). python3 build/make_pose_refs.py → assets/refs/pose_*.png"""
import asyncio, base64, io, os
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = """POSES.tri=Object.assign({},POSES.low,{hf:[0,0,1],cf:[0,0,1],R:{ua:[-.62,-.78,-.1],fa:[.62,-.62,.45],h:'fist'},L:{ua:[.62,-.78,-.1],fa:[-.62,-.62,.45],h:'fist'}});
POSES.vee={air:.13,ph:.519,cu:[0,1,-.04],r:{th:[-.06,-.97,.22],sh:[.10,-.85,-.52],ft:[0,-.75,-.4]},l:{th:[.02,-.98,.14],sh:[-.04,-.99,-.1],ft:[0,-.85,.4]},R:{ua:[-.86,.5,.02],fa:[-.62,.78,.05],h:'fist'},L:{ua:[.86,.5,.02],fa:[.62,.78,.05],h:'fist'}};
POSES.ball={ph:.40,pu:[-.35,.93,.05],pf:[.45,0,1],cu:[.42,.9,.12],cf:[.35,0,1],hu:[.85,.6,.15],l:{at:[-.02,0],k:[.7,0,.7],ft:[.5,0,.85]},r:{th:[.62,.1,.78],sh:[-.55,-.82,.05],ft:[-.2,-.5,.8]},R:{ua:[-.35,.92,.05],fa:[.80,.58,.1],h:'open'},L:{ua:[.75,-.62,.2],fa:[-.72,-.55,.45],h:'open'}};"""
# 이름: (가로, 세로, [(자세, 가운데 x, 키 높이(px), 바닥 y, 옆 회전)])
SHEETS = {"pose_four_shapes": (1536, 1024, [("tri", 262, 570, 840, 0), ("vee", 640, 570, 840, 0), ("ball", 1005, 570, 840, 0), ("ypose", 1320, 570, 840, 0)]),
          "pose_shadow_duel": (1536, 1024, [("triangle", 480, 700, 850, 0), ("guard", 1060, 700, 850, 0)])}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(); await pg.set_content("<canvas id=c></canvas>")
        for f in ("js_pose3d.js", "js_poses.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        await pg.evaluate(EXTRA)
        for n, (W, H, L) in SHEETS.items():
            Z = Image.new("RGB", (W, H), "white")
            for k, cx, px, gy, yaw in L:
                q = 1100; r = await pg.evaluate("""([k,q,px,yaw])=>{const c=document.getElementById('c');c.width=c.height=q*2;window.R3=window.R3||POSE3D.gl3(c);const o=POSE3D.solve(POSES[k]),D=6,C=POSE3D.cam(o,{asp:1,dist:D,yaw});C.s=q/(2*px)/D;const g=POSE3D.proj(C,[o.com[0],0,0],q,q);R3(o,C,{clear:1,shadow:false});return [c.toDataURL('image/png'),g]}""", [k, q, px, yaw])
                m = Image.open(io.BytesIO(base64.b64decode(r[0].split(",")[1]))).convert("RGBA").resize((q, q), Image.LANCZOS); Z.paste(m, (int(cx - r[1][0]), int(gy - r[1][1])), m)
            Z.save(os.path.join(ROOT, "assets", "refs", n + ".png"), optimize=True)
        await b.close()
asyncio.run(main())
