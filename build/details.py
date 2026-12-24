# -*- coding: utf-8 -*-
"""2부 그림 상세 화면: part2/img/{키}.html 91쪽 + part2/gallery.html(모아 보기와 A·B 점수). build2.py가 부른다."""
import json, math, os
from build import E, ROOT, SITE, AUTHOR_URL, head, img_wh, ALT, RESULT
from make_requests2 import CHS, PR, KO, ex, AFTER, MORE, RPG
from cards_part2 import CARD, HAIR, OUTF, ROLEF, STY, DROP, HAND
D = json.load(open(os.path.join(ROOT, "build", "analysis_part2.json")))
for k, n in DROP.items(): D[k]["P"] = D[k]["P"][:n]
for k, p in HAND.items(): D[k]["P"] = p
KEYS = []; INFO = {}
def reg(k, ch, st, kind, who, role): KEYS.append(k); INFO[k] = dict(ch=ch, st=st, kind=kind, who=ex(who), role=role)
for P in CHS:
    n = P["no"]
    for s in P["steps"]:
        k = s["key"]; reg(k, n, s, "A", s["A"][1], n == 9)
        if s["B"]: reg(k + "_b", n, s, "B", s["A"][1], n == 9)
        for m in MORE.get(k, ("", "", []))[2]: reg(m[0], n, s, "뒤", m[2], True)
        reg(k + "_c", n, s, "용사물", RPG[k][1], True)
    if n == 9:
        for a in AFTER: reg(a[0], n, None, "촬영 뒤", a[2], True)
INFO["q8_1_b"]["who"] = []; HUM = set(HAIR)
# ── 1부(details1.py)가 이 파일을 복사해 쓰면서 바꿔 끼우는 값
PRE = "../../"; OUT = "part2/img/"; MODEL = "YOLO11-pose"; MON = {}; OUTX = {"q5_4_c": {"*": "남색 원피스 수영복, 넓은 밀짚모자"}}
def OG(k): c = INFO[k]["ch"]; return "og_p2_10.jpg" if c == 0 else f"og_p2_{c:02d}.jpg"
def BACK(k): I = INFO[k]; return "../" + CHS[I["ch"] - 1]["file"].split("/")[1] + (f"#s{I['st']['i']}" if I["st"] else f"#{k}")
def PAIR(k):
    a = k[:-2] if INFO[k]["kind"] == "B" else k if k + "_b" in D else None
    return (a, a + "_b", "A", "B") if a else None
def STYK(k): return {"q8_1_b": "real", "q8_2_c": "paint", "q8_1_c": "ink"}.get(k, "role" if INFO[k]["role"] else "cel")
def DRESS(k, x): return OUTX.get(k, {}).get(x) or OUTX.get(k, {}).get("*") or (ROLEF if INFO[k]["role"] else OUTF).get(x, OUTF.get(x, ""))
COL = ["#e03131", "#f76707", "#f59f00", "#fab005", "#94d82d", "#40c057", "#12b886", "#15aabf", "#228be6", "#7950f2", "#be4bdb", "#e64980"]
LIMB = [(5, 7), (7, 9), (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13), (12, 14), (13, 15), (14, 16)]
def alt(k): return ALT.get(k, PR[k]["alt"])
def shots(k): return f"{INFO[k]['ch']}장 " + (f"{INFO[k]['st']['i']}단계 · " if INFO[k]["st"] else "") + {"A": "본문 그림(A)", "B": "비교 그림(B)", "뒤": "뒤에서 담기", "용사물": "용사물 장면", "촬영 뒤": "촬영이 끝난 뒤"}[INFO[k]["kind"]]
def skel(k, w, h, sw=2.4):
    o = ""
    for n, p in enumerate(D[k]["P"]):
        q = p["kp"]; op = 1 if n == 0 else .55
        for c, (i, j) in zip(COL, LIMB):
            if q[i][2] > .4 and q[j][2] > .4: o += f'<line x1="{q[i][0]*w:.1f}" y1="{q[i][1]*h:.1f}" x2="{q[j][0]*w:.1f}" y2="{q[j][1]*h:.1f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>'
        for i, (x, y, c) in enumerate(q):
            if c > .4 and (i == 0 or i > 4): o += f'<circle cx="{x*w:.1f}" cy="{y*h:.1f}" r="{sw*.75:.1f}" fill="#16212b" opacity="{op}"/>'
    return o
def dims(k):
    W, H = D[k]["W"], D[k]["H"]; return (120, 180) if H > W else (214, 120)
