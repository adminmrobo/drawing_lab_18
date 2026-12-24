# -*- coding: utf-8 -*-
"""요약표와 수업 안내(summary.html). 각 장의 정리 표를 한곳에 모으고, 강의에 쓰는 차례를 제안한다."""
import build as B
from build import E, AUTHOR_URL, REPO, head
from make_requests import PARTS
from make_requests2 import CHS
WEEKS = [("1", "첫 화면, 1부 1장", "두 선을 반대로 기울이기", "내 사진에서 어깨선과 골반선 긋기"), ("2", "1부 2·3장", "S자, 관절과 근육", "꺾인 관절 찾기"), ("3", "1부 4·5장", "과장 원근, 실루엣", "내 그림을 검게 칠해 보기"), ("4", "1부 6장", "무게중심", "일어서는 동작 관찰하기"), ("5", "1부 7·8장", "머리와 옷, 감정 포즈", "표정 없이 감정 전하기"), ("6", "1부 9·10장", "액션, 필살기", "세 순간 가운데 하나 고르기"), ("7", "1부 11·12·13장", "마법, 실패 실험실, 연습장", "진단 데스크 미션"), ("8", "중간 과제 발표", "한 가지만 바꾼 A·B 두 장", "무엇이 달라졌는지 말하기"),
         ("9", "2부 1·2장", "카메라, 큰 모양", "같은 물건을 세 높이에서 찍기"), ("10", "2부 3·4장", "화면 나누기, 눈길 이끌기", "좋아하는 포스터에 선 긋기"), ("11", "2부 5·6장", "깊이와 자르기, 담는 범위", "사진 한 장을 다섯 범위로 자르기"), ("12", "2부 7장", "두 사람, 세 사람, 여럿", "세 얼굴의 높이 다르게 두기"), ("13", "2부 8장", "네 덩어리로 나눠 적기", "내 문장을 네 덩어리로 가르기"), ("14", "2부 10장(9장은 선택)", "실전 연습장", "한 곳만 고치기 미션"), ("15", "기말 과제 발표", "내 캐릭터의 영화 포스터 한 장", "자세와 구도를 고른 까닭 말하기")]
def rows(L, pre, tag):
    o = ""
    for P in L:
        f = P["file"] if not P["file"].startswith("part2/") else P["file"]
        for i, (a, b, c) in enumerate(P["summary"]):
            o += "<tr>" + (f'<th rowspan="{len(P["summary"])}" scope="rowgroup"><a href="{f}">{P["no"]}장 <br>{E(P["short"])}</a></th>' if i == 0 else "") + f"<td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>"
    return f'<div class="tbl"><table class="sumt"><thead><tr><th>장</th><th>주제</th><th>한 줄</th><th>작업에서는</th></tr></thead><tbody>{o}</tbody></table></div>'
