# -*- coding: utf-8 -*-
"""2부 구도와 프롬프트 페이지 빌드: part2/index.html, 01~08, practice.html, assets/part2.js. build.py 다음에 실행한다."""
import os, sys, json, shutil
sys.path.insert(0, os.path.dirname(__file__))
import build as B
from build import E, ROOT, AUTHOR_URL, REPO, CHARREPO, talk, face, art, quiz, three, head, REFS_DL
from make_requests2 import CHS, PR, KO, ex, AFTER, DB, MORE
from meta18_p2 import ABBR2, K2, EDGES2, REFS2, FLOW2, BENCH, ONE, DESK, NOTE2
_art = art
def art(key, *a, **kw):
    """그림 설명 끝에 상세 화면 링크를 단다"""
    h = _art(key, *a, **kw)
    return h.replace("</figcaption>", f' <a class="dlink" href="img/{key}.html">구조 분해 보기 →</a></figcaption>') if key[0] == "q" and B.has_img(key) else h
VER, DATE = "v1.0", "2026-12-24"
pre = "../"
S2 = "구조 먼저 그리기 연구실 18 · 2부 구도와 프롬프트"
DN = {"tang": ("탕", "대역 · 하루의 상대역"), "miki": ("미키", "대역 · 시아의 상대역"), "sanghyun": ("상현", "대역 · 모아의 상대역"), "junseo": ("준서", "대역 · 작화선생의 상대역")}
B.CH.update(DN); B.COLOR.update({k: "robo" for k in DN}); RV = "https://adminmrobo.github.io/ahn_boat_reviewer_lab/"
FN = lambda P: P["file"].split("/")[1]
BY = f'<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p>'
def T(l): return talk(l, pre)
def nav(links): return f'<nav class="top"><div class="row"><a class="logo" href="index.html">2부 <i>· 구도와 프롬프트</i></a><div class="links">' + "".join(f'<a href="{h}">{E(t)}</a>' for h, t in links) + '</div></div></nav>\n'
def foot():
    refs = "".join(f"<tr><td>[{i+1}]</td><td>{E(r['author'])} ({r['year']}). {E(r['title'])}</td><td>{E(r['note'])}</td></tr>" for i, r in enumerate(REFS2))
    links = " · ".join([f'<a href="{pre}index.html">첫 화면</a>', f'<a href="{pre}part1.html">1부 포즈·격투</a>', '<a href="index.html">2부 목차</a>', f'<a href="{pre}ko_en.html">한글 프롬프트</a>', f'<a href="{pre}summary.html">요약표와 수업 안내</a>'] + [f'<a href="{FN(P)}">{P["no"]}장</a>' for P in CHS] + ['<a href="practice.html">10장 연습장</a>', '<a href="gallery.html">그림 모아 보기</a>', '<a href="poses.html">구도 구조도</a>', '<a href="cast.html">구도 겹쳐 보기</a>', f'<a href="{pre}poses.html">1부 포즈 구조도</a>', f'<a href="{REPO}">저장소</a>'])
    return f"""<footer><div class="wrap"><h3>출처·참고</h3><div class="tbl"><table><thead><tr><th>#</th><th>자료</th><th>어디에 썼나</th></tr></thead><tbody>{refs}</tbody></table></div>
<h3>예시값·설명용 숫자</h3><p>{E(NOTE2)}</p>
<p>등장인물은 모두 성인입니다(하루·시아·모아와 X1·X2·X3는 20대, 작화선생은 30대 후반, 박사는 성인 남성, 대역 배우 네 명은 22~39세). 9장의 포옹과 키스는 드라마 촬영 장면입니다. X1·X2·X3의 타이즈와 네 모델의 운동복은 몸의 방향을 잘 보려고 입는 연구용 차림입니다. 그림의 수위는 이 프로젝트의 공통 수위 기준을 따르고, 다른 작품의 캐릭터를 닮은 그림은 만들지 않습니다.</p>
<p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · {DATE} · {VER}</p><p>{links}</p></div></footer>
<script src="{pre}assets/panels.js"></script><script src="{pre}assets/part2.js"></script>
</body></html>
"""
def math(m):
    return B.mathbox(m).replace('src="assets/', f'src="{pre}assets/')
def flow(cur=None):
    it = [(P["no"], P["short"], FN(P)) for P in CHS] + [(10, "연습장", "practice.html")]
    return '<div class="flowgrid" style="grid-template-columns:repeat(auto-fit,minmax(110px,1fr));margin-top:16px">' + "".join(f'<a href="{f}"' + (' style="border-color:var(--orange);background:var(--orange-soft)"' if n == cur else "") + f'><b>{n}장</b>{E(t)}</a>' for n, t, f in it) + "</div>"
