# -*- coding: utf-8 -*-
"""첫 화면(index.html): 영화 포스터 형식의 소개 페이지. build2.py가 마지막에 부른다.
새 포스터(assets/img/poster_*.webp)가 있으면 쓰고, 없으면 이미 있는 그림을 잘라 임시로 쓴다. 예전 목차 주소(#source 등)는 part1.html로 잇는다."""
import build as B
from build import E, AUTHOR_URL, REPO, CHARREPO, head, has_img, ALT
from requests_poster import JOBS
from make_requests import PROMPTS
from make_requests2 import PR
import meta18, meta18_p2
# 키: (임시 그림, 자르는 자리)
TMP = {"poster_part1": ("cover_01", "27% 50%"), "poster_part2": ("p2_cover_index", "62% 50%"), "poster_haru": ("b10_1", "50% 0"), "poster_sia": ("b7_2", "50% 0"), "poster_moa": ("b4_2", "50% 0"),
       "poster_teacher": ("f7_fixed", "50% 0"), "poster_doctor": ("b10_3", "50% 0"), "poster_monsters": ("boss_12", "46% 50%"),
       "poster_special": ("q7_3_c", "50% 0"), "poster_haru_tang": ("q9_2_c", "50% 0"), "poster_sia_miki": ("q9_3_e", "50% 0"), "poster_moa_sanghyun": ("q9_4_c", "50% 0"), "poster_teacher_junseo": ("q9_3_c", "50% 50%"), "poster_x123": ("p2_cover_01", "50% 50%"), "poster_crew": ("p2_cover_index", "4% 50%")}
def pic(key, eager=False):
    k, pos = (key, "50% 50%") if has_img(key) else TMP[key]
    alt = ALT.get(k) or (JOBS[key]["alt"] if k == key else (PR.get(k) or PROMPTS[k])["alt"])
    w, h = B.img_wh(k)
    return f'<img src="assets/img/{k}.webp" alt="{E(alt)}" width="{w}" height="{h}" style="object-position:{pos}" ' + ('fetchpriority="high"' if eager else 'loading="lazy"') + ' decoding="async">'
def poster(key, href, top, title, line, foot, cls=""):
    return f'<a class="poster {cls}" href="{href}">{pic(key)}<span class="ptx"><small>{E(top)}</small><b>{E(title)}</b><i>{E(line)}</i><em>{E(foot)}</em></span></a>'
