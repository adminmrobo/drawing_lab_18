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
 "flym": "the monster Fruit Fly (a big playful boss-monster version, about twice a person's height, of the same cartoon fruit fly: large glowing red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables like a mane, tattered white lab coat like a cape, translucent wings; mischievous, not gory or horrifying)",
 "botm": "the monster AbaBot (a big playful boss-monster version, about twice a person's height, of the same boxy beige retro CRT-monitor robot: dark green screen face with sly mint pixel eyes, short antenna topped with a red-brown abacus bead, abacus-frame shoulder armor, thick gray segmented arms, tank treads; mischievous, not horrifying)",
 "boss": "the combined final boss (the monster Fruit Fly riding on the shoulders of the armored monster AbaBot, its colorful cables plugged into the robot's antenna and abacus armor, wings spread; playful and imposing, not horrifying)",
 "fly": "the Fruit Fly researcher (tiny cartoon fruit fly, large red compound eyes, retro dark blue helmet with a yellow-white stripe, colorful dangling cables, tiny white lab coat, translucent wings)",
 "bot": "AbaBot (boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes, short antenna topped with a red-brown abacus bead, gray segmented arms, small tank treads)",
 "npc": "the three villagers X, small cute dark navy silhouette characters with white dot eyes (one with a pink side-ponytail bow, one with a beret and teal round glasses, one with a cat-ear hood and yellow pompoms) holding small blank wooden signs"}
OUT = {"haru": "a lavender martial-arts jacket over a white T-shirt, loose white training pants and a navy belt, barefoot, small padded open-finger gloves",
       "sia": "a black martial-arts jacket with wide sleeves, loose charcoal training pants and a long light-gray sash, barefoot, small padded open-finger gloves",
       "moa": "a camel-colored martial-arts jacket over a white T-shirt, loose cream training pants and a red-and-navy plaid belt, barefoot, small padded open-finger gloves",
       "teacher": "a gray martial-arts jacket with rolled-up sleeves, wide dark navy training pants and a mustard-yellow belt, barefoot, small padded open-finger gloves",
       "doctor": "a white martial-arts uniform with a black belt, barefoot, small padded open-finger gloves"}
REFS = {"haru": ["haru_anime_base.png", "haru_sheet.png"], "sia": ["sia_anime_base.png", "sia_sheet.png"], "moa": ["moa_anime_base.png", "moa_sheet.png"], "teacher": ["teacher_sheet.png"], "doctor": ["doctor_full.png", "doctor_bust.png"], "fly": ["fruitfly_sprites_6.png"], "bot": ["jupanbot_ref_genspark_v0.png"], "npc": ["npc_x123.png"], "botm": [], "flym": [], "boss": []}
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
        elif k in MON: r.append(f"out:ref_{k}")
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
MON = {"botm": ["jupanbot_ref_genspark_v0.png"], "flym": ["fruitfly_sprites_6.png"], "boss": []}
KO = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생", "doctor": "박사"}
for k in OUT:
    add(f"ref_{k}_fight", "(참고용)", "대회 의상 설정 시트", f"{KO[k]} — 격투 대회 의상 설정 시트", f"Character outfit sheet, wide 16:9.\n{ANI.replace(', tournament outfit', '')}\n{who_lines([k])}\nLayout: the same character shown three times side by side on a plain white background: full-body front view, full-body back view, and a relaxed three-quarter fighting stance. Keep face, hair and accessories exactly as in the reference; only the outfit is new.\n{base([k])}", ["refs/" + r for r in REFS[k]], "16/9")
for k, t in (("botm", "몬스터 주판봇"), ("flym", "몬스터 초파리"), ("boss", "합체한 최종 보스")):
    add(f"ref_{k}", "(참고용)", "몬스터 설정 시트", f"{t} — 설정 시트", f"Monster design sheet, wide 16:9.\nArt style: high-quality anime illustration, clean confident lineart, two-tone cel shading.\nCharacter: {CH[k]}.\nKeep the recognizable design of the attached reference; only the size, armor and mood are new.\nLayout: the same monster shown twice on a plain white background: front view and three-quarter action pose.\nFriendly game monster for a teaching page: no blood, no gore, no real weapons.\nNot resembling any famous character; no text, letters, numbers or logos in the image.", (["out:ref_botm", "out:ref_flym"] if k == "boss" else ["refs/" + r for r in MON[k]]), "16/9")
