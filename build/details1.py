# -*- coding: utf-8 -*-
"""1부 그림 상세 화면: img/{키}.html 86쪽 + gallery.html. details.py(2부)의 틀을 복사해 1부 값으로 바꿔 끼운다. build2.py가 부른다."""
import importlib.util, json, os, re
from build import E, ROOT, PARTS, head, nav, footer, img_wh, RESULT
from make_requests import PROMPTS
import cards_part1 as C
_s = importlib.util.spec_from_file_location("details_p1", os.path.join(ROOT, "build", "details.py")); d = importlib.util.module_from_spec(_s); _s.loader.exec_module(d)
D = json.load(open(os.path.join(ROOT, "build", "analysis_part1.json"))); C.fix(D)
NAME = {"Haru": "haru", "Sia": "sia", "Moa": "moa", "the Drawing Teacher": "teacher", "the Professor": "doctor", "the monster AbaBot": "botm", "the monster Fruit Fly": "flym", "the combined final boss": "boss"}
KO = dict(haru="하루", sia="시아", moa="모아", teacher="작화선생", doctor="박사", botm="몬스터 주판봇", flym="몬스터 초파리")
FILE = {P["no"]: P["file"] for P in PARTS}; TITLE = {P["no"]: P.get("short") or P["title"] for P in PARTS}
FIXR = {
 1: "바꾼 것은 자세입니다. 두 발을 벌리고 한쪽 다리에 무게를 싣자 골반과 어깨가 반대로 기울었습니다. 인물이 차지하는 자리도 넓어졌습니다.",
 2: "고친 그림에서는 팔을 뻗지 않고 굽혀 가슴 앞으로 들었습니다. 팔꿈치만 고친 것이 아니라 막는 동작으로 바뀌었습니다.",
 3: "앞주먹이 얼굴보다 커지고 한 발을 내디뎠습니다. 원근만 부탁했는데 다리와 몸의 방향까지 함께 바뀌었습니다.",
 4: "두 발이 매트에 닿고 발 사이가 넓어졌습니다. 몸의 기울기는 거의 사라져서, 기운 채 버티는 그림이라기보다 안정된 겨눔 자세가 되었습니다.",
 5: "머리카락과 띠가 뒤로 흐릅니다. 달리는 자세는 거의 같은데, 머리카락이 차지하던 자리가 비면서 인물이 화면 왼쪽으로 옮겨 갔습니다.",
 6: "얼굴이 찌푸린 표정으로 바뀌었습니다. 표정의 변화는 아주 작은 자리에서 일어나므로 점수보다 눈으로 견주는 편이 정확합니다.",
 7: "빛의 띠가 얼굴에서 허리로 내려왔습니다. 자세는 거의 그대로입니다.",
 8: "흰 리본이 왼쪽 귀(보는 사람 오른쪽)로 옮겨 갔습니다. 리본은 아주 작아 점수로는 드러나지 않습니다. 서 있는 다리도 조금 달라졌습니다."}
KEYS, INFO = [], {}
for k in D:
    p = PROMPTS[k]; n = int(p["page"][:2]); who = []
    for x in re.findall(r"^Character ?\d*: ([^(,]+?) ?\(", p["prompt"], re.M): who += ["botm", "flym"] if NAME[x] == "boss" else [NAME[x]]
    if not who: who = re.findall(r"out:ref_(haru|sia|moa|teacher|doctor)_fight", " ".join(p["refs"]))
    f = k[0] == "f"; i = None if k[0] == "m" or k.startswith("boss") else int(k[1]) if f else int(re.search(r"_(\d)", k)[1])
    KEYS.append(k); INFO[k] = dict(ch=n, i=i, who=who, role=False, kind="실패" if k.endswith("fail") else "고침" if k.endswith("fixed") else "B" if k.endswith("_b") else "대련" if k.startswith("match") else "전투" if k.startswith("boss") else "A")
KEYS.sort(key=lambda k: (INFO[k]["ch"], INFO[k]["i"] or 9, k.endswith("_b") or k.endswith("fixed"), k[0] == "b" and k[1] == "o"))
def shots(k):
    I = INFO[k]; return f"{I['ch']}장 " + {"A": f"{I['i']}단계 · 본문 그림(A)", "B": f"{I['i']}단계 · 비교 그림(B)", "대련": "오늘의 대련", "전투": "몬스터 전투", "실패": f"실패 {I['i']} · 일부러 틀린 그림", "고침": f"실패 {I['i']} · 고친 그림"}[I["kind"]]
def PAIR(k):
    I = INFO[k]
    if I["kind"] in ("실패", "고침"): return (f"f{I['i']}_fail", f"f{I['i']}_fixed", "실패", "고침")
    a = k[:-2] if I["kind"] == "B" else k if k + "_b" in D else None
    return (a, a + "_b", "A", "B") if a else None
def BACK(k): I = INFO[k]; return f"../{FILE[I['ch']]}#" + ("boss" if I["kind"] == "전투" else "judge" if I["kind"] == "대련" else f"f{I['i']}" if I["kind"] in ("실패", "고침") else f"s{I['i']}")
R1 = dict(RESULT); R1.update({f"f{i}_fail": t for i, t in FIXR.items()})
d.__dict__.update(D=D, CARD=C.CARD, HAIR=C.HAIR, OUTF=C.OUTF, OUTX=C.OUTX, STY=C.STY, HAND=C.HAND, MON=C.MON, KO=KO, HUM=set(C.HAIR), KEYS=KEYS, INFO=INFO, PR=PROMPTS, RESULT=R1, PRE="../", OUT="img/", MODEL="YOLOv8-pose(P6)", shots=shots, PAIR=PAIR, BACK=BACK,
    OG=lambda k: f"og_{INFO[k]['ch']:02d}.jpg", STYK=lambda k: "sil" if k in ("b5_2", "match_05") else "mix" if k in ("b5_1", "b5_1_b") else "cel")