CSS = """<style>
.ph{padding:34px 0 26px}.ph .g{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);gap:44px;align-items:center}
.poster{position:relative;display:block;aspect-ratio:2/3;border-radius:6px;overflow:hidden;background:#101828;color:#fff;text-decoration:none;box-shadow:0 2px 4px rgba(16,24,40,.18),0 16px 34px rgba(16,24,40,.2);transition:transform .25s,box-shadow .25s}
a.poster:hover,a.poster:focus-visible{transform:translateY(-5px);box-shadow:0 4px 8px rgba(16,24,40,.2),0 24px 44px rgba(16,24,40,.28)}
.poster img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ptx{position:absolute;left:0;right:0;bottom:0;padding:16% 18px 20px;text-align:center;background:linear-gradient(to bottom,rgba(10,16,30,0),rgba(10,16,30,.7) 34%,rgba(10,16,30,.88));display:flex;flex-direction:column;gap:5px;word-break:keep-all;text-shadow:0 1px 2px #0a101e,0 0 6px #0a101e,0 0 10px rgba(10,16,30,.8)}
.ptx small{font-size:13px;color:#ffd9a0;font-weight:700}.ptx b{font-size:30px;line-height:1.2;font-weight:700}.ptx i{font-style:normal;font-size:15.5px;line-height:1.5;color:#eef2f8}.ptx em{font-style:normal;font-size:12.5px;color:#c3ccda;margin-top:4px}
.sheet{position:relative;border:1px solid var(--rule);border-radius:6px;background:#fff;box-shadow:0 2px 4px rgba(16,24,40,.12),0 16px 34px rgba(16,24,40,.16);text-align:center;padding:26px 0 22px;word-break:keep-all}
.sheet .tl{font-size:15px;color:var(--orange);font-weight:700;margin:0 16px}.sheet .big{font-size:clamp(40px,11vw,60px);font-weight:700;line-height:1.1;margin:6px 10px 16px;color:var(--navy)}
.sheet img{display:block;width:100%;height:auto}.sheet .names{margin:16px 18px 0;font-weight:700;font-size:15px;line-height:1.7}.sheet .bill{margin:8px 20px 0;font-size:12.5px;line-height:1.7;color:var(--muted)}
.ph h1{margin:6px 0 12px;font-size:clamp(28px,5vw,42px);line-height:1.25;word-break:keep-all}
.ph .go{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0 14px}.ph .go a{flex:1 1 200px;text-align:center;text-decoration:none;font-weight:700;padding:13px 16px;border-radius:10px;border:2px solid var(--navy);color:var(--navy);background:#fff}.ph .go a:first-child{background:var(--navy);color:#fff}
.ph ul{padding-left:20px;margin:0}.ph li{margin:6px 0}
.two,.six{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}.six .ptx b{font-size:25px}.six .ptx i{font-size:14.5px}
.kgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-top:16px}.kcard{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:16px;align-items:center;border:1px solid var(--rule);border-radius:12px;padding:12px;background:#fff;color:inherit;text-decoration:none;transition:box-shadow .2s}.kcard:hover,.kcard:focus-visible{box-shadow:0 8px 22px rgba(16,24,40,.14)}.kcard img{width:100%;height:auto;border-radius:8px;border:1px solid var(--rule)}.kcard.wide{grid-template-columns:minmax(0,1fr);align-content:start}.kcard span{display:flex;flex-direction:column;gap:7px}.kcard small{color:var(--orange);font-weight:700;font-size:14px}.kcard q{font-size:15px;line-height:1.65;word-break:keep-all}.kcard em{font-style:normal;font-weight:700;color:var(--teal);font-size:14.5px}#korean .go{display:flex;margin-top:20px}#korean .go a{text-decoration:none;font-weight:700;padding:13px 20px;border-radius:10px;background:var(--navy);color:#fff}
@media (max-width:860px){.kgrid{grid-template-columns:minmax(0,1fr)}.kcard{grid-template-columns:minmax(0,130px) minmax(0,1fr)}}
.trail h3{margin:26px 0 12px}.trail h3:first-of-type{margin-top:8px}
.credits{text-align:center;word-break:keep-all}.credits dl{display:grid;grid-template-columns:1fr 1fr;gap:9px 22px;max-width:720px;margin:0 auto}.credits dt{text-align:right;color:var(--muted)}.credits dd{text-align:left;margin:0;font-weight:700}.credits p{max-width:720px;margin:18px auto 0;font-size:15px}
.kgbox>summary{cursor:pointer;font-weight:700;padding:14px 0}
@media (max-width:860px){.ph .g{grid-template-columns:minmax(0,1fr);gap:26px}.sheet{max-width:440px;width:100%;margin:0 auto}.poster.main{width:100%;max-width:440px;margin:0 auto}.two,.six{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.two .poster:nth-child(3){grid-column:1/-1;justify-self:center;width:calc(50% - 6px)}.ptx{padding:18% 9px 12px}.two .ptx b,.six .ptx b{font-size:19px}.two .ptx i,.six .ptx i{font-size:13px;line-height:1.45}.ptx em,.ptx small{font-size:12px}.credits dl{gap:9px 14px}}
@media (prefers-reduced-motion:reduce){.poster{transition:none}a.poster:hover{transform:none}}
</style>
<script>(function(){function go(){var h=location.hash;if(/^#(source|parts|tools|books|bracket|map|cast)$/.test(h))location.replace('part1.html'+h);}go();addEventListener('hashchange',go);})();</script>
"""
TITLE, TAG = "네 개의 문", "몸으로 열고, 화면으로 남긴다"
NAMES = "하루 · 시아 · 모아 · 작화선생 · 박사"
def main_poster():
    if has_img("poster_main_film"):
        return f'<div class="poster main">{pic("poster_main_film", True)}<span class="ptx"><small>{TAG}</small><b style="font-size:46px">{TITLE}</b><i>{NAMES}</i><em>그리고 몬스터 주판봇 · 초파리</em></span></div>'
    w, h = B.img_wh("cover_index")
    return (f'<div class="sheet"><p class="tl">{TAG}</p><p class="big">{TITLE}</p><img src="assets/img/cover_index.webp" alt="{E(PROMPTS["cover_index"]["alt"])}" width="{w}" height="{h}" fetchpriority="high" decoding="async">'
            f'<img src="assets/img/p2_cover_index.webp" alt="{E(ALT.get("p2_cover_index") or PR["p2_cover_index"]["alt"])}" width="{B.img_wh("p2_cover_index")[0]}" height="{B.img_wh("p2_cover_index")[1]}" decoding="async"><p class="names">{NAMES}<br>그리고 몬스터 주판봇 · 초파리</p><p class="bill">대역 모델 X1 · X2 · X3<br>대역 배우 탕 · 니시우치 미키 · 박상현 · 조준서<br>글 안상선 · (주)M-Robo<br>연구실 특별편 · 그리기와 렌더링 열여덟 번째 편</p></div>')
