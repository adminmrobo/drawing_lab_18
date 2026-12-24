# -*- coding: utf-8 -*-
"""part2/cast.html — 구도 겹쳐 보기. build2.py가 부른다."""
import json, os
from build import E, ROOT, head, cam_svg, AUTHOR_URL, DATE, VER
from cast2 import CAST2
from cast import XWHO, WHO
from make_cast2 import words
from requests_cast2 import JOBS, NAME
FN = {1: "01_camera", 2: "02_shape", 3: "03_divide", 5: "05_depth", 6: "06_framing"}
def pic(c, k, alt, sk):
    W, H = (1200, 800) if c["ar"] == "3/2" else (800, 1200)
    return f'<div class="ov{" ld" if W > H else ""}"><img class="ph" src="cast/{k}.webp" alt="{E(alt)}" width="{W}" height="{H}" loading="lazy">' + (f'<img class="sk" src="cast/{c["id"]}.svg" alt="" width="{W}" height="{H}" loading="lazy">' if sk else "") + "</div>"
def four(c, ok):
    if not ok: return '<p class="muted castwait">하루·시아·모아·작화선생 그림을 준비하고 있습니다. 같은 자세와 카메라, 트레이닝복 차림으로 들어옵니다.</p>'
    ld = " ld" if c["ar"] == "3/2" else ""; f = lambda sk: "".join(f'<figure>{pic(c, c["id"] + "_" + w, JOBS[c["id"] + "_" + w]["alt"] + (", 뼈대와 구도 선을 겹친 그림" if sk else ""), sk)}<figcaption>{n}</figcaption></figure>' for w, n in WHO)
    return f'<h4>겹치지 않은 그림 — 옷, 머리, 표정</h4><div class="five{ld}">{f(0)}</div><h4>겹친 그림 — 뼈대, 구도 선, 눈높이선, 카메라 자리</h4><div class="five{ld}">{f(1)}</div>'
def build(write, nav, foot):
    J = json.load(open(os.path.join(ROOT, "part2", "cast", "cast.json"))); has = lambda c: all(os.path.exists(os.path.join(ROOT, "part2", "cast", f"{c['id']}_{w}.webp")) for w, _ in WHO)
    s = head("2부 구도 겹쳐 보기 — 자세, 카메라, 구도를 한 장에", "트레이닝복을 입은 하루·시아·모아·작화선생을 같은 자세, 같은 카메라, 같은 구도로 세우고 뼈대와 구도 선, 카메라 자리를 겹쳐 봅니다. 장면 12개.", "og_p2_index.jpg", "part2/cast.html", "../")
    s += nav([("#scenes", "장면 12개"), ("#how", "읽는 법"), ("gallery.html", "그림 모아 보기"), ("../cast.html", "1부 겹쳐 보기")]); body = ""
    for i, c in enumerate(CAST2, 1):
        a, b = words(c); ok = has(c); y = (c["yaw"] + 180) % 360 - 180; a = "반대쪽 옆으로 돌아감" if abs(y) == 180 else a; n = NAME(c)
        d = "아주 가까이" if c["dist"] < 1 else "가까이" if c["dist"] < 1.6 else "보통" if c["dist"] < 2.7 else "멀리"; ld = " ld" if c["ar"] == "3/2" else ""
        xs = "".join(f'<figure>{pic(c, c["id"] + "_" + w + "_3d", f"{m} — {n}, {c['shot']}", 1)}<figcaption>{m}</figcaption></figure>' for w, m in XWHO)
        body += f'''<article class="castsc" id="{c["id"]}"><h3>{i}. {E(c["comp"])} — {E(n)} <small class="muted">{E(c["shot"])}</small></h3>
<div class="scinfo"><div>{cam_svg(c)}</div><div><p>{E(c["why"])}</p><ul><li><b>옆 회전</b> {a}</li><li><b>위아래</b> {b}</li><li><b>거리</b> {d}(키의 {c["dist"]:g}배)</li>{f"<li><b>화면 기울기</b> {abs(c['roll'])}°</li>" if c.get("roll") else ""}<li><b>눈높이선</b> {"화면 안에 보임" if J[c["id"]]["horizon"] else "화면 밖"}</li></ul><p><a href="{FN[c["ch"]]}.html#s{c["st"]}">{c["ch"]}장 {c["st"]}단계에서 원리 보기 →</a></p></div></div>
{four(c, ok)}<h4>인형과 X1·X2·X3</h4><div class="five{ld}"><figure>{pic(c, c["id"] + "_body", f"{n} 인형, {c['shot']}", 1)}<figcaption>인형</figcaption></figure>{xs}</div>
<details><summary>이 장면의 요청문과 참고 그림</summary><div class="promptbox"><pre>{E(JOBS[c["id"] + "_haru"]["prompt"])}</pre><button type="button" class="btn cpy">복사하기</button></div><p style="font-size:14px">첫째 참고 그림: <a href="../assets/refs/{c["id"]}.png" download>인형과 바닥 격자</a> · 겹친 선: <a href="cast/{c["id"]}.svg" download>SVG</a> · 다른 사람은 Character 줄과 캐릭터 참고 그림만 바꿉니다.</p></details></article>'''
    toc = "".join(f'<a href="#{c["id"]}">{i}. {E(c["comp"])}</a>' for i, c in enumerate(CAST2, 1))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">2부 부록</span><h1>구도 겹쳐 보기 — 자세, 카메라, 구도를 한 장에</h1>
