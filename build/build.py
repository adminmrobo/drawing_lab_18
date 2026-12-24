# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 18 · 포즈·격투 편 — 페이지 빌드.
python3 build/build.py 로 part1.html(1부 목차), 01~12 페이지, practice/index.html 을 다시 만든다.
그림 파일(assets/img/{키}.webp)이 있으면 넣고, 없으면 '그림 준비 중' 자리만 둔다."""
import json, os, html, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from make_requests import PARTS, PROMPTS
from img_notes import ALT, RESULT
from meta18 import CH, COLOR, ABBR, K as _K, EDGES as KG_EDGES, REFS, FLOW

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "v1.0"
DATE = "2026-12-23"
SITE = "https://adminmrobo.github.io/drawing_lab_18/"
BODY_SITE = "https://adminmrobo.github.io/drawing_lab_14/"
CLOTH_SITE = "https://adminmrobo.github.io/structure_first_drawing_lab_01/"
CONTI_SITE = "https://adminmrobo.github.io/drawing_lab_05/"
FACE_SITE = "https://adminmrobo.github.io/drawing_lab_17/"
REPO = "https://github.com/adminmrobo/drawing_lab_18"
AUTHOR_URL = "https://adminmrobo.github.io/who_am_i/who_am_i.html"
CHARREPO = "https://github.com/adminmrobo/fruitfly-lab-expressions"
SERIES = "구조 먼저 그리기 연구실 18 · 포즈·격투 편"
E = html.escape
PG = {P["no"]: P["file"] for P in PARTS}; PG[13] = "practice/index.html"
KG = [(i, t, ko, en, PG[n], "#s%d" % st if isinstance(st, int) else "#" + st, d) for i, t, ko, en, n, st, d in _K]
FOOT_LINKS = [("index.html", "첫 화면"), ("part1.html", "1부 목차"), ("ko_en.html", "한글 프롬프트"), ("summary.html", "요약표와 수업 안내")] + [(P["file"], f"{P['no']}장") for P in PARTS] + [("practice/index.html", "13장 실전 연습장"), ("part2/index.html", "2부 구도와 프롬프트"), ("gallery.html", "그림 모아 보기")]

def footer(pre=""):
    links = " · ".join(f'<a href="{pre}{h}">{E(t)}</a>' for h, t in FOOT_LINKS) + f' · <a href="{REPO}">저장소</a>'
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS))
    return f"""<footer><div class="wrap">
<h3>출처·참고</h3>
<div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3>
<p>기울기 구간(8~22°), 옆구리 길이(30cm), S자 폭의 구간(0.12~0.26), 눈높이 구간, 다리만 드는 각(45°), 주먹 확대 구간(1.8~2.8배), 앞뒤 비율, 빈 곳 50%, 짐까지의 거리(25cm), 역삼각형 채움 식, 감정 점수, 인물 크기 구간, 앞쪽 공간 55%, 효과의 양, 밝기, 대련 점수는 모두 원리를 보이기 위한 예시값입니다. 무게중심은 몸 부위의 무게 비율(Winter 2009)을 바탕으로 인형의 자세에서 직접 계산합니다. 실제 사람·작품·도구마다 다릅니다.</p>
<p>등장인물은 모두 성인입니다(하루·시아·모아는 20대, 작화선생은 30대 후반, 박사는 성인 남성). 이 편의 격투는 보호 장갑과 매트를 갖춘 친선 스포츠로, 다치거나 피가 나는 장면은 그리지 않습니다. 실제 무술을 가르치는 글이 아니니 따라 하지 마세요. 그림의 수위는 이 프로젝트의 공통 수위 기준을 따르고, 다른 작품의 캐릭터를 닮은 그림은 만들지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>
<p>{links}</p>
</div></footer>
<script src="{pre}assets/panels.js"></script>
</body></html>
"""

def face(k, e="e13", pre="", cls=""):
    n = CH[k][0]
    return f'<img src="{pre}assets/chars/{k}_{e}.webp" alt="{E(n)}" width="96" height="96" loading="lazy"{(" class=%s" % cls) if cls else ""}>'

def has_img(key):
    return os.path.exists(os.path.join(ROOT, "assets", "img", key + ".webp"))

def img_wh(key):
    from PIL import Image
    return Image.open(os.path.join(ROOT, "assets", "img", key + ".webp")).size
def img_h(key):
    return img_wh(key)[1]

def art(key, alt, ar="16/9", cap=None, pre="", cls=""):
    if key in ALT:
        if cap == alt:
            cap = ALT[key]
        alt = ALT[key]
    cap_html = f"<figcaption>{E(cap)}</figcaption>" if cap else ""
    if re.match(r"(b\d+_\d|match_\d|boss_\d|f\d_)", key) and has_img(key):  # 1부 그림 상세 화면(details1.py)
        cap_html = f'<figcaption>{E(cap) if cap else ""} <a class="dlink" href="{pre}img/{key}.html">구조 분해 보기 →</a></figcaption>'
    if has_img(key):
        return f'<figure class="art {cls}" data-img="{key}"><img src="{pre}assets/img/{key}.webp" alt="{E(alt)}" width="{img_wh(key)[0]}" height="{img_wh(key)[1]}" loading="lazy" decoding="async">{cap_html}</figure>'
    return (f'<figure class="art {cls}" data-img="{key}"><div class="ph-art" style="--ar:{ar}" role="img" aria-label="{E(alt)}">'
            f'<b>그림 준비 중 · {key}</b><span>{E(alt)}</span></div>{cap_html}</figure>')

def head(title, desc, og, path, pre=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}assets/og/{og}"><meta property="og:url" content="{SITE}{path}"><meta name="twitter:card" content="summary_large_image">
<meta name="author" content="안상선"><meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/lab.css">
</head>
<body data-root="{pre}">
<div id="prog"></div>
"""

def nav(links, pre=""):
    a = "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links)
    return f'<nav class="top"><div class="row"><a class="logo" href="{pre}index.html">구조 먼저 그리기 <i>· 포즈·격투 편</i></a><div class="links">{a}</div></div></nav>\n'