def m(k):
    """가장 크게 잡힌 사람의 비율. 못 재면 None"""
    d = D[k]; q = d["P"][0]["kp"]; W, H = d["W"], d["H"]
    def ds(i, j): return math.hypot((q[i][0] - q[j][0]) * W, (q[i][1] - q[j][1]) * H) if q[i][2] > .4 and q[j][2] > .4 else None
    sh, hp = ds(5, 6), ds(11, 12); t = [x for x in (ds(5, 11), ds(6, 12)) if x]; tr = sum(t) / len(t) if t else None
    lg = [a + b for a, b in ((ds(11, 13), ds(13, 15)), (ds(12, 14), ds(14, 16))) if a and b]
    tilt = abs(math.degrees(math.atan2((q[5][1] - q[6][1]) * H, abs(q[5][0] - q[6][0]) * W + 1e-6))) if sh else None
    return dict(sh=sh, hp=hp, tr=tr, lg=sum(lg) / len(lg) if lg else None, tilt=tilt)
SIG = [.026, .025, .025, .035, .035, .079, .079, .072, .072, .062, .062, .107, .107, .087, .087, .089, .089]
def score(a, b):
    A, B = D[a], D[b]; o = {}
    o["색감"] = 100 * sum(min(x, y) for x, y in zip(A["hist"], B["hist"])); o["배경"] = 100 * sum(min(x, y) for x, y in zip(A["bh"], B["bh"]))
    p, q = A["P"][0]["box"], B["P"][0]["box"]; ix = max(0, min(p[2], q[2]) - max(p[0], q[0])) * max(0, min(p[3], q[3]) - max(p[1], q[1])); ar = lambda z: (z[2] - z[0]) * (z[3] - z[1]); o["구도"] = 100 * ix / (ar(p) + ar(q) - ix)
    u, v = m(a), m(b); W, H = A["W"], A["H"]
    if all(u[x] and v[x] for x in ("sh", "tr")): o["카메라"] = (max(0, 100 - abs(u["sh"] / u["tr"] - v["sh"] / v["tr"]) / .6 * 100) + max(0, 100 - abs(u["tilt"] - v["tilt"]) / 30 * 100)) / 2
    else: o["카메라"] = None
    s2 = ar(p) * W * H; e = [math.exp(-(((x[0] - y[0]) * W) ** 2 + ((x[1] - y[1]) * H) ** 2) / (2 * s2 * (2 * s) ** 2)) for x, y, s in zip(A["P"][0]["kp"], B["P"][0]["kp"], SIG) if x[2] > .4 and y[2] > .4]
    o["포즈"] = 100 * sum(e) / len(e) if len(e) >= 5 else None
    return o
ORD = ["색감", "구도", "카메라", "포즈", "배경"]
def scores(): return {p[0]: score(p[0], p[1]) for p in map(PAIR, KEYS) if p}
SC = scores()
def bar(l, v, t, c="var(--orange)"): return f'<div class="r"><span>{E(l)}</span><div class="bar"><i style="width:{max(0,min(100,v)):.0f}%;background:{c}"></i></div><b>{E(t)}</b></div>'
def card(n, t, how, body, cls=""):
    return f'<section class="c {cls}"><h2><b>{n}</b>{E(t)}<span class="how {"calc" if how != "보고 적음" else ""}">{E(how)}</span></h2>{body}</section>'