<p class="lead">장면마다 자세와 카메라를 먼저 정하고, 인물을 화면 어디에 얼마나 크게 둘지 정했습니다. 그 위에 트레이닝복을 입은 네 사람을 세우고, 뼈대와 구도 선을 겹친 그림과 겹치지 않은 그림을 함께 보여 줍니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="scenes"><div class="wrap"><h2>장면 12개</h2><div class="casttoc">{toc}</div>
<div class="ovctl"><label><input type="checkbox" id="ov-ph" checked> 그림</label><label><input type="checkbox" id="ov-sk" checked> 겹친 선</label><label>선 진하기 <input type="range" id="ov-op" min="15" max="100" value="90"></label></div>
{body}</div></section>
<section id="how"><div class="wrap"><h2>읽는 법</h2><div class="box"><ol style="margin:0;padding-left:20px"><li><b>색 막대와 점</b>은 뼈대입니다. 자세가 지켜졌는지 봅니다.</li><li><b>분홍 점선</b>은 구도 선입니다. 몸의 큰 방향과 얼굴의 자리가 선과 어떻게 만나는지 봅니다.</li><li><b>파란 선</b>은 눈높이선, 곧 카메라의 높이입니다. 많이 내려다보면 화면 위로 벗어나 보이지 않습니다.</li><li><b>구석의 작은 그림</b>은 카메라 자리입니다. 왼쪽은 위에서 본 방향, 오른쪽은 옆에서 본 높이입니다.</li></ol></div>
<div class="limit"><b>주의할 점</b> — 겹친 선은 인형을 세울 때 정한 자리입니다. AI가 그린 사람은 여기서 조금씩 벗어날 수 있습니다. 얼마나 벗어났는지 보는 것도 이 페이지의 쓰임입니다. 하루의 2·3·6·10·11·12번 그림에는 요청하지 않은 작은 노란 배지가 옷에 생겼고, 배지 모양도 그림마다 다릅니다. 같은 참고 그림을 주어도 작은 장식은 이렇게 흔들립니다.</div>
<div class="next"><a href="index.html">← 2부 목차</a><a href="practice.html">실전 연습장 →</a></div></div></section>
<script>(function(){{var b=document.body,f=function(){{b.classList.toggle('noph',!document.getElementById('ov-ph').checked);b.classList.toggle('nosk',!document.getElementById('ov-sk').checked);b.style.setProperty('--sk',document.getElementById('ov-op').value/100);}};['ov-ph','ov-sk','ov-op'].forEach(function(i){{document.getElementById(i).addEventListener('input',f);}});f();document.querySelectorAll('.cpy').forEach(function(x){{x.addEventListener('click',function(){{if(navigator.clipboard)navigator.clipboard.writeText(x.previousElementSibling.textContent).then(function(){{x.textContent='복사됨';}});}});}});}})();</script>
"""
    write("part2/cast.html", s + foot()); print("part2/cast", sum(map(has, CAST2)), "/ 12 장면에 네 사람")