def cover(key, page, part, alt, who, en):
    add(key, page, part, alt, f"Website top cover illustration, wide 16:9.\n{PIX}\n{who_lines(who)}\nScene: {en.rstrip('.')}.\nComposition: every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom).\n{base(who)}", rf(who, True), "16/9")
cover("cover_index", "part1.html", "목차 표지", "네 개의 문과 몬스터 · 하루·시아·모아·작화선생·박사와 맞은편의 몬스터 주판봇·초파리", ["haru", "sia", "moa", "teacher", "doctor", "botm", "flym"],
      "A bright underground laboratory arena with four big round gates: on the left Haru, Sia, Moa, the Drawing Teacher and the Professor stand as a hero party on the blue mat, each in a different dynamic fighting pose; on the right the two playful boss monsters AbaBot and the Fruit Fly loom over them")
for P in PARTS:
    f, n = P["file"], P["no"]
    cover(P["cover_key"], f, f"{n}장 표지", P["cover_cap"], P["cover_who"], P["cover_en"])
    for i, s in enumerate(P["steps"], 1):
        if not s["A"]: continue
        alt, who, en, ar = s["A"]
        add(s["key"], f, f"{n}장 {i}단계", alt, scene(who, en, ar), rf(who), ar)
        if s["B"]:
            _, balt, ben, _ = s["B"]
            add(s["key"] + "_b", f, f"{n}장 {i}단계 비교 B", balt, scene(who, en, ar) + f"\nSame image as the attached first picture. Change only: {ben}. Keep the same character, outfit and framing.", [f"out:{s['key']}"] + rf(who), ar)
    if P["match"]:
        alt, who, en = P["match"]
        add(f"match_{n:02d}", f, f"{n}장 오늘의 대련", alt, scene(who, en, "16/9"), rf(who), "16/9")
from boss import BOSS
for n, b in BOSS.items():
    alt, who, en = b["img"]; add(f"boss_{n:02d}", PARTS[n - 1]["file"], f"{n}장 몬스터 전투", alt, scene(who, en, "16/9"), rf(who), "16/9")
for x in P12["fails"]:
    add(x["key"], P12["file"], x["title"], x["alt"], scene(x["who"], x["en"] + " (an intentional drawing mistake for a teaching page; keep this mistake clearly visible)", x["ar"]), rf(x["who"]), x["ar"])
    add(x["fix_key"], P12["file"], x["title"] + " 고친 그림", x["fix_alt"], scene(x["who"], x["fixen"], x["ar"]) + "\n" + x["fix"], rf(x["who"]), x["ar"])
p8 = PROMPTS["f8_fail"]; p8["prompt"] = p8["prompt"].replace("over her LEFT ear (viewer's right side), round", "over her RIGHT ear (viewer's left side), round")
cover("cover_13", "practice/index.html", "13장 표지", "최종 전투 다음 날의 연습장 · 주판봇의 자세를 고쳐 주는 하루와 막 뒤의 실루엣", ["haru", "bot", "teacher", "fly"],
      "The day after the final battle, a practice hall with four corners: Haru gently adjusts AbaBot's stiff arms into a fighting stance; behind a white screen the Drawing Teacher's silhouette poses; a desk with colored strips of paper; the Fruit Fly holds a blank checklist")
# 5장 두 장: 포즈 구조도(인형)를 첫 참고 그림으로 넣어 다시 만든다
_POSE = "Reference image 1 is a pose layout made of plain mannequins: copy only the poses, their order, positions and sizes from it. Do not draw the mannequins, their blue bodysuit, the joint lines or the center lines.\n"
_SIL = "The figures are flat, completely solid black silhouettes: one single black shape each, no face, no color, no inner lines, no shading. The gaps between arms, legs and body stay open and bright so every limb reads clearly.\n"
def redo(key, sheet, scene_en, who):
    p = PROMPTS[key]; p["refs"] = [f"refs/{sheet}.png"] + p["refs"]
    p["prompt"] = f"Illustration, wide 3:2.\n{_POSE}{_SIL}Scene: {scene_en}\nUse the character reference images only for the outer shape of the hair, accessories and outfit.\n{base(who)}"
