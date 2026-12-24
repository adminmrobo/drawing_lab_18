# -*- coding: utf-8 -*-
"""구조 먼저 그리기 연구실 18 · 포즈·격투 편 — 공유 미리보기(og) 그림을 만든다. 표지 그림(assets/img/cover_*.webp)이 들어오면 그것을 잘라 쓰고, 없으면 글자+캐릭터로 만든다."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
sys.path.insert(0, os.path.dirname(__file__))
from make_requests import PARTS
ITEMS = [("og_index", "cover_index", "구조 먼저 그리기 연구실 18", "포즈·격투 편 — 네 개의 문과 몬스터", ["haru", "sia", "moa", "teacher", "doctor"])] + [(P["og"][:-4], P["cover_key"], f"{P['no']}장 {P['short']}", P["title"].split(" — ")[1], [k for k, _ in P["cover_cast"]][:4]) for P in PARTS] + [("og_13", "cover_13", "13장 실전 연습장", "포즈 교정소·실루엣·문장 공방·진단", ["haru", "jupanbot", "teacher", "fruitfly"])]
from make_requests2 import CHS
ITEMS += [("og_p2_index", "p2_cover_index", "2부 구도와 프롬프트", "화보집을 만드는 아홉 장", ["haru", "sia", "moa", "teacher"])] + [(f"og_p2_{P['no']:02d}", "p2_cover_sp" if P['no'] == 9 else f"p2_cover_{P['no']:02d}", f"2부 {P['no']}장 {P['short']}", P["title"].split(" — ")[1], P["who"][:3] + ["jupanbot"]) for P in CHS] + [("og_p2_10", "p2_cover_09", "2부 10장 실전 연습장", "조립소·한 곳만 고치기·진단", ["haru", "jupanbot", "teacher", "fruitfly"])]
os.makedirs(os.path.join(ROOT, "assets", "og"), exist_ok=True)
for key, cover, t1, t2, cast in ITEMS:
    cp = os.path.join(ROOT, "assets", "img", cover + ".webp")
    if os.path.exists(cp):
        im = Image.open(cp).convert("RGB"); w, h = im.size; nh = int(w * 630 / 1200)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh)).resize((1200, 630))
    else:
        im = Image.new("RGB", (1200, 630), "#ffffff"); d = ImageDraw.Draw(im)
        for x in range(0, 1200, 40):
            for y in range(0, 630, 40):
                if (x // 40 + y // 40) % 2 == 0: d.rectangle([x, y, x + 39, y + 39], fill="#f3f6fa")
        d.rectangle([0, 0, 1200, 8], fill="#0f8f84")
        d.text((60, 70), t1, font=ImageFont.truetype(F, 58), fill="#16212b")
        d.text((60, 160), t2, font=ImageFont.truetype(F, 36), fill="#0f8f84")
        d.text((60, 560), "안상선 · ahnboat lab", font=ImageFont.truetype(F, 24), fill="#5b6874")
        for i, c in enumerate(cast):
            f = Image.open(os.path.join(ROOT, "assets", "chars", f"{c}_e01.webp")).convert("RGBA").resize((220, 220), Image.NEAREST)
            im.paste(f, (1200 - 60 - 230 * (len(cast) - i), 330), f)
    im.save(os.path.join(ROOT, "assets", "og", key + ".jpg"), quality=82)
P = [os.path.join(ROOT, "assets", "img", f"poster_{k}.webp") for k in ("part1", "main_film", "part2")]  # 첫 화면: 포스터 세 장을 나란히
if all(map(os.path.exists, P)):
    W = Image.new("RGB", (1200, 630), "#ffffff")
    for i, p in enumerate(P):
        im = Image.open(p).convert("RGB").resize((420, 630), Image.LANCZOS).crop((13, 0, 407, 630)); W.paste(im, (i * 403, 0))
    W.save(os.path.join(ROOT, "assets", "og", "og_home.jpg"), quality=86)
print("og done")