def cam(c):
    y, p = c["yaw"], c["pit"]; a = math.radians(90 - y); cx, cy = 80 + 44 * math.cos(a), 80 + 44 * math.sin(a); nm = "정면" if y < 12 else "비스듬히" if y < 65 else "옆" if y < 115 else "뒤 비스듬히" if y < 170 else "바로 뒤"
    b = math.radians(p); X, Y = 267 - 66 * math.cos(b), 84 - 66 * math.sin(b); pn = "눈높이" if abs(p) < 8 else "올려다봄" if p < 0 else "내려다봄"
    return f'''<svg viewBox="0 0 320 158" role="img" aria-label="카메라 위치: {nm}, {pn}"><g font-size="11" fill="#5b6874"><text x="8" y="13">위에서 본 자리</text><text x="176" y="13">옆에서 본 높이</text></g><circle cx="80" cy="80" r="44" fill="none" stroke="#d5dbe2" stroke-dasharray="3 3"/><circle cx="80" cy="80" r="9" fill="#2458d6"/><path d="M75 92h10l-5 7z" fill="#2458d6"/><line x1="80" y1="80" x2="{cx:.1f}" y2="{cy:.1f}" stroke="#e8731a" stroke-width="2"/><rect x="{cx-8:.1f}" y="{cy-6:.1f}" width="16" height="12" rx="2" fill="#e8731a"/><text x="80" y="151" text-anchor="middle" font-size="12" font-weight="700" fill="#e8731a">{nm} {y}°</text>
<line x1="180" y1="134" x2="312" y2="134" stroke="#d5dbe2"/><rect x="262" y="58" width="10" height="76" rx="4" fill="#2458d6"/><circle cx="267" cy="50" r="8" fill="#2458d6"/><line x1="{X:.1f}" y1="{Y:.1f}" x2="262" y2="84" stroke="#e8731a" stroke-width="2"/><rect x="{X-9:.1f}" y="{min(Y,126)-6:.1f}" width="18" height="12" rx="2" fill="#e8731a"/><text x="246" y="151" text-anchor="middle" font-size="12" font-weight="700" fill="#e8731a">{pn} {abs(p)}°</text></svg>'''
def compo(k, c):
    w, h = dims(k); b = D[k]["P"][0]["box"]; q = D[k]["P"][0]["kp"][0]; g = "".join(f'<line x1="{w*i/3:.1f}" y1="0" x2="{w*i/3:.1f}" y2="{h}" stroke="#2458d6" stroke-dasharray="2 2" opacity=".6"/><line x1="0" y1="{h*i/3:.1f}" x2="{w}" y2="{h*i/3:.1f}" stroke="#2458d6" stroke-dasharray="2 2" opacity=".6"/>' for i in (1, 2))
    f = q[2] > .4; fx = ["왼쪽", "가운데", "오른쪽"][min(2, int(q[0] * 3))]; fy = ["위", "가운데", "아래"][min(2, int(q[1] * 3))]
    t = f'얼굴이 가로 <b>{fx}</b>, 세로 <b>{fy}</b> 3분의 1 구역에 있습니다. ' if f else "얼굴의 자리를 재지 못했습니다. "
    more = f'가장 크게 잡힌 사람' if len(D[k]["P"]) > 1 else "인물"
    return f'<div class="mid"><svg viewBox="0 0 {w} {h}" class="fig" role="img" aria-label="구도 격자"><rect width="{w}" height="{h}" fill="#fff" stroke="#8a96a3"/>{g}<rect x="{b[0]*w:.1f}" y="{b[1]*h:.1f}" width="{(b[2]-b[0])*w:.1f}" height="{(b[3]-b[1])*h:.1f}" fill="rgba(232,115,26,.10)" stroke="#e8731a" stroke-width="1.4"/>' + (f'<circle cx="{q[0]*w:.1f}" cy="{q[1]*h:.1f}" r="5" fill="none" stroke="#c42a6e" stroke-width="1.6"/>' if f else "") + f'</svg></div><p><small>구도 틀</small> <b>{E(c["comp"])}</b></p><p>{t}{more}이 화면 높이의 <b>{(b[3]-b[1])*100:.0f}%</b>, 너비의 <b>{(b[2]-b[0])*100:.0f}%</b>를 차지합니다.</p>'
LAB = [("Illustration", "형식"), ("Art style", "화풍"), ("Match the", "참고 그림"), ("Character", "인물과 옷"), ("Scene", "장면: 자세·구도·세부"), ("Keep the background", "배경"), ("Plain bright", "배경"), ("Paint a simple", "배경"), ("All human", "나이와 비율"), ("Rated for", "수위"), ("No school", "옷 막기"), ("Not resembling", "닮음·글자 막기"), ("Same image", "바꿀 한 가지"), ("A cool fight", "뭉뚱그린 문장")]
def prompt(k):
    o = ""
    for l in PR[k]["prompt"].split("\n"):
        t = next((b for a, b in LAB if l.startswith(a)), "그 밖"); o += f'<div class="pr {"key" if t in ("장면: 자세·구도·세부", "바꿀 한 가지", "고치는 문장", "뭉뚱그린 문장") else ""}"><b>{t}</b><code>{E(l)}</code></div>'
    return o
