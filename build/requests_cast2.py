# -*- coding: utf-8 -*-
"""2부 구도 겹쳐 보기 요청문 48장(12장면 × 하루·시아·모아·작화선생, 트레이닝복). python3 build/requests_cast2.py <폴더> → jobs.jsonl + refs/"""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from cast2 import CAST2, P2
from cast import WHO
from poses import POSES
from make_requests2 import lines, base, ROOT, R1
NAME = lambda c: P2[c["pose"]][0] if c["pose"] in P2 else POSES[c["pose"]][0]
EN = lambda c: P2[c["pose"]][1] if c["pose"] in P2 else POSES[c["pose"]][5]
def prompt(c, w):
    ld = c["ar"] == "3/2"
    return (f"Illustration, {'wide 3:2' if ld else 'vertical 2:3'}.\n"
        "Reference image 1 is a pose, camera and composition guide: a plain mannequin on a floor grid. Redraw the character in EXACTLY this pose, seen from EXACTLY this camera. Keep the same position, the same size, the same cropping and the same empty space in the frame: the head, hands, elbows, knees and feet must land on the same spots as in image 1. Keep the same foreshortening and the same tilt of the floor.\n"
        "Reference image 2 shows the same shot in the rendering style to copy: a clean 3D toon render with smooth rounded volumes, soft two-step cel shading, a thin dark outline, a soft contact shadow and thin pale blue floor grid lines on white. Copy ONLY its rendering style, lighting and floor grid. Do not copy its dark bodysuit, its face, its hair or its bow.\n"
        f"Camera: {c['en']}.\nComposition: {c['cen']}.\nPose: {EN(c)}.\n"
        f"Expression: {c['face']}; an appealing, clearly readable anime face with detailed eyes and eyebrows whenever the face is visible from this camera.\n"
        f"Hair and cloth: {c['mv']}; show the hairstyle, accessories and fabric folds clearly.\n"
        "Do not draw the mannequin, joint lines, a skeleton, composition lines or any guide marks. Long hair may flow, but must not hide the elbows, knees and ankles.\n"
        f"The other reference images show who she is and what she wears: match her face, hair, colors and accessories, and dress her in the training wear of the outfit sheet, sneakers on (not barefoot, no martial-arts clothes).\n{lines([w])}\n"
        f"Plain white background, the same pale blue floor grid in the same perspective as image 1.\n{base([w])}")
JOBS = {f"{c['id']}_{w}": dict(size="1536x1024" if c["ar"] == "3/2" else "1024x1536", prompt=prompt(c, w), page="part2/cast.html", part=f"구도 겹쳐 보기 {c['id'][1:]}", alt=f"{n} — {NAME(c)}, {c['shot']}, {c['comp']}",
        refs=[f"refs/{c['id']}.png", f"refs/{c['id']}_style.png", f"refs/{w}_suit.png", "refs/" + ("teacher_sheet.png" if w == "teacher" else f"{w}_anime_base.png")]) for c in CAST2 for w, n in WHO}
if __name__ == "__main__":
    from PIL import Image
    O = sys.argv[1]; os.makedirs(O + "/refs", exist_ok=True); fs = set()
    with open(O + "/jobs.jsonl", "w") as fh:
        for k, p in JOBS.items(): fh.write(json.dumps(dict(key=k, **p), ensure_ascii=False) + "\n"); fs |= set(p["refs"])
    for r in fs:
        b = os.path.basename(r); d = f"{O}/refs/{b}"
        if b.endswith("_style.png"): Image.open(f"{ROOT}/part2/cast/{b[:3]}_x1_3d.webp").convert("RGB").save(d)
        elif b.endswith("_suit.png"): Image.open(f"{ROOT}/assets/img/ref_{b[:-4]}.webp").convert("RGB").save(d)
        else: shutil.copy(f"{ROOT}/assets/refs/{b}", d)
    print(len(JOBS), "jobs", len(fs), "refs")
