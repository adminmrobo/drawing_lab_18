# -*- coding: utf-8 -*-
"""2부 구도 겹쳐 보기 요청문(새 장면만). python3 build/requests_comp.py <폴더> → jobs.jsonl + refs/"""
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from comp30 import S, SOLO
from cast2 import CAST2
from poses import POSES
from make_requests2 import lines, base, ROOT
import requests_cast2 as Q
C2 = {c["id"]: c for c in CAST2}
KO = dict(haru="하루", sia="시아", moa="모아", teacher="작화선생", tang="탕(대역)", miki="미키(대역)", sanghyun="상현(대역)", junseo="준서(대역)")
MEN = ("tang", "miki", "sanghyun", "junseo")
PEN = {"ypose": "both arms raised high in a wide Y, feet close together", "wave": "standing relaxed, right arm raised and waving with an open hand, left hand on the hip", "quiet": "standing upright and still, both arms hanging down", "sit": Q.P2["sit"][1]}
PO = lambda s: s.get("po") or PEN.get(s["figs"][0]["p"]) or POSES[s["figs"][0]["p"]][5]
MV = "hair and cloth hang or flow naturally with the pose"
def cast_of(s):
    if s.get("d"): return []
    if s.get("group"): return [("all", s["group"])]
    if s.get("pairs"): return [("_".join(p), p) for p in s["pairs"]]
    return [(w, [w]) for w in SOLO]
def person(ws):
    t = lines(ws).split("\n"); return "\n".join(l.rstrip(".") + ", wearing training wear: a plain charcoal short-sleeved T-shirt, gray joggers and white sneakers (NOT a fantasy costume)." if w in MEN else l for w, l in zip(ws, t))
def prompt(s, ws):
    H = s["ar"] == "3/2"; many = len(ws) > 1; st = s.get("styles", {}).get(ws[0]); she = "The characters" if many else "The character"
    order = " The people in image 1 from left to right are, in this order: " + ", ".join(f"Character {i + 1}" for i in range(len(ws))) + "." if many else ""
    style = (f"Reference image 2 shows the same shot with stand-in models. Use it only for pose, light direction and floor grid. Do NOT copy its bodysuits, faces or hair.\nRendering style (important, different from image 2): {st[1]}.\n" if st else
        "Reference image 2 shows the same shot in the rendering style to copy: a clean 3D toon render with smooth rounded volumes, soft two-step cel shading, a thin dark outline, a soft contact shadow and thin pale blue floor grid lines on white. Copy ONLY its rendering style, lighting and floor grid. Do not copy the dark bodysuits, faces, hair or accessories.\n")
    return (f"Illustration, {'wide 3:2' if H else 'vertical 2:3'}.\nReference image 1 is a pose, camera and composition guide with plain mannequins on a floor grid. Replace every mannequin with a character, keeping EXACTLY the same pose, camera, position, size, cropping, overlap and empty space.{order}\n" + style +
        f"Camera: {s['cam']}.\nComposition: {s['en']}.\nPose: {PO(s)}.\nExpression: {s['fc']}; appealing, clearly readable anime faces wherever a face is visible.\nHair and cloth: {s.get('mv', MV)}.\n" + (s["prop"] + "\n" if s.get("prop") else "") +
        "Do not draw mannequins, joint lines, a skeleton, composition lines or any guide marks. Hair must not hide the elbows, knees and ankles.\n"
        f"The other reference images show who {'they are and what they wear' if many else 'she is and what she wears'}: match faces, hair, colors and accessories. Everyone wears training wear and sneakers (not barefoot, no martial-arts clothes). The gray top is plain: no badge, no star, no logo.\n{person(ws)}\nPlain white background with the same pale blue floor grid in the same perspective as image 1.\n{base(ws)}")
JOBS = {}
for s in S:
    for k, ws in cast_of(s):
        r = [f"refs/{s['id']}.png", f"refs/{s['id']}_style.png"]
        for w in ws: r += [f"refs/{w}_role.png"] if w in MEN else [f"refs/{w}_suit.png"] + ([] if len(ws) > 3 else ["refs/teacher_sheet.png" if w == "teacher" else f"refs/{w}_anime_base.png"])
        JOBS[f"{s['id']}_{k}"] = dict(size="1536x1024" if s["ar"] == "3/2" else "1024x1536", prompt=prompt(s, ws), page="part2/cast.html", part=f"구도 겹쳐 보기 {s['id'][1:].replace('_', '장 ')}단계", alt=f"{'·'.join(KO[w] for w in ws)} — {s['name']}, {s['shot']}", refs=r)
if __name__ == "__main__":
    from PIL import Image
    O = sys.argv[1]; os.makedirs(O + "/refs", exist_ok=True); fs = set()
    with open(O + "/jobs.jsonl", "w") as fh:
        for k, p in JOBS.items(): fh.write(json.dumps(dict(key=k, **p), ensure_ascii=False) + "\n"); fs |= set(p["refs"])
    for r in fs:
        b = os.path.basename(r); d = f"{O}/refs/{b}"; n = b[:-4]
        if n.endswith("_style"): Image.open(f"{ROOT}/part2/comp/{n[:-6]}_x1.webp").convert("RGB").save(d)
        elif n.endswith(("_suit", "_role")): Image.open(f"{ROOT}/assets/img/ref_{n}.webp").convert("RGB").save(d)
        else: shutil.copy(f"{ROOT}/part2/comp/{b}" if n[0] == "s" and n[1].isdigit() else f"{ROOT}/assets/refs/{b}", d)
    print(len(JOBS), "jobs", len(fs), "refs")