def cover(key, cap, cast, pre=""):
    if has_img(key):
        return f'<div class="cover"><div class="frame" data-img="{key}"><img class="art" src="{pre}assets/img/{key}.webp" alt="{E(cap)}" width="1600" height="{img_h(key)}" fetchpriority="high" decoding="async"></div></div>\n'
    # 그림이 오기 전 픽셀 대체 표지: 네모 격자 + 경기장 + 픽셀 캐릭터
    cells = []
    for x in range(0, 1600, 40):
        for y in range(0, 900, 40):
            if (x // 40 + y // 40) % 2 == 0:
                cells.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#f3f6fa"/>')
    px = ['<rect x="80" y="600" width="1440" height="220" fill="#cfe0f5"/><rect x="80" y="600" width="1440" height="20" fill="#8fb0dd"/>']
    for x in range(100, 1500, 80):
        px.append(f'<rect x="{x}" y="{100 + (x // 80 % 2) * 20}" width="60" height="50" fill="{["#f4a9c4", "#dcd0f5", "#e6c9a0", "#a8d8c9"][x // 80 % 4]}"/>')
    imgs = "".join(face(k, e, pre) for k, e in cast)
    return f"""<div class="cover"><div class="frame" data-img="{key}"><svg class="grid" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" shape-rendering="crispEdges">{''.join(cells)}{''.join(px)}</svg>
<span class="cap">{E(cap)}</span><span class="badge">표지 그림 준비 중 · {key}</span><div class="cast" style="image-rendering:pixelated">{imgs}</div></div></div>
"""

def three(a, b, c, abbr):
    dl = "".join(f"<dt>{E(x)}</dt><dd>{E(y)}</dd>" for x, y in abbr)
    return f"""<div class="three"><h2>처음 오신 분께 — 세 줄 요약</h2><ul>
<li><b>무엇을</b>: {E(a)}</li><li><b>왜 알아야 하나</b>: {E(b)}</li><li><b>어디에 쓰나</b>: {E(c)}</li></ul>
<p>그림 실력·코드·수식을 몰라도 됩니다. 실험을 눌러 보며 따라오세요.</p>
<details class="abbr"><summary>낱말·약어 풀이 (펼치기)</summary><dl>{dl}</dl></details></div>\n"""

def talk(lines, pre=""):
    out = []
    for k, e, t in lines:
        side = " r" if k in ("moa", "sia", "haru", "teacher") else ""
        out.append(f'<div class="line{side}">{face(k, e, pre)}<div class="bub"><b style="color:var(--c-{COLOR[k]})">{E(CH[k][0])}</b>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def quiz(q, opts, ans, ok, no):
    b = "".join(f'<button type="button">{E(o)}</button>' for o in opts)
    return f'<div class="quiz" data-ans="{ans}"><div class="qq">확인 퀴즈 — {E(q)}</div><div class="opts">{b}</div><div class="fb" aria-live="polite"></div><span class="qok" hidden>{E(ok)}</span><span class="qno" hidden>{E(no)}</span></div>'

def panel(no, i, p):
    dp = f'data-panel="gen" data-spec="{E(json.dumps(p["spec"], ensure_ascii=False))}"' if p.get("spec") else f'data-panel="{p["key"]}"'
    note = '<p class="hint xnote">실험에는 타이즈를 입은 대역 모델 X1·X2·X3가 섭니다. 옷에 가려지지 않아 몸이 어떻게 이어지는지 잘 보입니다.</p>' if str(i) == "1" else ""
    return (note + f'<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(p["note"])}</small></div>'
            f'<div id="pp-{p["key"]}" {dp}></div><div class="ctrl">{p["ctrl"]}</div><div class="readout" aria-live="polite"></div></div>')

def mathbox(m):
    tries = "".join(f"<div>{E(t)}</div>" for t in m["tries"])
    pcs = "".join(f"<tr><td class='m'>{E(a)}</td><td>{E(b)}</td></tr>" for a, b in m["pieces"])
    return f"""<div class="box mathbox"><h4>수식이 어려운 조수가 대신 묻습니다</h4>
<div class="q">{face('haru','e04')}<div><b>조수</b> {E(m['ask'])}</div></div>
<div class="easy"><b>말로 하면</b> — {E(m['words'])}</div>
<div class="try"><b>숫자로 한 번 해 보기</b>{tries}</div>
<p><b>학교 수학으로 보면</b> — {E(m['school'])}</p>
<div class="fx">{E(m['formula'])}</div>
<table><thead><tr><th>식 조각</th><th>뜻</th></tr></thead><tbody>{pcs}</tbody></table>
<div class="q">{face('haru','e16')}<div><b>조수</b> {E(m['comment'])}</div></div></div>"""

from poses import POSES, BY_STEP, RATIO, prompt as pose_prompt
PINFO = json.load(open(os.path.join(ROOT, "assets", "pose", "poses.json")))["poses"] if os.path.exists(os.path.join(ROOT, "assets", "pose", "poses.json")) else {}
def pose_num(k):
    i = PINFO[k]["info"]; d = lambda a: "옆모습이라 재지 않음" if a is None else "수평" if a == 0 else f"{'오른쪽' if a > 0 else '왼쪽'}이 {abs(a)}° 높음"
    c = "공중" if i["air"] else "디딘 곳 안" if i["ins"] else "디딘 곳 밖"
    return f"화면에서 어깨선 {d(i['sh'])} · 골반선 {d(i['hp'])} · 중심선 {c}"
def pose_family(k):
    from cast import CAST, WHO
    c = next((c for c in CAST if c["pose"] == k), None)
    if not c: return ""
    f = lambda w, n: f'<figure><div class="ov"><img class="ph" src="assets/cast/{c["id"]}_{w}.webp" alt="{n} — {E(POSES[k][0])}, {E(c["shot"])}, 뼈대를 겹친 그림" width="800" height="1200" loading="lazy"><img class="sk" src="assets/cast/{c["id"]}.svg" alt="" width="1024" height="1536" loading="lazy"></div><figcaption>{n}</figcaption></figure>'
    return f'<div class="pr4">{"".join(f(w, n) for w, n in WHO)}</div><p class="muted">식구들의 카메라: {E(c["shot"])} · <a href="cast.html#{c["id"]}">뼈대를 껐다 켜며 보기 →</a></p>'
def pose_box(step_key):
    ks = BY_STEP.get(step_key)
    if not ks: return ""
    rows = "".join(f'''<div class="poserow"><h5>{E(POSES[k][0])}</h5><div class="pr4 p34">{"".join(f'<figure><div class="ov"><img class="ph" src="assets/pose/{k}_{w}.webp" alt="타이즈를 입은 {n} — {E(POSES[k][0])}" width="600" height="800" loading="lazy"></div><figcaption>{n}</figcaption></figure>' for w, n in (("x1", "X1"), ("x2", "X2"), ("x3", "X3")))}<figure><div class="ov"><img class="ph" src="assets/pose/{k}_x1.webp" alt="{E(POSES[k][0])} — X1의 몸에 관절점 17개를 이은 뼈대를 겹친 그림" width="600" height="800" loading="lazy"><img class="sk" src="assets/pose/{k}.svg" alt="" width="600" height="800" loading="lazy"></div><figcaption>X1 + 뼈대</figcaption></figure></div>{pose_family(k)}<div><ul>{"".join(f"<li>{E(x)}</li>" for x in POSES[k][4])}</ul><p class="muted">{E(pose_num(k))}</p><p><a href="poses.html#{k}">돌려 보고 내려받기 →</a></p></div></div>''' for k in ks)
    return f'<div class="posebox"><h4>포즈 구조도</h4>{rows}</div>'

def step(P, i, s):
    no = P["no"]
    labels = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = "".join(f"<li><b>{labels[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"]))
    whybox = f'<div class="box why"><h4>왜 이렇게 하나</h4><ol>{why}</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    calm = talk([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")])
    duo = f'<div class="duo">{whybox}{mathbox(s["math"])}</div>{calm}' if s.get("math") else f'<div style="margin:16px 0">{whybox}</div>'
    solve = "".join(f"<p>{E(x)}</p>" for x in s["solve"])
    img = art(s["img"][0], s["img"][1], s["img"][2], s["img"][1], cls="tall" if s["img"][2] == "2/3" else "") if s.get("img") else ""
    q = s["quiz"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap">
<div class="roomno">{no}장 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{talk(s['talk'])}
{panel(no, i, s['panel'])}
<div class="solve"><h4>풀이</h4>{solve}</div>
{img}
{pose_box(s['key'])}
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(q[0], q[1], q[2], q[3], q[4])}
</div></section>
"""

def judge(J, no=0, match=None):
    rows = ""
    for idx, item in enumerate(J["items"]):
        a, b = J["a"][1][idx], J["b"][1][idx]
        rows += f'<span>{E(item)}</span><span class="bar" title="{J["a"][0]} {a}"><i style="width:{a*10:.0f}%"></i></span><span class="bar" title="{J["b"][0]} {b}"><i style="width:{b*10:.0f}%;background:var(--teal)"></i></span>'
    sa, sb = sum(J["a"][1]), sum(J["b"][1])
    tbl = "".join(f"<tr><td>{E(it)}</td><td>{J['a'][1][k]}</td><td>{J['b'][1][k]}</td></tr>" for k, it in enumerate(J["items"]))
    pic = art(f"match_{no:02d}", match[0], "16/9", match[0]) if match else ""
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">{"오늘의 대련" if match else "NPC 채점"}</div><h2>{E(J['title'])}</h2>
{talk(J['setup'])}{pic}
<div class="judge"><h4>마을 주민 X1·X2·X3 채점</h4>
<div class="score"><span></span><b>{E(J['a'][0])}</b><b>{E(J['b'][0])}</b>{rows}</div>
<div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(J['a'][0])}</th><th>{E(J['b'][0])}</th></tr></thead><tbody>{tbl}<tr><th>합계</th><th>{sa}</th><th>{sb}</th></tr></tbody></table></div>
{talk(J['comments'])}</div>
{talk(J['result'])}
<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p>
</div></section>
"""

def boss(no):
    if no not in BOSS: return ""
    b = BOSS[no]; r = E(json.dumps(b["rounds"], ensure_ascii=False))
    mon = f'<img src="assets/img/mon_{"boss" if len(b["who"]) > 1 else b["who"][0]}.webp" alt="{E(b["name"])}" width="480" height="480" loading="lazy">'
    return f"""<section class="room" id="boss"><div class="wrap"><div class="roomno">몬스터 전투</div><h2>{E(b['title'])}</h2>
<p class="muted">공격 그림을 보고, 배운 원리 하나를 골라 받아치세요. 틀려도 끝나지 않습니다.</p>
{talk(b['intro'])}{art(f"boss_{no:02d}", b['img'][0], "16/9", b['img'][0])}
<div class="boss" data-rounds="{r}"><div class="bhead"><div class="mon">{mon}</div><div class="bstat"><b>{E(b['name'])}</b> <small class="muted">{E(b['hp'])}</small><div class="hpv"><i style="width:100%"></i></div><small class="hpt"></small><div class="hearts" role="img"></div></div></div>
<div class="pair"><div class="bfig"></div><div><p class="atk" aria-live="polite"></p><div class="opts"></div><div class="blog" aria-live="polite"></div><button type="button" class="btn bnext" hidden></button></div></div>
<div class="bwin" hidden>{talk(b['win'])}</div></div>
</div></section>
"""

def summary(P):
    rows = "".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])
    return f"""<section id="sum"><div class="wrap"><h2>{P['no']}장 정리</h2>
<div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
"""

def outro(P):
    return f"""<section id="outro"><div class="wrap"><h2>다음으로</h2>{talk(P['outro'])}
<div class="next"><a href="{P['prev'][0]}">{E(P['prev'][1])}</a><a href="{P['next'][0]}">{E(P['next'][1])}</a></div></div></section>
"""

def failcard(f):
    note = f'<p class="hint">{E(f["note"])}</p>' if f.get("note") else ""
    fixed = f'<div class="pair" style="margin-top:10px"><div>{art(f["key"], f["alt"], f["ar"], "실패 그림")}</div><div>{art(f["fix_key"], f["fix_alt"], f["ar"], "고친 그림 — 고치는 조각을 넣어 다시 만든 결과")}</div></div>'
    return f"""<div class="failcard" id="{f['key'].split('_')[0]}"><h3>{E(f['title'])}</h3>
<p><span class="chip">요청</span>{E(f['asked'])}</p>
{fixed}
<p><span class="chip">증상</span>{E(f['symptom'])}</p>
{quiz(f['q'], f['opts'], f['ans'], f['ok'], f['no'])}
<p><span class="chip">연결된 원리</span><a href="{f['link'][0]}">{E(f['link'][1])}</a></p>
<div class="promptbox"><b>고치는 프롬프트 조각</b><pre>{E(f['fix'])}</pre><button type="button" class="btn copy">복사하기</button></div>{note}</div>"""