redo("b5_2", "pose_four_shapes", "four solid black full-body silhouettes of the same adult woman in one row on a plain white background, from left to right: a wide low stance with fists on the hips (triangle), a leap with both arms spread up (inverted triangle), a curled one-leg spin (circle), a cheer with both arms up and feet together (Y shape). Each has a chin-length bob, a thin pencil sticking out behind the ear on the viewer's right side, a belted martial-arts jacket, wide training pants and bare feet. A thin soft blue floor line under them.", ["teacher"])
redo("match_05", "pose_shadow_duel", "a large glowing white backlit screen fills the picture, held by a thin frame; behind it two solid black full-body silhouettes stand side by side facing each other. Left: a woman with a chin-length bob and a thin pencil sticking out behind her ear, one fist raised diagonally overhead, the other fist on her hip. Right: a woman with two round hair buns on top of her head and waist-long hair, in a fighting guard with both fists up. Both wear belted martial-arts jackets and wide training pants, barefoot. A blue mat lies in front of the screen.", ["teacher", "haru"])
# 겹쳐 보기: 같은 뼈대·같은 카메라로 네 사람
from cast import CAST, WHO, FACE
from poses import POSES as _PO
MOVE = {"c01": "hair hangs naturally, belt ends resting", "c02": "hair and belt ends lift upward and spread with the jump", "c03": "hair swings away from the lean, sleeves follow half a beat late", "c04": "hair and belt ends swing opposite to the kicking leg", "c05": "hair blows straight back from the punch, belt ends fly behind", "c06": "hair settles on the shoulders, cloth folds gather at the bent knees", "c07": "hair and belt ends stream straight behind the run", "c08": "hair falls down the back and sways a little to one side", "c09": "hair and belt ends float up slightly as if in rising air", "c10": "hair falls forward past the shoulders and nearly touches the floor", "c11": "hair and sleeves are pushed back from the open palm", "c12": "hair and belt ends swirl gently around the turn"}
def cast_job(c, w, n):
    p = (f"Illustration, vertical 2:3.\nReference image 1 is a pose and camera guide: a plain mannequin on a floor grid. Redraw the character in EXACTLY this pose, seen from EXACTLY this camera. Keep the same position, the same size and the same margins in the frame: the head, both hands, elbows, knees and feet must land on the same spots as in image 1. Keep the same foreshortening.\n"
         f"Reference image 2 shows the same pose in the rendering style to copy: a clean 3D toon render with smooth rounded volumes, soft two-step cel shading, a thin dark outline, a soft contact shadow and thin pale blue floor grid lines on white. Copy ONLY its rendering style, lighting and floor grid. Do not copy its dark bodysuit, its face, its hair or its bow.\n"
         f"Camera: {c['en']}.\nPose: {_PO[c['pose']][5]}.\nExpression: {FACE[c['id']]}; an appealing, clearly readable anime face with detailed eyes and eyebrows whenever the face is visible from this camera.\n"
         f"Hair and cloth: {MOVE[c['id']]}; show the hairstyle, accessories, jacket collar, belt knot and fabric folds clearly.\n"
         f"Do not draw the mannequin, joint lines, a skeleton or any guide marks on the body. Long hair and loose clothes may flow, but must not hide the joints: keep the sleeves and trousers close enough to the body that elbows, knees and ankles are easy to find.\n"
         f"The other reference images show who she is: match her face, hair, colors, accessories and tournament outfit.\n{who_lines([w])}\n"
         f"Plain white background, the same pale blue floor grid in the same perspective as image 1.\n{base([w])}")
    add(f"{c['id']}_{w}", "cast.html", f"겹쳐 보기 {c['id'][1:]}", f"{n} — {_PO[c['pose']][0]}, {c['shot']}", p, [f"refs/{c['id']}.png", f"refs/{c['id']}_style.png", f"refs/{w}_fight.png", "refs/" + ("teacher_sheet.png" if w == "teacher" else f"{w}_anime_base.png")], "2/3")
for _c in CAST:
    for _w, _n in WHO: cast_job(_c, _w, _n)
if __name__ == "__main__":
    D = os.path.join(ROOT, "docs", "gpt_jobs"); os.makedirs(D, exist_ok=True)
    with open(os.path.join(D, "jobs.jsonl"), "w") as fh:
        for k, p in PROMPTS.items():
            fh.write(json.dumps(dict(key=k, size=p["size"], refs=p["refs"], prompt=p["prompt"], page=p["page"], part=p["part"], alt=p["alt"]), ensure_ascii=False) + "\n")
    print(len(PROMPTS), "jobs")
