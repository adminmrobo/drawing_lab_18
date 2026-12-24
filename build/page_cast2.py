# -*- coding: utf-8 -*-
"""2부의 두 자료실: part2/poses.html(구도 구조도) · part2/cast.html(구도 겹쳐 보기). 전체 흐름 1~9장 30단계를 따른다. build2.py가 부른다."""
import json, os
from build import E, ROOT, head, cam_svg, AUTHOR_URL, DATE, VER
from cast2 import CAST2
from cast import XWHO, WHO
from comp30 import S, EXTRA
import requests_cast2 as Q, requests_comp as R
P = os.path.join(ROOT, "part2"); C2 = {c["id"]: c for c in CAST2}; EXI = lambda f: os.path.exists(os.path.join(P, f))
LINE = dict(ratio="머리·몸통·다리가 화면에서 차지한 비율", eye="눈높이선과 네 사람이 만나는 곳", invtri="역삼각형", center="가운데 십자선", circle="둘러싼 원", diag="대각선", sky="3분할 선과 하늘·땅 비율", space="3분할 선과 앞자리", frame="액자와 눈길 화살표", path="눈길의 차례", panels="읽는 차례", spiral="나선", overlap="앞·중간·뒤", focus="초점과 흐림", cut="자르는 자리", noface="남은 주인공인 두 손", ranges="다섯 가지 담는 범위", emotion="감정을 맡은 곳", foot="땅에 닿은 곳", gap="두 사람의 사이", trif="세 얼굴의 삼각형", leader="얼굴 크기의 차이", chunks="네 덩어리", style="빛과 그림자 쪽", wind="바람 방향", hands="손끝의 틈", merge="하나로 묶인 모양", kiss="고개 축과 얼굴 사이", gaze="눈길 각도")
SHORT = dict(zip([s["id"] for s in S], "올려다보기 내려다보기 눈높이선 역삼각형 가운데 원 대각선 반과_셋 앞자리_비우기 액자 눈길의_차례 나눈_화면 나선 겹치기 흐리기 자르는_자리 얼굴_빼기 다섯_범위 감정을_맡길_곳 발끝과_그림자 두_사람의_사이 세_얼굴_삼각형 주인공_키우기 네_덩어리 화풍과_느낌 바람_방향 손끝 포옹 키스_직전 눈길_각도".replace("_", "\u00a0").split(" ")))
def words(v):
    y = (v["yaw"] + 180) % 360 - 180; p = v["pitch"]
    return ("정면" if abs(y) < 5 else "반대쪽 옆으로 돌아감" if abs(y) > 176 else f"{'오른쪽' if y > 0 else '왼쪽'} {abs(y):g}°"), ("눈높이 0°" if abs(p) < 3 else f"{'위에서' if p > 0 else '아래에서'} {abs(p):g}°")
def scenes(CHS):
    J = json.load(open(os.path.join(P, "comp", "comp.json"))); out = []
    for s in S:
        n, st = int(s["id"][1]), int(s["id"][3]); ch = CHS[n - 1]; step = [x for x in ch["steps"] if x["i"] == st][0]; j = J[s["id"]]; c = C2.get(s.get("d")); o = dict(s, ch=n, st=st, chs=ch["short"], title=step["title"], sub=step["sub"], file=ch["file"].split("/")[1], v=dict(j["v"], yaw=j["v"]["yaw"] if j["v"]["yaw"] <= 180 else j["v"]["yaw"] - 360), figs=j["figs"], W=j["size"][0], H=j["size"][1])
        if c: o.update(ar=c["ar"], name=Q.NAME(c), shot=c["shot"], x=dict(cam=c["en"], en=c["cen"], pose=Q.EN(c), fc=c["face"], mv=c["mv"]))
        else: o["x"] = dict(cam=s["cam"], en=s["en"], pose=R.PO(s), fc=s["fc"], mv=s.get("mv", R.MV))
        o["body"] = (lambda w, c=c, s=s: f"cast/{c['id']}_{w if w == 'body' else w + '_3d'}" if c else f"comp/{s['id']}_{w}")
        o["ppl"] = [(R.KO[w], f"cast/{c['id']}_{w}", Q.JOBS[f"{c['id']}_{w}"]) for w, _ in WHO] if c else [("·".join(R.KO[w] for w in ws) + (f" — {s['styles'][ws[0]][0]}" if s.get("styles") else ""), f"comp/{s['id']}_{k}", R.JOBS[f"{s['id']}_{k}"]) for k, ws in R.cast_of(s)]
        out.append(o)
    return out
