# -*- coding: utf-8 -*-
"""목차의 자료실 소개 움직이는 썸네일. 2부 gallery·poses·cast, 1부 p1_gallery·p1_poses·p1_cast → assets/thumb/{이름}.webp(움직임) · _still.webp(멈춘 그림)"""
import asyncio, base64, io, json, os, sys
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = os.path.join(ROOT, "assets", "thumb"); os.makedirs(O, exist_ok=True); W, H = 720, 405
A = json.load(open(os.path.join(ROOT, "build", "analysis_part2.json"))); A1 = json.load(open(os.path.join(ROOT, "build", "analysis_part1.json"))); J = json.load(open(os.path.join(ROOT, "part2", "comp", "comp.json")))
def uri(p): return "data:image/" + ("svg+xml" if p.endswith("svg") else "webp") + ";base64," + base64.b64encode(open(os.path.join(ROOT, p), "rb").read()).decode()
CSS = "<meta charset=utf8><style>*{box-sizing:border-box}body{margin:0;width:720px;height:405px;overflow:hidden;background:#fff;font-family:'Noto Sans KR','Noto Sans CJK KR',sans-serif;position:relative}img,svg.a{position:absolute}</style>"
def gallery(A=A, ks=("q8_1", "q3_1", "q4_1", "q2_1")):
    L = [(5,7,"#e03131"),(7,9,"#e8590c"),(6,8,"#f08c00"),(8,10,"#f5b301"),(5,6,"#94d82d"),(5,11,"#40c057"),(6,12,"#12b886"),(11,12,"#15aabf"),(11,13,"#228be6"),(13,15,"#4c6ef5"),(12,14,"#7950f2"),(14,16,"#be4bdb")]; B = ""
    for i, k in enumerate(ks):
        a = A[k]; w = round(H * a["W"] / a["H"]); q = a["P"][0]["kp"]; s = "".join(f'<path d="M{q[u][0]*w:.1f} {q[u][1]*H:.1f}L{q[v][0]*w:.1f} {q[v][1]*H:.1f}" stroke="{c}" stroke-width="5" stroke-linecap="round"/>' for u, v, c in L if q[u][2] > .4 and q[v][2] > .4)
        B += f'<div class="s" style="position:absolute;inset:0"><img src="{uri(f"assets/img/{k}.webp")}" style="left:0;top:0;height:{H}px"><svg class="a" width="{w}" height="{H}" style="left:0;top:0">{s}</svg><div style="position:absolute;left:306px;bottom:20px;width:390px;display:flex">' + "".join(f'<i style="flex:{max(8, p):.0f};height:34px;background:{c};border:1px solid #cfd8e3"></i>' for c, p in a["pal"][:5]) + "</div></div>"
    P = "".join(f'<b style="font-size:28px;line-height:36px;padding:5px 0;text-align:center;border-radius:12px;border:2px solid #cfd8e3;color:#8b98a8">{x}</b>' for x in "자세 카메라 구도 배경 머리 옷 비율 피부색 감정 화풍".split())
    return CSS + B + f'<div id="p" style="position:absolute;left:306px;top:24px;width:390px;display:grid;grid-template-columns:1fr 1fr;gap:9px 12px">{P}</div>' + """<script>function draw(t){var S=document.querySelectorAll('.s'),n=S.length,u=t*n,i=Math.floor(u),f=u-i;S.forEach(function(e,j){e.style.opacity=j===i?1:0;e.querySelector('svg').style.opacity=Math.max(0,Math.min(1,(f-.22)*6))*(f>.92?(1-f)*12:1);});document.querySelectorAll('#p b').forEach(function(b,j){var on=f*13>j+1;b.style.background=on?'#0f8f82':'#fff';b.style.color=on?'#fff':'#8b98a8';b.style.borderColor=on?'#0f8f82':'#cfd8e3';});}</script>"""
def cast():
    ks = [("s7_2_all", "s7_2"), ("s8_3_sia", "s8_3"), ("s9_1_haru_tang", "s9_1"), ("s5_2_all", "s5_2")]
    B = "".join(f'<div class="s" style="position:absolute;left:56px;top:0;width:608px;height:405px"><img src="{uri(f"part2/comp/{a}.webp")}" style="width:608px"><div class="c" style="position:absolute;inset:0"><img src="{uri(f"part2/comp/{b}.svg")}" style="width:608px"></div></div>' for a, b in ks)
    return CSS + B + '<div id="b" style="position:absolute;top:0;width:6px;height:405px;background:#e0337f"></div>' + """<script>function draw(t){var S=document.querySelectorAll('.s'),n=S.length,u=t*n,i=Math.floor(u),f=u-i,x=Math.max(0,Math.min(1,(f-.2)/.42));x=x*x*(3-2*x);S.forEach(function(e,j){e.style.opacity=j===i?1:0;e.querySelector('.c').style.clipPath='inset(0 '+(100-x*100)+'% 0 0)';});var b=document.getElementById('b');b.style.left=(56+x*608-3)+'px';b.style.opacity=x>0&&x<1?1:0;}</script>"""