# ---------------- 지식 색인
def kg_block(page, pages):
    nodes = [dict(id="lab:" + i, type=t, label=dict(ko=ko, en=en), page=p, anchor=a, definition=dict(ko=d), source="lab:work/structure_first_drawing_18")
             for i, t, ko, en, p, a, d in KG if p in pages]
    ids = {n["id"] for n in nodes}
    edges = [dict(s="lab:" + s, p=p, o="lab:" + o) for s, p, o in KG_EDGES if "lab:" + s in ids and "lab:" + o in ids]
    raw = dict(version="1.3", page=page, series=SERIES, nodes=nodes, edges=edges)
    ld = {"@context": {"@vocab": "urn:lab:", "skos": "http://www.w3.org/2004/02/skos/core#", "schema": "https://schema.org/"},
          "@graph": [{"@id": "urn:" + n["id"], "@type": n["type"], "skos:prefLabel": [{"@value": n["label"]["ko"], "@language": "ko"}, {"@value": n["label"]["en"], "@language": "en"}],
                      "skos:definition": n["definition"]["ko"], "schema:url": SITE + n["page"] + n["anchor"]} for n in nodes]}
    meta = dict(title=page, series=SERIES, creator=[dict(name="안상선", role="author", affiliation="(주)M-Robo")], date=DATE, version=VER, license="캐릭터·그림 무단 사용 금지")
    J = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    return f"""<section id="kg"><div class="wrap"><h2>지식 색인 — 이 페이지의 낱말 찾기</h2>
<p class="muted">이 페이지에 나온 개념·방법·비유·쓰임을 모았습니다. 검색하고, "설명 보러 가기"로 본문에 돌아갑니다.</p><div id="kg-mount"></div></div></section>
<section id="export"><div class="wrap"><h2>온톨로지·서지 꾸러미 내려받기</h2>
<p class="muted">지식 색인을 출처와 함께 파일로 내려받습니다. 서지 관리는 BibTeX·RIS, 온톨로지 편집은 Turtle, 그래프 도구는 CSV, 여러 페이지 합치기는 kg.json입니다.</p><div id="export-mount"></div></div></section>
<script type="application/json" id="kg-raw">{J(raw)}</script>
<script type="application/ld+json" id="kg-ld">{J(ld)}</script>
<script type="application/json" id="refs-csl">{J(REFS)}</script>
<script type="application/json" id="page-meta">{J(meta)}</script>
"""

REFS_DL = ["haru_anime_base.png", "sia_anime_base.png", "moa_anime_base.png", "teacher_sheet.png", "doctor_full.png", "fruitfly_sprites_6.png", "jupanbot_ref_genspark_v0.png", "pixel_style_ref_prev_cover.png"]
from boss import BOSS
KNAME = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생", "doctor": "박사"}
def resbox(t):
    return f'<p style="background:#fff7ec;border-left:4px solid var(--orange);padding:8px 12px;border-radius:6px">{E(t)}</p>' if t else ""
