# -*- coding: utf-8 -*-
"""2부 구도 겹쳐 보기 자료. part2/cast/{id}_body.webp · {id}_x1_3d.webp… · {id}.svg(뼈대 + 구도 선 + 눈높이선 + 카메라 자리) · assets/refs/{id}.png"""
import asyncio, base64, io, json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast2 import CAST2
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "part2", "cast"); os.makedirs(D, exist_ok=True)
CAM = "const cm=(o,c,W,H)=>{const C=POSE3D.cam(o,{asp:W/H,yaw:c.yaw,pitch:c.pitch,dist:c.dist,pad:1.14,roll:c.roll||0,shot:c.crop});C.s*=c.zoom||1;C.ox-=(c.px||0)*C.s*W/H;C.oy-=(c.py||0)*C.s;return C;};"
JS = "([c,W,H])=>{" + CAM + """const cv=document.getElementById('c');cv.width=W*2;cv.height=H*2;window.R3=window.R3||POSE3D.gl3(cv);const o=POSE3D.solve(POSES[c.pose]),C=cm(o,c,W,H);R3(o,C,{clear:1});
 let g='';const seg=(a,b)=>{const n=48;let d='';for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n,p=[a[0]+(b[0]-a[0])*u,0,a[1]+(b[1]-a[1])*u],q=[a[0]+(b[0]-a[0])*v,0,a[1]+(b[1]-a[1])*v];const P=POSE3D.proj(C,p,W,H),Q=POSE3D.proj(C,q,W,H);if(P[2]<.12||Q[2]<.12)continue;d+='M'+P[0].toFixed(1)+' '+P[1].toFixed(1)+'L'+Q[0].toFixed(1)+' '+Q[1].toFixed(1);}g+='<path d="'+d+'" stroke="#b7c9e6" stroke-width="3" fill="none"/>';};
 for(let i=-12;i<=12;i++){seg([i*.2,-2.4],[i*.2,2.4]);seg([-2.4,i*.2],[2.4,i*.2]);}
 const y=c.yaw*Math.PI/180,hz=[-1,1].map(s=>{const a=y+Math.PI+s*.12;return POSE3D.proj(C,[C.e[0]+Math.sin(a)*1e3,C.e[1],C.e[2]+Math.cos(a)*1e3],W,H).slice(0,2);});
 return {img:cv.toDataURL('image/png'),grid:g,sk:POSE3D.skel(o,C,W,H,{w:9*1.536/H}),kp:POSE3D.kp17(o).map(p=>POSE3D.proj(C,p,W,H).slice(0,2).map(x=>+x.toFixed(1))),info:POSE3D.info(o,C),eye:C.e[1],pitch:C.pitch,hz:hz}}"""
JC = "([c,W,H,w])=>{" + CAM + "const cv=window.C2||(window.C2=document.createElement('canvas'));cv.width=W*1.2;cv.height=H*1.2;window.RC=window.RC||TIGHTS3D.gl(cv);const o=POSE3D.solve(POSES[c.pose]);RC(o,cm(o,c,W,H),w,{grid:1});return cv.toDataURL('image/png')}"
def words(c):
    y = (c["yaw"] + 180) % 360 - 180; p = c["pitch"]
    a = "정면" if abs(y) < 5 else "바로 뒤 또는 반대쪽 옆" if abs(y) == 180 else f"{'오른쪽' if y > 0 else '왼쪽'} {abs(y)}°"
    return a, "눈높이 0°" if abs(p) < 3 else f"{'위에서' if p > 0 else '아래에서'} {abs(p)}°"