def detail(k, i):
    d, c, I = D[k], CARD[k], INFO[k]; w, h = dims(k); W, H = img_wh(k); who = I["who"]; ppl = [x for x in who if x in HUM]; tight = bool(ppl) and all(x[0] == "x" for x in ppl); back = BACK(k); mons = [x for x in who if x in MON]
    pv, nx = KEYS[i - 1] if i else None, KEYS[i + 1] if i + 1 < len(KEYS) else None
    mk = f'<nav class="pn">' + (f'<a href="{pv}.html">← 앞 그림</a>' if pv else "<span></span>") + f'<a href="../gallery.html#c{I["ch"]}">모아 보기</a><a href="{back}">본문으로</a>' + (f'<a href="{nx}.html">다음 그림 →</a>' if nx else "<span></span>") + "</nav>"
    s = head(f"{alt(k)} — 열 가지로 나눠 읽기 ({k})", f"{shots(k)}. 자세, 카메라, 구도, 배경, 머리, 옷, 신체 비율, 피부색, 감정, 화풍으로 나눠 읽고 프롬프트를 함께 봅니다.", OG(k), f"{OUT}{k}.html", PRE).replace("</head>", f'<link rel="stylesheet" href="{PRE}assets/detail.css">\n</head>')
    s += f'<header class="dh"><div class="wrap">{mk}<p class="k">{E(shots(k))}</p><h1>{E(alt(k))}</h1><div class="pills"><span>{k}</span><span>받은 크기 {d["W"]}×{d["H"]}</span><span>{"인물 " + str(len(ppl)) + "명" if ppl else "인물 지정 없음"}{" · 몬스터" if mons else ""}</span><span>관절점 {len(d["P"])}명{" · 직접 짚음" if k in HAND else ""}</span><span>GPT 이미지 API</span></div></div></header><main class="wrap">'
    s += f'<div class="top2 {"land" if W > H else ""}"><figure class="big"><div class="dov"><img src="{PRE}assets/img/{k}.webp" width="{W}" height="{H}" alt="{E(alt(k))}"><svg viewBox="0 0 {W} {H}" class="sk" aria-hidden="true">{skel(k, W, H, max(W, H) / 170)}</svg></div><figcaption><label><input type="checkbox" class="tg"> 뼈대 겹쳐 보기</label></figcaption></figure><div>'
    f4 = [("① 자세", c["pose"] + " · " + c["hand"]), ("② 구도", f'{c["shot"]} · {c["comp"]}'), ("③ 화풍과 느낌", f'{c["light"]} · {c["emo"]}'), ("④ 세부", f'눈길: {c["gaze"]}')]
    s += '<section class="c four"><h2>네 덩어리로 한눈에</h2>' + "".join(f"<p><b>{a}</b>{E(b)}</p>" for a, b in f4) + "</section>"
    pr = PAIR(k)
    if pr:
        ka, kb, la, lb = pr; o = SC[ka]; low = min((x for x in ORD if o[x] is not None), key=lambda x: o[x])
        s += f'<section class="c"><h2>{la}와 {lb} 견주기<span class="how calc">그림에서 계산</span></h2><div class="ab{" ld" if W > H else ""}"><a href="{ka}.html"><img src="{PRE}assets/img/{ka}.webp" alt="{la} 그림" loading="lazy"><b>{la}</b></a><a href="{kb}.html"><img src="{PRE}assets/img/{kb}.webp" alt="{lb} 그림" loading="lazy"><b>{lb}</b></a></div>' + "".join(bar(x, o[x], f"{o[x]:.0f}점", "var(--red)" if x == low and o[x] < 84 else "var(--teal)") if o[x] is not None else f'<div class="r"><span>{x}</span><small>관절점이 모자라 재지 못함</small></div>' for x in ORD) + (f'<p>가장 많이 달라진 항목은 <b>{low}</b>입니다. ' if o[low] < 84 else "<p>다섯 항목은 거의 그대로입니다. 눈길, 머리카락, 흐림 같은 작은 변화는 이 점수에 잘 잡히지 않습니다. ") + f'{E(RESULT.get(ka, ""))}</p><small>100점이면 똑같다는 뜻입니다. 재는 법은 <a href="../gallery.html#how">모아 보기</a>에 있습니다.</small></section>'
    s += "</div></div>" + '<div class="dg">'
    s += card(1, "자세", "관절점 + 보고 적음", f'<div class="mid"><svg viewBox="0 0 {w} {h}" class="fig" role="img" aria-label="막대 인형"><rect width="{w}" height="{h}" fill="#fff" stroke="#8a96a3"/>{skel(k, w, h)}</svg></div><p><small>자세</small> {E(c["pose"])}</p><p><small>손</small> {E(c["hand"])}</p><small>{"자동으로 잡히지 않아 직접 짚은 관절점입니다." if k in HAND else MODEL + "로 뽑은 관절점 17개입니다. 그림에서는 어림값입니다."}</small>')
    s += card(2, "카메라", "보고 적음", cam(c) + f'<p><small>담는 범위</small> <b>{E(c["shot"])}</b></p>')
    s += card(3, "구도", "그림에서 계산", compo(k, c))
    s += card(4, "주변 배경", "보고 적음", f'<p><small>배경·소품</small> {E(c["bg"])}</p><p><small>빛</small> {E(c["light"])}</p>')
    nm = lambda x: KO[x].replace("(대역)", ""); al = ppl + mons
    s += card(5, "머리 모양", "고정값" if ppl else "보고 적음", "<table>" + "".join(f"<tr><th>{nm(x)}</th><td>{E(HAIR[x] if x in HAIR else MON[x][0])}</td></tr>" for x in al) + "</table>" if ppl else "<p>적지 않아 AI가 정했습니다: 뒤로 높이 묶은 짙은 머리, 꽃 장식.</p>")
    of = lambda x: DRESS(k, x) if x in HAIR else MON[x][1]
    s += card(6, "옷과 분위기", "고정값" if ppl else "보고 적음", "<table>" + "".join(f"<tr><th>{nm(x)}</th><td>{E(of(x))}</td></tr>" for x in al) + "</table>" if ppl else "<p>적지 않아 AI가 정했습니다: 보라색 무늬의 어깨 드러난 무사 옷, 긴 양말.</p>")
    v = m(k); mx = max([x for x in (v["sh"], v["hp"], v["tr"], v["lg"]) if x] or [1]); r = "".join(bar(a, v[b] / mx * 100, f"{v[b]:.0f}px") for a, b in (("어깨너비", "sh"), ("엉덩이 너비", "hp"), ("어깨→엉덩이", "tr"), ("엉덩이→발목", "lg")) if v[b])
    t = ([f'어깨너비 ÷ 엉덩이 너비 = <b>{v["sh"]/v["hp"]:.2f}</b>'] if v["sh"] and v["hp"] and (c["yaw"] < 45 or c["yaw"] > 135) else []) + ([f'다리 ÷ 상체 = <b>{v["lg"]/v["tr"]:.2f}</b>'] if v["lg"] and v["tr"] else [])
    s += card(7, "신체 비율", "관절점에서 계산", (r or "<p>관절점이 모자라 재지 못했습니다.</p>") + (f'<p>{"<br>".join(t)}</p>' if t else "") + "<small>화면에 보이는 길이입니다. 몸을 돌리거나 카메라가 낮으면 실제 비율과 달라집니다." + (" 옆모습이라 너비의 비는 내지 않았습니다." if 45 <= c["yaw"] <= 135 else "") + (" 가장 크게 잡힌 사람만 쟀습니다." if len(d["P"]) > 1 else "") + "</small>")
    s += card(8, "피부색 비율", "그림에서 계산", "<p>타이즈 차림의 대역 모델이라 피부색이 없습니다.</p>" if tight else bar("색만으로 잰 값", d["skin"] * 2, f'{d["skin"]}%', "#a9b4c0") + bar("관절점 영역 안", d["skinB"] * 2, f'{d["skinB"]}%') + "<p>색만으로 재면 머리카락, 노을, 나무처럼 비슷한 색까지 잡힙니다. 얼굴·팔·몸통·다리 자리 안에서만 다시 잽니다.</p>")
    s += card(9, "감정", "보고 적음", f'<p><b>{E(c["emo"])}</b> · 세기 {c["lv"]}%</p>{bar("세기", c["lv"], str(c["lv"]) + "%")}<p><small>눈길</small> {E(c["gaze"])}</p><small>30% 이하 은은함 · 60% 이하 분명함 · 그 이상 강함</small>')
    st = STY[STYK(k)]
    s += card(10, "화풍", "계산 + 보고 적음", '<div class="sty"><div><h3>색 다섯 가지(넓은 순)</h3>' + "".join(f'<div class="pal"><i style="background:{a}"></i><code>{a}</code><span>{b}%</span></div>' for a, b in d["pal"]) + bar("채도", d["sat"], str(d["sat"])) + bar("밝기", d["val"], str(d["val"])) + bar("대비", d["con"], str(d["con"])) + f'<p class="muted">색 온도: {"따뜻한" if d["warm"] > 3 else "차가운" if d["warm"] < -3 else "가운데"} 쪽 (빨강 − 파랑 {d["warm"]:+.1f})</p></div><div><h3>화풍 카드</h3><table>' + "".join(f"<tr><th>{a}</th><td>{E(b)}</td></tr>" for a, b in zip(("선", "명암", "채색", "눈"), st)) + f'<tr><th>느낌</th><td>{E(c["light"])}, {E(c["emo"])}</td></tr></table></div></div>', "wide")
    refs = " · ".join(x.replace("out:", "앞에서 만든 ").replace("refs/", "").replace(".png", "") for x in PR[k]["refs"]) or "없음(새 대화)"
    s += f'</div><section class="c wide prb"><h2>실제로 쓴 프롬프트</h2><p class="muted">참고 그림: {E(refs)}</p>{prompt(k)}<div class="promptbox"><details><summary>한 덩어리로 보기</summary><pre>{E(PR[k]["prompt"])}</pre></details><button type="button" class="btn copy">프롬프트 복사</button></div></section>{mk}'
    s += f'<p class="hint">표시: <span class="how">보고 적음</span> AI(Claude)가 완성된 그림을 보고 적은 값 · <span class="how calc">계산</span> 관절점과 점의 색에서 계산한 값. 그림은 GPT 이미지 API로 만들었습니다. 각도와 세기는 어림값입니다.</p><p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a></p></main><script src="{PRE}assets/panels.js"></script><script>(function(){{var t=document.querySelector(".tg"),o=document.querySelector(".dov");t.addEventListener("change",function(){{o.classList.toggle("on",t.checked);}});}})();</script></body></html>\n'
    return s