GUIDE = """<details class="code howto"><summary>영어 프롬프트가 낯설다면 — 줄마다 무엇을 적었나</summary><div class="tbl"><table><thead><tr><th>줄의 첫머리</th><th>우리말로 하면</th><th>내 그림에 쓸 때</th></tr></thead><tbody>
<tr><td>Illustration, …</td><td>그림의 모양. wide는 가로, vertical은 세로</td><td>원하는 비율로 바꿉니다</td></tr>
<tr><td>Art style: …</td><td>화풍. 선, 색 칠하는 방법, 몸의 비율</td><td>좋아하는 화풍의 특징을 적습니다</td></tr>
<tr><td>Match the attached …</td><td>붙인 참고 그림과 얼굴·머리·옷을 똑같이</td><td>그대로 둡니다</td></tr>
<tr><td>Character: …</td><td>누구인가. 머리 모양, 눈 색, 옷</td><td>내 캐릭터의 고정값으로 바꿉니다</td></tr>
<tr><td><b>Scene: …</b></td><td><b>이 장에서 배운 자세나 구도가 들어 있는 줄</b></td><td><b>A와 B를 견줄 때 여기를 먼저 봅니다</b></td></tr>
<tr><td>… background</td><td>배경</td><td>장면에 맞게 바꿉니다</td></tr>
<tr><td>All … are adults …</td><td>어른의 얼굴과 몸 비율, 그림의 수위</td><td>나이만 내 캐릭터에 맞춥니다</td></tr>
<tr><td>Not resembling …</td><td>실제 인물이나 유명 캐릭터와 닮지 않게, 글자 없이</td><td>그대로 둡니다</td></tr></tbody></table></div><p class="hint">B는 'Change only:' 뒤에 적힌 한 가지만 바꾸라는 뜻입니다. 상자마다 '한글 프롬프트 보기'를 두었습니다. 이 페이지의 그림은 영어 문장으로 만들었습니다. 한글로도 45장을 모두 만들어 견주어 보았고, 배우는 원리가 대부분 똑같이 나왔습니다(<a href="KOEN">결과 보기</a>).</p></details>"""
def make_section(P):
    import ko_prompts as KP
    ts = [s for s in P["steps"] if s["B"]]
    if not ts:
        return ""
    refs = " · ".join(f'<a href="assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in REFS_DL) + "".join(f' · <a href="assets/img/ref_{k}_fight.webp" download>{n} 대회 의상</a>' for k, n in KNAME.items())
    out = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">{P['no']}장 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p>이 장에서 배운 원리를 그림 생성 AI로 확인합니다. <b>A</b>는 위 단계의 그림을 만드는 프롬프트 그대로이고, <b>B</b>는 원리 하나만 빼거나 바꾼 비교용입니다.</p>
<ol style="margin:6px 0 0;padding-left:20px"><li>새 대화에 참고 그림을 올리고 A를 넣습니다. 대회 의상은 문장에 적혀 있습니다.</li><li>A 그림을 첨부해 B를 만듭니다. 차이가 약하면 새 대화에서 B의 바뀐 문장을 장면 줄에 넣어 처음부터 만듭니다.</li><li>두 그림을 나란히 놓고 확인할 것을 봅니다. 결과는 매번 다릅니다.</li></ol>
<p class="hint" style="margin-top:8px">참고 그림 내려받기: {refs}</p></div>""" + GUIDE.replace("KOEN", "ko_en.html")
    for i, s in enumerate(ts, 1):
        bt, balt, ben, chk = s["B"]; A = PROMPTS[s["key"]]; ar = A["ar"]; bk = s["key"] + "_b"
        att = " · ".join(KNAME[w] + " 기준 그림" for w in s["A"][1] if w in KNAME)
        ck = "".join(f"<li>{E(c)}</li>" for c in chk)
        out += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(s['title'])}</h3><p>연결된 원리: <a href="#{s['id']}">{s['id'][1:]}단계로 가기</a></p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 만드는 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A['prompt'])}</pre><button type="button" class="btn copy">복사하기</button>{KP.box(s['key'], 'a')}</div><div>{art(s['key'], A['alt'], ar, "A 결과")}</div></div>
<div class="pair"><div class="promptbox"><b>{E(bt)}</b><p class="hint">첨부: A 결과 그림 + {E(att)}</p><pre>{E("Same image as the attached first picture. Change only: " + ben + ". Keep the same character, outfit and framing.")}</pre><button type="button" class="btn copy">복사하기</button>{KP.box(s['key'], 'b')}</div><div>{art(bk, balt, ar, "B 결과")}</div></div>
<h4>결과에서 확인할 것</h4><ol>{ck}</ol>{resbox(RESULT.get(s['key']) or "실제 결과: 아직 그림을 받지 않았습니다. A와 B가 들어오면 무엇이 달라졌는지, 또는 달라지지 않았는지 그대로 적습니다.")}</div>"""
    return out + "</div></section>"

R6 = lambda name, lab, mn, mx, st, v: f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def flow_strip(cur=None, pre=""):
    files = {P["no"]: P["file"] for P in PARTS}
    files[13] = "practice/index.html"
    cells = []
    for n, t, _, _ in FLOW:
        mark = ' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else ""
        cells.append(f'<a href="{pre}{files[n]}"{mark}><b>{n}장</b>{E(t)}</a>')
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin-top:16px">' + "".join(cells) + "</div>"


def build_part(P):
    t = f"{SERIES} {P['no']}장 — {P['title']}"
    s = head(t, P["desc"], P["og"], P["file"])
    navl = [(f"#{x['id']}", f"{k+1}단계") for k, x in enumerate(P["steps"])]
    if P.get("fails"): navl += [("#fails", "실패 8종")]
    if any(x["B"] for x in P["steps"]): navl += [("#make", "직접 만들기")]
    navl += [("#judge", "대련" if P["match"] else "평가"), *([("#boss", "몬스터")] if P["no"] in BOSS else []), ("#sum", "정리"), (P["next"][0], "다음 →")]
    s += nav(navl)
    s += cover(P["cover_key"], P["cover_cap"], P["cover_cast"])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">{E(P['kicker'])}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three(*P['three'], ABBR)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{talk(P['intro'])}{flow_strip(P['no'])}</div></section>
"""
    for k, st in enumerate(P["steps"]):
        s += step(P, k + 1, st)
    if P.get("fails"):
        s += f'<section class="room" id="fails"><div class="wrap"><div class="roomno">{P["no"]}장 · 실패 카드</div><h2>포즈 실패 8종 진단</h2><p class="muted">요청한 포즈와 실패한 그림을 나란히 보고, 처음 걸리는 점검 줄을 고른 뒤 연결된 원리와 고치는 문장 조각을 확인합니다. 오른쪽은 고치는 조각을 넣어 다시 만든 그림입니다.</p>'
        s += "".join(failcard(f) for f in P["fails"])
        d = P["drift"]
        s += f'<div class="failcard" id="drift"><h3>{E(d["title"])}</h3>' + "".join(f"<p>{E(x)}</p>" for x in d["body"]) + '<p><span class="chip">연결된 원리</span><a href="11_magic.html#s1">11장 1단계 유형</a></p></div></div></section>'
    s += make_section(P)
    s += judge(P["judge"], P["no"], P["match"]) + boss(P["no"]) + summary(P) + outro(P)
    s += kg_block(P["file"].replace(".html", ""), [P["file"]])
    s += footer()
    open(os.path.join(ROOT, P["file"]), "w").write(s)


for _i, _P in enumerate(PARTS):
    _P["prev"] = ("part1.html", "← 1부 목차") if _i == 0 else (PARTS[_i - 1]["file"], f"← {PARTS[_i - 1]['no']}장 {PARTS[_i - 1]['short']}")
    _P["next"] = ("practice/index.html", "13장 실전 연습장 →") if _i == len(PARTS) - 1 else (PARTS[_i + 1]["file"], f"{PARTS[_i + 1]['no']}장 {PARTS[_i + 1]['short']} →")

BRACKET = [("개막 대련", "하루 27 : 19 모아", "하루 4강", 1), ("1회전 1경기", "시아 26 : 23 모아", "시아 4강", 2), ("1회전 2경기", "작화선생 27 : 24 박사", "작화선생 4강", 3), ("패자부활전", "모아 27 : 23 박사", "모아 4강", 4), ("그림자 대결(번외)", "작화선생 28 : 25 하루", "기록만", 5), ("준결승 1경기", "하루 28 : 27 작화선생", "하루 결승", 6), ("준결승 2경기", "시아 28 : 26 모아", "시아 결승", 7), ("3·4위전", "모아 28 : 27 작화선생", "모아 3위", 8), ("결승 1라운드", "하루 25 : 26 시아", "시아 1점 앞섬", 9), ("결승 2라운드", "하루 28 : 26 시아", "합계 53 : 52, 하루 우승", 10), ("마지막 훈련", "시아·모아 28 : 28 작화선생·박사", "무승부", 11)]
def build_index():
    t = f"{SERIES} — 콘트라포스토에서 필살기와 마법까지"
    d = "연구소 식구끼리 대련하고 관마다 몬스터와 싸우며 콘트라포스토, S자, 관절, 과장 원근, 실루엣, 무게중심, 머리와 옷, 감정, 액션, 필살기, 마법 포즈를 움직이는 인형으로 실험합니다."
    s = head(t, d, "og_index.jpg", "part1.html")
    s += nav([("index.html", "첫 화면"), ("#tools", "자료실"), ("#parts", "1부"), ("part2/index.html", "2부 구도"), ("poses.html", "포즈 구조도"), ("cast.html", "겹쳐 보기"), ("gallery.html", "그림 모아 보기"), ("#bracket", "대진표"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("cover_index", PROMPTS["cover_index"]["alt"], [("haru", "e24"), ("sia", "e13"), ("moa", "e19"), ("teacher", "e15"), ("doctor", "e16"), ("fruitfly", "e08"), ("jupanbot", "e01")])
    cards = ""
    for P in PARTS:
        k, e = P["cover_cast"][0]
        cards += f'<a class="card" href="{P["file"]}">{face(k, e)}<span class="n">{E(P["kicker"])}</span><h3>{E(P["short"])}</h3><p>{E(P["desc"])}</p></a>'
    cards += f'<a class="card" href="practice/index.html">{face("jupanbot", "e15")}<span class="n">13장 · 마지막 장</span><h3>실전 연습장</h3><p>포즈 교정소, 실루엣 대기실, 필살기 문장 공방, 진단 데스크를 직접 운영합니다.</p></a>'
    bt = "".join(f'<tr><td>{b["hp"]}</td><td>{E(b["name"])}</td><td>{len(b["rounds"])}번의 공격</td><td><a href="{PG[n]}#boss">{n}장</a></td></tr>' for n, b in BOSS.items())
    br = "".join(f'<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td><td><a href="{PG[n]}#judge">{n}장</a></td></tr>' for a, b, c, n in BRACKET)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 특별편 · 그리기와 렌더링 · 열여덟 번째 편</span>
<h1>구조 먼저 그리기 연구실 18<br>포즈·격투 편 — 네 개의 문과 몬스터</h1>
<p class="lead">하루, 시아, 모아, 작화선생, 박사가 매트 위에 섭니다. 격투장의 문은 네 개, 문마다 <b>몬스터 주판봇과 초파리</b>가 지킵니다. 식구끼리 대련하며 포즈의 원리를 하나씩 익히고, 관 끝에서 그 원리로 몬스터의 공격을 받아칩니다. 길 안내와 회복은 NPC X1·X2·X3가 맡습니다. 규칙은 하나, <b>다치게 하지 않고 포즈로 겨룬다</b>.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section><div class="wrap">{three("뻣뻣한 포즈를 살아 있는 포즈로 바꾸는 열한 가지 원리를 대련과 몬스터 전투로 익히고, 그대로 AI 프롬프트로 옮깁니다.", "얼굴과 옷이 아무리 좋아도 포즈가 굳어 있으면 그림이 멈춥니다. 어디를 고쳐야 하는지 모르면 계속 다시 그리게 됩니다.", "캐릭터 전신, 액션 장면, 만화의 큰 장면, 게임 기술 컷, AI 그림의 검수에 씁니다.", ABBR)}
<p class="muted" style="margin-top:12px">차례로 읽으면 두 시간 반쯤 걸립니다(한 장에 10분 안팎, 연습장 20분). 앞 편을 안 읽어도 따라올 수 있습니다. 손·발·비율은 <a href="{BODY_SITE}">14 몸 부품 편</a>, 옷 주름은 <a href="{CLOTH_SITE}">01 옷장 편</a>, 표정은 <a href="{FACE_SITE}">17 감정 지도 편</a>에서 더 자세히 다룹니다.</p></div></section>
<section id="books"><div class="wrap"><h2>두 부로 나눠 읽기</h2><div class="cards"><a class="card" href="#parts">{face("haru", "e24")}<span class="n">1부 · 열두 장과 연습장</span><h3>포즈·격투</h3><p>몸을 배웁니다. 기울기, 관절, 무게, 감정, 액션을 대련과 몬스터 전투로 익힙니다. 지금 이 페이지입니다.</p></a><a class="card" href="part2/index.html">{face("x1", "e01")}<span class="n">2부 · 아홉 장과 연습장</span><h3>구도와 프롬프트</h3><p>화면을 배웁니다. 카메라, 자리, 겹침, 담는 범위를 실험하고 자세·구도·화풍·세부 네 덩어리의 문장으로 옮깁니다.</p></a></div></div></section>
<section id="tools"><div class="wrap"><h2>1부 자료실 — 보고, 돌리고, 겹쳐 보기</h2><div class="thumbs"><a class="thumbcard" href="gallery.html"><picture><source srcset="assets/thumb/p1_gallery_still.webp" media="(prefers-reduced-motion: reduce)"><img src="assets/thumb/p1_gallery.webp" alt="그림이 바뀔 때마다 뼈대가 겹치고 자세, 카메라, 구도 등 열 항목에 차례로 불이 들어오는 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>그림 모아 보기 →</b>그림 86장을 자세부터 화풍까지 열 가지로 나눠 읽은 상세 화면입니다. 실패한 그림과 고친 그림도 견줍니다.</span></a><a class="thumbcard" href="poses.html"><picture><source srcset="assets/thumb/p1_poses_still.webp" media="(prefers-reduced-motion: reduce)"><img src="assets/thumb/p1_poses.webp" alt="발차기, 뛰어오르기, 요술봉 들기 자세가 차례로 나오고 카메라가 돌면서 뼈대가 함께 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>포즈 구조도 →</b>주요 자세 {len(POSES)}개를 인형과 X1·X2·X3로 세워 돌려 보고, 네 덩어리 문장으로 옮깁니다.</span></a><a class="thumbcard" href="cast.html"><picture><source srcset="assets/thumb/p1_cast_still.webp" media="(prefers-reduced-motion: reduce)"><img src="assets/thumb/p1_cast.webp" alt="도복을 입은 두 사람의 그림 위로 세로선이 지나가며 뼈대가 겹쳐지는 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>겹쳐 보기 →</b>장면 12개에서 도복을 입은 식구들이 같은 자세로 서고, 그 위에 뼈대를 겹쳐 봅니다.</span></a></div><p class="kolink"><a href="ko_en.html"><b>한글 프롬프트로 그린 그림 →</b> 한글로 적은 문장으로 만든 그림 45장을 영어판과 견줍니다.</a></p></div></section>
<section id="parts"><div class="wrap"><h2>1부 편 목록 — 네 관, 열두 장, 그리고 연습장</h2><div class="cards">{cards}</div></div></section>
<section id="bracket"><div class="wrap"><h2>대진표와 몬스터</h2>
<details class="code"><summary>결과 펼치기 (경기를 먼저 보고 싶다면 접어 두세요)</summary><div class="tbl"><table><thead><tr><th>경기</th><th>점수</th><th>결과</th><th>보러 가기</th></tr></thead><tbody>{br}</tbody></table></div></details>
<p class="hint">마을 주민 X1·X2·X3가 읽힘·원리·자연스러움을 10점씩 매긴 이야기 속 점수입니다.</p>
<h3>몬스터 전투</h3><div class="tbl"><table><thead><tr><th>문</th><th>몬스터</th><th>공격</th><th>싸우러 가기</th></tr></thead><tbody>{bt}</tbody></table></div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 1장부터 13장까지 이어지는 순서</h2>{flow_strip()}
<div class="tbl" style="margin-top:16px"><table><thead><tr><th>장</th><th>제목</th><th>앞에서 막힌 곳</th><th>여기서 배우는 것</th></tr></thead><tbody>{''.join(f"<tr><td>{n}</td><td>{E(t_)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t_, a, b in FLOW)}</tbody></table></div></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{''.join(f'<div class="who">{face(k, "e01")}<b>{E(CH[k][0])}</b><span>{E(CH[k][1])}</span></div>' for k in CH)}</div>
<h3 style="margin-top:28px">대회 의상과 몬스터 설정 시트</h3><div class="cards">{''.join(art('ref_' + k, PROMPTS['ref_' + k]['alt'], '16/9', PROMPTS['ref_' + k]['alt']) for k in ('haru_fight', 'sia_fight', 'moa_fight', 'teacher_fight', 'doctor_fight', 'botm', 'flym', 'boss'))}</div></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2>
<p>포즈의 열한 가지 주제와 근육 부록은 <a href="https://ndlsearch.ndl.go.jp/books/R100000002-I028038096">시카타 시요미(シカタシヨミ), 『デジタルイラストの「構図・ポーズ」事典 キャラクターを引き立てる絵作りの秘訣40』, SBクリエイティブ, 2017</a>의 Part 2 포즈(p.119~170)를 참고했습니다. 우리말로는 "디지털 일러스트의 구도·포즈 사전, 캐릭터를 돋보이게 하는 그림 만들기의 비결 40"이라는 뜻입니다. 포즈 구조도의 구도 틀은 같은 책 Part 1에서 원리만 가져왔습니다. 원리만 가져왔고, 그림·문장·도식은 옮기지 않았습니다. 이야기와 실험, 예시 숫자, 그림 요청문은 연구실 식구로 새로 만들었습니다. 책에서 무기로 설명한 장면은 주먹과 소품으로, 맨몸이나 수영복 예시는 대회 의상으로 바꿨습니다.</p>
<p>책과 다르게 적은 곳도 있습니다. 책은 몸에서 머리가 가장 무겁다고 설명하지만, 이 페이지에서는 몸통이 절반쯤이고 머리는 8% 안팎이라는 생체역학 자료(Winter 2009)를 따랐습니다. 무게중심 실험도 이 비율로 계산합니다.</p>
<p>실험 인형은 페이지 안에서 직접 계산해 그립니다. 그림은 페이지에 실린 프롬프트로 GPT에서 만들었습니다(2026-12-23). 요청과 다르게 나온 그림은 설명에 그대로 적었습니다.</p></div></section>
"""
    s += kg_block("part1", list(PG.values())) + footer()
    open(os.path.join(ROOT, "part1.html"), "w").write(s)

from cast import WHO, XWHO
LABSEC = '<section id="labsec"><div class="wrap"><h2>프롬프트 분해 — 네 덩어리로 나누고 다시 합치기</h2>\n<div class="box"><b>쉽게 말하면</b> — "멋진 격투 장면"이라고 한 번에 말하면 무엇이 잘못됐는지 알 수 없습니다. 자세, 구도, 화풍과 느낌, 세부로 나눠 적으면 마음에 안 드는 한 곳만 고칠 수 있습니다. 위에서 자세와 카메라를 바꾸면 아래 문장도 함께 바뀌고, 아래에서 표정·머리카락·땀·빛을 고르면 위의 인물에게 나타납니다.</div>\n<div id="lab"></div>\n<div class="limit"><b>주의할 점</b> — 위 인물은 자세와 앵글, 표정, 머리카락 방향, 땀, 빛의 방향만 보여 줍니다. 화풍, 배경, 어깨, 옷 주름은 문장으로만 나가므로 만든 그림에서 확인하세요. 그림 AI는 각도 숫자를 정확히 지키지 못합니다. 자세와 카메라는 참고 그림으로, 화풍과 세부는 문장으로 맡기는 편이 낫습니다.</div>\n<h3 id="parts">정밀함을 만드는 요소 14가지</h3><p>왼쪽은 그림에서 어디를 볼지, 오른쪽은 흐릿한 말을 눈에 보이는 말로 바꾼 예입니다.</p>\n<div class="tbl"><table class="parts"><thead><tr><th>덩어리</th><th>요소</th><th>눈으로 볼 곳</th><th>정하는 값</th><th>흐릿한 말</th><th>보이는 말로</th></tr></thead><tbody><tr><td>① 자세</td><td><b>두 기울기</b></td><td>어깨선과 골반선</td><td>기울기(°)와 방향</td><td><span class="weak">dynamic pose</span></td><td><code>hips tilted, shoulders tilted the opposite way</code></td></tr><tr><td>① 자세</td><td><b>굽힘</b></td><td>팔꿈치와 무릎</td><td>굽힌 각도</td><td><span class="weak">bent arms</span></td><td><code>right elbow sharply bent, left elbow almost straight</code></td></tr><tr><td>① 자세</td><td><b>무게</b></td><td>몸의 중심선과 발</td><td>발 안 / 발 밖 / 공중</td><td><span class="weak">balanced</span></td><td><code>her weight falls outside her feet</code></td></tr><tr><td>② 구도</td><td><b>카메라 자리</b></td><td>바닥 격자와 턱 밑</td><td>옆 회전·위아래(°)·거리</td><td><span class="weak">cool angle</span></td><td><code>low angle looking up from near the floor, wide-angle lens</code></td></tr><tr><td>② 구도</td><td><b>담는 범위와 자리</b></td><td>머리 위 여백, 잘린 곳</td><td>전신~얼굴, 왼쪽·가운데·오른쪽</td><td><span class="weak">good composition</span></td><td><code>framed from the knees up, placed on the left third</code></td></tr><tr><td>② 구도</td><td><b>구도 틀</b></td><td>큰 모양과 빈 곳</td><td>삼각형·원·대각선·삼등분·여백·겹침·액자</td><td><span class="weak">dynamic layout</span></td><td><code>diagonal composition, the body crosses the frame from corner to corner</code></td></tr><tr><td>③ 화풍·느낌</td><td><b>선과 그림자</b></td><td>선 굵기, 그림자의 경계</td><td>선 종류, 그림자 단계</td><td><span class="weak">anime style</span></td><td><code>clean lineart, flat two-tone cel shading, crisp shadow edges</code></td></tr><tr><td>③ 화풍·느낌</td><td><b>느낌</b></td><td>색의 양과 대비</td><td>채도·대비·빈 곳</td><td><span class="weak">emotional</span></td><td><code>muted colors, strong contrast, one small bright accent</code></td></tr><tr><td>③ 화풍·느낌</td><td><b>빛</b></td><td>밝은 가장자리와 그림자 쪽</td><td>빛의 방향·색·세기</td><td><span class="weak">beautiful lighting</span></td><td><code>low warm light from behind, a bright rim along the hair</code></td></tr><tr><td>④ 세부</td><td><b>표정</b></td><td>눈썹·눈꺼풀·입·턱</td><td>부위마다 움직임, 세기</td><td><span class="weak">angry face</span></td><td><code>brows drawn together, upper eyelids lowered, lips pressed firmly</code></td></tr><tr><td>④ 세부</td><td><b>머리카락</b></td><td>뿌리와 끝의 방향 차이</td><td>방향·세기·덩어리 수</td><td><span class="weak">flowing hair</span></td><td><code>streaming to the left, tips lag behind the roots, three large locks</code></td></tr><tr><td>④ 세부</td><td><b>땀</b></td><td>관자놀이, 턱, 머리끝</td><td>개수·자리·튀는 방향</td><td><span class="weak">sweating</span></td><td><code>one clear drop sliding down the temple with a tiny highlight</code></td></tr><tr><td>④ 세부</td><td><b>옷 주름</b></td><td>굽힌 안쪽, 당겨진 두 점 사이</td><td>자리·종류·크기 순서</td><td><span class="weak">realistic clothes</span></td><td><code>compressed folds at the inner elbow, pulled folds from belt to armpit</code></td></tr><tr><td>④ 세부</td><td><b>잔움직임</b></td><td>발밑, 가장 빠른 손발</td><td>먼지·선·번짐의 자리</td><td><span class="weak">motion effect</span></td><td><code>motion blur only on the fastest fist, the face perfectly sharp</code></td></tr></tbody></table></div></div></section>\n'
from make_requests import CH as RCH, OUT as ROUT
def build_poses():
    t = f"{SERIES} — 포즈 구조도"
    s = head(t, "여성 실측 비율로 만든 입체 인형과 관절점 17개 뼈대로 주요 자세와 이어지는 동작을 돌려 보고 내려받습니다.", "og_index.jpg", "poses.html")
    s += nav([("#pv", "돌려 보기"), ("#labsec", "프롬프트 분해"), ("#ratio", "인체 비율"), ("#all", "자세 모음"), ("#use", "쓰는 법"), ("cast.html", "겹쳐 보기")])
    picks = ""
    for n in range(1, 12): picks += f"<b>{n}장</b>" + "".join(f'<button type="button" data-k="{k}">{E(v[0])}</button>' for k, v in POSES.items() if v[1] == n)
    seq = "".join(f'<button type="button" data-q="{i}">{x}</button>' for i, x in enumerate(["정권 지르기", "옆차기", "피하기", "맞고 무너지기", "필살기의 세 순간"]))
    minis = "".join(f'<button type="button" data-w="{w}"><span class="mini"><canvas></canvas><svg viewBox="0 0 300 400" aria-hidden="true"></svg></span>{n}</button>' for w, n in [("body", "인형")] + XWHO)
    pre = "".join(f'<button type="button" data-v="{v}">{n}</button>' for n, v in (("정면", "0,0,3.2"), ("비스듬한 앞", "35,0,3.2"), ("옆", "90,0,3.2"), ("뒤", "180,0,3.2"), ("로우 앵글", "20,-20,1.4"), ("바닥에서 올려다보기", "-25,-30,0.95"), ("하이 앵글", "25,35,2.4"), ("탑다운", "0,75,2.6"), ("망원", "25,0,5"), ("광각", "10,5,0.8")))
    info = {k: dict(n=v[0], r=v[5]) for k, v in POSES.items()}
    young = "a woman in her twenties"; info["_who"] = {w: dict(n=n, c=RCH[w], o=ROUT[w], a="a woman in her late thirties" if w == "teacher" else young, f="teacher_sheet.png" if w == "teacher" else w + "_sheet.png") for w, n in WHO}
    info["_base"] = "She is an adult ({AGE}) with an adult face and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.\nBroadcast-safe, general TV level: friendly sports sparring, no blood, no injury, no weapons; fully clothed in a martial-arts outfit; no nudity, no underwear, nothing sexual.\nNot resembling any real person or famous character; no text, letters, numbers or logos in the image."
    data = E(json.dumps(info, ensure_ascii=False)).replace("&quot;", '"').replace("&#x27;", "'")
    rows = "".join(f"<tr><td>{E(a)}</td><td>{b * 100:.1f}%</td><td>{'—' if c is None else f'{c:.1f}'}</td><td>{E(d)}</td></tr>" for a, b, c, d in RATIO)
    files = {P["no"]: P["file"] for P in PARTS}
    cards = ""
    for k, v in POSES.items():
        g = f'<img src="assets/img/{v[3]}.webp" alt="{E(v[0])} — 연구실 그림" loading="lazy">' if v[3] and has_img(v[3]) else "<span></span>"
        cards += f'''<div class="posecard" id="p-{k}"><div class="trio">{g}<img src="assets/pose/{k}.webp" alt="{E(v[0])} — 입체 인형" width="600" height="800" loading="lazy"><img src="assets/pose/{k}_skel.png" alt="{E(v[0])} — 뼈대" width="600" height="800" loading="lazy"></div><h3>{E(v[0])}</h3><ul>{"".join(f"<li>{E(x)}</li>" for x in v[4])}</ul><p class="muted" style="font-size:13.5px">{E(pose_num(k))}</p><p style="font-size:14px"><a href="#{k}">돌려 보기</a> · <a href="assets/pose/{k}.webp" download>인형</a> · <a href="assets/pose/{k}_skel.png" download>뼈대</a> · <a href="{files[v[1]]}#s{v[2].split('_')[1]}">{v[1]}장에서 배우기</a></p></div>'''
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">18 포즈·격투 편 · 자료실</span><h1>포즈 구조도 — 자세와 앵글을 정하고, 문장으로 나눠 옮긴다</h1>
<p class="lead">자세를 고르면 타이즈를 입은 X1·X2·X3가 인형과 같은 뼈대, 같은 크기로 그 자세를 잡습니다. 카메라 앵글까지 정하면, 그 장면을 그리는 문장이 <b>자세 · 구도 · 화풍과 느낌 · 세부</b> 네 덩어리로 나뉘어 나옵니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="pv"><div class="wrap"><h2>돌려 보기</h2>
<div class="pv-pick">{picks}</div>
<div class="pv-seq"><b style="align-self:center;font-size:13px;color:var(--muted)">이어지는 동작</b>{seq}</div>
<p class="hint" style="margin:10px 0 4px">같은 자세, 같은 카메라, 같은 크기입니다. 누르면 아래에 크게 나옵니다. 옷 가운데의 솔기 선은 몸통이 어디를 향하고 얼마나 비틀렸는지 보여 줍니다.</p>
<div id="pv-minis">{minis}</div>
<div class="pvgrid"><div><div class="pv-stage" aria-label="자세를 잡은 캐릭터. 좌우로 끌면 돌아갑니다"><canvas id="pv-c"></canvas><svg id="pv-o" viewBox="0 0 300 400" aria-hidden="true"></svg></div>
<p class="hint" style="text-align:center">좌우로 끌면 돌아갑니다. 사람은 위에서 고르세요.</p>
<p id="pv-nogl" class="hint" hidden>이 기기에서는 입체 캐릭터를 그릴 수 없어 인형이나 뼈대만 보입니다.</p></div>
<div><h3 style="margin-top:0"><span id="pv-who"></span> · <span id="pv-name"></span></h3>
<div class="cambox"><h4>카메라 앵글 설정</h4><div class="cams"><figure><svg id="cam-a" viewBox="0 0 200 200" role="img" aria-label="위에서 본 카메라 자리. 끌어서 옮깁니다"><circle cx="100" cy="100" r="78" fill="none" stroke="#dfe5ec"/><circle cx="100" cy="100" r="26" fill="none" stroke="#dfe5ec" stroke-dasharray="3 4"/><path id="cam-fov" fill="#e0337f" opacity=".10"/><ellipse cx="100" cy="100" rx="17" ry="9" fill="#8fa9cc"/><circle cx="100" cy="101" r="8" fill="#5f7fa8"/><path d="M95 112l5 8 5-8z" fill="#5f7fa8"/><line id="cam-tl" x1="100" y1="100" stroke="#e0337f" stroke-dasharray="4 3"/><circle id="cam-top" r="10" fill="#e0337f"/></svg><figcaption>위에서 본 자리<br><small>끌면 옆 회전과 거리</small></figcaption></figure>
<figure><svg id="cam-b" viewBox="0 0 200 200" role="img" aria-label="옆에서 본 카메라 높이. 끌어서 옮깁니다"><path d="M10 168H190" stroke="#b9c3cf" stroke-width="2"/><path d="M60 26A74 74 0 0 1 130 124" fill="none" stroke="#dfe5ec" stroke-width="2"/><rect x="50" y="62" width="20" height="104" rx="10" fill="#8fa9cc"/><circle cx="60" cy="44" r="14" fill="#5f7fa8"/><line id="cam-sl" x1="60" y1="100" stroke="#e0337f" stroke-dasharray="4 3"/><circle id="cam-side" r="10" fill="#e0337f"/></svg><figcaption>옆에서 본 높이<br><small>끌면 위아래 각도</small></figcaption></figure></div>
<p id="cam-txt" aria-live="polite"></p>
<div class="pv-seq" id="cam-pre">{pre}</div>
<div class="ctrl"><label>옆 회전 <input type="range" name="yaw" min="-180" max="180" value="0"></label><label>위아래 <input type="range" name="pitch" min="-35" max="80" value="0"></label><label>거리 <input type="range" name="dist" min="0.75" max="5" step="0.05" value="3.2"></label><label>화면 기울기 <input type="range" name="roll" min="-25" max="25" value="0"></label><label>담는 범위 <select name="shot"><option value="full">전신</option><option value="knee">무릎 위</option><option value="waist">허리 위</option><option value="bust">가슴 위</option><option value="face">얼굴</option></select></label><label>인물 자리 <select name="place"><option value="0">가운데</option><option value="-1">왼쪽</option><option value="1">오른쪽</option></select></label></div></div>
<div class="ctrl"><label><input type="checkbox" name="body" checked> 사람</label><label><input type="checkbox" name="bone" checked> 뼈대</label><label><input type="checkbox" name="com"> 중심선</label><label><input type="checkbox" name="grid" checked> 바닥 격자</label><label><input type="checkbox" name="lines" checked> 가운데 솔기 선</label><label>머리 크기 <select name="ratio"><option value="7">캐릭터 약 7등신</option><option value="7.5">실제 사람 7.5등신</option></select></label></div>
<div class="ctrl"><label>동작의 때 <input type="range" id="pv-t" min="0" max="100" value="0"></label><button type="button" class="btn" id="pv-play">▶ 재생</button></div>
<div id="pv-info" aria-live="polite"></div>
<div class="ctrl"><button type="button" class="btn" id="pv-s1">이 사람 저장(PNG)</button><button type="button" class="btn" id="pv-s4">네 모습 나란히 저장</button><button type="button" class="btn" id="pv-s2">뼈대 저장(PNG)</button><button type="button" class="btn" id="pv-s3">관절점 저장(JSON)</button><label><input type="checkbox" name="dark"> 뼈대 배경을 검게</label></div>
<p><a class="btn" href="#labsec">이 장면을 문장으로 나누기 ↓</a></p></div></div></div></section>
""" + LABSEC + f"""<section id="ratio"><div class="wrap"><h2>인체 비율 — 인형의 길이는 어디서 왔나</h2>
<div class="pair"><div><p>미국 육군이 2012년에 여성 1,986명을 잰 자료(ANSUR II)의 평균을 키로 나눈 값입니다. 자세가 바뀌어도 이 길이는 그대로이고, 화면에서 짧아 보이는 것은 카메라 쪽으로 향했을 때뿐입니다.</p>
<div class="tbl"><table><thead><tr><th>부위</th><th>키에 대한 비율</th><th>cm(키 162.9)</th><th>기억하기</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="hint">군인 여성의 평균이라 모든 사람이나 한국인 평균을 대표하지 않습니다. 머리 크기는 그리기의 7.5등신을 따랐고, 살의 두께는 보기 좋게 다듬은 어림값입니다.</p></div>
<div><img src="assets/pose/attn.webp" alt="차렷 자세의 여성 비율 인형" width="600" height="800" loading="lazy" style="max-width:420px;width:100%;height:auto;display:block;margin:0 auto"></div></div></div></section>
<section id="all"><div class="wrap"><h2>자세 모음 — {len(POSES)}개</h2><p class="muted">왼쪽부터 연구실 그림, 인형, 뼈대입니다. 그림을 보며 관절을 직접 잡았으므로 그림과 조금씩 다릅니다.</p><div class="posecards">{cards}</div></div></section>
<section id="use"><div class="wrap"><h2>쓰는 법</h2><div class="box"><ol style="margin:0;padding-left:20px"><li>자세를 고르고 원하는 각도로 돌립니다.</li><li>X1~X3나 인형, 뼈대를 저장합니다. 앞뒤가 헷갈리는 자세(뒷모습, 화면 앞 주먹)는 인형 쪽이 덜 틀립니다.</li><li>그림 AI에 첫째 그림으로 구조도, 둘째 그림으로 캐릭터 기준 그림을 올리고 「프롬프트 분해」의 합친 문장을 붙입니다.</li><li>나온 그림의 어깨선, 골반선, 무릎을 구조도와 견줍니다.</li></ol></div>
<h3>뼈대의 색</h3><p>빨강·주황은 인물의 왼팔, 노랑은 오른팔, 파랑은 왼다리, 보라는 오른다리, 초록은 몸통, 회색은 목입니다. 앞모습에서는 인물의 왼쪽이 화면 오른쪽에 옵니다.</p>
<p>관절점 전체: <a href="assets/pose/poses.json" download>poses.json</a> ({len(POSES)}개 자세, 2차원·3차원)</p>
<div class="limit"><b>주의할 점</b> — 받은 그림에서 관절을 자동으로 뽑아 보니 헐렁한 도복 바지 때문에 무릎을 자주 잘못 짚었습니다. 그래서 이 구조도는 사람이 잡은 자세입니다. 손가락과 어깨뼈의 움직임은 단순하게 줄였습니다. X1~X3의 키와 뼈 길이는 비교하기 쉽게 모두 같게 두었습니다.</div>
<div class="next"><a href="part1.html">← 1부 목차</a><a href="01_contrapposto.html">1장 콘트라포스토 →</a></div></div></section>
<script type="application/json" id="pv-data">{data}</script>
"""
    s += footer().replace("</body>", '<script src="assets/pose3d.js"></script></body>')
    open(os.path.join(ROOT, "poses.html"), "w").write(s)

from cast import CAST, WHO, FIT
CINFO = json.load(open(os.path.join(ROOT, "assets", "cast", "cast.json")))
def cam_words(c):
    y = c["yaw"]; a = "정면" if abs(y) < 10 else f"{'오른쪽' if y > 0 else '왼쪽'}으로 {abs(y)}°"
    p = c["pitch"]; b = "눈높이" if abs(p) < 6 else f"{'위에서' if p > 0 else '아래에서'} {abs(p)}°"
    d = c["dist"]; e = "아주 가까이" if d < 1 else "가까이" if d < 1.6 else "보통" if d < 2.7 else "멀리"
    return a, b, f"{e}(키의 {d:g}배)"
def cam_svg(c):
    """왼쪽: 위에서 본 카메라 자리, 오른쪽: 옆에서 본 카메라 높이"""
    import math
    y, p = math.radians(c["yaw"]), math.radians(c["pitch"]); R = 30 + 12 * min(1, max(0, (c["dist"] - .7) / 2.5))
    x1, y1 = 60 + R * math.sin(y), 58 + R * math.cos(y); x2, y2 = 190 + R * math.cos(p), 62 - R * math.sin(p)
    eye = lambda x, z: f'<circle cx="{x:.1f}" cy="{z:.1f}" r="6" fill="#e0337f"/>'
    return (f'<svg viewBox="0 0 250 120" role="img" aria-label="카메라 자리" style="width:100%;max-width:300px;height:auto"><circle cx="60" cy="58" r="42" fill="none" stroke="#dfe5ec"/><circle cx="60" cy="58" r="9" fill="#8fa9cc"/><path d="M60 67v9" stroke="#8fa9cc" stroke-width="4"/><path d="M60 58L{x1:.1f} {y1:.1f}" stroke="#e0337f" stroke-dasharray="4 3"/>{eye(x1, y1)}'
            f'<path d="M140 104H246" stroke="#b9c3cf" stroke-width="2"/><rect x="185" y="36" width="10" height="68" rx="5" fill="#8fa9cc"/><circle cx="190" cy="28" r="8" fill="#8fa9cc"/><path d="M190 62L{x2:.1f} {y2:.1f}" stroke="#e0337f" stroke-dasharray="4 3"/>{eye(x2, y2)}<text x="60" y="117" text-anchor="middle" font-size="11" fill="#5a6776">위에서 본 자리</text><text x="196" y="117" text-anchor="middle" font-size="11" fill="#5a6776">옆에서 본 높이</text></svg>')
def cast_layer(c, w, n, lazy=True):
    k = f"{c['id']}_{w}"; ok = os.path.exists(os.path.join(ROOT, "assets", "cast", k + ".webp")); src = k if ok else k + "_3d"
    s0, dx, dy = FIT.get(k, (1, 0, 0)); st = f' style="transform:translate({dx / 10.24:.2f}%,{dy / 15.36:.2f}%) scale({s0})"' if k in FIT else ""
    alt = f"{n} — {POSES[c['pose']][0]}, {c['shot']}" if ok else f"{n} — {POSES[c['pose']][0]}, {c['shot']}"
    return f'<div class="ov"><img class="ph" src="assets/cast/{src}.webp" alt="{E(alt)}" width="800" height="1200"{" loading=lazy" if lazy else ""}><img class="sk" src="assets/cast/{c["id"]}.svg" alt="" width="1024" height="1536"{" loading=lazy" if lazy else ""}{st}></div>'
def cast_four(c):
    """하루·시아·모아·작화선생: 겹치지 않은 그림과 뼈대를 겹친 그림"""
    n0 = POSES[c["pose"]][0]
    f = lambda sk: "".join(f'<figure><div class="ov"><img class="ph" src="assets/cast/{c["id"]}_{w}.webp" alt="{E(n)} — {E(n0)}, {E(c["shot"])}{", 뼈대를 겹친 그림" if sk else ""}" width="800" height="1200" loading="lazy">' + (f'<img class="sk" src="assets/cast/{c["id"]}.svg" alt="" width="1024" height="1536" loading="lazy">' if sk else "") + f"</div><figcaption>{E(n)}</figcaption></figure>" for w, n in WHO)
    return f'<h4>겹치지 않은 그림 — 옷, 머리, 표정</h4><div class="five">{f(0)}</div><h4>뼈대를 겹친 그림</h4><div class="five">{f(1)}</div>'
def build_cast():
    t = f"{SERIES} — 뼈대와 카메라로 겹쳐 보기"
    s = head(t, "같은 뼈대, 같은 카메라로 하루·시아·모아·작화선생과 X1·X2·X3를 그리고 그 위에 뼈대를 겹쳐 봅니다. 장면 12개, 카메라 각도와 거리 포함.", "og_index.jpg", "cast.html")
    s += nav([("#scenes", "장면 12개"), ("#how", "읽는 법"), ("poses.html", "포즈 구조도")])
    toc = "".join(f'<a href="#{c["id"]}">{i}. {E(POSES[c["pose"]][0])}</a>' for i, c in enumerate(CAST, 1)); body = ""
    for i, c in enumerate(CAST, 1):
        a, b, d = cam_words(c); q = CINFO[c["id"]]["info"]
        body += f'''<article class="castsc" id="{c["id"]}"><h3>{i}. {E(POSES[c["pose"]][0])} <small class="muted">{E(c["shot"])}</small></h3>
<div class="scinfo"><div>{cam_svg(c)}</div><div><p>{E(c["why"])}</p><ul><li><b>옆 회전</b> {a}</li><li><b>위아래</b> {b}</li><li><b>거리</b> {d}</li><li><b>중심선</b> {"공중" if q["air"] else "디딘 곳 안" if q["ins"] else "디딘 곳 밖"}</li></ul></div></div>
{cast_four(c)}<h4>인형과 X1·X2·X3</h4><div class="five"><figure><div class="ov"><img class="ph" src="assets/cast/{c["id"]}_body.webp" alt="{E(POSES[c["pose"]][0])} 인형, {E(c["shot"])}" width="800" height="1200" loading="lazy"><img class="sk" src="assets/cast/{c["id"]}.svg" alt="" width="1024" height="1536" loading="lazy"></div><figcaption>인형</figcaption></figure>{"".join(f"<figure>{cast_layer(c, w, n)}<figcaption>{n}</figcaption></figure>" for w, n in XWHO)}</div>
<details><summary>이 장면의 요청문과 참고 그림</summary><div class="promptbox"><pre>{E(PROMPTS[c["id"] + "_haru"]["prompt"])}</pre><button type="button" class="btn cpy">복사하기</button></div><p style="font-size:14px">첫째 참고 그림: <a href="assets/refs/{c["id"]}.png" download>인형과 바닥 격자</a> · 뼈대: <a href="assets/cast/{c["id"]}.svg" download>SVG</a> · 다른 사람은 Character 줄과 캐릭터 참고 그림만 바꿉니다.</p></details></article>'''
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">18 포즈·격투 편 · 자료실</span><h1>겹쳐 보기 — 같은 뼈대, 같은 카메라, 일곱 사람</h1>
<p class="lead">자세(뼈대)와 카메라(옆 회전·위아래·거리)를 먼저 정하고, 그 안에 도복을 입은 네 사람과 타이즈를 입은 X1·X2·X3를 세웠습니다. 네 사람은 겹치지 않은 그림과 뼈대를 겹친 그림을 함께 보여 줍니다. 앞의 것에서는 옷과 머리, 표정을 보고, 뒤의 것에서는 자세를 봅니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="scenes"><div class="wrap"><h2>장면 12개</h2><div class="casttoc">{toc}</div>
<div class="ovctl"><label><input type="checkbox" id="ov-ph" checked> 그림</label><label><input type="checkbox" id="ov-sk" checked> 뼈대</label><label>뼈대 진하기 <input type="range" id="ov-op" min="15" max="100" value="85"></label></div>
{body}</div></section>
<section id="how"><div class="wrap"><h2>읽는 법</h2><div class="box"><ol style="margin:0;padding-left:20px"><li>인형에서 자세와 카메라를 먼저 봅니다.</li><li>네 사람과 X1~X3의 어깨, 골반, 무릎, 발목이 뼈대의 점과 만나는지 봅니다.</li><li>뼈대를 껐다 켜며 솔기 선이 몸의 방향을 어떻게 따라가는지 봅니다.</li></ol></div>
<div class="limit"><b>주의할 점</b> — X1~X3는 컴퓨터가 뼈대 위에 바로 그린 입체 인물이고, 네 사람은 인형을 참고 그림으로 주고 AI로 그렸습니다. 네 사람에게 겹친 뼈대는 인형의 뼈대라서 손끝이나 무릎이 조금씩 벗어난 곳이 있습니다. 10번 장면처럼 많이 가려진 자세는 특히 그렇습니다.</div>
<div class="next"><a href="poses.html">← 포즈 구조도</a><a href="part1.html">1부 목차 →</a></div></div></section>
<script>(function(){{var b=document.body,f=function(){{b.classList.toggle('noph',!document.getElementById('ov-ph').checked);b.classList.toggle('nosk',!document.getElementById('ov-sk').checked);b.style.setProperty('--sk',document.getElementById('ov-op').value/100);}};['ov-ph','ov-sk','ov-op'].forEach(function(i){{document.getElementById(i).addEventListener('input',f);}});f();document.querySelectorAll('.cpy').forEach(function(x){{x.addEventListener('click',function(){{if(navigator.clipboard)navigator.clipboard.writeText(x.previousElementSibling.textContent).then(function(){{x.textContent='복사됨';}});}});}});}})();</script>
"""
    open(os.path.join(ROOT, "cast.html"), "w").write(s + footer())

def build_practice():
    pre = "../"
    t = f"{SERIES} 13장 — 실전 연습장"
    d = "포즈 교정소, 실루엣 대기실, 필살기 문장 공방, 진단 데스크 네 곳을 직접 운영하며 1~12장을 함께 연습합니다."
    s = head(t, d, "og_13.jpg", "practice/index.html", pre)
    s += nav([("#fix", "포즈 교정소"), ("#guess", "실루엣 대기실"), ("#workshop", "문장 공방"), ("#desk", "진단 데스크"), ("#wrap", "마무리")], pre)
    s += cover("cover_13", PROMPTS["cover_13"]["alt"], [("haru", "e15"), ("jupanbot", "e16"), ("teacher", "e15"), ("fruitfly", "e09")], pre)
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">13장 · 마지막 장</span><h1>실전 연습장</h1>
<p class="lead">최종 전투 다음 날, 격투장이 연습장으로 바뀌었습니다. 몬스터 역할을 마친 주판봇과 초파리도 동료로 돌아왔습니다. <span style="color:var(--green)">초록 조작판</span>은 주문, <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p></div></header>
<section id="practice"><div class="wrap">
<div class="tabs"><button type="button" data-t="fix">포즈 교정소</button><button type="button" data-t="guess">실루엣 대기실</button><button type="button" data-t="workshop">필살기 문장 공방</button><button type="button" data-t="desk">진단 데스크</button></div>
"""
    def sc(id_, title, situ, env, me, missions, back, extra=""):
        ms = "".join(f"<li>{E(m)}</li>" for m in missions); bk = " · ".join(f'<a href="{pre}{h}">{E(x)}</a>' for h, x in back)
        return f"""<div class="scene" id="{id_}"><h2>{E(title)}</h2><div class="box"><b>상황</b> — {E(situ)}</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 주문 · 파랑 = 내 결정</small></div><div class="ctrl ctl-env">{env}</div><div class="ctrl ctl-me">{me}</div>
<div class="board" aria-live="polite"></div><div class="pair"><div class="g1">{extra}</div><div class="g2"></div></div><div class="talk"></div><h4>미션</h4><ol class="missions">{ms}</ol></div>
<p class="muted">배운 곳 다시 보기: {bk}</p></div>
"""
    s += sc("fix", "포즈 교정소 — 차렷 자세를 살려 내기", "주판봇이 저주 그림을 한 장 남겨 두었습니다. 하루가 차렷 자세로 굳어 있습니다. 주문에 맞게 두 선, 몸의 기울기, 다리, 머리카락을 고쳐 주세요.",
            '<label>주문 <select name="target"><option value="guard">겨눔 — 단단히 버티기</option><option value="dash">돌진 — 왼쪽으로 달려들기</option><option value="quiet">고요 — 조용한 필살기 직전</option></select></label>',
            R6("hp", "골반선(°)", -16, 16, 1, 0) + R6("sh", "어깨선(°)", -16, 16, 1, 0) + R6("lean", "몸의 기울기(− 왼쪽, °)", -36, 36, 2, 0) + R6("w", "다리 벌림(°)", 2, 36, 1, 3) + R6("hf", "머리카락(− 왼쪽 / + 오른쪽, °)", -80, 80, 5, 0) + '<label><input type="checkbox" name="kick"> 뒷발을 접어 다음 걸음 준비</label>',
            ["겨눔 주문 완성", "돌진 주문 완성", "고요 주문 완성"], [("01_contrapposto.html#s1", "1장 두 선"), ("06_balance.html#s1", "6장 중심선"), ("06_balance.html#s3", "6장 다음 발"), ("07_hair_cloth.html#s1", "7장 반대쪽")])
    s += sc("guess", "실루엣 대기실 — 막 뒤의 포즈 맞히기", "막 뒤에서 선수들이 몸을 풉니다. 검은 모양만 보고 어떤 동작인지 고르면 막이 걷힙니다.", '<span class="hint">포즈는 여덟 가지 가운데 무작위로 나옵니다.</span>', '<div class="gopts" style="width:100%"></div>',
            ["3개 연속 맞히기", "포즈 여섯 가지 이상 맞히기", "틀리지 않고 5개 맞히기"], [("05_silhouette.html#s1", "5장 빈 곳"), ("05_silhouette.html#s2", "5장 도형"), ("09_action.html#s1", "9장 순간")])
    s += sc("workshop", "필살기 문장 공방 — 일곱 조각으로 주문 쓰기", "하루의 필살기를 그림 도구에 주문합니다. 시끄러운 필살기와 조용한 필살기, 두 가지 주문서를 완성하세요.", '<label>주문 <select name="goal"><option value="loud">시끄러운 필살기 — 날아오는 주먹</option><option value="quiet">조용한 필살기 — 끝난 뒤의 고요</option></select></label>', '<div class="ow" style="width:100%"></div>',
            ["시끄러운 필살기 문장을 어긋난 곳 없이 완성", "조용한 필살기 문장을 어긋난 곳 없이 완성", "두 주문서를 모두 완성"], [("04_overpers.html#s1", "4장 원근"), ("10_special.html#s1", "10장 세 순간"), ("10_special.html#s2", "10장 효과선"), ("10_special.html#s3", "10장 고요함")],
            '<div class="promptbox"><b>조립된 필살기 문장</b><pre aria-live="polite"></pre><button type="button" class="btn copy">복사하기</button></div>')
    s += sc("desk", "진단 데스크 — 처음 틀린 곳 맞히기", "증상이 적힌 쪽지가 하나씩 들어옵니다. 다섯 줄 점검표를 떠올리며 원인을 고르세요.", '<span class="hint">증상은 무작위로 들어옵니다.</span>', '<div style="width:100%"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div></div>',
            ["3개 연속 정답", "8종 원인을 모두 한 번 이상 맞히기", "틀리지 않고 5개 맞히기"], [("12_failure_lab.html#s1", "12장 진단 순서"), ("12_failure_lab.html#fails", "12장 실패 8종")])
    s += f"""</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 내 캐릭터의 첫 경기</h2>
<div class="box"><p>네 작업대가 묻는 것은 같습니다. <b>이 사람은 지금 무엇을 하고 있고, 다음 순간에는 어떻게 될까?</b> 그 답이 그림에서 읽히면 좋은 포즈입니다.</p>
<p><b>실제 그림으로 이어 가기</b> — ① 문장 공방에서 만든 주문서를 복사해 그림 생성 AI에 넣습니다. ② 하루 대신 내 캐릭터의 고정값과 기준 그림을 넣습니다. ③ 나온 그림을 검게 칠해 실루엣을 봅니다. ④ 12장의 다섯 줄로 점검하고, 처음 걸린 줄 하나만 고칩니다.</p>
<p class="hint">주의할 점: 판정 기준은 원리를 보이기 위한 예시입니다. 돌진 주문은 왼쪽으로 달리지만, 오른쪽이어도 원리는 같습니다(좌우만 뒤집습니다). 실제 무술 동작을 가르치는 것이 아니니 따라 하지 마세요.</p></div>
<div class="next"><a href="{pre}12_failure_lab.html">← 12장 실패 실험실</a><a href="{pre}part2/index.html">2부 구도와 프롬프트로 →</a></div></div></section>
"""
    s += kg_block("practice_index", ["practice/index.html"]) + footer(pre)
    open(os.path.join(ROOT, "practice", "index.html"), "w").write(s)

if __name__ == "__main__":
    JS = ["js_base.js", "js_practice_util.js", "js_tools.js", "js_fig.js", "js_xbody.js", "js_panels1.js", "js_panels2.js", "js_practice.js", "js_boss.js", "js_tail.js", "js_fit.js"]
    os.makedirs(os.path.join(ROOT, "practice"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "panels.js"), "w").write("\n".join(open(os.path.join(ROOT, "build", f)).read() for f in JS))
    build_index()
    for P in PARTS:
        build_part(P)
    build_practice()
    open(os.path.join(ROOT, 'assets', 'pose3d.js'), 'w').write(''.join(open(os.path.join(ROOT, 'build', f)).read() for f in ('js_pose3d.js', 'js_poses.js', 'js_tights3d.js', 'js_promptlab.js', 'js_viewer.js')))
    build_poses(); build_cast()
    man = {k: dict(page=v["page"], part=v["part"], alt=ALT.get(k, v["alt"]), ready=has_img(k)) for k, v in PROMPTS.items() if not k.startswith("ref_")}
    json.dump(dict(series=SERIES, date=DATE, version=VER, images=man), open(os.path.join(ROOT, "cover_manifest.json"), "w"), ensure_ascii=False, indent=1)
    print("built", len(PARTS) + 4, "pages")