def korean():
    import ko_prompts as K
    from make_requests import PARTS
    from make_requests2 import CHS
    o = ""
    for k in sorted(K.TESTED, key=lambda k: B.img_wh("ko_" + k)[0] > B.img_wh("ko_" + k)[1]):
        P = next(p for p in PARTS + CHS if any(x["key"] == k for x in p["steps"])); n = "ko_" + k; w, h = B.img_wh(n)
        o += f'<a class="kcard{" wide" if w > h else ""}" href="ko_en.html#{k}"><img src="assets/img/{n}.webp" alt="한글 프롬프트로 만든 그림 — {E(K.D[k]["alt"])}" width="{w}" height="{h}" loading="lazy" decoding="async"><span><small>{"1부" if k[0] == "b" else "2부"} {P["no"]}장 {E(P["short"])}</small><q>{E(K.KO[k][0])}</q><em>영어판과 견주기 →</em></span></a>'
    return f'<section id="korean"><div class="wrap"><h2>한글 프롬프트로 그린 그림</h2><p>영어를 몰라도 됩니다. 아래 그림 여덟 장은 <b>한글로 적은 문장</b>과 캐릭터 참고 그림을 그림 AI에 건네 만들었습니다. 그림 옆에는 장면을 적은 줄만 옮겨 두었습니다.</p><div class="kgrid">{o}</div><div class="go"><a href="ko_en.html">한글 프롬프트 전체 문장과 영어판 견주기 →</a></div></div></section>'
def tcard(href, th, alt, title, d):
    return f'<a class="thumbcard" href="{href}"><picture><source srcset="assets/thumb/{th}_still.webp" media="(prefers-reduced-motion: reduce)"><img src="assets/thumb/{th}.webp" alt="{E(alt)}" width="720" height="405" loading="lazy"></picture><span><b>{E(title)} →</b>{E(d)}</span></a>'