def guide(c, W, H, r):
    """구도 선(분홍)과 눈높이선(파랑)"""
    L = lambda *p: f'<path d="M{" L".join(f"{x:.0f} {y:.0f}" for x, y in p)}" fill="none" stroke="#e0337f" stroke-width="6" stroke-dasharray="20 13"/>'
    k = r["kp"]; xs = [p[0] for p in k]; ys = [p[1] for p in k]; x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); t = c["line"]; g = ""
    if t == "center": g = L((W / 2, 0), (W / 2, H)) + L((0, H / 2), (W, H / 2))
    if t in ("thirds", "space"): g = L((W / 3, 0), (W / 3, H)) + L((W * 2 / 3, 0), (W * 2 / 3, H)) + L((0, H / 3), (W, H / 3)) + L((0, H * 2 / 3), (W, H * 2 / 3))
    if t == "diag":
        p, q = (k[16], ((k[5][0] + k[6][0]) / 2, (k[5][1] + k[6][1]) / 2)) if c["pose"] == "kick" else (k[10], k[13]); m = (q[1] - p[1]) / (q[0] - p[0]); f = lambda x: p[1] + m * (x - p[0]); g = L((0, f(0)), (W, f(W)))
    if t == "tri": g = L((k[16][0] - 60, y1 + 70), (k[15][0] + 60, y1 + 70), (k[10][0], y0 - 70), (k[16][0] - 60, y1 + 70))
    if t == "invtri": g = f'<path d="M{(k[15][0] + k[16][0]) / 2:.0f} {y1 + 50:.0f} Q{(k[11][0] + k[12][0]) / 2 - 90:.0f} {(k[11][1] + k[12][1]) / 2:.0f} {(k[9][0] + k[10][0]) / 2:.0f} {y0 - 70:.0f}" fill="none" stroke="#e0337f" stroke-width="6" stroke-dasharray="20 13"/>'
    if t == "circle":
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = min(max(math.hypot(a - cx, b - cy) for a, b in k) + 55, W / 2 - 12, H / 2 - 12); cx = min(max(cx, R + 8), W - R - 8); cy = min(max(cy, R + 8), H - R - 8); g = f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{R:.0f}" fill="none" stroke="#e0337f" stroke-width="6" stroke-dasharray="20 13"/>'
    if t == "rays": q = k[9]; g = "".join(L((q[0] + (e[0] - q[0]) * .25, q[1] + (e[1] - q[1]) * .25), e) for e in ((0, 0), (W, 0), (0, H), (W, H), (0, H / 2)))
    (a, b), (e, f) = r["hz"]; m = (f - b) / (e - a) if abs(e - a) > 1e-6 else 0; l, q = b - m * a, b + m * (W - a); on = min(l, q) < H - 4 and max(l, q) > 4
    if on: g += f'<path d="M0 {l:.0f}L{W} {q:.0f}" stroke="#1c4fd6" stroke-width="5"/>' + (txt(14, l - 14, "눈높이선", "#1c4fd6") if 40 < l < H - 230 or r["hz"][0][1] == r["hz"][1][1] else txt(W - 14, max(40, q - 14), "눈높이선", "#1c4fd6", "end"))
    return g, on
def txt(x, y, s, col, a="start", z=30): return f'<text x="{x:.0f}" y="{y:.0f}" font-family="Pretendard,Noto Sans KR,sans-serif" font-size="{z}" font-weight="700" fill="{col}" text-anchor="{a}" stroke="#fff" stroke-width="6" paint-order="stroke">{s}</text>'
def inset(c, W, H, kp):
    """카메라 자리: 위에서 본 방향과 옆에서 본 높이를 그림의 빈 구석에 얹는다"""
    w, h = 340, 210; pts = [(a[0] + (b[0] - a[0]) * t / 6, a[1] + (b[1] - a[1]) * t / 6) for a, b in ((kp[i], kp[j]) for i, j in ((0, 5), (0, 6), (5, 7), (7, 9), (6, 8), (8, 10), (5, 11), (6, 12), (11, 13), (13, 15), (12, 14), (14, 16))) for t in range(7)]
    pts += [(kp[w][0] + (kp[w][0] - kp[e][0]) * t, kp[w][1] + (kp[w][1] - kp[e][1]) * t) for w, e in ((9, 7), (10, 8)) for t in (.4, .8)]
    def cost(x, y): return sum(1 for a, b in pts if x - 70 < a < x + w + 70 and y - 90 < b < y + h + 60) * 10 + (0 if y > H / 2 else 1)
    x, y = min([(16, H - h - 16), (W - w - 16, H - h - 16), (16, 16), (W - w - 16, 16)], key=lambda p: cost(*p))
    ya, pi = math.radians(c["yaw"]), math.radians(c["pitch"]); a, b = words(c); a = a.replace("바로 뒤 또는 반대쪽 옆", "반대쪽 180°")
    cx, cy = x + 88, y + 82; ex, ey = cx + 58 * math.sin(ya), cy + 58 * math.cos(ya); sx, sy = x + 262, y + 88; fx, fy = sx - 66 * math.cos(pi), sy - 66 * math.sin(pi)
    eye = lambda u, v, p, q: f'<path d="M{u:.0f} {v:.0f}L{p:.0f} {q:.0f}" stroke="#f76707" stroke-width="5"/><circle cx="{u:.0f}" cy="{v:.0f}" r="13" fill="#f76707" stroke="#fff" stroke-width="3"/>'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" fill-opacity=".92" stroke="#cfd8e3" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="58" fill="none" stroke="#cfd8e3" stroke-width="3" stroke-dasharray="7 7"/>{eye(ex, ey, cx, cy)}<circle cx="{cx}" cy="{cy}" r="15" fill="#1c2b6b"/><path d="M{cx - 9} {cy + 16}h18l-9 14z" fill="#1c2b6b"/>'
            f'<path d="M{x + 188} {y + 142}H{x + 326}" stroke="#8b98a8" stroke-width="4"/><rect x="{sx - 9}" y="{y + 58}" width="18" height="84" rx="9" fill="#1c2b6b"/><circle cx="{sx}" cy="{y + 44}" r="13" fill="#1c2b6b"/>{eye(fx, fy, sx, sy)}' + txt(cx, y + 192, a, "#c2410c", "middle", 27) + txt(sx - 4, y + 192, b, "#c2410c", "middle", 27))