def how():
    rows = [("색감", "색상 18묶음 × 진하기 8단계, 모두 144묶음의 넓이가 얼마나 겹치나", "색 히스토그램 교집합(Swain & Ballard, 1991)"), ("구도", "인물을 감싼 두 상자의 겹친 넓이 ÷ 합친 넓이", "IoU, COCO 평가 방식(Lin 외, 2014)"), ("카메라", "'어깨너비 ÷ 몸통 길이'의 차이(0.6이면 0점)와 어깨선 기울기의 차이(30°면 0점)의 평균", "자체 방식"), ("포즈", "같은 관절끼리 화면에서 얼마나 떨어졌나", "OKS, COCO 평가 방식(Lin 외, 2014)"), ("배경", "화면 가장자리 띠의 색이 얼마나 겹치나", "자체 방식")]
    return '</div></section><section id="how"><div class="wrap"><h2>재는 법 — A와 B가 얼마나 같은가</h2><p>A와 B는 한 가지만 바꾼 짝입니다. 그러니 <b>바꾼 항목만 점수가 낮고 나머지는 높아야</b> 잘 바꾼 것입니다. 다섯 항목을 0~100점으로 잽니다.</p><div class="tbl"><table><thead><tr><th>항목</th><th>무엇을 재나</th><th>근거</th></tr></thead><tbody>' + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + '</tbody></table></div><div class="box"><h4>숫자로 한 번 해 보기 — 구도</h4><p>두 상자의 넓이가 저마다 100이고 겹친 곳이 60이라면, 합친 넓이는 100 + 100 − 60 = 140입니다. 60 ÷ 140 = 0.43이니 43점입니다.</p></div><div class="limit"><b>주의할 점</b> — 관절점은 사진으로 배운 모델이 그림에서 어림한 값입니다. 포즈는 화면 속 자리로 재기 때문에, 자세가 같아도 사람이 옆으로 옮겨 가면 점수가 내려갑니다. 여러 명이면 가장 크게 잡힌 사람만 견줍니다. 흰 바탕은 아주 옅은 색도 다른 색으로 세어 색감 점수가 실제보다 낮게 나올 수 있고, 눈길이나 머리카락 방향 같은 작은 변화는 점수에 거의 나타나지 않습니다. 그래서 점수와 눈으로 본 결과를 함께 적었습니다.</div></div></section>'
