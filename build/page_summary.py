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
    s = s.replace("</head>", "<style>.sumt th[scope]{min-width:86px;vertical-align:top;text-align:left}.sumt td:nth-last-child(3){white-space:nowrap}@media (max-width:600px){.sumt,.sumt tbody{display:block}.sumt thead{display:none}.sumt tr{display:block;border-bottom:1px solid var(--rule);padding:8px 0}.sumt th[scope],.sumt td{display:block;border:0;padding:2px 10px}.sumt th[scope]{margin:6px 0;padding:8px 10px}.sumt th br{display:none}.sumt td:nth-last-child(3){font-weight:700;color:var(--navy)}.sumt td:last-child{color:var(--muted)}.sumt td:last-child:before{content:'작업에서는 · '}}@media print{nav.top,footer,#prog,.noprint{display:none!important}.sumt{font-size:10.5pt}tr{break-inside:avoid}}</style></head>", 1)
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
<h3>과제를 볼 때 묻는 것(예시)</h3><div class="tbl"><table><thead><tr><th>묻는 것</th><th>부족함</th><th>알맞음</th><th>뛰어남</th></tr></thead><tbody><tr><td>한 가지만 바꾸었나</td><td>여러 곳이 한꺼번에 바뀜</td><td>한 가지만 바뀜</td><td>그 한 가지를 고른 까닭까지 말함</td></tr><tr><td>원리와 이어지나</td><td>"멋있어졌다"</td><td>배운 낱말로 설명함</td><td>다른 그림에도 같은 원리를 씀</td></tr><tr><td>결과를 의심했나</td><td>나온 대로 냄</td><td>어긋난 곳을 하나 찾음</td><td>찾은 곳을 고치고 다시 견줌</td></tr></tbody></table></div></div></section>
<footer><div class="wrap"><p>원리의 출처는 <a href="part1.html#source">1부</a>와 <a href="part2/index.html#source">2부</a>에 있습니다. 캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.</p><p><a href="index.html">첫 화면</a> · <a href="part1.html">1부 목차</a> · <a href="part2/index.html">2부 목차</a> · <a href="practice/index.html">1부 연습장</a> · <a href="part2/practice.html">2부 연습장</a> · <a href="{REPO}">저장소</a></p></div></footer>
<script src="assets/panels.js"></script></body></html>
"""
    write("summary.html", s); print("built summary")