async def main():
    only = sys.argv[1].split(",") if len(sys.argv) > 1 else None; fj = os.path.join(D, "cast.json"); out = json.load(open(fj)) if os.path.exists(fj) else {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); s2 = await b.new_page()
        for ar, (W, H) in (("2/3", (1024, 1536)), ("3/2", (1536, 1024))):
            pg = await b.new_page(); await pg.set_content("<canvas id=c></canvas>"); await s2.set_viewport_size({"width": W, "height": H})
            for f in ("js_pose3d.js", "js_poses.js", "js_poses2.js", "js_tights3d.js"): await pg.add_script_tag(path=os.path.join(ROOT, "build", f))
            for c in CAST2:
                if c["ar"] != ar or (only and c["id"] not in only): continue
                r = await pg.evaluate(JS, [c, W, H]); assert r["eye"] > .02, (c["id"], "카메라가 바닥 아래")
                if r["pitch"] != c["pitch"]: print(c["id"], "실제 위아래", r["pitch"], "적은 값", c["pitch"])
                O = (W * 25 // 32, H * 25 // 32); m = Image.open(io.BytesIO(base64.b64decode(r["img"].split(",")[1]))).convert("RGBA").resize((W, H), Image.LANCZOS)
                await s2.set_content(f'<body style="margin:0;background:#fff"><svg width="{W}" height="{H}">{r["grid"]}</svg>'); z = Image.open(io.BytesIO(await s2.screenshot())).convert("RGB"); z.paste(m, (0, 0), m)
                z.quantize(128).save(os.path.join(ROOT, "assets", "refs", c["id"] + ".png")); z.resize(O, Image.LANCZOS).save(os.path.join(D, c["id"] + "_body.webp"), quality=86, method=6)
                for w in ("x1",) if os.environ.get("QUICK") else ("x1", "x2", "x3"):
                    q = await pg.evaluate(JC, [c, W, H, w]); Image.open(io.BytesIO(base64.b64decode(q.split(",")[1]))).convert("RGB").resize(O, Image.LANCZOS).save(os.path.join(D, f"{c['id']}_{w}_3d.webp"), quality=84, method=6)
                g, on = guide(c, W, H, r); open(os.path.join(D, c["id"] + ".svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{g}{r["sk"]}{inset(c, W, H, r["kp"])}</svg>'); out[c["id"]] = dict(keypoints_2d=r["kp"], info=r["info"], size=[W, H], horizon=on); print(c["id"], end=" ", flush=True)
        json.dump(out, open(fj, "w"), ensure_ascii=False, separators=(",", ":")); await b.close(); print("cast2", len(out))
if __name__ == "__main__": asyncio.run(main())