FILT = '</tbody></table></div></div></section><script>document.querySelectorAll(".fil button").forEach(function(b){b.addEventListener("click",function(){var f=b.dataset.f;document.querySelectorAll(".gg a").forEach(function(a){a.hidden=!(!f||a.dataset.k===f||(f==="9"&&a.dataset.c==="9"));});document.querySelectorAll(".fil button").forEach(function(x){x.setAttribute("aria-pressed",x===b);});});});</script>'
def gallery(nav, foot):
    s = head("2부 그림 모아 보기 — 한 장을 열 가지로 나눠 읽기", "2부의 그림 91장을 자세, 카메라, 구도, 배경, 머리, 옷, 비율, 피부색, 감정, 화풍으로 나눠 읽은 상세 화면을 모았습니다.", "og_p2_index.jpg", "part2/gallery.html", "../").replace("</head>", '<link rel="stylesheet" href="../assets/detail.css">\n</head>')
    s += nav([("index.html", "2부 목차"), ("#list", "그림"), ("#how", "재는 법"), ("#score", "A·B 점수"), ("../gallery.html", "1부 모아 보기")])
    s += f'<header class="hero"><div class="wrap"><span class="kicker">2부 부록</span><h1>그림 모아 보기 — 한 장을 열 가지로 나눠 읽기</h1><p class="lead">그림 {len(KEYS)}장마다 상세 화면이 있습니다. 자세와 카메라부터 화풍까지 열 가지로 나눠 읽고, 실제로 쓴 프롬프트와 견줍니다.</p></div></header><section id="list"><div class="wrap"><div class="fil" role="group" aria-label="그림 종류">' + "".join(f'<button type="button" class="btn" data-f="{a}">{b}</button>' for a, b in (("", "모두"), ("A", "본문 A"), ("B", "비교 B"), ("용사물", "용사물"), ("9", "특집 촬영"))) + "</div>"
    for P in CHS:
        s += f'<h2 id="c{P["no"]}">{P["no"]}장 {E(P["short"])}</h2><div class="gg">' + "".join(f'<a href="img/{k}.html" data-k="{INFO[k]["kind"]}" data-c="{P["no"]}"><img src="../assets/img/{k}.webp" width="{img_wh(k)[0]}" height="{img_wh(k)[1]}" alt="{E(alt(k))}" loading="lazy"><b>{E(shots(k).split(" ", 1)[1])}</b><span>{E(CARD[k]["comp"])} · {E(CARD[k]["emo"])}</span></a>' for k in KEYS if INFO[k]["ch"] == P["no"]) + "</div>"
    s += how()
    cell = lambda v, lo: '<td class="na">—</td>' if v is None else f'<td{" class=lo" if lo else ""}>{v:.0f}</td>'
    s += '<section id="score"><div class="wrap"><h2>A·B 점수표</h2><p>빨간 숫자가 그 짝에서 가장 많이 달라진 항목입니다. 모두 84점(예시 기준)을 넘으면 표시하지 않았습니다.</p><div class="tbl"><table class="sc"><thead><tr><th>짝</th><th>바꾼 것</th>' + "".join(f"<th>{x}</th>" for x in ORD) + "</tr></thead><tbody>"
    for k, o in SC.items():
        lo = min((x for x in ORD if o[x] is not None), key=lambda x: o[x]); s += f'<tr><td><a href="img/{k}_b.html">{INFO[k]["ch"]}장 {INFO[k]["st"]["i"]}단계</a></td><td>{E(INFO[k]["st"]["B"][0].split("— ")[1])}</td>' + "".join(cell(o[x], x == lo and o[x] < 84) for x in ORD) + "</tr>"
    return s + FILT + foot()