def pic(o, src, alt, svg=None):
    W, H = o["W"] * 25 // 32, o["H"] * 25 // 32
    return f'<div class="ov{" ld" if W > H else ""}"><img class="ph" src="{src}.webp" alt="{E(alt)}" width="{W}" height="{H}" loading="lazy">' + (f'<img class="sk" src="{svg}" alt="" width="{W}" height="{H}" loading="lazy">' if svg else "") + "</div>"
CPY = "document.querySelectorAll('.cpy').forEach(function(x){x.addEventListener('click',function(){if(navigator.clipboard)navigator.clipboard.writeText(x.previousElementSibling.textContent).then(function(){x.textContent='복사됨';});});});"
def build(write, nav, foot, CHS):
    SC = scenes(CHS); cast_page(SC, CHS, write, nav, foot); comp_page(SC, CHS, write, nav, foot)
def cast_page(SC, CHS, write, nav, foot):
    s = head("2부 구도 겹쳐 보기 — 1장부터 9장까지, 구도 30가지", "2부의 전체 흐름을 따라 30단계의 구도를 트레이닝복을 입은 연구소 식구들로 보여 줍니다. 겹치지 않은 그림과 뼈대·구도 선·카메라를 겹친 그림을 나란히 봅니다.", "og_p2_index.jpg", "part2/cast.html", "../")
    s += nav([("#scenes", "30단계"), ("#how", "읽는 법"), ("poses.html", "구도 구조도"), ("gallery.html", "그림 모아 보기"), ("../cast.html", "1부 겹쳐 보기")]); body = ""; ch = 0; done = 0
    def rows(o, svg):
        ok = all(EXI(f + ".webp") for _, f, _ in o["ppl"])
        if not ok: return '<p class="muted castwait">연구소 식구들의 그림을 준비하고 있습니다. 아래 인형과 같은 구도, 트레이닝복 차림으로 들어옵니다.</p>'
        cls = "five" + (" ld" if o["W"] > o["H"] else "") + (" one" if len(o["ppl"]) == 1 else ""); f = lambda sk: "".join(f'<figure>{pic(o, src, j["alt"] + (", 구도 선과 뼈대를 겹친 그림" if sk else ""), svg if sk else None)}<figcaption>{E(n)}</figcaption></figure>' for n, src, j in o["ppl"])
        return f'<h4>겹치지 않은 그림 — 옷, 머리, 표정</h4><div class="{cls}">{f(0)}</div><h4>겹친 그림 — 뼈대, 구도 선, 눈높이선, 카메라</h4><div class="{cls}">{f(1)}</div>'
    for o in SC:
        if o["ch"] != ch:
            body += "</details>" if ch else ""; ch = o["ch"]; mine = [x for x in SC if x["ch"] == ch]
            body += f'<details class="cfold" id="c{ch}"{" open" if ch == 1 else ""}><summary class="cchap"><h2>{ch}장 {E(o["chs"])}</h2><span>{len(mine)}단계 · {E(" · ".join(x["name"] for x in mine))}</span></summary>'
        a, b = words(o["v"]); v = o["v"]; D = v["dist"]; svg = f'comp/{o["id"]}.svg'; done += all(EXI(f + ".webp") for _, f, _ in o["ppl"]); ex = ""
        if o["id"] in EXTRA:
            c = C2[EXTRA[o["id"]]]; x = dict(W=1536 if c["ar"] == "3/2" else 1024, H=1024 if c["ar"] == "3/2" else 1536, ppl=[(n, f"cast/{c['id']}_{w}", Q.JOBS[f"{c['id']}_{w}"]) for w, n in WHO])
            ex = f'<details class="cextra"><summary>같은 단계의 다른 예 — {E(c["comp"])}, {E(Q.NAME(c))}</summary><p>{E(c["why"])}</p>{rows(x, "cast/" + c["id"] + ".svg")}</details>'
        first = o["ppl"][0][2]
        body += f'''<article class="castsc" id="{o["id"]}"><h3>{o["ch"]}장 {o["st"]}단계. {E(o["title"])} <small class="muted">{E(o["name"])} · {E(o["shot"])}</small></h3>
<div class="scinfo"><div>{cam_svg(dict(yaw=v["yaw"], pitch=v["pitch"], dist=D))}</div><div><p>{E(o["sub"])}</p><ul><li><b>옆 회전</b> {a}</li><li><b>위아래</b> {b}</li><li><b>거리</b> {"아주 가까이" if D < 1 else "가까이" if D < 1.6 else "보통" if D < 3.8 else "멀리"}(키의 {D:g}배)</li>{f"<li><b>화면 기울기</b> {abs(v['roll'])}°</li>" if v.get("roll") else ""}<li><b>겹친 구도 선</b> {LINE[o["line"]]}</li><li><b>볼 것</b> {E(o["see"])}</li></ul><p><a href="{o["file"]}#s{o["st"]}">이 단계에서 원리 배우기 →</a> · <a href="poses.html#{o["id"]}">구도 구조도에서 돌려 보기 →</a></p></div></div>
{rows(o, svg)}<h4>{"인형과 X1·X2·X3" if o["ch"] != 9 else "인형, 그리고 X와 대역"}</h4><div class="five{" ld" if o["W"] > o["H"] else ""}">{"".join(f'<figure>{pic(o, o["body"](w), f"{n} — " + o["name"], svg)}<figcaption>{n}</figcaption></figure>' for w, n in [("body", "인형")] + (list(XWHO) if len(o["figs"]) == 1 else [("x1", "X1~X3" if o["ch"] != 9 else "X와 대역")]))}</div>{ex}
<details><summary>이 장면의 요청문과 참고 그림</summary><div class="promptbox"><pre>{E(first["prompt"])}</pre><button type="button" class="btn cpy">복사하기</button></div><p style="font-size:14px">첫째 참고 그림: <a href="{"../assets/refs/" + o["d"] if o.get("d") else "comp/" + o["id"]}.png" download>인형과 바닥 격자</a> · 겹친 선: <a href="{svg}" download>SVG</a></p></details></article>'''
    toc = "".join(f'<a href="#c{i}">{i}장 {E(c["short"])}</a>' for i, c in enumerate(CHS[:9], 1))
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">2부 자료실</span><h1>구도 겹쳐 보기 — 1장부터 9장까지, 구도 30가지</h1>
<p class="lead">2부의 <a href="index.html#map">전체 흐름</a>을 그대로 따라갑니다. 단계마다 트레이닝복을 입은 식구들이 그 구도로 서고, 겹치지 않은 그림과 뼈대·구도 선·카메라를 겹친 그림을 함께 보여 줍니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="scenes"><div class="wrap"><div class="casttoc">{toc}</div>
<div class="ovctl"><label><input type="checkbox" id="ov-ph" checked> 그림</label><label><input type="checkbox" id="ov-sk" checked> 겹친 선</label><label>선 진하기 <input type="range" id="ov-op" min="15" max="100" value="90"></label></div>
<p class="foldctl"><button type="button" class="btn" id="fold1">모두 펼치기</button> <button type="button" class="btn" id="fold0">모두 접기</button></p>
{body}</details></div></section>
<section id="how"><div class="wrap"><h2>읽는 법</h2><div class="box"><ol style="margin:0;padding-left:20px"><li><b>색 막대와 점</b>은 포즈의 뼈대입니다.</li><li><b>분홍 선</b>은 그 단계에서 배우는 구도입니다. 단계마다 모양이 다릅니다. 삼각형, 원, 대각선일 때도 있고 손끝의 틈이나 눈길 각도일 때도 있습니다.</li><li><b>파란 선</b>은 눈높이선, 곧 카메라의 높이입니다. 많이 내려다보면 화면 위로 벗어나 보이지 않습니다.</li><li><b>구석의 작은 그림</b>은 카메라 자리입니다. 왼쪽은 위에서 본 방향, 오른쪽은 옆에서 본 위아래 각도입니다.</li></ol></div>
<div class="limit"><b>주의할 점</b> — 겹친 선과 %는 인형을 세울 때 계산한 값입니다. AI가 그린 사람은 여기서 조금씩 벗어날 수 있습니다. 하루의 몇몇 그림에는 요청하지 않은 작은 노란 배지가 옷에 생겼고, 배지 모양도 그림마다 다릅니다. 10장 연습장은 배운 것을 조립하는 곳이라 따로 장면을 두지 않았습니다.</div>
<div class="next"><a href="index.html">← 2부 목차</a><a href="practice.html">10장 연습장 →</a></div></div></section>
<script>(function(){{var b=document.body,f=function(){{b.classList.toggle('noph',!document.getElementById('ov-ph').checked);b.classList.toggle('nosk',!document.getElementById('ov-sk').checked);b.style.setProperty('--sk',document.getElementById('ov-op').value/100);}};['ov-ph','ov-sk','ov-op'].forEach(function(i){{document.getElementById(i).addEventListener('input',f);}});f();var D=[].slice.call(document.querySelectorAll('.cfold'));function go(){{var t=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(!t)return;var d=t.closest('.cfold');if(d&&!d.open){{d.open=true;}}if(d)setTimeout(function(){{t.scrollIntoView();}},30);}}document.getElementById('fold1').onclick=function(){{D.forEach(function(d){{d.open=true;}});}};document.getElementById('fold0').onclick=function(){{D.forEach(function(d){{d.open=false;}});}};document.querySelector('.casttoc').addEventListener('click',function(e){{var a=e.target.closest('a');if(a&&a.getAttribute('href')===location.hash){{e.preventDefault();go();}}}});addEventListener('hashchange',go);go();{CPY.replace("{", "{").replace("}", "}")}}})();</script>
"""
    write("part2/cast.html", s + foot()); print("part2/cast", done, "/ 30 단계에 식구 그림")
STYLE = [("셀 애니 — 또렷한 선, 두 단계 그림자", "clean thin lineart, crisp two-step cel shading, clear bright colors, cheerful mood"), ("먹선 — 굵은 선, 강한 대비", "bold varied ink lines, large solid black shadows, strong contrast, muted cool colors, tense mood"), ("수채 — 옅은 선, 번지는 색", "soft pencil lines, transparent watercolor washes, warm pastel colors, tender mood"), ("유화풍 — 선 없이 면으로, 노을빛", "painterly rendering with almost no lines, visible brush strokes, warm sunset light, nostalgic mood"), ("입체 셀풍 — 이 페이지의 그림", "clean 3D toon render, smooth rounded volumes, soft two-step cel shading, thin dark outline")]
def comp_page(SC, CHS, write, nav, foot):
    s = head("2부 구도 구조도 — 구도 30가지를 돌려 보고 문장으로 옮기기", "2부의 30단계 구도를 입체 인형과 X1·X2·X3로 세우고, 카메라 앵글과 인물의 자리를 바꿔 보며 구도 선과 뼈대를 겹쳐 봅니다.", "og_p2_index.jpg", "part2/poses.html", "../")
    s += nav([("#cv", "돌려 보기"), ("#txt", "문장으로 나누기"), ("#all", "구도 모음"), ("#use", "쓰는 법"), ("cast.html", "구도 겹쳐 보기"), ("../poses.html", "1부 포즈 구조도")])
    picks = "".join(f'<div class="cvrow"><b>{i}장 {E(c["short"])}</b><span>' + "".join(f'<button type="button" data-k="{o["id"]}">{SHORT[o["id"]]}</button>' for o in SC if o["ch"] == i) + "</span></div>" for i, c in enumerate(CHS[:9], 1))
    minis = "".join(f'<button type="button" data-w="{w}"><span class="mini"><canvas></canvas><svg viewBox="0 0 1024 1536" aria-hidden="true"></svg></span>{n}</button>' for w, n in [("body", "인형")] + list(XWHO))
    data = dict(scenes=[{k: v for k, v in dict(id=o["id"], ch=o["ch"], st=o["st"], title=o["title"], sub=o["sub"], name=o["name"], shot=o["shot"], see=o["see"], ar=o["ar"], figs=o["figs"], v=o["v"], line=o["line"], balls=o.get("balls"), win=o.get("win"), panels=o.get("panels"), main=o.get("main", 0), ends=o.get("ends"), cor=o.get("cor"), a0=o.get("a0", 0), href=f'{o["file"]}#s{o["st"]}', multi=len(o["figs"]) > 1, x=dict(o["x"], who=R.person(R.cast_of(o)[0][1]) if len(o["figs"]) > 1 else "")).items() if v is not None} for o in SC], who={w: R.person([w]) for w, _ in WHO}, style=[b for _, b in STYLE], base=R.base(["haru", "teacher", "tang"]))
    js = E(json.dumps(data, ensure_ascii=False)).replace("&quot;", '"').replace("&#x27;", "'")
    from make_requests2 import PR
    cards = ""
    for i, c in enumerate(CHS[:9], 1):
        cards += f'<h3 id="a{i}">{i}장 {E(c["short"])}</h3><div class="compcards">'
        for o in SC:
            if o["ch"] != i: continue
            q = f"q{o['ch']}_{o['st']}"; b = o["body"]("body"); pn, pf, pj = o["ppl"][SC.index(o) % len(o["ppl"])]  # 네 사람이 돌아가며 나온다
            face = pic(o, pf, pj["alt"]) if EXI(pf + ".webp") else f'<div class="ov cwait{" ld" if o["W"] > o["H"] else ""}"><span>{E(pn.split(" — ")[0])}<br>그림 준비 중</span></div>'
            cards += f'''<div class="compcard" id="p-{o["id"]}"><div class="cpair{" ld" if o["W"] > o["H"] else ""}">{face}{pic(o, b, o["name"] + " 인형")}{pic(o, b, o["name"] + " 인형에 구도 선을 겹친 그림", "comp/" + o["id"] + ".svg")}</div><h4>{E(o["title"])}</h4><p>{E(o["see"])}</p><p class="muted">{E(o["name"])} · {E(o["shot"])} · 구도 선: {LINE[o["line"]]}</p><p><a href="#{o["id"]}">돌려 보기</a> · <a href="cast.html#{o["id"]}">식구들과 겹쳐 보기</a> · <a href="{o["file"]}#s{o["st"]}">배우기</a>{f' · <a href="img/{q}.html">2부 그림 분해</a>' if EXI(f"img/{q}.html") else ""}</p></div>'''
        cards += "</div>"
    sl = lambda n, t, a, b, st, v: f'<label>{t} <input type="range" name="{n}" min="{a}" max="{b}" step="{st}" value="{v}"></label>'; ck = lambda n, t: f'<label><input type="checkbox" name="{n}" checked> {t}</label>'
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">2부 자료실</span><h1>구도 구조도 — 구도 30가지를 돌려 보고, 문장으로 옮긴다</h1>
<p class="lead">1부의 <a href="../poses.html">포즈 구조도</a>가 몸을 다뤘다면, 여기서는 <b>화면</b>을 다룹니다. <a href="index.html#map">전체 흐름</a>의 1장부터 9장까지, 단계마다 배운 구도를 인형과 X1·X2·X3로 세웠습니다. 카메라와 인물의 자리를 바꾸면 구도 선과 문장도 함께 바뀝니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="cv"><div class="wrap"><h2>돌려 보기</h2><div class="cvpick">{picks}</div>
<h3 style="margin-bottom:2px" id="cv-name"></h3><p class="muted" style="margin:0 0 8px" id="cv-shot"></p>
<div id="cv-minis">{minis}</div>
<div class="cvgrid"><div><div class="cv-stage" aria-label="구도 장면. 좌우로 끌면 카메라가 돕니다"><canvas id="cv-c"></canvas><svg id="cv-o" aria-hidden="true"></svg></div><p class="hint" style="text-align:center">좌우로 끌면 카메라가 돕니다.</p><p id="cv-nogl" class="hint" hidden>이 기기에서는 입체 인물을 그릴 수 없어 뼈대와 구도 선만 보입니다.</p></div>
<div><p id="cv-why" style="margin-top:0"></p><div class="box"><b>볼 것</b> — <span id="cv-see"></span></div>
<div class="cambox"><h4>카메라</h4><div class="ctrl">{sl("yaw", "옆 회전", -180, 180, 1, 0)}{sl("pitch", "위아래", -35, 80, 1, 0)}{sl("dist", "거리", .6, 5, .05, 3)}{sl("roll", "화면 기울기", -30, 30, 1, 0)}</div><h4>화면 속 자리</h4><div class="ctrl">{sl("size", "인물 크기", 50, 180, 1, 100)}{sl("px", "왼쪽·오른쪽", -80, 80, 1, 0)}{sl("py", "아래·위", -80, 80, 1, 0)}</div><p style="margin:8px 0 0"><button type="button" class="btn" id="cv-reset">처음 구도로</button></p></div>
<div class="ctrl">{ck("body", "사람")}{ck("bone", "뼈대")}{ck("line", "구도 선")}{ck("eye", "눈높이선")}{ck("camb", "카메라 자리")}{ck("grid", "바닥 격자")}</div>
<div id="cv-info" class="pvinfo" aria-live="polite"></div>
<p><a id="cv-learn" href="index.html"></a> · <a id="cv-cast" href="cast.html">식구들과 겹쳐 보기 →</a></p>
<div class="ctrl"><button type="button" class="btn" id="cv-s1">그림 저장(PNG)</button><button type="button" class="btn" id="cv-s2">겹친 그림 저장(PNG)</button><button type="button" class="btn" id="cv-s3">선만 저장(SVG)</button></div></div></div></div></section>
<section id="txt"><div class="wrap"><h2>문장으로 나누기 — 네 덩어리</h2><div class="box"><b>쉽게 말하면</b> — 위에서 저장한 그림을 첫째 참고 그림으로 올리고, 아래 문장을 붙입니다. 마음에 안 드는 곳이 있으면 그 덩어리 하나만 고칩니다.</div>
<div class="ctrl"><label>인물 <select name="who">{"".join(f'<option value="{w}">{n}</option>' for w, n in WHO)}</select></label><label>화풍 <select name="sty">{"".join(f'<option value="{i}">{E(a)}</option>' for i, (a, _) in enumerate(STYLE))}</select></label></div><p class="hint">여럿이 나오는 장면은 배역이 정해져 있어 인물을 고를 수 없습니다.</p>
<div id="cv-txt"></div><div class="promptbox"><pre id="cv-all"></pre><button type="button" class="btn" id="cv-cpy">합친 문장 복사</button></div></div></section>
<section id="all"><div class="wrap"><h2>구도 모음 — 30단계</h2><p class="muted">왼쪽부터 식구 그림, 인형, 그리고 뼈대와 구도 선, 카메라 자리를 겹친 인형입니다. 식구는 단계마다 돌아가며 나옵니다.</p>{cards}</div></section>
<section id="use"><div class="wrap"><h2>쓰는 법</h2><div class="box"><ol style="margin:0;padding-left:20px"><li>그리려는 이야기에 맞는 단계를 고릅니다. 나아가는 장면이면 3장 3단계, 눈길을 모으고 싶으면 4장 1단계처럼 고릅니다.</li><li>카메라와 자리를 조금씩 바꿔 봅니다. 구도 선에서 멀어지면 무엇이 약해지는지 봅니다.</li><li>그림을 저장해 참고 그림으로 올리고, 네 덩어리 문장을 붙입니다.</li><li>나온 그림에 선 그림(SVG)을 겹쳐 어디가 벗어났는지 봅니다.</li></ol></div>
<div class="limit"><b>주의할 점</b> — 화면의 %와 각도는 인형에서 계산한 값입니다. 인물은 모두 같은 여성 비율이고, 9장의 대역만 키와 어깨를 조금 키웠습니다. 흐림은 거리에 따라 정한 예시값입니다. 카메라를 많이 돌리면 처음 정한 구도 선이 맞지 않는 것이 정상입니다.</div>
<div class="next"><a href="index.html">← 2부 목차</a><a href="cast.html">구도 겹쳐 보기 →</a></div></div></section>
<script type="application/json" id="cv-data">{js}</script>
"""
    write("part2/poses.html", (s + foot()).replace("</body>", '<script src="../assets/comp3d.js"></script></body>')); print("part2/poses", len(SC), "단계")
    open(os.path.join(ROOT, "assets", "comp3d.js"), "w").write("".join(open(os.path.join(ROOT, "build", f)).read() for f in ("js_pose3d.js", "js_poses.js", "js_poses2.js", "js_tights3d.js", "js_comp.js", "js_compview.js")))
