# -*- coding: utf-8 -*-
"""2부 실험에 쓰는 X1~X3 조각 그림(바탕 투명)과 관절점을 만든다 → part2/sp/{이름}.webp, part2/sp/sp.json"""
import asyncio, base64, io, json, os, sys
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "part2", "sp"); os.makedirs(D, exist_ok=True)
W, H = 600, 800
# 이름: (사람, 자세, 옆 회전, 위아래, 거리, 표정, 바람 배율)
SP = {}
def a(n, who, pose, yaw=0, pitch=0, dist=3.4, face=None, wind=1): SP[n] = dict(who=who, pose=pose, yaw=yaw, pitch=pitch, dist=dist, face=face, wind=wind)
for w in ("x1", "x2", "x3"):
    a(w + "_guard", w, "guard", 20); a(w + "_quiet", w, "quiet", 10); a(w + "_crossed", w, "crossed", 0)
a("x1_triangle", "x1", "triangle"); a("x1_ypose", "x1", "ypose"); a("x1_low", "x1", "low"); a("x1_spin", "x1", "spin"); a("x1_attn", "x1", "attn"); a("x1_joy", "x1", "ypose", 15, 0, 3.4, "smile")
a("x2_kick", "x2", "kick"); a("x2_lunge", "x2", "lunge"); a("x2_cast", "x2", "cast", 10); a("x2_sad", "x2", "sad", 25, 0, 3.4, "sad"); a("x2_kneel", "x2", "kneel", 30); a("x2_wand", "x2", "wand", 15)
a("x3_jump", "x3", "jump"); a("x3_dash", "x3", "dash"); a("x3_hit", "x3", "hit"); a("x3_block", "x3", "block", 15); a("x3_charge", "x3", "charge", 20); a("x3_sdodge", "x3", "sdodge"); a("x3_full", "x3", "full")
a("x1_dash_b", "x1", "dash"); a("x1_dash_f", "x1", "dash", wind=-1); a("x1_dash_s", "x1", "dash", wind=0)
a("x1_low1", "x1", "crossed", 15, -24, 1.0)
# 특집 장: 대역(d1)과 X1~X3의 옆모습. 여성은 오른쪽(yaw), 대역은 왼쪽을 본다
PAIR = {"p_stand": "{w:[0,0,0],e:'smile',ph:.51,r:{at:[-.08,.02],ft:[-.3,0,1]},l:{at:[.08,-.03],ft:[.3,0,1]},R:{ua:[-.16,-1,.02],fa:[-.05,-1,.18]},L:{ua:[.16,-1,.02],fa:[.05,-1,.18]}}",
 "p_reach": "{w:[0,0,0],e:'calm',ph:.51,r:{at:[-.08,.05],ft:[-.3,0,1]},l:{at:[.08,-.05],ft:[.3,0,1]},R:{ua:[-.12,-.75,.62],fa:[.05,-.12,1],h:'open'},L:{ua:[.12,-.75,.60],fa:[-.05,-.15,1],h:'open'}}",
 "p_hugw": "{w:[0,0,0],e:'smile',ph:.515,cu:[0,1,.06],hu:[0,1,-.10],hf:[0,.12,1],r:{at:[-.07,.02],ft:[-.2,0,1]},l:{at:[.07,-.05],ft:[.2,0,1]},R:{ua:[-.30,.10,.95],fa:[.45,.42,.80],h:'open'},L:{ua:[.30,.10,.95],fa:[-.45,.42,.80],h:'open'}}",
 "p_hugm": "{w:[0,0,0],e:'smile',ph:.505,cu:[0,1,.10],hu:[0,1,.10],hf:[0,-.18,1],r:{at:[-.10,.05],ft:[-.3,0,1]},l:{at:[.10,-.07],ft:[.3,0,1]},R:{ua:[-.35,-.55,.76],fa:[.55,-.05,.85],h:'open'},L:{ua:[.35,-.55,.76],fa:[-.55,-.05,.85],h:'open'}}",
 "p_lean": "{w:[0,0,0],e:'smile',ph:.51,cu:[0,1,.16],hu:[0,1,.22],hf:[0,0,1],r:{at:[-.08,.06],ft:[-.3,0,1]},l:{at:[.08,-.05],ft:[.3,0,1]},R:{ua:[-.14,-1,-.05],fa:[-.05,-1,.2]},L:{ua:[.14,-1,-.05],fa:[.05,-1,.2]}}"}
