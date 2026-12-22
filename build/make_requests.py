# -*- coding: utf-8 -*-
"""18 포즈·격투 편의 그림 요청 원본. 페이지의 A·B 프롬프트도 여기서 가져간다. python3 build/make_requests.py → docs/gpt_jobs/jobs.jsonl
PROMPTS[키] = dict(page, part, alt, prompt, size, refs, ar)"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from content_a import P1, P2, P3, P4
from content_b import P5, P6, P7, P8
from content_c import P9, P10, P11, P12
PARTS = [P1, P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, P12]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIX = "Art style (required): high-detail 16-bit RPG pixel art drawn at large size with small dense pixels (faces, hands and props finely detailed), limited palette, dark outline, 2-3 tone shading; no smooth gradients, no painterly, vector or 3D look. Use the attached previous cover only as a pixel-style reference.\nBright daytime laboratory gym, soft sunlight through large windows, clean white walls, a soft blue sparring mat."
ANI = "Art style: high-quality anime illustration, clean confident lineart, two-tone cel shading, natural adult proportions.\nMatch the attached reference images exactly (face, hair, colors, accessories, tournament outfit)."
CH = {
 "haru": "Haru (adult lab assistant in her twenties, waist-long straight pink hair with EXACTLY ONE thick navy streak down the CENTER of the bangs, EXACTLY TWO round hair buns on top, small ahoge, big blue eyes, no glasses)",
 "sia": "Sia (adult intern in her twenties, waist-long straight jet-black hair with NO hair ornament at all, calm gray eyes, small silver drop earrings)",
 "moa": "Moa (adult intern in her twenties, waist-long ash-beige wavy hair, EXACTLY ONE white frilled headband and EXACTLY ONE white ribbon over her LEFT ear (viewer's right side), round amber eyes)",
 "teacher": "the Drawing Teacher (adult woman in her late thirties, chin-length dark navy bob, a yellow pencil tucked behind her LEFT ear (viewer's right side), gray eyes, mature calm face)",
 "doctor": "the Professor (adult man in his thirties, dark charcoal spiky hair with ONE white streak at the front and a short ponytail, very thick black eyebrows, teal rectangular glasses)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads)",
 "judges": "three small cute dark navy silhouette judges with white dot eyes (one with a pink side-ponytail bow, one with a beret and teal round glasses, one with a cat-ear hood and yellow pompoms) holding blank score paddles"}
OUT = {"haru": "a lavender martial-arts jacket over a white T-shirt, loose white training pants and a navy belt, barefoot, small padded open-finger gloves",
       "sia": "a black martial-arts jacket with wide sleeves, loose charcoal training pants and a long light-gray sash, barefoot, small padded open-finger gloves",
       "moa": "a camel-colored martial-arts jacket over a white T-shirt, loose cream training pants and a red-and-navy plaid belt, barefoot, small padded open-finger gloves",
       "teacher": "a gray martial-arts jacket with rolled-up sleeves, wide dark navy training pants and a mustard-yellow belt, barefoot, small padded open-finger gloves",
       "doctor": "a white martial-arts uniform with a black belt, barefoot, small padded open-finger gloves"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"], "teacher": ["teacher_sheet.png"], "doctor": ["doctor_full.png", "doctor_bust.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "judges": []}
AGE = {"haru": "Haru, Sia and Moa are women in their twenties", "teacher": "the Drawing Teacher is a woman in her late thirties", "doctor": "the Professor is a man in his thirties"}
def base(who):
    ages = [AGE["haru"]] if set(who) & {"haru", "sia", "moa"} else []
    ages += [AGE[k] for k in ("teacher", "doctor") if k in who]
    return (f"All human characters are adults ({'; '.join(ages) or 'no children'}) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.\n"
            "Broadcast-safe, general TV level: friendly sports sparring with protective gloves on a soft mat, no blood, no injury, no real weapons; fully clothed in martial-arts outfits; no nudity, no underwear, nothing sexual.\n"
            "Not resembling any real person or famous character; no text, letters, numbers or logos in the image.")
def who_lines(who):
    return "\n".join(f"Character{'' if len(who) == 1 else ' ' + str(i)}: {CH[k]}" + (f", wearing {OUT[k]}" if k in OUT else "") + "." for i, k in enumerate(who, 1))
PROMPTS = {}
def add(key, page, part, alt, prompt, refs, ar):
    PROMPTS[key] = dict(page=page, part=part, alt=alt, prompt=prompt, refs=refs[:10], ar=ar, size="1536x1024" if ar == "16/9" else "1024x1536")
def rf(who, pix=False):
    r = []
    for k in who:
        if k in OUT and not pix:
            r.append(f"out:ref_{k}_fight"); r += ["refs/" + x for x in (REFS[k][:1] if len(who) < 4 else [])]
        elif k in OUT:
            r.append(f"out:ref_{k}_fight")
        else:
            r += ["refs/" + x for x in REFS[k]]
    return r + (["refs/pixel_style_ref_prev_cover.png"] if pix else [])
def scene(who, en, ar, bg="Plain bright white or off-white background with only a hint of a blue mat."):
    head = "Illustration, wide 16:9." if ar == "16/9" else "Illustration, vertical 2:3."
    if "dark background" in en: bg = "Keep the background as described above."
    elif any(w in en for w in ("gym", "ramp", "window", "screen")): bg = "Keep the background simple and bright."
    return f"{head}\n{ANI}\n{who_lines(who)}\nScene: {en}.\n{bg}\n{base(who)}"
KO = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생", "doctor": "박사"}
for k in OUT:
    add(f"ref_{k}_fight", "(참고용)", "대회 의상 설정 시트", f"{KO[k]} — 격투 대회 의상 설정 시트", f"Character outfit sheet, wide 16:9.\n{ANI.replace(', tournament outfit', '')}\n{who_lines([k])}\nLayout: the same character shown three times side by side on a plain white background: full-body front view, full-body back view, and a relaxed three-quarter fighting stance. Keep face, hair and accessories exactly as in the reference; only the outfit is new.\n{base([k])}", ["refs/" + r for r in REFS[k]], "16/9")
def cover(key, page, part, alt, who, en):
    add(key, page, part, alt, f"Website top cover illustration, wide 16:9.\n{PIX}\n{who_lines(who)}\nScene: {en.rstrip('.')}.\nComposition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom).\n{base(who)}", rf(who, True), "16/9")
cover("cover_index", "index.html", "목차 표지", "제1회 연구소 격투 대회 · 매트 위에 모인 하루·시아·모아·작화선생·박사와 심판 초파리, 중계석의 주판봇", ["haru", "sia", "moa", "teacher", "doctor", "fly", "bot"],
      "The opening of the friendly laboratory fighting tournament: Haru, Sia, Moa, the Drawing Teacher and the Professor stand on the blue mat, each in a different dynamic fighting pose; the Fruit Fly referee hovers in the middle with a tiny blank flag; AbaBot sits at a commentary desk; colorful plain bunting")
for P in PARTS:
    f, n = P["file"], P["no"]
    cover(P["cover_key"], f, f"{n}부 표지", P["cover_cap"], P["cover_who"], P["cover_en"])
    for i, s in enumerate(P["steps"], 1):
        if not s["A"]: continue
        alt, who, en, ar = s["A"]
        add(s["key"], f, f"{n}부 {i}단계", alt, scene(who, en, ar), rf(who), ar)
        if s["B"]:
            _, balt, ben, _ = s["B"]
            add(s["key"] + "_b", f, f"{n}부 {i}단계 비교 B", balt, scene(who, en, ar) + f"\nSame image as the attached first picture. Change only: {ben}. Keep the same character, outfit and framing.", [f"out:{s['key']}"] + rf(who), ar)
    if P["match"]:
        alt, who, en = P["match"]
        add(f"match_{n:02d}", f, f"{n}부 오늘의 대련", alt, scene(who, en, "16/9"), rf(who), "16/9")
for x in P12["fails"]:
    add(x["key"], P12["file"], x["title"], x["alt"], scene(x["who"], x["en"] + " (an intentional drawing mistake for a teaching page; keep this mistake clearly visible)", x["ar"]), rf(x["who"]), x["ar"])
    add(x["fix_key"], P12["file"], x["title"] + " 고친 그림", x["fix_alt"], scene(x["who"], x["fixen"], x["ar"]) + "\n" + x["fix"], rf(x["who"]), x["ar"])
p8 = PROMPTS["f8_fail"]; p8["prompt"] = p8["prompt"].replace("over her LEFT ear (viewer's right side), round", "over her RIGHT ear (viewer's left side), round")
cover("cover_13", "practice/index.html", "13부 표지", "대회 다음 날의 연습장 · 주판봇의 자세를 고쳐 주는 하루와 막 뒤의 실루엣", ["haru", "bot", "teacher", "fly"],
      "The day after the tournament, a practice hall with four corners: Haru gently adjusts AbaBot's stiff arms into a fighting stance; behind a white screen the Drawing Teacher's silhouette poses; a desk with colored strips of paper; the Fruit Fly holds a blank checklist")
if __name__ == "__main__":
    D = os.path.join(ROOT, "docs", "gpt_jobs"); os.makedirs(D, exist_ok=True)
    with open(os.path.join(D, "jobs.jsonl"), "w") as fh:
        for k, p in PROMPTS.items():
            fh.write(json.dumps(dict(key=k, size=p["size"], refs=p["refs"], prompt=p["prompt"], page=p["page"], part=p["part"], alt=p["alt"]), ensure_ascii=False) + "\n")
    print(len(PROMPTS), "jobs")