def cover(key, cast): return B.cover(key, PR[key]["alt"], cast, pre)
def more(k):
    if k not in MORE: return ""
    t, d, L, st = MORE[k]
    return f'<h4>{E(t)}</h4><p>{E(d)}</p>' + "".join(art(i, alt, ar, cap, pre, "tall" if ar == "2/3" else "") for i, alt, _, _, ar, cap in L) + f'<div class="promptbox"><b>눈에 보이는 말 — 카메라 자리, 앞에 오는 것, 가려지는 것</b><pre>{E(st)}</pre><button type="button" class="btn copy">복사하기</button></div>'
def step(P, s):
    lab = ["무엇이 문제인가", "그냥 하면 막히는 곳", "이렇게 푼다"]
    why = '<div class="box why"><h4>왜 이렇게 하나</h4><ol>' + "".join(f"<li><b>{lab[k]}</b> — {E(x)}</li>" for k, x in enumerate(s["why"])) + f'</ol><div class="easy"><b>쉽게 말하면</b> — {E(s["easy"])}</div></div>'
    duo = f'<div class="duo">{why}{math(s["math"])}</div>' + T([("doctor", "e08", "여기서 한 번 멈춰도 괜찮아요. 식이 낯설면 건너뛰고 아래 실험부터 눌러 보세요. 숫자는 실험이 대신 계산해 줍니다.")]) if s["math"] else f'<div style="margin:16px 0">{why}</div>'
    A = s["A"]; q = s["quiz"]; no, i = P["no"], s["i"]
    return f"""<section class="room" id="{s['id']}"><div class="wrap"><div class="roomno">2부 {no}장 · {i}단계</div>
<h2>{E(s['title'])}</h2><p class="muted">{E(s['sub'])}</p>
<div class="tags"><span class="tag how">{E(s['how'])}</span><span class="tag day">{E(s['day'])}</span></div>
{duo}
<div class="pair"><div class="box"><h4>일상으로 치면</h4><p>{E(s['daily'])}</p></div><div class="box ml"><h4>그림·애니메이션 현장에서는</h4><p>{E(s['field'])}</p></div></div>
{T(s['talk'])}
<div class="panel"><div class="ph"><b>실험 {no}-{i}</b><small>{E(s['note'])}</small></div><div data-p2="{no}_{i}"></div><div class="ctrl">{s['ctrl']}</div><div class="readout" aria-live="polite"></div></div>
<div class="solve"><h4>풀이</h4>{"".join(f"<p>{E(x)}</p>" for x in s['solve'])}</div>
<div class="box"><h4>문장으로 옮기기</h4><p><span class="chip">흐릿한 말</span><span class="weak">{E(s['weak'])}</span></p><div class="promptbox"><b>눈에 보이는 말 — {E(s['strong'][1])}</b><pre>{E(s['strong'][0])}</pre><button type="button" class="btn copy">복사하기</button></div></div>
{art(s['key'], A[0], A[3], A[0], pre, "tall" if A[3] == "2/3" else "")}
{more(s["key"])}<h4>용사물 장면에 쓰면</h4>
{art(s['key'] + "_c", PR[s['key'] + "_c"]["alt"], PR[s['key'] + "_c"]["ar"], PR[s['key'] + "_c"]["alt"], pre, "tall" if PR[s['key'] + "_c"]["ar"] == "2/3" else "")}<details class="code"><summary>이 장면의 프롬프트 보기</summary><div class="promptbox"><pre>{E(PR[s['key'] + "_c"]["prompt"])}</pre><button type="button" class="btn copy">복사하기</button></div></details>
<div class="solve"><h4>AI 결과, 그대로 써도 될까?</h4><p>{E(s['ai'][0])}</p><details class="code"><summary>답 보기</summary><p>{E(s['ai'][1])}</p></details></div>
<div class="limit"><b>주의할 점</b> — {E(s['limit'])}</div>
{quiz(*q)}
</div></section>
"""
def after(P):
    if P["no"] != 9: return ""
    from dsl import D
    return '<section class="room" id="after"><div class="wrap"><div class="roomno">2부 9장 · 촬영 뒤</div><h2>촬영이 끝난 뒤 — 역시 프로배우</h2><p class="muted">카메라가 꺼지면 배우도 사람입니다. 직후의 부끄러움은 그림으로 남기기 좋은 순간이기도 합니다.</p>' + "".join(f'<h3 id="{k}">{E(t)}</h3>{art(k, alt, "16/9", alt, pre)}{T(D(l))}' for k, alt, _, _, t, l in AFTER) + '<div class="box"><h4>그림으로 옮길 때</h4><p>부끄러움은 볼의 붉은색 하나로는 약합니다. 6장에서 배운 대로 <b>돌린 등, 가린 손, 빨개진 귀, 마주치지 않는 눈</b> 가운데 두세 가지를 고릅니다.</p><div class="promptbox"><b>눈에 보이는 말</b><pre>turned away, face hidden behind both hands, ears bright red, he looks at the ceiling and scratches the back of his head</pre><button type="button" class="btn copy">복사하기</button></div></div></div></section>'