def build(write):
    s = head("요약표와 수업 안내 — 구조 먼저 그리기 연구실 18", "포즈와 구도 두 부에서 배운 것을 표 두 장으로 모으고, 15주 수업과 두 시간 특강에 쓰는 차례를 제안합니다.", "og_home.jpg", "summary.html")
    s = s.replace("</head>", "<style>@page{size:A4 portrait;margin:14mm 12mm}.sumt th[scope]{min-width:86px;vertical-align:top;text-align:left}.sumt td:nth-last-child(3){white-space:nowrap}@media (max-width:600px){.sumt,.sumt tbody{display:block}.sumt thead{display:none}.sumt tr{display:block;border-bottom:1px solid var(--rule);padding:8px 0}.sumt th[scope],.sumt td{display:block;border:0;padding:2px 10px}.sumt th[scope]{margin:6px 0;padding:8px 10px}.sumt th br{display:none}.sumt td:nth-last-child(3){font-weight:700;color:var(--navy)}.sumt td:last-child{color:var(--muted)}.sumt td:last-child:before{content:'작업에서는 · '}}@media print{nav.top,footer,#prog,.noprint{display:none!important}.sumt{font-size:10.5pt}tr{break-inside:avoid}}</style></head>", 1)
    s += '<nav class="top"><div class="row"><a class="logo" href="index.html">네 개의 문 <i>· 그리기 연구실 18</i></a><div class="links">' + "".join(f'<a href="{h}">{x}</a>' for h, x in [("#order", "고치는 순서"), ("#t1", "1부 요약"), ("#t2", "2부 요약"), ("#class", "수업 안내"), ("part1.html", "1부 목차"), ("part2/index.html", "2부 목차")]) + "</div></div></nav>\n"
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">18 · 한눈에 보기</span><h1>요약표와 수업 안내</h1><p class="lead">작업하다가 다시 찾아볼 것만 표로 모았습니다. 배운 순서대로 읽으려면 목차로 가세요.</p>
<p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · 2026-12-24 · v1.0</p><p class="noprint"><button type="button" class="btn" onclick="print()">인쇄하기</button></p></div></header>
<section id="order"><div class="wrap"><h2>그림이 어색할 때 살피는 순서</h2><p>위에서부터 보다가 <b>처음 걸리는 줄 하나만</b> 고치고 다시 봅니다.</p>
<div class="tbl"><table><thead><tr><th>차례</th><th>몸 (1부 12장)</th><th>화면 (2부 10장)</th></tr></thead><tbody><tr><td>1</td><td>기울기와 곡선</td><td>카메라 높이와 거리</td></tr><tr><td>2</td><td>관절과 원근</td><td>큰 모양과 인물의 자리</td></tr><tr><td>3</td><td>무게</td><td>눈길이 가는 곳</td></tr><tr><td>4</td><td>흐름과 감정</td><td>겹침, 흐림, 자르는 곳</td></tr><tr><td>5</td><td>효과와 캐릭터 고정값</td><td>담는 범위와 사람 수</td></tr></tbody></table></div></div></section>
<section id="t1"><div class="wrap"><h2>1부 요약 — 몸</h2><p class="muted">각도와 배율의 구간은 원리를 보이기 위한 예시값입니다. 화풍에 따라 달라집니다.</p>{rows(PARTS, "", 1)}</div></section>
<section id="t2"><div class="wrap"><h2>2부 요약 — 화면</h2>{rows(CHS, "part2/", 2)}</div></section>
<section id="class"><div class="wrap"><h2>수업 안내</h2><p>대학생과 성인 수업을 생각하고 만든 차례입니다. 한 장을 읽는 데 10분 안팎이고(1분에 500자 기준), 실험과 퀴즈를 하면 조금 더 걸립니다. 남는 시간은 활동과 발표에 씁니다.</p>
<h3>15주 수업(예시)</h3><div class="tbl"><table><thead><tr><th>주</th><th>읽을 곳</th><th>배우는 것</th><th>활동</th></tr></thead><tbody>{"".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in w) + "</tr>" for w in WEEKS)}</tbody></table></div>
<h3>두 시간 특강(예시)</h3><ol><li>1부 1장: 두 선을 반대로 기울이기 (25분)</li><li>1부 5장: 검게 칠해 보기 (25분)</li><li>2부 1장: 카메라 높이 바꾸기 (25분)</li><li>2부 8장: 네 덩어리로 나눠 적고 한 곳만 고치기 (30분)</li><li>서로의 그림에서 처음 걸리는 줄 찾기 (15분)</li></ol>
<h3>미리 알아 둘 것</h3><ul><li><b>2부 9장은 드라마의 포옹과 키스 장면을 다룹니다.</b> 등장인물은 모두 성인입니다. 수업 성격에 맞지 않으면 건너뛰어도 8장에서 10장으로 바로 이어집니다. 5장 4단계에는 수영장 배경의 수영복 그림이 한 장 있습니다.</li><li>대련 점수와 평가단 점수는 이야기 속 숫자입니다. 학생의 그림을 채점하는 기준으로 쓰지 마세요.</li><li>그림 AI의 결과는 매번 다릅니다. 과제는 그림의 완성도보다 <b>무엇을 바꾸었고 무엇이 달라졌는지 설명하는 힘</b>을 보는 편이 좋습니다.</li><li>그림 AI를 쓸 수 없는 교실에서는 실험과 퀴즈, 연습장만으로 진행할 수 있습니다.</li></ul>
<h3>프롬프트를 한글로 써도 될까</h3><p>써도 됩니다. 실습의 45장면을 두 언어로 만들어 <a href="ko_en.html">나란히 견주어 보았습니다</a>. 네 장에서는 배우려던 점이 어긋났습니다. 사람 수나 화면에 담을 범위를 또렷하게 한 줄 더 적자 그중 세 장이 바로잡혔습니다.</p>
<h3>독자에게 시험해 보기</h3><p>실제 독자가 어디에서 막히는지 알고 싶다면 <a href="reader_test.html">독자 시험지</a>를 인쇄해 쓰세요. 다섯 사람, 한 사람에 25분입니다.</p>
<h3>과제를 볼 때 묻는 것(예시)</h3><div class="tbl"><table><thead><tr><th>묻는 것</th><th>부족함</th><th>알맞음</th><th>뛰어남</th></tr></thead><tbody><tr><td>한 가지만 바꾸었나</td><td>여러 곳이 한꺼번에 바뀜</td><td>한 가지만 바뀜</td><td>그 한 가지를 고른 까닭까지 말함</td></tr><tr><td>원리와 이어지나</td><td>"멋있어졌다"</td><td>배운 낱말로 설명함</td><td>다른 그림에도 같은 원리를 씀</td></tr><tr><td>결과를 의심했나</td><td>나온 대로 냄</td><td>어긋난 곳을 하나 찾음</td><td>찾은 곳을 고치고 다시 견줌</td></tr></tbody></table></div></div></section>
<footer><div class="wrap"><p>원리의 출처는 <a href="part1.html#source">1부</a>와 <a href="part2/index.html#source">2부</a>에 있습니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">첫 화면</a> · <a href="part1.html">1부 목차</a> · <a href="part2/index.html">2부 목차</a> · <a href="practice/index.html">1부 연습장</a> · <a href="part2/practice.html">2부 연습장</a> · <a href="{REPO}">저장소</a></p></div></footer>
<script src="assets/panels.js"></script></body></html>
"""
    write("summary.html", s); reader(write); koen(write); print("built summary, reader_test, ko_en")
TASK = [("첫 화면을 30초만 보고 화면을 가립니다. 무엇을 배우는 곳인지 말해 달라고 합니다.", "몸(포즈)과 화면(구도), 두 가지를 말한다", "index.html", "첫 화면"),
        ("1부 1장의 실험 1-1에서 세 점검이 모두 초록이 되게 합니다. 5분까지 기다립니다.", "막대 두 개와 무게 실은 발을 바꿔 셋을 모두 맞힌다", "01_contrapposto.html#s1", "1부 1장"),
        ("같은 단계의 확인 퀴즈를 풀고, 왜 그 답인지 자기 말로 설명합니다.", "무게를 실은 쪽 골반이 올라간다고 말한다", "01_contrapposto.html#s1", "1부 1장"),
        ("'사람을 우뚝해 보이게 하려면 카메라를 어디에 둘까?'의 답을 찾습니다. 어디로 가는지는 알려 주지 않습니다. 3분까지 기다립니다.", "2부 1장이나 요약표를 찾아 '낮게, 가까이'를 말한다", "part2/01_camera.html", "2부 1장"),
        ("1부 4장 실습 1의 A와 B 그림을 보고 무엇이 달라졌는지 말합니다.", "주먹의 크기(원근)가 달라졌다고 말한다", "04_overpers.html#make1", "1부 4장")]
ASK = ["글자가 읽기 편했다", "낱말이 어렵지 않았다", "실험에서 무엇을 해야 하는지 알았다", "배운 것을 내 그림에 써 볼 수 있겠다", "다음 장도 읽고 싶다"]
def reader(write):
    s = head("독자 시험지 — 구조 먼저 그리기 연구실 18", "실제 독자 다섯 명에게 25분 동안 써 보게 하고 막히는 곳을 찾는 인쇄용 시험지입니다.", "og_home.jpg", "reader_test.html")
    s = s.replace("</head>", "<style>@page{size:A4 portrait;margin:14mm 12mm}.rt td.blank{min-width:44px;height:44px}.rt td.wide{width:62%!important}@media print{nav.top,footer,#prog,.noprint{display:none!important}body{font-size:10.5pt}section{padding:8px 0!important}tr{break-inside:avoid}}</style></head>", 1)
    s += '<nav class="top"><div class="row"><a class="logo" href="index.html">네 개의 문 <i>· 그리기 연구실 18</i></a><div class="links"><a href="#how">진행 방법</a><a href="#sheet">기록지</a><a href="#read">결과 읽기</a><a href="summary.html">요약표와 수업 안내</a></div></div></nav>\n'
    B5 = '<td class="blank"></td>' * 5
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">18 · 독자 시험</span><h1>독자 시험지</h1><p class="lead">페르소나 검사는 만들어 낸 독자로 했습니다. 이 종이는 <b>진짜 독자</b>가 어디에서 멈추는지 보려고 만들었습니다. 다섯 사람, 한 사람에 25분이면 됩니다.</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · 2026-12-24 · v1.0</p><p class="noprint"><button type="button" class="btn" onclick="print()">인쇄하기</button></p></div></header>
<section id="how"><div class="wrap"><h2>진행 방법</h2><ol><li>그림이나 AI를 처음 접하는 성인 다섯 명을 부릅니다. 세 명은 휴대폰, 두 명은 컴퓨터로 봅니다.</li><li>"사람이 아니라 페이지를 시험합니다. 막히면 페이지 탓입니다"라고 먼저 말합니다.</li><li>과제를 하나씩 읽어 주고, 생각을 소리 내어 말해 달라고 합니다. 도와주지 않고 기다립니다.</li><li>멈추거나 되돌아간 곳을 독자의 말 그대로 적습니다.</li><li>이름과 연락처는 적지 않습니다. 독자 1, 독자 2처럼 번호만 씁니다. 녹음하려면 먼저 허락을 받습니다.</li></ol></div></section>
<section id="sheet"><div class="wrap"><h2>기록지</h2><p>혼자 해내면 ○, 힌트를 주면 △, 못 하면 ×를 적습니다.</p><div class="tbl"><table class="rt"><thead><tr><th>과제</th><th>해낸 것으로 보는 기준</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody>{"".join(f'<tr><td><b>{i}.</b> {E(a)} <a class="noprint" href="{h}">{n} 열기</a></td><td>{E(b)}</td>{B5}</tr>' for i, (a, b, h, n) in enumerate(TASK, 1))}</tbody></table></div>
<h3>끝나고 묻는 것 (1 전혀 아니다 ~ 5 매우 그렇다)</h3><div class="tbl"><table class="rt"><thead><tr><th>문장</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead><tbody>{"".join(f"<tr><td>{E(q)}</td>{B5}</tr>" for q in ASK)}</tbody></table></div>
<h3>멈춘 곳과 독자의 말</h3><div class="tbl"><table class="rt"><thead><tr><th>독자</th><th>쪽과 단계</th><th>한 말, 한 행동</th></tr></thead><tbody>{'<tr><td class="blank"></td><td class="blank"></td><td class="blank wide"></td></tr>' * 6}</tbody></table></div></div></section>
<section id="read"><div class="wrap"><h2>결과 읽기</h2><ul><li>한 과제에서 다섯 명 가운데 <b>두 명 이상</b>이 △나 ×면 그 자리를 먼저 고칩니다.</li><li>한 명만 막혔으면 기록해 두고, 다음 시험에서 다시 나오는지 봅니다.</li><li>고친 뒤에는 다른 사람에게 같은 과제를 다시 줍니다. 한 번 본 사람은 이미 길을 압니다.</li><li>다섯 명은 막히는 곳을 찾기에 알맞은 수입니다. "독자의 80%가 좋아한다"처럼 비율을 말하기에는 모자랍니다.</li></ul><p>기록지를 사진으로 찍어 두면, 다음 수정 때 그대로 근거로 쓸 수 있습니다.</p></div></section>
<footer><div class="wrap"><p><a href="index.html">첫 화면</a> · <a href="summary.html">요약표와 수업 안내</a> · <a href="part1.html">1부 목차</a> · <a href="part2/index.html">2부 목차</a> · <a href="{REPO}">저장소</a></p></div></footer><script src="assets/panels.js"></script></body></html>
"""
    write("reader_test.html", s)

