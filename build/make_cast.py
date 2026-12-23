# -*- coding: utf-8 -*-
"""겹쳐 보기 자료를 만든다. assets/cast/{id}_body.webp(인형) · {id}.svg(뼈대) · assets/refs/{id}.png(요청에 붙이는 인형 + 바닥 격자) · cast.json"""
import asyncio, base64, io, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast import CAST, XWHO
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "assets", "cast"); os.makedirs(D, exist_ok=True)
W, H = 1024, 1536
JS = """([c,W,H])=>{const cv=document.getElementById('c');cv.width=W*2;cv.height=H*2;window.R3=window.R3||POSE3D.gl3(cv);const o=POSE3D.solve(POSES[c.pose]),C=POSE3D.cam(o,{asp:W/H,yaw:c.yaw,pitch:c.pitch,dist:c.dist,pad:1.3});R3(o,C,{clear:1});
 let g='';const seg=(a,b)=>{const n=24;let d='';for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,p=[a[0]+(b[0]-a[0])*u,0,a[1]+(b[1]-a[1])*u],q=[a[0]+(b[0]-a[0])*v,0,a[1]+(b[1]-a[1])*v];const P=POSE3D.proj(C,p,W,H),Q=POSE3D.proj(C,q,W,H);if(P[2]<.12||Q[2]<.12)continue;d+='M'+P[0].toFixed(1)+' '+P[1].toFixed(1)+'L'+Q[0].toFixed(1)+' '+Q[1].toFixed(1);}g+='<path d="'+d+'" stroke="#b7c9e6" stroke-width="3" fill="none"/>';};
 for(let i=-6;i<=6;i++){seg([i*.2,-1.2],[i*.2,1.2]);seg([-1.2,i*.2],[1.2,i*.2]);}
 return {img:cv.toDataURL('image/png'),grid:g,sk:POSE3D.skel(o,C,W,H,{w:.009}),kp:POSE3D.kp17(o).map(p=>POSE3D.proj(C,p,W,H).slice(0,2).map(x=>+x.toFixed(1))),info:POSE3D.info(o,C),eye:C.e[1]}}"""
JC = """([c,W,H,w])=>{const cv=window.C2||(window.C2=document.createElement('canvas'));cv.width=1200;cv.height=1800;window.RC=window.RC||TIGHTS3D.gl(cv);const o=POSE3D.solve(POSES[c.pose]),C=POSE3D.cam(o,{asp:W/H,yaw:c.yaw,pitch:c.pitch,dist:c.dist,pad:1.3});RC(o,C,w,{grid:1});return cv.toDataURL('image/png')}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(); s2 = await b.new_page(viewport={"width": W, "height": H}); await pg.set_content("<canvas id=c></canvas>"); out = {}
        for f in ("js_pose3d.js", "js_poses.js", "js_tights3d.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        for c in CAST:
            r = await pg.evaluate(JS, [c, W, H]); assert r["eye"] > .02, (c["id"], "카메라가 바닥 아래", r["eye"]); m = Image.open(io.BytesIO(base64.b64decode(r["img"].split(",")[1]))).convert("RGBA").resize((W, H), Image.LANCZOS)
            await s2.set_content(f'<body style="margin:0;background:#fff"><svg width="{W}" height="{H}">{r["grid"]}</svg>'); z = Image.open(io.BytesIO(await s2.screenshot())).convert("RGB"); z.paste(m, (0, 0), m)
            z.quantize(128).save(os.path.join(ROOT, "assets", "refs", c["id"] + ".png"), optimize=True); z.resize((800, 1200), Image.LANCZOS).save(os.path.join(D, c["id"] + "_body.webp"), quality=86, method=6)
            for w, _ in XWHO:
                if os.environ.get('SKIP') and os.path.exists(os.path.join(D, f"{c['id']}_{w}_3d.webp")): continue
                q = await pg.evaluate(JC, [c, W, H, w]); Image.open(io.BytesIO(base64.b64decode(q.split(",")[1]))).convert("RGB").resize((800, 1200), Image.LANCZOS).save(os.path.join(D, f"{c['id']}_{w}_3d.webp"), quality=84, method=6)
            open(os.path.join(D, c["id"] + ".svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{r["sk"]}</svg>'); out[c["id"]] = dict(keypoints_2d=r["kp"], info=r["info"], size=[W, H])
        json.dump(out, open(os.path.join(D, "cast.json"), "w"), ensure_ascii=False, separators=(",", ":")); await b.close(); print("cast", len(out))
asyncio.run(main())