def make(P):
    import ko_prompts as KP
    ts = [s for s in P["steps"] if s["B"]]
    dl = " · ".join(f'<a href="{pre}assets/refs/{f}" download>{f.replace(".png", "")}</a>' for f in ["x123_suit.png"] + REFS_DL)
    o = f"""<section class="room" id="make"><div class="wrap"><div class="roomno">2부 {P['no']}장 · 직접 만들기</div><h2>프롬프트로 직접 만들어 보기</h2>
<div class="box"><p><b>A</b>는 위 단계의 그림을 만드는 프롬프트 그대로이고, <b>B</b>는 한 가지만 바꾼 비교용입니다.</p><ol style="margin:6px 0 0;padding-left:20px"><li>새 대화에 참고 그림을 올리고 A를 넣습니다.</li><li>A 그림을 첨부해 B를 만듭니다. 차이가 약하면 새 대화에서 처음부터 만듭니다.</li><li>두 그림을 나란히 놓고 확인할 것을 봅니다. 결과는 매번 다릅니다.</li></ol><p class="hint" style="margin-top:8px">참고 그림 내려받기: {dl}</p></div>""" + B.GUIDE.replace("KOEN", "../ko_en.html")
    for i, s in enumerate(ts, 1):
        bt, balt, ben, chk = s["B"]; k = s["key"]; A = PR[k]
        att = " · ".join(KO[w] + " 기준 그림" for w in ex(s["A"][1]) if w in KO)
        new = ben == "NEW"; bp = PR[k + "_b"]["prompt"] if new else f"Same image as the attached first picture. Change only: {ben}. Keep everything else the same."
        o += f"""<div class="failcard" id="make{i}"><h3>실습 {i} · {E(s['title'])}</h3><p>연결된 원리: <a href="#{s['id']}">{s['i']}단계로 가기</a></p>
<div class="pair"><div class="promptbox"><b>A — 이 페이지 그림을 만드는 프롬프트</b><p class="hint">첨부: {E(att)}</p><pre>{E(A['prompt'])}</pre><button type="button" class="btn copy">복사하기</button>{KP.box(k, 'a')}</div><div>{art(k, A['alt'], A['ar'], "A 결과", pre)}</div></div>
<div class="pair"><div class="promptbox"><b>{E(bt)}</b><p class="hint">{"첨부 없음 · 새 대화에서" if new else "첨부: A 결과 그림 + " + E(att)}</p><pre>{E(bp)}</pre><button type="button" class="btn copy">복사하기</button>{KP.box(k, 'b')}</div><div>{art(k + "_b", balt, A['ar'], "B 결과", pre)}</div></div>
<h4>결과에서 확인할 것</h4><ol>{"".join(f"<li>{E(c)}</li>" for c in chk)}</ol>{B.resbox(B.RESULT.get(k) or "실제 결과: 아직 그림을 받지 않았습니다. A와 B가 들어오면 무엇이 달라졌는지, 또는 달라지지 않았는지 그대로 적습니다.")}</div>"""
    return o + "</div></section>"