for q in PAIR: a("x1_" + q, "x1", q, -90, 0, 6, "smile", 0); a("d1_" + q, "d1", q, 90, 0, 6, "calm", 0)
for v, dy in (("wq", -45), ("mq", 45), ("wb", -90)): a("x1_v_" + v, "x1", "p_lean", -90 + dy, 0, 6, "smile", 0); a("d1_v_" + v, "d1", "p_lean", 90 + dy, 0, 6, "calm", 0)
a("d1_quiet", "d1", "quiet", 10, wind=0); a("d1_shy", "d1", "sad", 150, wind=0)
JS = """([c,W,H])=>{const cv=document.getElementById('c');cv.width=W*2;cv.height=H*2;window.RC=window.RC||TIGHTS3D.gl(cv);const o0=POSE3D.solve(POSES[c.pose]),o=Object.create(o0);if(c.face)o.face=c.face;o.wind=POSE3D.v3.mul(o0.wind,c.wind);const C=POSE3D.cam(o0,{asp:W/H,yaw:c.yaw,pitch:c.pitch,dist:c.dist,pad:1.32});RC(o,C,c.who,{clear:1});
 const P=k=>POSE3D.proj(C,o0.J[k],W,H).slice(0,2).map(x=>+x.toFixed(1)),J={};for(const k in o0.J)J[k]=P(k);return {img:cv.toDataURL('image/png'),J:J,kp:POSE3D.kp17(o0).map(p=>POSE3D.proj(C,p,W,H).slice(0,2).map(x=>+x.toFixed(1)))}}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = await b.new_page(); await pg.set_content("<canvas id=c></canvas>"); out = {}
        for f in ("js_pose3d.js", "js_poses.js", "js_tights3d.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
        await pg.evaluate("p=>{for(const k in p)POSES[k]=(0,eval)('('+p[k]+')')}", PAIR); only = sys.argv[1] if len(sys.argv) > 1 else ""
        if only: out = json.load(open(os.path.join(D, "sp.json")))
        for n, c in SP.items():
            if only and only not in n: continue
            r = await pg.evaluate(JS, [c, W, H]); im = Image.open(io.BytesIO(base64.b64decode(r["img"].split(",")[1]))).convert("RGBA").resize((W, H), Image.LANCZOS)
            x0, y0, x1, y1 = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox(); x0, y0, x1, y1 = max(0, x0 - 2), max(0, y0 - 2), min(W, x1 + 2), min(H, y1 + 2); q = im.crop((x0, y0, x1, y1))
            if c["who"] == "d1": *rgb, al = q.split(); q = Image.merge("RGBA", (*Image.blend(Image.merge("RGB", rgb), Image.new("RGB", q.size, (96, 140, 150)), .42).split(), al))  # 대역은 밝은 청회색
            q.save(os.path.join(D, n + ".webp"), quality=86, method=6)
            m = lambda v: [round(v[0] - x0, 1), round(v[1] - y0, 1)]; out[n] = dict(w=x1 - x0, h=y1 - y0, J={k: m(v) for k, v in r["J"].items()}, kp=[m(v) for v in r["kp"]])
        json.dump(out, open(os.path.join(D, "sp.json"), "w"), separators=(",", ":")); await b.close(); print(len(out), "sprites")
if __name__ == "__main__": asyncio.run(main())