def cast1():
    ks = [("c04", "haru", "sia"), ("c11", "moa", "teacher"), ("c02", "sia", "moa"), ("c07", "teacher", "haru")]; B = ""
    for c, *ws in ks: B += '<div class="s" style="position:absolute;left:56px;top:0;width:608px;height:405px">' + "".join(f'<img src="{uri(f"assets/cast/{c}_{w}.webp")}" style="left:{20 + i * 298}px;height:405px">' for i, w in enumerate(ws)) + '<div class="c" style="position:absolute;inset:0">' + "".join(f'<img src="{uri(f"assets/cast/{c}.svg")}" style="left:{20 + i * 298}px;height:405px">' for i in (0, 1)) + "</div></div>"
    return CSS + B + cast()[cast().index('<div id="b"'):]
P1 = [(dict(id="a", figs=[dict(p=p, x=0, z=0, ry=0)], line="none"), dict(yaw=y, pitch=pt, dist=2.6, t=t, span=sp, px=0, py=0, roll=0), w) for p, y, pt, t, sp, w in (("kick", 0, 2, [-.05, .52, 0], 1.45, "x1"), ("jump", -10, -4, [0, .74, 0], 1.85, "body"), ("wand", 10, 4, [0, .55, 0], 1.5, "x2"))]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        def save(n, F, ms, still):
            if n.endswith("poses"): F = [f.resize((600, 338), Image.LANCZOS) for f in F]  # 매 장면이 달라 용량이 커서 줄인다
            F[0].save(os.path.join(O, n + ".webp"), save_all=True, append_images=F[1:], duration=ms, loop=0, quality=48 if n.endswith("poses") else 68, method=4, minimize_size=False); F[still].save(os.path.join(O, n + "_still.webp"), quality=84, method=6); print(n, len(F), os.path.getsize(os.path.join(O, n + ".webp")) // 1024, "KB", flush=True)
        for n, h, k, st in (("gallery", gallery(), 80, 17), ("cast", cast(), 80, 16), ("p1_gallery", gallery(A1, ("b1_3", "b4_2", "b6_1", "b11_3")), 80, 17), ("p1_cast", cast1(), 80, 16)):
            if sys.argv[1:] and n not in sys.argv[1:]: continue
            g = await b.new_page(viewport=dict(width=W, height=H)); await g.set_content(h); await g.wait_for_timeout(500); F = []
            for i in range(k): await g.evaluate("t=>draw(t)", i / k); F.append(Image.open(io.BytesIO(await g.screenshot(type="jpeg", quality=95))).convert("RGB"))
            save(n, F, 100, st)
        if sys.argv[1:] and not {"poses", "p1_poses"} & set(sys.argv[1:]): return await b.close()
        g = await b.new_page(viewport=dict(width=W, height=H)); await g.set_content(CSS + f'<canvas id=c width={W} height={H} style="position:absolute"></canvas><svg id=o class=a width={W} height={H} viewBox="0 0 1820 1024"></svg>'); g.set_default_timeout(120000)
        for f in ("js_pose3d.js", "js_poses.js", "js_poses2.js", "js_tights3d.js", "js_comp.js"): await g.add_script_tag(path=os.path.join(ROOT, "build", f))
        import math
        S2 = []
        for k, who, line, ends, sp in (("s2_1", "x1", "invtri", None, 1.55), ("s3_1", "x3", "diag", ["aR", "n"], None), ("s7_2", "x2", "trif", None, None)): v = dict(J[k]["v"]); v.update({"span": sp} if sp else {}); S2.append((dict(id=k, figs=J[k]["figs"], line=line, ends=ends), v, who))
        for n, SS, am in (("poses", S2, 38), ("p1_poses", P1, 60)):
            if sys.argv[1:] and n not in sys.argv[1:]: continue
            F = []
            for sc, v, who in SS:
                for t in range(24):
                    await g.evaluate("([sc,v,w])=>{COMP.paint(document.getElementById('c').getContext('2d'),720,405,sc,v,w,{});document.getElementById('o').innerHTML=COMP.over(sc,v,1820,1024,{})}", [sc, dict(v, yaw=v["yaw"] + am * math.sin(t / 24 * 2 * math.pi), pitch=v["pitch"] + 6 * (1 - math.cos(t / 24 * 2 * math.pi))), who]); F.append(Image.open(io.BytesIO(await g.screenshot(type="jpeg", quality=95))).convert("RGB"))
            save(n, F, 100, 0)
        await b.close()
if __name__ == "__main__": asyncio.run(main())