def koen(write):
    import ko_prompts as K
    N = {"b": "1부", "q": "2부"}; cards = ""; last = ""; jump = {"b": "", "q": ""}
    for k, (a, b) in K.TESTED.items():
        P = next(p for p in PARTS + CHS if any(x["key"] == k for x in p["steps"])); d = K.D[k]; f = P["file"]
        im = lambda key, t: '<figure><img src="assets/img/%s.webp" alt="%s 문장으로 만든 그림 — %s" width="%d" height="%d" loading="lazy" decoding="async"><figcaption>%s 문장</figcaption></figure>' % (key, t, E(d["alt"]), *B.img_wh(key), t)
        if f != last:
            cards += f'<h3 class="kch" id="c-{k[:k.index("_")]}">{N[k[0]]} {P["no"]}장 {E(P["short"])}</h3>'; jump[k[0]] += f'<a href="#c-{k[:k.index("_")]}">{P["no"]}장 {E(P["short"])}</a>'; last = f
        cards += f'<article class="ke" id="{k}"><h4>{E(d["alt"].split(" — ")[-1])}</h4><div class="kepair">{im(k, "영어")}{im("ko_" + k, "한글")}</div><p><b>같은 점</b> {E(a)}<br><b>다른 점</b> {E(b)}</p><details class="kfull"><summary>이 그림을 만든 한글 프롬프트 전체</summary><pre>{E(K.ko_a(k))}</pre><button type="button" class="btn copy">복사하기</button></details><p><a href="{f}#make">이 실습의 문장 보기 →</a></p></article>'
    s = head("한글 프롬프트로 그리기, 영어판과 견주기 — 구조 먼저 그리기 연구실 18", "같은 장면을 영어와 한글로 적어 그림 AI에 건네고, 45쌍을 나란히 놓아 무엇이 같고 다른지 봅니다.", "og_home.jpg", "ko_en.html")
    s = s.replace("</head>", "<style>.fh{margin:0 0 10px;font-size:18px;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center}.fh small{color:var(--muted);font-weight:500;font-size:14px}.fh span{font-size:13px;border-radius:999px;padding:3px 10px;background:#dff3ea;color:#0b6b4a}.fh span.half{background:#fff0d6;color:#7a5600}.tblwrap{margin:16px 0}.kjump{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 16px}.kjump a{border:1px solid var(--rule);border-radius:999px;padding:7px 13px;text-decoration:none;font-size:14.5px;background:#fff}.kch{margin:44px 0 0;font-size:22px;color:var(--navy)}.ke h4{margin:0 0 10px;font-size:17px;word-break:keep-all}.ke,.kch{scroll-margin-top:70px}.ke{margin:34px 0;padding-top:18px;border-top:1px solid var(--rule)}.kfull{margin:12px 0}.kfull summary{cursor:pointer;font-weight:700;color:var(--teal)}.kfull pre{white-space:pre-wrap;word-break:keep-all;background:#16202c;color:#e8edf4;border-radius:8px;padding:14px;font-size:14px;line-height:1.7}.kepair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;align-items:start;max-width:900px}.kepair figure{margin:0}.kepair img{width:100%;height:auto;border:1px solid var(--rule);border-radius:8px}</style></head>", 1)
    s += '<nav class="top"><div class="row"><a class="logo" href="index.html">네 개의 문 <i>· 그리기 연구실 18</i></a><div class="links"><a href="#find">알게 된 것</a><a href="#miss">고치기 전과 후</a><a href="#pairs">45쌍</a><a href="summary.html">요약표와 수업 안내</a><a href="part2/08_breakdown.html">2부 8장 나눠 적기</a></div></div></nav>\n'
    fixed = ""
    for k, (t, w, r, ok) in K.FIXED.items():
        fi = lambda n, c: '<figure><img src="assets/img/%s.webp" alt="%s — %s" width="%d" height="%d" loading="lazy" decoding="async"><figcaption>%s</figcaption></figure>' % (n, c, E(K.D[k]["alt"]), *B.img_wh(n), c)
        fixed += f'<article class="ke" id="fix-{k}"><h3 class="fh">{E(t)} <small>{N[k[0]]} {k[1]}장</small><span class="{"ok" if ok else "half"}">{"바로잡힘" if ok else "일부만 바로잡힘"}</span></h3><div class="kepair">{fi("ko_" + k, "고치기 전")}{fi("kofix_" + k, "고친 뒤")}</div><p><b>새로 적은 말</b> "{E(w)}"<br><b>결과</b> {E(r)}</p><details class="kfull"><summary>고친 한글 프롬프트 전체</summary><pre>{E(K.ko_fix(k))}</pre><button type="button" class="btn copy">복사하기</button></details><p><a href="#{k}">영어판과 견주기 →</a></p></article>'
    s += f"""<header class="hero"><div class="wrap"><span class="kicker">18 · 프롬프트 실험</span><h1>한글 프롬프트로 그리기 — 영어판과 견주기</h1><p class="lead">실습 45개의 장면을 두 언어로 적어 모두 만들어 보았습니다. 참고 그림은 똑같이 붙였습니다. 41장에서는 배우려던 자세와 구도가 한글로도 나왔고, 네 장에서는 어긋났습니다. 어긋난 곳을 한 줄씩 고쳐 다시 만든 결과도 함께 보입니다.</p><p class="byline">글 · 안상선 ((주)M-Robo 대표) · <a href="{AUTHOR_URL}">저자 소개</a> · 2026-12-25 · v2.1</p></div></header>
<section id="find"><div class="wrap"><h2>알게 된 것</h2><ol><li><b>원리는 한글로도 이어졌습니다.</b> 기울기, 원근, 실루엣, 무게중심, 흐르는 방향, 여백, 겹침, 눈길을 한글로 적어도 그림에 나타났습니다.</li><li><b>인물도 거의 그대로였습니다.</b> 머리 모양과 옷이 같습니다. 두 번 모두 같은 참고 그림을 붙인 덕으로 보입니다. 다만 모아의 리본은 두 장에서 반대쪽 귀로 옮겨 갔습니다. 영어판에도 그런 그림이 한 장 있습니다.</li><li><b>배경은 적은 만큼 나왔습니다.</b> 아래 표처럼 "아무것도 없는 밝은 흰색"이라고 적은 23장은 모두 비어 있었습니다. "적힌 것만 그린다"고 적은 열 장 가운데 네 장에는 하늘이나 나무 같은 배경이 새로 생겼습니다. 그 네 장도 "아무것도 없는 밝은 흰색"으로 고쳐 적자 모두 비워졌습니다.</li><li><b>적지 않은 것은 AI가 정했습니다.</b> 차는 방향, 두 사람의 자리, 화면에 담을 범위를 적지 않은 장면에서는 두 판이 서로 달랐습니다.</li></ol>
<div class="tblwrap"><table><thead><tr><th>한글로 적은 배경 줄</th><th>그림 수</th><th>결과</th></tr></thead><tbody><tr><td>아무것도 없는 밝은 흰색(매트만 조금 보이는 것 포함)</td><td>23장</td><td>23장 모두 새 배경이 없음</td></tr><tr><td>장면에 적힌 것만 단순하고 밝게</td><td>10장</td><td>4장에 적지 않은 배경이 생김</td></tr><tr><td>장면에 맞게 단순하게(2부 9장)</td><td>4장</td><td>적은 장소가 그대로 나옴</td></tr><tr><td>적혀 있으면 그리고 없으면 비운다(먼저 만든 것)</td><td>8장</td><td>연습장이나 운동장이 생기고 매트가 사라지기도 함</td></tr></tbody></table></div>
<div class="box"><b>쉽게 말하면</b> — 언어보다 <b>얼마나 또렷하게 적었는지</b>를 먼저 살피세요. "적힌 것만 그린다" 대신 "배경은 아무것도 없는 흰색"이라고 적습니다. 사람 수, 방향, 화면에 담을 범위도 함께 적습니다.</div>
<div class="limit"><b>주의할 점</b> — 장면마다 한 장씩만 만들어 견주었습니다. 그림 AI는 같은 문장에도 매번 다른 그림을 내므로, 다른 점이 모두 문장 탓이라고 할 수는 없습니다. 41장과 네 장, 바로잡힌 일곱 장도 만든 사람이 눈으로 보고 나눈 수입니다. 화면 비율이 조금 다른 쌍도 있습니다.</div></div></section>
<section id="miss"><div class="wrap"><h2>한 줄만 고쳐 다시 그리기</h2><p>배우려던 점이 어긋난 네 장과, 적지 않은 배경이 생긴 네 장을 골랐습니다. 장마다 <b>한 줄만</b> 고치고 나머지 문장과 참고 그림은 그대로 두었습니다. 여덟 장 가운데 <b>일곱 장이 바로잡혔고</b>, 한 장은 일부만 나아졌습니다.</p><div class="box"><b>쉽게 말하면</b> — 그림이 어긋나면 문장을 통째로 바꾸지 말고, 어긋난 곳을 <b>눈으로 확인할 수 있는 말</b>로 한 줄 더 적으세요. 사람 수, 자르는 곳, 높이를 견줄 자리, 서는 순서 같은 말입니다.</div>{fixed}<div class="limit"><b>주의할 점</b> — 고친 문장도 한 번씩만 만들어 보았습니다. 같은 문장으로 다시 만들기만 해도 나아졌을 수 있습니다. 지평선의 높이는 두 번 모두 허리께로 나왔습니다. 말로 잘 전해지지 않는 곳은 그림을 고르거나 <a href="part2/poses.html">구도 구조도</a>에서 만든 그림을 참고 그림으로 붙이는 방법도 있습니다. 이 방법은 아직 시험해 보지 않았습니다.</div></div></section>
<section id="pairs"><div class="wrap"><h2>45쌍</h2><p><b>1부 포즈·격투</b></p><nav class="kjump" aria-label="1부 장 고르기">{jump["b"]}</nav><p><b>2부 구도와 프롬프트</b></p><nav class="kjump" aria-label="2부 장 고르기">{jump["q"]}</nav>{cards}</div></section>
<footer><div class="wrap"><p>캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">첫 화면</a> · <a href="summary.html">요약표와 수업 안내</a> · <a href="part1.html">1부 목차</a> · <a href="part2/index.html">2부 목차</a> · <a href="{REPO}">저장소</a></p></div></footer><script src="assets/panels.js"></script></body></html>
"""
    write("ko_en.html", s)