def meet(P):
    J = P["meet"]; (an, a), (bn, b) = J["a"], J["b"]
    rows = "".join(f'<span>{E(t)}</span><span class="bar" title="{E(an)} {a[k]}"><i style="width:{a[k]*10}%"></i></span><span class="bar" title="{E(bn)} {b[k]}"><i style="width:{b[k]*10}%;background:var(--teal)"></i></span>' for k, t in enumerate(J["items"]))
    tb = "".join(f"<tr><td>{E(t)}</td><td>{a[k]}</td><td>{b[k]}</td></tr>" for k, t in enumerate(J["items"]))
    return f"""<section class="room" id="judge"><div class="wrap"><div class="roomno">편집 회의</div><h2>{E(J['q'])} 고르기</h2>{T(J['setup'])}
<div class="judge"><h4>평가단 채점</h4><div class="score"><span></span><b>{E(an)}</b><b>{E(bn)}</b>{rows}</div><div class="tbl" style="margin-top:10px"><table><thead><tr><th>항목</th><th>{E(an)}</th><th>{E(bn)}</th></tr></thead><tbody>{tb}<tr><th>합계</th><th>{sum(a)}</th><th>{sum(b)}</th></tr></tbody></table></div>{T(J['comments'])}</div>
{T(J['result'])}<p class="hint">점수는 이야기 속 예시입니다. 실제 그림을 평가한 값이 아닙니다.</p></div></section>
"""
KGN = [(i, t, ko, en, f"part2/{'practice.html' if n == 10 else FN(CHS[n-1])}", "#s%d" % st if isinstance(st, int) else "#" + st, d) for i, t, ko, en, n, st, d in K2]
def kg(page, pages):
    B.KG, B.KG_EDGES, B.SERIES, B.REFS, B.DATE = KGN, EDGES2, S2, REFS2, DATE
    return B.kg_block(page, pages).replace("structure_first_drawing_18", "structure_first_drawing_18_part2")
