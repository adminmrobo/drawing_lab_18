# -*- coding: utf-8 -*-
"""포즈 구조도 그림을 만든다(로컬 서버 8765 필요). assets/pose/{키}.webp 인형 · {키}_skel.png 뼈대 · poses.json 관절점 17개"""
import asyncio, base64, io, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from poses import POSES
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "assets", "pose"); os.makedirs(D, exist_ok=True)
W, H = 600, 800
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(viewport={"width": W, "height": H}); s2 = await b.new_page(viewport={"width": W, "height": H})
        await pg.goto("http://localhost:8765/404.html"); await pg.set_content("<canvas id=c></canvas>")
        for f in ("js_pose3d.js", "js_poses.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        assert set(await pg.evaluate("Object.keys(POSES)")) == set(POSES)
        out = {}
        for k in POSES:
            r = await pg.evaluate("""([k,W,H])=>{const c=document.getElementById('c');c.width=W*2;c.height=H*2;window.R3=window.R3||POSE3D.gl3(c);const q=POSES[k],o=POSE3D.solve(q),v=Object.assign({asp:W/H},q.v||{}),C=POSE3D.cam(o,v);R3(o,C,{});
              const B=POSE3D.B,J=o.J,d=(a,b)=>Math.hypot(J[a][0]-J[b][0],J[a][1]-J[b][1],J[a][2]-J[b][2]);
              return {img:c.toDataURL('image/png'),sk:POSE3D.skel(o,C,W,H,{}),kp:POSE3D.kp17(o).map(p=>POSE3D.proj(C,p,1,1).slice(0,2).map(x=>+x.toFixed(4))),k3:POSE3D.kp17(o).map(p=>p.map(x=>+x.toFixed(4))),info:POSE3D.info(o,C),
              err:Math.max(...['R','L'].flatMap(S=>[Math.abs(d('s'+S,'e'+S)-B.ua),Math.abs(d('e'+S,'wr'+S)-B.fa),Math.abs(d('h'+S,'k'+S)-B.th),Math.abs(d('k'+S,'a'+S)-B.sh)]))}}""", [k, W, H])
            assert r["err"] < 1e-6, (k, r["err"])
            Image.open(io.BytesIO(base64.b64decode(r["img"].split(",")[1]))).convert("RGB").resize((W, H), Image.LANCZOS).save(os.path.join(D, k + ".webp"), quality=88, method=6)
            await s2.set_content(f'<body style="margin:0;background:#fff"><svg width="{W}" height="{H}">{r["sk"]}</svg>'); Image.open(io.BytesIO(await s2.screenshot())).convert("RGB").quantize(64).save(os.path.join(D, k + "_skel.png"), optimize=True)
            out[k] = dict(name=POSES[k][0], keypoints_2d=r["kp"], keypoints_3d=r["k3"], info=r["info"])
        json.dump(dict(order="COCO 17: nose, L eye, R eye, L ear, R ear, L shoulder, R shoulder, L elbow, R elbow, L wrist, R wrist, L hip, R hip, L knee, R knee, L ankle, R ankle", note="keypoints_2d: 가로·세로 0~1(3:4 화면), keypoints_3d: 키를 1로 둔 길이(x 보는 사람 오른쪽, y 위, z 보는 사람 쪽)", poses=out), open(os.path.join(D, "poses.json"), "w"), ensure_ascii=False, separators=(",", ":"))
        await b.close(); print("poses", len(out), "· 뼈 길이 모두 일정")
asyncio.run(main())