CSS = """/* 그림 상세 화면 */
.dh{background:var(--orange-soft);border-bottom:2px solid var(--orange);padding:14px 0 18px}.dh h1{font-size:clamp(21px,3vw,32px);margin:4px 0 10px}.dh .k{margin:12px 0 0;color:var(--orange);font-weight:700;font-size:14px}
.pn{display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:space-between;font-size:14px;margin:0 0 4px}main>.pn{margin:22px 0}
.pills{display:flex;flex-wrap:wrap;gap:6px}.pills span{background:#fff;border:1px solid var(--rule);border-radius:99px;padding:2px 11px;font-size:13px}
.c{border:1px solid var(--rule);border-radius:12px;padding:14px 16px;background:#fff;min-width:0}.c h2{font-size:17px;margin:0 0 10px;display:flex;align-items:center;gap:7px}.c h2>b{color:var(--orange)}.c h3{font-size:14px;margin:0 0 8px}.c p{margin:0 0 8px;font-size:15px;line-height:1.7}.c small{color:var(--muted);font-size:13px}
.how{margin-left:auto;font-size:11.5px;font-weight:700;background:var(--blue-soft);color:var(--blue);border-radius:6px;padding:2px 7px;white-space:nowrap}.how.calc{background:#fff3c9;color:#7a5600}.hint .how{margin:0}
.top2{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:16px;margin:20px 0 16px;align-items:start}.top2.land{grid-template-columns:minmax(0,3fr) minmax(0,2fr)}.top2>div{display:grid;gap:14px}
.big{margin:0;border:1px solid var(--rule);border-radius:12px;overflow:hidden}.big img{display:block;width:100%;height:auto}.big figcaption{padding:8px 14px;font-size:14px}.dov{position:relative}.dov .sk{position:absolute;inset:0;width:100%;height:100%;display:none}.dov.on .sk{display:block}.dov.on img{opacity:.55}
.four p{display:grid;grid-template-columns:104px 1fr;gap:8px;border-bottom:1px dashed var(--rule);padding-bottom:8px}.four p:last-child{border:0;padding:0;margin:0}.four b{color:var(--teal);font-size:14px}
.dg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.dg .wide{grid-column:1/-1}.c svg{display:block;width:100%}.mid{display:flex;justify-content:center;margin-bottom:10px}.mid .fig{width:auto;height:190px;max-width:100%}
.c table{width:100%;border-collapse:collapse;font-size:14.5px}.c th{text-align:left;color:var(--muted);font-weight:500;white-space:nowrap;padding:5px 10px 5px 0;vertical-align:top;background:none;border:0;border-bottom:1px dashed var(--rule)}.c td{border:0;border-bottom:1px dashed var(--rule);padding:5px 0}
.r{display:grid;grid-template-columns:94px 1fr 58px;gap:8px;align-items:center;font-size:13.5px;margin:4px 0}.r b{font-weight:500;font-variant-numeric:tabular-nums}.r small{grid-column:2/-1}.r .bar{height:8px;border-radius:4px;background:var(--panel2);overflow:hidden}.r .bar i{display:block;height:100%}
.sty{display:grid;grid-template-columns:1fr 1fr;gap:22px}.pal{display:flex;gap:10px;align-items:center;font-size:13.5px;margin:4px 0}.pal i{width:38px;height:18px;border-radius:4px;border:1px solid var(--rule)}
.ab{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:10px}.ab a{position:relative;display:block}.ab img{width:100%;height:190px;object-fit:cover;object-position:top;border-radius:8px;border:1px solid var(--rule);display:block}.ab.ld img{height:auto}.ab b{position:absolute;left:6px;top:6px;background:var(--navy);color:#fff;border-radius:6px;padding:0 9px;font-size:14px}
.prb{margin-top:16px;border:2px solid var(--orange)}.pr{display:grid;grid-template-columns:150px minmax(0,1fr);gap:12px;border-top:1px solid var(--rule);padding:8px 0}.pr b{font-size:13px;color:var(--muted)}.pr code{font-size:13.5px;line-height:1.6;white-space:pre-wrap;overflow-wrap:anywhere}.pr.key{background:var(--orange-soft);margin:0 -10px;padding:8px 10px;border-radius:8px}.pr.key b{color:var(--orange)}
.fil{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:8px}.fil [aria-pressed=true]{background:var(--navy);color:#fff}.gg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin:0 0 30px}.gg a{border:1px solid var(--rule);border-radius:10px;overflow:hidden;text-decoration:none;color:inherit;display:block}.gg a[hidden]{display:none}.gg img{width:100%;height:190px;object-fit:cover;object-position:top;display:block}.gg b,.gg span{display:block;padding:0 9px;font-size:13px}.gg b{padding-top:6px;color:var(--navy)}.gg span{padding-bottom:8px;color:var(--muted)}
.sc td:nth-child(n+3){text-align:right;font-variant-numeric:tabular-nums}.sc .lo{color:var(--red);font-weight:700}.sc .na{color:var(--muted)}.dlink{white-space:nowrap}
@media(max-width:860px){.dg{grid-template-columns:1fr}.top2,.top2.land{grid-template-columns:1fr}.sty{grid-template-columns:1fr}.pr{grid-template-columns:1fr;gap:2px}}
"""
def run(write, nav, foot):
    os.makedirs(os.path.join(ROOT, "part2", "img"), exist_ok=True); open(os.path.join(ROOT, "assets", "detail.css"), "w").write(CSS)
    for i, k in enumerate(KEYS): write(f"part2/img/{k}.html", detail(k, i))
    write("part2/gallery.html", gallery(nav, foot)); print("details", len(KEYS), "+ gallery")