PXFIX = open(os.path.join(ROOT, "build", "px_fix.html")).read()  # 그림 픽셀 깨짐 보정(ahnboat_translations 순찰과 같은 코드)
def write(f, s): open(os.path.join(ROOT, f), "w").write(s.replace("</head>", PXFIX + "</head>", 1))
def chapter(P):
    i = P["no"] - 1; no = P["no"]
    prv = ("index.html", "← 2부 목차") if i == 0 else (FN(CHS[i-1]), f"← {i}장 {CHS[i-1]['short']}")
    nxt = ("practice.html", "10장 실전 연습장 →") if i == 8 else (FN(CHS[i+1]), f"{i+2}장 {CHS[i+1]['short']} →")
    s = head(f"{S2} {no}장 — {P['title']}", P["desc"], f"og_p2_{no:02d}.jpg", P["file"], pre)
    s += nav([(f"#{x['id']}", f"{x['i']}단계") for x in P["steps"]] + ([("#after", "촬영 뒤")] if no == 9 else []) + [("#make", "직접 만들기"), ("#judge", "편집 회의"), ("#sum", "정리"), (nxt[0], "다음 →")])
    s += cover("p2_cover_sp" if no == 9 else f"p2_cover_{no:02d}", [(w, "e07" if w[0] != "x" else "e01") for w in P["who"]][:3] + [("jupanbot", "e16"), ("fruitfly", "e09")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">2부 {no}장 · 모델 {E(" · ".join(KO[w] for w in P["who"]))}</span><h1>{E(P['title'])}</h1><p class="lead">{E(P['lead'])}</p>{BY}</div></header>
<section><div class="wrap">{three(*P['three'], ABBR2)}</div></section>
<section><div class="wrap"><h2>오늘의 과제</h2>{T(P['intro'])}{flow(no)}</div></section>
"""
    s += "".join(step(P, x) for x in P["steps"]) + after(P) + make(P) + meet(P)
    s += f"""<section id="sum"><div class="wrap"><h2>{no}장 정리</h2><div class="tbl"><table><thead><tr><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{"".join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in P["summary"])}</tbody></table></div></div></section>
<section id="outro"><div class="wrap"><h2>다음으로</h2>{T(P['outro'])}<div class="next"><a href="{prv[0]}">{E(prv[1])}</a><a href="{nxt[0]}">{E(nxt[1])}</a></div></div></section>
"""
    write(P["file"], s + kg(P["file"].replace(".html", ""), [P["file"]]) + foot())
def index():
    s = head(f"{S2} — 카메라에서 나눠 적기까지", "같은 자세라도 카메라와 자리, 겹침, 담는 범위에 따라 다른 그림이 됩니다. 구도의 원리를 움직이는 실험으로 익히고 자세·구도·화풍·세부 네 덩어리의 문장으로 옮깁니다.", "og_p2_index.jpg", "part2/index.html", pre)
    s += nav([(pre + "index.html", "첫 화면"), (pre + "part1.html", "1부로"), ("#tools", "자료실"), ("#parts", "장 목록"), ("#map", "전체 흐름"), ("#cast", "등장인물"), ("#source", "원리와 출처")])
    s += cover("p2_cover_index", [("x1", "e01"), ("x2", "e01"), ("x3", "e01"), ("haru", "e14"), ("sia", "e14"), ("moa", "e19"), ("teacher", "e14")])
    cards = "".join(f'<a class="card" href="{FN(P)}">{face(P["who"][0], "e01", pre)}<span class="n">2부 {P["no"]}장</span><h3>{E(P["short"])}</h3><p>{E(P["desc"])}</p></a>' for P in CHS) + f'<a class="card" href="practice.html">{face("jupanbot", "e15", pre)}<span class="n">2부 10장 · 마지막 장</span><h3>실전 연습장</h3><p>주문서대로 장면을 조립하고, 한 곳만 고치고, 증상을 진단합니다.</p></a>'
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">연구실 18 · 2부</span><h1>구도와 프롬프트 — 화보집을 만드는 아홉 장</h1><p class="lead">대회가 끝나자 화보집 주문이 들어왔습니다. 그런데 자세는 멋진데 사진이 모두 평범합니다. 1부에서 <b>몸</b>을 배웠다면, 2부에서는 <b>화면</b>을 배웁니다. 카메라, 큰 모양, 자리, 눈길, 겹침, 담는 범위, 사람 수를 바꿔 보고, 마지막에는 그 장면을 <b>자세 · 구도 · 화풍과 느낌 · 세부</b> 네 덩어리의 문장으로 옮깁니다. 끝에는 용사물 드라마 <b>특집 촬영</b>이 기다립니다.</p>{BY}</div></header>
<section><div class="wrap">{three("같은 자세를 다른 그림으로 바꾸는 구도의 원리를 실험하고, 눈에 보이는 문장으로 옮깁니다.", "자세가 좋아도 화면이 평범하면 눈길이 가지 않습니다. '멋지게'라고만 적으면 AI가 마음대로 정합니다.", "만화와 포스터, 게임 캐릭터 소개, 그림 AI에게 주문할 때 씁니다.", ABBR2)}<p class="muted" style="margin-top:12px">차례로 읽으면 두 시간 반쯤 걸립니다(한 장에 12분 안팎, 연습장 20분). 1부를 안 읽어도 따라올 수 있습니다. 자세가 막히면 <a href="{pre}part1.html">1부 포즈·격투</a>, 직접 앵글을 돌려 보려면 <a href="{pre}poses.html">포즈 구조도</a>로 가세요.</p></div></section>
<section id="tools"><div class="wrap"><h2>2부 자료실 — 보고, 돌리고, 겹쳐 보기</h2><div class="thumbs"><a class="thumbcard" href="gallery.html"><picture><source srcset="../assets/thumb/gallery_still.webp" media="(prefers-reduced-motion: reduce)"><img src="../assets/thumb/gallery.webp" alt="그림이 바뀔 때마다 뼈대가 겹치고 자세, 카메라, 구도 등 열 항목에 차례로 불이 들어오는 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>그림 모아 보기 →</b>그림 91장을 자세부터 화풍까지 열 가지로 나눠 읽은 상세 화면입니다.</span></a><a class="thumbcard" href="poses.html"><picture><source srcset="../assets/thumb/poses_still.webp" media="(prefers-reduced-motion: reduce)"><img src="../assets/thumb/poses.webp" alt="X1, X3, 세 사람이 차례로 나오고 카메라가 돌면서 구도 선과 뼈대가 함께 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>구도 구조도 →</b>구도 30가지를 인형과 X1·X2·X3로 세워 돌려 보고 문장으로 옮깁니다.</span></a><a class="thumbcard" href="cast.html"><picture><source srcset="../assets/thumb/cast_still.webp" media="(prefers-reduced-motion: reduce)"><img src="../assets/thumb/cast.webp" alt="식구들의 그림 위로 세로선이 지나가며 뼈대와 구도 선이 겹쳐지는 움직이는 그림" width="720" height="405" loading="lazy"></picture><span><b>구도 겹쳐 보기 →</b>같은 30가지 구도를 식구들의 그림으로 보고, 뼈대·구도 선·카메라를 겹쳐 봅니다.</span></a></div><p class="kolink"><a href="../ko_en.html"><b>한글 프롬프트로 그린 그림 →</b> 한글로 적은 문장으로 만든 그림 여덟 장을 영어판과 견줍니다.</a></p></div></section>
<section id="parts"><div class="wrap"><h2>장 목록</h2><div class="cards">{cards}</div></div></section>
<section id="map"><div class="wrap"><h2>전체 흐름 — 앞에서 막힌 곳이 다음 장으로 이어지는 순서</h2>{flow()}<div class="tbl" style="margin-top:16px"><table><thead><tr><th>장</th><th>제목</th><th>앞에서 막힌 곳</th><th>여기서 배우는 것</th></tr></thead><tbody>{"".join(f"<tr><td>{n}</td><td>{E(t)}</td><td>{E(a)}</td><td>{E(b)}</td></tr>" for n, t, a, b in FLOW2)}</tbody></table></div></div></section>
<section id="cast"><div class="wrap"><h2>등장인물</h2><div class="cast-grid">{"".join(f'<div class="who">{face(k, "e01", pre)}<b>{E(n)}</b><span>{E(d)}</span></div>' for k, n, d in [("doctor","박사","화보집 감독. 질문으로 열고 해석으로 닫는다"),("jupanbot","주판봇","촬영감독. 결과부터 서두르다 틀린다"),("fruitfly","초파리","편집자. 원리부터 의심하고 실험을 권한다"),("x1","X1","대역 모델(1·6장)과 평가단. 한눈에를 본다"),("x2","X2","대역 모델(1·6장)과 평가단. 원리를 본다"),("x3","X3","대역 모델(1·6장)과 평가단. 자연스러움을 본다"),("haru","하루","모델(2·7·8장)과 수식 질문 담당"),("sia","시아","모델(3·7·8장)"),("moa","모아","모델(4·7·8장)"),("teacher","작화선생","모델(5·7·9장)과 그림 쪽 조언"),("tang","탕","대역 배우(9장). 하루의 상대역, 용병 검사"),("miki","미키","대역 배우(9장). 시아의 상대역, 방랑 시인"),("sanghyun","상현","대역 배우(9장). 모아의 상대역, 기사"),("junseo","준서","대역 배우(9장). 작화선생의 상대역, 사냥꾼")])}</div>
<p class="hint">대역 배우 네 명은 <a href="{RV}">AI 손님 방명록</a>의 손님입니다. 실제 사람이 아니라 만들어 낸 인물이고, 모두 성인입니다.</p><h3 style="margin-top:28px">구도 연구용 운동복</h3><p>회색 민소매 운동 상의와 조거 팬츠입니다. 팔과 허리선이 보여 몸의 방향을 읽기 쉽고, 바지에는 옷 주름이 생겨 움직임도 볼 수 있습니다. X1·X2·X3는 타이즈 차림의 대역 모델입니다.</p><div class="cards">{"".join(art(f"ref_{k}_suit", PR[f"ref_{k}_suit"]["alt"], "16/9", PR[f"ref_{k}_suit"]["alt"], pre) for k in ("haru","sia","moa","teacher"))}</div><h3 style="margin-top:28px">용사물 의상과 대역 배우</h3><div class="cards">{"".join(art(f"ref_{k}_role", PR[f"ref_{k}_role"]["alt"], "16/9", PR[f"ref_{k}_role"]["alt"], pre) for k in ("haru","tang","sia","miki","moa","sanghyun","teacher","junseo"))}</div></div></section>
<section id="source"><div class="wrap"><h2>원리와 출처</h2><p>구도의 주제는 <a href="https://ndlsearch.ndl.go.jp/books/R100000002-I028038096">시카타 시요미(シカタシヨミ), 『デジタルイラストの「構図・ポーズ」事典 キャラクターを引き立てる絵作りの秘訣40』, SBクリエイティブ, 2017</a>의 Part 1 구도(p.6~118)를 참고했습니다. 우리말로는 "디지털 일러스트의 구도·포즈 사전, 캐릭터를 돋보이게 하는 그림 만들기의 비결 40"이라는 뜻입니다. 원리만 가져왔고 그림·문장·도식은 옮기지 않았습니다. 이야기, 실험, 숫자, 그림 요청문은 연구실 식구로 새로 만들었습니다.</p><p>책과 다르게 적은 곳도 있습니다. 책은 왼쪽을 앞날, 오른쪽을 지난날로 설명합니다. 오른쪽에서 왼쪽으로 읽는 일본 만화 기준이기 때문입니다. 이 페이지는 한국 기준에 맞춰 <b>오른쪽을 앞날, 왼쪽을 지난날</b>로 바꿔 씁니다. 황금비는 아름다움의 근거가 아니라 흐름을 잡는 길잡이로만 다룹니다.</p><p>실험 속 인물은 여성 실측 비율로 만든 입체 인형을 미리 그려 둔 것입니다. 배경, 자리, 흐림, 자르기, 숫자는 페이지 안에서 바로 계산합니다.</p></div></section>
"""
    write("part2/index.html", s + kg("part2_index", [n[4] for n in KGN]) + foot())
def practice():
    js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
    sel = lambda n: f'<label>{BENCH["ko"][n]} <select name="{n}">' + "".join(f'<option value="{k}">{E(t)}</option>' for k, t in BENCH["opt"][n]) + "</select></label>"
    ms = lambda l: '<h4>미션</h4><ol class="missions">' + "".join(f"<li>{E(x)}</li>" for x in l) + "</ol>"
    bk = lambda l: '<p class="muted">배운 곳 다시 보기: ' + " · ".join(f'<a href="{h}">{E(t)}</a>' for h, t in l) + "</p>"
    f = [FN(P) for P in CHS]
    s = head(f"{S2} 10장 — 실전 연습장", "화보집의 빈 쪽을 채웁니다. 장면 조립소, 한 곳만 고치기, 구도 진단 데스크에서 1~9장을 함께 연습합니다.", "og_p2_10.jpg", "part2/practice.html", pre)
    s += nav([("#build", "장면 조립소"), ("#one", "한 곳만 고치기"), ("#desk2", "구도 진단"), ("#wrap", "마무리")]) + cover("p2_cover_09", [("haru", "e15"), ("jupanbot", "e16"), ("teacher", "e15"), ("fruitfly", "e09")])
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">2부 10장 · 마지막 장</span><h1>실전 연습장 — 화보집의 빈 쪽 채우기</h1><p class="lead">마감은 오늘 저녁, 빈 쪽은 셋입니다. <span style="color:var(--green)">초록 조작판</span>은 주문, <span style="color:var(--blue)">파랑 조작판</span>은 내 결정입니다. 미션은 직접 조작해야 판정됩니다.</p>{BY}</div></header>
<section id="practice2"><div class="wrap"><div class="tabs"><button type="button" data-t="build">장면 조립소</button><button type="button" data-t="one">한 곳만 고치기</button><button type="button" data-t="desk2">구도 진단 데스크</button></div>
<div class="scene" id="build"><h2>장면 조립소 — 네 덩어리로 한 장면 만들기</h2><div class="box"><b>상황</b> — 주문서 세 장이 남았습니다. 자세·구도·화풍과 느낌·세부를 골라 주문에 맞는 문장을 조립하세요. 답은 하나가 아닙니다. 주문과 어긋나는 곳만 '다시'로 표시됩니다.</div>
<div class="panel"><div class="ph"><b>조작판</b><small>초록 = 주문 · 파랑 = 내 결정</small></div><div class="ctrl ctl-env"><label>주문서 <select name="order"><option value="a">표지</option><option value="b">펼침 면</option><option value="c">마지막 쪽</option></select></label><p class="want" style="margin:0;flex:1 1 220px"></p></div>
<div class="ctrl ctl-me"><b style="width:100%">① 자세</b>{sel("pose")}<b style="width:100%">② 구도</b>{sel("cam")}{sel("shot")}{sel("comp")}<b style="width:100%">③ 화풍과 느낌</b>{sel("style")}{sel("mood")}{sel("light")}<b style="width:100%">④ 세부</b>{sel("face")}{sel("fine")}</div>
<div class="board" aria-live="polite"></div><div class="pair"><div class="g1"></div><div class="promptbox"><b>조립된 문장 — 모델은 하루</b><pre aria-live="polite"></pre><button type="button" class="btn cp2">복사하기</button></div></div><p class="hint">미리 보기는 자세, 담는 범위, 기울기, 구도 틀, 바탕색만 보여 줍니다. 카메라 높이와 나머지는 문장으로 나갑니다.</p><div class="talk"></div>{ms(["표지 주문 완성", "펼침 면 주문 완성", "마지막 쪽 주문 완성"])}</div>{bk([(f[7] + "#s1", "8장 네 덩어리"), (f[0] + "#s1", "1장 카메라"), (f[2] + "#s1", "3장 대각선")])}</div>
<div class="scene" id="one"><h2>한 곳만 고치기 — 어느 덩어리부터?</h2><div class="box"><b>상황</b> — 그림이 돌아왔는데 조금씩 아쉽습니다. 통째로 다시 만들지 말고, 가장 먼저 고칠 문장 하나를 고르세요.</div><div class="panel"><div class="ph"><b>돌아온 그림</b><small>한 번에 하나만</small></div><div style="padding:14px"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div><div class="fb" aria-live="polite" style="min-height:3.2em"></div>{ms(["3개 연속 정답", "여덟 그림을 모두 고치기", "틀리지 않고 5개 맞히기"])}</div></div>{bk([(f[7] + "#s1", "8장 고칠 차례"), (f[5] + "#s2", "6장 감정을 맡길 곳"), (f[7] + "#s3", "8장 세부의 방향")])}</div>
<div class="scene" id="desk2"><h2>구도 진단 데스크 — 처음 틀린 곳 맞히기</h2><div class="box"><b>상황</b> — 독자들이 보낸 쪽지입니다. 증상을 읽고 원인을 고르세요. 카메라부터 사람 수까지 배운 차례로 살피면 쉽습니다.</div><div class="panel"><div class="ph"><b>증상 쪽지</b><small>무작위로 들어옵니다</small></div><div style="padding:14px"><p class="sym" style="font-weight:600"></p><div class="opts deskopts"></div><div class="fb" aria-live="polite" style="min-height:3.2em"></div>{ms(["3개 연속 정답", "여덟 원인을 모두 한 번 이상 맞히기", "틀리지 않고 5개 맞히기"])}</div></div>{bk([(f[0], "1장"), (f[1], "2장"), (f[2], "3장"), (f[3], "4장"), (f[4], "5장"), (f[5], "6장"), (f[6], "7장"), (f[7], "8장")])}</div>
<script type="application/json" id="bench-data">{js({k: BENCH[k] for k in ("en", "ko", "order", "who", "base")})}</script><script type="application/json" id="one-data">{js(ONE)}</script><script type="application/json" id="desk-data">{js(DESK)}</script>
</div></section>
<section id="wrap"><div class="wrap"><h2>마무리 — 내 캐릭터의 화보집</h2><div class="box"><p>세 작업대가 묻는 것은 같습니다. <b>이 화면에서 무엇을 가장 먼저 보여 주고 싶은가?</b> 그 답을 정하면 카메라, 자리, 색이 따라옵니다.</p><p><b>실제 그림으로 이어 가기</b> — ① 조립소의 문장을 복사해 그림 생성 AI에 넣습니다. ② <a href="{pre}poses.html">포즈 구조도</a>에서 같은 자세와 앵글의 그림을 내려받아 참고 그림으로 붙입니다. ③ 하루 대신 내 캐릭터의 고정값과 기준 그림을 넣습니다. ④ 가장 크게 어긋난 덩어리 하나만 고쳐 다시 만듭니다.</p><p class="hint">주의할 점: 판정 기준은 원리를 보이기 위한 예시입니다. 어긋난 구도가 더 좋은 그림이 될 때도 있습니다. 그때는 까닭을 말할 수 있으면 됩니다.</p></div>
{T([("doctor", "e19", "화보집 『네 개의 문』, 오늘 인쇄소로 간다. 모두 수고했다."), ("jupanbot", "e19", "제 두루마리는 띠지로 쓰였습니다!"), ("haru", "e19", "다음 책은 여러분의 캐릭터예요.")])}
<div class="next"><a href="{f[8]}">← 9장 특집 촬영</a><a href="index.html">2부 목차로 →</a></div></div></section>
"""
    write("part2/practice.html", s + kg("part2_practice", ["part2/practice.html"]) + foot())
if __name__ == "__main__":
    shutil.copy(os.path.join(ROOT, "build", "js_part2.js"), os.path.join(ROOT, "assets", "part2.js"))
    index(); [chapter(P) for P in CHS]; practice()
    import details; details.run(write, nav, foot)
    import details1; details1.run(write)
    import page_cast2; page_cast2.build(write, nav, foot, CHS)
    import page_home; page_home.build(write, KGN)
    import page_summary; page_summary.build(write)
    import finish; finish.run()
    mp = os.path.join(ROOT, "cover_manifest.json"); m = json.load(open(mp))
    m["images"].update({k: dict(page=v["page"], part=v["part"], alt=B.ALT.get(k, v["alt"]), ready=B.has_img(k)) for k, v in PR.items() if not k.startswith("ref_")})
    m["images"].update({k: dict(page="index.html", part=v["part"], alt=B.ALT.get(k, v["alt"]), ready=B.has_img(k)) for k, v in page_home.JOBS.items()})
    json.dump(m, open(mp, "w"), ensure_ascii=False, indent=1); print("built part2", len(CHS) + 2, "pages")