A1 = "그림이 바뀔 때마다 뼈대가 겹치고 자세, 카메라, 구도 등 열 항목에 차례로 불이 들어오는 움직이는 그림"
def build(write, KGN):
    t = "네 개의 문 — 구조 먼저 그리기 연구실 18"
    s = head(t, "연구소 식구와 몬스터가 출연하는 그리기 해설 두 편. 1부에서 포즈와 격투로 몸을, 2부에서 카메라와 구도로 화면을 배우고 그림 AI에 건네는 문장으로 옮깁니다.", "og_home.jpg", "").replace("</head>", CSS + "</head>", 1)
    s += '<nav class="top"><div class="row"><a class="logo" href="index.html">네 개의 문 <i>· 그리기 연구실 18</i></a><div class="links">' + "".join(f'<a href="{h}">{x}</a>' for h, x in [("part1.html", "1부 목차"), ("part2/index.html", "2부 목차"), ("#films", "두 편과 특집"), ("#players", "1부 출연"), ("#players2", "2부 출연"), ("#korean", "한글 프롬프트"), ("#trailer", "예고편"), ("#credits", "엔딩 크레딧")]) + "</div></div></nav>\n"
    s += f"""<header class="ph"><div class="wrap"><div class="g">{main_poster()}
<div><span class="kicker">구조 먼저 그리기 연구실 18 · {TITLE}</span><h1>두 편으로 배우는<br>포즈와 구도</h1>
<p class="lead">연구실 지하 격투장에 문이 네 개 있습니다. 몬스터 주판봇과 초파리가 그 문을 지킵니다. 식구들은 대련하며 자세의 원리를 익히고, 그 원리로 문을 하나씩 엽니다. 대회가 끝나자 이번에는 화보집 주문이 들어옵니다.</p>
<div class="go"><a href="part1.html">1부 보기 · 포즈와 격투</a><a href="part2/index.html">2부 보기 · 구도와 프롬프트</a></div>
<h2 style="font-size:20px;margin:22px 0 6px">처음 오신 분께 — 세 줄 요약</h2><ul><li><b>무엇을</b>: 1부에서 몸을, 2부에서 화면을 배우고 그림 AI에 건네는 문장으로 옮깁니다.</li><li><b>왜 알아야 하나</b>: 어디가 어색한지 알아야 그곳만 골라 고칠 수 있습니다.</li><li><b>어디에 쓰나</b>: 캐릭터 그림, 만화의 큰 장면, 포스터, AI 그림 고르기에 씁니다.</li></ul>
<p class="muted" style="margin-top:12px">그림 실력이나 코드를 몰라도 됩니다. 한 편에 두 시간 반쯤 걸리고, 어느 편을 먼저 봐도 됩니다. 배운 것만 모아 보거나 수업에 쓰려면 <a href="summary.html">요약표와 수업 안내</a>로 가세요.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a></p></div></div></div></header>
<section id="films"><div class="wrap"><h2>두 편과 특집 한 편</h2><div class="two">
{poster("poster_part1", "part1.html", "1부 · 본편", "포즈·격투 편", "다치게 하지 않는다. 포즈로 겨룬다.", "열두 장과 연습장 · 두 시간 반")}
{poster("poster_part2", "part2/index.html", "2부 · 촬영 현장", "구도·프롬프트 편", "대회는 끝났다. 이제 카메라가 돈다.", "아홉 장과 연습장 · 두 시간 반")}
{poster("poster_special", "part2/09_close_up.html", "2부 · 특집 촬영", "거리가 0이 되는 순간", "손끝, 포옹, 키스. 화면은 얼마나 다가갈까.", "2부 9장")}</div></div></section>
<section id="players"><div class="wrap"><h2>1부 출연 — 매트 위의 다섯 사람과 몬스터</h2><p class="muted">포스터를 누르면 그 인물이 원리를 보여 주는 장으로 갑니다.</p><div class="six">
{poster("poster_haru", "01_contrapposto.html", "실험조수", "하루", "차렷 자세부터 버린다", "1부 1장 콘트라포스토")}
{poster("poster_sia", "02_s_curve.html", "인턴", "시아", "말 대신 곡선으로 답한다", "1부 2장 S자")}
{poster("poster_moa", "04_overpers.html", "인턴", "모아", "주먹은 가까울수록 크다", "1부 4장 과장 원근")}
{poster("poster_teacher", "05_silhouette.html", "그림 스승", "작화선생", "그림자만 보아도 알게 한다", "1부 5장 실루엣")}
{poster("poster_doctor", "03_joints.html", "연구실 책임자", "박사", "관절은 거짓말을 못 한다", "1부 3장 관절과 근육")}
{poster("poster_monsters", "12_failure_lab.html#boss", "몬스터", "주판봇과 초파리", "문을 열고 싶다면 이겨 보라", "1부 12장 마지막 전투")}</div></div></section>
<section id="players2"><div class="wrap"><h2>2부 출연 — 카메라 앞과 뒤</h2><p class="muted">특집 촬영의 네 쌍과 대역 모델, 촬영팀입니다. 하루, 시아, 모아, 작화선생의 상대역은 대역 배우가 맡습니다.</p><div class="six">
{poster("poster_haru_tang", "part2/09_close_up.html#s2", "용사와 용병", "하루 · 탕", "두 모양이 하나가 된다", "2부 9장 2단계 포옹")}
{poster("poster_sia_miki", "part2/09_close_up.html#s3", "그림자 검사와 방랑 시인", "시아 · 미키", "눈이 그치기 전에", "2부 9장 3단계 키스의 세 순간")}
{poster("poster_moa_sanghyun", "part2/09_close_up.html#s4", "치유사와 기사", "모아 · 상현", "가까울수록 고개를 든다", "2부 9장 4단계 눈높이")}
{poster("poster_teacher_junseo", "part2/09_close_up.html#s3", "마법사와 사냥꾼", "작화선생 · 준서", "해가 지면 윤곽만 남는다", "2부 9장 3단계 키스의 세 순간")}
{poster("poster_x123", "part2/01_camera.html", "대역 모델", "X1 · X2 · X3", "카메라가 움직이면 이야기가 바뀐다", "2부 1장 카메라")}
{poster("poster_crew", "part2/index.html#cast", "촬영팀", "박사 · 주판봇 · 초파리", "감독, 촬영, 편집", "2부 등장인물")}</div></div></section>
{korean()}
<section id="trailer" class="trail"><div class="wrap"><h2>예고편 — 자료실 여섯 곳</h2><h3>1부 · 몸</h3><div class="thumbs">
{tcard("poses.html", "p1_poses", "발차기와 뛰어오르기 같은 자세를 인형과 뼈대가 이어서 보여 주는 움직이는 그림", "포즈 구조도", "자세 28개를 돌려 보고 문장으로 옮깁니다.")}{tcard("cast.html", "p1_cast", "식구들의 그림 위로 세로선이 지나가며 뼈대가 겹쳐지는 움직이는 그림", "겹쳐 보기", "식구들의 그림에 뼈대를 겹쳐 봅니다.")}{tcard("gallery.html", "p1_gallery", A1, "그림 모아 보기", "그림 86장을 열 가지로 나눠 읽습니다.")}</div>
<h3>2부 · 화면</h3><div class="thumbs">
{tcard("part2/poses.html", "poses", "카메라가 돌면서 구도 선과 뼈대가 함께 움직이는 그림", "구도 구조도", "구도 30가지를 세워 돌려 봅니다.")}{tcard("part2/cast.html", "cast", "식구들의 그림 위로 세로선이 지나가며 뼈대와 구도 선이 겹쳐지는 움직이는 그림", "구도 겹쳐 보기", "같은 구도를 식구들의 그림으로 봅니다.")}{tcard("part2/gallery.html", "gallery", A1, "그림 모아 보기", "그림 91장을 열 가지로 나눠 읽습니다.")}</div></div></section>
<section id="credits"><div class="wrap credits"><h2>엔딩 크레딧</h2><dl>
<dt>출연</dt><dd>하루, 시아, 모아, 작화선생, 박사</dd><dt>몬스터</dt><dd>주판봇, 초파리</dd><dt>길 안내와 평가단</dt><dd>X1, X2, X3</dd>
<dt>하루의 상대역(대역)</dt><dd>탕</dd><dt>시아의 상대역(대역)</dt><dd>니시우치 미키</dd><dt>모아의 상대역(대역)</dt><dd>박상현</dd><dt>작화선생의 상대역(대역)</dt><dd>조준서</dd>
<dt>2부 감독</dt><dd>박사</dd><dt>2부 촬영</dt><dd>주판봇</dd><dt>2부 편집</dt><dd>초파리</dd><dt>글</dt><dd>안상선 ((주)M-Robo 대표)</dd></dl>
<p><b>참고 도서</b><br><a href="https://ndlsearch.ndl.go.jp/books/R100000002-I028038096">시카타 시요미(シカタシヨミ), 『デジタルイラストの「構図・ポーズ」事典 キャラクターを引き立てる絵作りの秘訣40』, SBクリエイティブ, 2017</a><br>원리만 참고했고 그림·문장·도식은 옮기지 않았습니다. 자세한 출처는 <a href="part1.html#source">1부</a>와 <a href="part2/index.html#source">2부</a>에 있습니다.</p>
<p class="muted">영화 포스터 형식으로 꾸민 해설 사이트이며, 실제 영화가 아닙니다. 등장인물은 모두 만들어 낸 성인이고, 대역 배우 네 명은 <a href="https://adminmrobo.github.io/ahn_boat_reviewer_lab/">AI 손님 방명록</a>의 손님입니다.</p></div></section>
<div class="wrap"><details class="kgbox"><summary>지식 색인과 온톨로지·서지 꾸러미 펼치기</summary></div>
"""
    KG1 = [(i, ty, ko, en, B.PG[n], "#s%d" % st if isinstance(st, int) else "#" + st, d) for i, ty, ko, en, n, st, d in meta18.K]
    ids = {x[0] for x in KG1}
    B.KG = KG1 + [x for x in KGN if x[0] not in ids]; B.KG_EDGES = meta18.EDGES + meta18_p2.EDGES2
    seen = set(); B.REFS = [dict(r, title=r["title"].replace("Part 2 포즈 p.119~170", "Part 1 구도, Part 2 포즈")) for r in meta18.REFS + meta18_p2.REFS2 if not (r["id"] in seen or seen.add(r["id"]))]
    B.SERIES, B.DATE = "구조 먼저 그리기 연구실 18", "2026-12-24"
    s = s.replace('펼치기</summary></div>\n', '펼치기</summary>' + B.kg_block("index", sorted({x[4] for x in B.KG})) + '</details></div>\n')
    s += f"""<footer><div class="wrap"><p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다. 캐릭터 그림: <a href="{CHARREPO}">fruitfly-lab-expressions</a>.</p>
<p>글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · 2026-12-24 · v1.0</p>
<p><a href="summary.html">요약표와 수업 안내</a> · <a href="part1.html">1부 목차</a> · <a href="part2/index.html">2부 목차</a> · <a href="practice/index.html">1부 연습장</a> · <a href="part2/practice.html">2부 연습장</a> · <a href="{REPO}">저장소</a></p></div></footer>
<script src="assets/panels.js"></script></body></html>
"""
    write("index.html", s); print("built home, posters", sum(has_img(k) for k in JOBS), "/", len(JOBS))
