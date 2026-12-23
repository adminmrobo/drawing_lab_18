# -*- coding: utf-8 -*-
"""2부 구도와 프롬프트 — 그림 요청 원본. 페이지의 A·B 문장도 여기서 가져간다. python3 build/make_requests2.py → docs/gpt_jobs/jobs_part2.jsonl"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from p2_a import C1, C2, C3, C4
from p2_b import C5, C6, C7, C8
import make_requests as R1
CHS = [C1, C2, C3, C4, C5, C6, C7, C8]
ROOT = R1.ROOT
SUIT = "a plain opaque full-body athletic training suit like a speed skater's or gymnast's warm-up suit: thick matte fabric from the neck to the wrists and ankles, bare feet, no logo"
OUT2 = {"haru": f"{SUIT}, soft lavender with one navy seam line along each side", "sia": f"{SUIT}, charcoal with one light-gray seam line along each side", "moa": f"{SUIT}, deep wine red with one cream seam line along each side", "teacher": f"{SUIT}, slate gray with one mustard-yellow seam line along each side",
        "doctor": "a white shirt with rolled-up sleeves, a dark vest and gray trousers"}
XB = "an adult stand-in model shown as a solid dark navy full-body figure with thin light seam lines, a featureless smooth face with only two white oval eyes, natural adult proportions of about 7 heads tall"
XC = {"x1": f"X1 ({XB}, a side ponytail tied with ONE pink bow)", "x2": f"X2 ({XB}, a navy beret and teal round glasses)", "x3": f"X3 ({XB}, a cat-ear hood shape on the head with two yellow pompoms)"}
CH2 = {**{k: R1.CH[k] for k in ("haru", "sia", "moa", "teacher", "doctor", "fly", "bot")}, **XC}
REF2 = {"x1": ["x123_suit.png"], "x2": ["x123_suit.png"], "x3": ["x123_suit.png"], "doctor": ["doctor_full.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"]}
KO = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생", "doctor": "박사", "x1": "X1", "x2": "X2", "x3": "X3"}
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly (face, hair, colors, accessories, suit)."
def ex(who):
    o = []
    for k in who: o += ["x1", "x2", "x3"] if k == "x123" else [k]
    return o
def base(who):
    who = ex(who); a = []
    if set(who) & {"haru", "sia", "moa"}: a.append(R1.AGE["haru"])
    a += [R1.AGE[k] for k in ("teacher", "doctor") if k in who]
    if set(who) & {"x1", "x2", "x3"}: a.append("X1, X2 and X3 are adults in their twenties")
    if not set(who) - {"x1", "x2", "x3"}:
        return base(["haru"]).replace(f"({R1.AGE['haru']}) with adult faces and", f"({a[0]}) with").replace(" (horizontally longer eyes, a defined nose)", "")
    return (f"All human characters are adults ({'; '.join(a)}) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.\n"
            "Rated for adult readers (15-18 TV drama and fantasy RPG level): a sports training photo shoot, natural adult body shapes, fitted suits, any pose or camera angle; embraces and kisses between adults are fine when the scene asks for them; no explicit sexual depiction, no sex acts or simulated sex acts, no exposed nipples or genitals, no gore.\n"
            "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.")
def lines(who):
    w = ex(who); return "\n".join(f"Character{'' if len(w) == 1 else ' ' + str(i)}: {CH2[k]}" + (f", wearing {OUT2[k]}" if k in OUT2 else "") + "." for i, k in enumerate(w, 1))
def rf(who, pix=False):
    r = []
    for k in ex(who):
        n = [f"out:ref_{k}_suit"] + ([f"refs/{R1.REFS[k][0]}"] if len(ex(who)) < 4 and not pix else []) if k in ("haru", "sia", "moa", "teacher") else ["refs/" + x for x in REF2[k]]
        r += [x for x in n if x not in r]
    return r + (["refs/pixel_style_ref_prev_cover.png"] if pix else [])
PR = {}
def add(key, page, part, alt, prompt, refs, ar): PR[key] = dict(page=page, part=part, alt=alt, prompt=prompt, refs=refs[:10], ar=ar, size="1536x1024" if ar == "16/9" else "1024x1536")
def scene(who, en, ar):
    head = "Illustration, wide 16:9." if ar == "16/9" else "Illustration, vertical 2:3."
    st = ANI.replace(", two-tone cel shading", "") if "shading" in en else ANI
    bg = "Keep the background simple and bright." if any(w in en for w in ("background", "studio", "rooftop", "floor", "window", "space", "light")) else "Plain bright white or off-white background."
    return f"{head}\n{st}\n{lines(who)}\nScene: {en}.\n{bg}\n{base(who)}"
PIX = R1.PIX.replace("Bright daytime laboratory gym, soft sunlight through large windows, clean white walls, a soft blue sparring mat.", "Bright daytime laboratory, soft sunlight through large windows, clean white walls.")
def cover(key, page, part, alt, who, en):
    add(key, page, part, alt, f"Website top cover illustration, wide 16:9.\n{PIX}\n{lines(who)}\nScene: {en.rstrip('.')}.\nComposition: every face and hand inside the central safe area (12% margin left and right, 15% margin top and bottom); clear silhouettes.\n{base(who)}", rf(who, True), "16/9")
for k in ("haru", "sia", "moa", "teacher"):
    add(f"ref_{k}_suit", "(참고용)", "연구용 타이즈 설정 시트", f"{KO[k]} — 구도 연구용 타이즈 설정 시트", f"Character outfit sheet, wide 16:9.\nArt style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly for face, hair, colors and accessories; only the outfit is new.\n{lines([k])}\nThree full-body views side by side on a plain white background: front view, three-quarter view, back view, standing upright in a neutral relaxed pose with arms slightly away from the body, same height.\n{base([k])}", ["refs/" + x for x in R1.REFS[k]], "16/9")
ALLW = ["haru", "sia", "moa", "teacher", "doctor", "bot", "fly"]
cover("p2_cover_index", "part2/index.html", "2부 목차 표지", "화보집 촬영장에 모인 식구들과 카메라 앞의 X1·X2·X3", ALLW, "a big bright photo studio inside the laboratory: the Professor directs with a blank clipboard, AbaBot stands behind a large camera, the Fruit Fly holds up an empty picture frame; Haru, Sia, Moa and the Drawing Teacher pose on a white backdrop, each in a different dynamic pose")
for P in CHS:
    n = P["no"]; f = P["file"]
    cover(f"p2_cover_{n:02d}", f, f"2부 {n}장 표지", P["cover"][0], P["cover"][1], P["cover"][2])
    for s in P["steps"]:
        alt, who, en, ar = s["A"]
        add(s["key"], f, f"2부 {n}장 {s['i']}단계 본문(A)", alt, scene(who, en, ar), rf(who), ar)
        if s["B"]:
            _, balt, ben, _ = s["B"]
            if ben == "NEW": add(s["key"] + "_b", f, f"2부 {n}장 {s['i']}단계 비교 B", balt, f"Illustration, vertical 2:3.\nA cool fight scene, anime woman, dynamic, aesthetic, masterpiece, best quality.\n{base(['haru']).replace('Haru, Sia and Moa are women in their twenties', 'the woman is in her twenties')}", [], ar)
            else: add(s["key"] + "_b", f, f"2부 {n}장 {s['i']}단계 비교 B", balt, scene(who, en, ar) + f"\nSame image as the attached first picture. Change only: {ben}. This change overrides the scene line above. Keep everything else the same.", [f"out:{s['key']}"] + rf(who), ar)
cover("p2_cover_09", "part2/practice.html", "2부 연습장 표지", "완성된 화보집을 펼쳐 든 식구들과 빈 쪽을 가리키는 주판봇", ALLW[:4] + ["bot", "fly"], "a huge open photo book with blank white pages lies on the studio floor; Haru, Sia, Moa and the Drawing Teacher arrange blank photo prints on it; AbaBot points at one empty page, the Fruit Fly holds a small paintbrush")
REDO = ["b5_2", "match_05"]
def fixref(r): return f"refs/{r[4:]}.png" if r.startswith("out:ref_") and r.endswith("_fight") else r
if __name__ == "__main__":
    with open(os.path.join(ROOT, "docs", "gpt_jobs", "jobs_part2.jsonl"), "w") as fh:
        for k, p in PR.items(): fh.write(json.dumps(dict(key=k, size=p["size"], refs=p["refs"], prompt=p["prompt"], page=p["page"], part=p["part"], alt=p["alt"]), ensure_ascii=False) + "\n")
        for k in REDO:
            p = R1.PROMPTS[k]; fh.write(json.dumps(dict(key=k, size=p["size"], refs=[fixref(r) for r in p["refs"]], prompt=p["prompt"], page=p["page"], part=p["part"] + "(다시)", alt=p["alt"]), ensure_ascii=False) + "\n")
    print(len(PR) + len(REDO), "jobs")