d.LAB[:0] = [("Reference image 1", "자세 참고 그림"), ("The figures are", "실루엣 화풍"), ("Use the character", "참고 그림"), ("Broadcast-safe", "수위"), ("Pose:", "고치는 문장"), ("Arm:", "고치는 문장"), ("Perspective:", "고치는 문장"), ("Weight:", "고치는 문장"), ("Flow:", "고치는 문장"), ("Face:", "고치는 문장"), ("Effects:", "고치는 문장"), ("EXACTLY ONE", "고치는 문장")]
d.SC = d.scores()
def gallery():
    s = head("1부 그림 모아 보기 — 한 장을 열 가지로 나눠 읽기", f"1부 포즈·격투의 그림 {len(KEYS)}장을 자세, 카메라, 구도, 배경, 머리, 옷, 비율, 피부색, 감정, 화풍으로 나눠 읽은 상세 화면을 모았습니다.", "og_index.jpg", "gallery.html").replace("</head>", '<link rel="stylesheet" href="assets/detail.css">\n</head>')
    s += nav([("#list", "그림"), ("#how", "재는 법"), ("#score", "점수표"), ("part2/gallery.html", "2부 모아 보기"), ("poses.html", "포즈 구조도")])
    s += f'<header class="hero"><div class="wrap"><span class="kicker">1부 부록</span><h1>그림 모아 보기 — 한 장을 열 가지로 나눠 읽기</h1><p class="lead">그림 {len(KEYS)}장마다 상세 화면이 있습니다. 자세와 카메라부터 화풍까지 열 가지로 나눠 읽고, 실제로 쓴 프롬프트와 견줍니다. 일부러 틀린 그림은 고친 그림과 나란히 봅니다.</p></div></header><section id="list"><div class="wrap"><div class="fil" role="group" aria-label="그림 종류">' + "".join(f'<button type="button" class="btn" data-f="{a}">{b}</button>' for a, b in (("", "모두"), ("A", "본문 A"), ("B", "비교 B"), ("대련", "대련"), ("전투", "몬스터 전투"), ("실패", "실패 그림"), ("고침", "고친 그림"))) + "</div>"
    for n in sorted(FILE):
        ks = [k for k in KEYS if INFO[k]["ch"] == n]
        if ks: s += f'<h2 id="c{n}">{n}장 {E(TITLE[n])}</h2><div class="gg">' + "".join(f'<a href="img/{k}.html" data-k="{INFO[k]["kind"]}" data-c="{n}"><img src="assets/img/{k}.webp" width="{img_wh(k)[0]}" height="{img_wh(k)[1]}" alt="{E(d.alt(k))}" loading="lazy"><b>{E(shots(k).split(" ", 1)[1])}</b><span>{E(C.CARD[k]["comp"])} · {E(C.CARD[k]["emo"])}</span></a>' for k in ks) + "</div>"
    s += d.how().replace("흰 바탕은", "모아의 황갈색 도복은 피부와 색이 비슷해 피부색 비율이 실제보다 크게 나옵니다. 흰 바탕은")
    cell = lambda v, lo: '<td class="na">—</td>' if v is None else f'<td{" class=lo" if lo else ""}>{v:.0f}</td>'
    s += '<section id="score"><div class="wrap"><h2>점수표 — A와 B, 실패와 고침</h2><p>빨간 숫자가 그 짝에서 가장 많이 달라진 항목입니다. 모두 84점(예시 기준)을 넘으면 표시하지 않았습니다.</p><div class="tbl"><table class="sc"><thead><tr><th>짝</th><th>두 번째 그림</th>' + "".join(f"<th>{x}</th>" for x in d.ORD) + "</tr></thead><tbody>"
    for k, o in d.SC.items():
        lo = min((x for x in d.ORD if o[x] is not None), key=lambda x: o[x]); b = PAIR(k)[1]; I = INFO[k]
        s += f'<tr><td><a href="img/{b}.html">{I["ch"]}장 {"실패 " + str(I["i"]) if k[0] == "f" else str(I["i"]) + "단계"}</a></td><td>{E(d.alt(b))}</td>' + "".join(cell(o[x], x == lo and o[x] < 84) for x in d.ORD) + "</tr>"
    return s + d.FILT + footer()
def run(write):
    os.makedirs(os.path.join(ROOT, "img"), exist_ok=True)
    for i, k in enumerate(KEYS):
        t = d.detail(k, i)
        if "moa" in INFO[k]["who"] and k != "b8_2": t = t.replace("나무처럼 비슷한 색까지 잡힙니다.", "나무처럼 비슷한 색까지 잡힙니다. 모아의 황갈색 도복도 피부와 색이 비슷해 관절점 영역 안의 값까지 크게 나옵니다.")
        write(f"img/{k}.html", t)
    write("gallery.html", gallery()); print("details1", len(KEYS), "+ gallery")
