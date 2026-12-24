# -*- coding: utf-8 -*-
"""첫 화면 영화 포스터 9장의 그림 요청 원본. python3 build/requests_poster.py <출력 폴더> → jobs.jsonl + refs/
받은 그림을 assets/img/{키}.webp 로 넣으면 page_home.py가 임시 그림 대신 쓴다. 제목·크레딧은 그림에 넣지 않고 페이지에서 얹는다."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import make_requests as R1, make_requests2 as R2
ROOT = R1.ROOT
PIX = ("Art style (required): high-detail 16-bit RPG pixel art drawn at large size with small dense pixels (faces, hands and props finely detailed), limited palette, dark outline, 2-3 tone shading; no smooth gradients, no painterly, vector or 3D look. "
       "Reference image 1 is an earlier cover of this series: copy only its pixel style, not its scene.\nMovie-poster lighting: bright and adventurous, one clear main light, strong readable silhouettes, rich colors.")
LAY = ("Composition: vertical movie one-sheet. Every face and hand stays inside the central area (10% margin left and right, 8% margin at the top). "
       "The bottom 30% of the picture is calm, darker and simple (floor, mist or shadow only, no faces, no hands), because a title is placed over it later. Do not draw any title, credits, letters, frames or borders.")
GATE = "a big round metal laboratory gate"
def job(key, who, scene, alt, page, role=False):
    L = R2.lines(who, role) if role is not False else R1.who_lines(who)
    refs = ["refs/pixel_cover.png"]
    for k in who:
        if role is False: refs.append(f"refs/ref_{k}.png" if k in R1.MON else f"refs/ref_{k}_fight.png")
        else: refs.append(f"refs/ref_{k}_suit.png" if k in ("haru", "sia", "moa", "teacher") else "refs/" + R2.REF2[k][0])
    if len(who) == 1 and role is False and who[0] not in R1.MON: refs.append("refs/" + R1.REFS[who[0]][0])
    b = R2.base(who, role) if role is not False else R1.base(who)
    return dict(key=key, size="1024x1536", refs=refs, page=page, part="첫 화면 포스터", alt=alt,
                prompt=f"Illustration for a movie poster, vertical 2:3.\n{PIX}\nThe other reference images show who the characters are and what they wear: match faces, hair, colors, accessories and outfits.\n{L}\nScene: {scene}.\n{LAY}\n{b}")
J = [
 job("poster_main", ["haru", "sia", "moa", "teacher", "doctor", "botm", "flym"], "four big round gates glow in a row far behind; the two playful boss monsters AbaBot and the Fruit Fly tower in the upper half like the villains of a film; in front of them, in the middle of the picture, Haru stands at the center in a fighting guard, Sia and Moa on her two sides, the Drawing Teacher and the Professor on the outside, all five in different dynamic poses forming one triangle", "네 개의 문과 두 몬스터 앞에 삼각형으로 선 하루·시아·모아·작화선생·박사", "index.html"),
 job("poster_part1", ["haru", "sia", "botm"], "Haru and Sia leap toward the viewer from both sides of a crack of light in the opening gate, fists forward; the monster AbaBot fills the gate behind them with its long arms spread", "열리는 문 앞으로 뛰어드는 하루와 시아, 문을 가득 채운 몬스터 주판봇", "part1.html"),
 job("poster_part2", ["haru", "moa", "bot", "fly"], "behind the scenes of a film shoot in a bright laboratory studio: seen from behind a big film camera run by AbaBot, Haru and Moa strike a dynamic pose together on a white backdrop under studio lights; the Fruit Fly hovers beside them holding up an empty picture frame", "주판봇의 카메라 앞에서 자세를 잡은 하루와 모아, 빈 액자를 든 초파리", "part2/index.html", role=0),
 job("poster_haru", ["haru"], f"Haru in a contrapposto fighting guard, seen from slightly below, long pink hair and belt ends blowing to one side, {GATE} with lavender light behind her", "연보라 문빛 앞에서 방어 자세를 잡은 하루", "01_contrapposto.html"),
 job("poster_sia", ["sia"], f"Sia turns with a flowing S-curve through her body, long black hair and gray sash drawing one big curve around her, {GATE} with cool silver moonlight behind her", "긴 머리와 허리띠로 큰 곡선을 그리며 도는 시아", "02_s_curve.html"),
 job("poster_moa", ["moa"], f"Moa throws a straight punch toward the viewer with strong foreshortening, the padded glove large in front, a bright smile, {GATE} with warm golden light behind her", "화면 앞으로 주먹을 크게 내지르는 모아", "04_overpers.html"),
 job("poster_teacher", ["teacher"], f"the Drawing Teacher in a wide low stance, one open palm forward, a ribbon of soft teal light curling around her arm like a brush stroke, {GATE} with teal light behind her", "붓 자국 같은 빛을 두르고 낮게 선 작화선생", "05_silhouette.html"),
 job("poster_doctor", ["doctor"], f"the Professor stands calmly with one fist raised in front of his chest, black belt ends lifting in the wind, light glinting on his glasses, {GATE} with deep blue light behind him", "주먹을 가슴 앞에 올리고 차분히 선 박사", "03_joints.html"),
 job("poster_monsters", ["botm", "flym"], f"the two boss monsters back to back in front of {GATE} with red light: AbaBot raises its big arms, the Fruit Fly spreads its wings above, both looking mischievous and a little proud", "붉은 문빛 앞에 등을 맞댄 몬스터 주판봇과 초파리", "12_failure_lab.html#boss"),
]
JOBS = {j["key"]: j for j in J}
if __name__ == "__main__":
    from PIL import Image
    O = sys.argv[1]; os.makedirs(O + "/refs", exist_ok=True)
    open(O + "/jobs.jsonl", "w").write("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in J))
    open(ROOT + "/docs/gpt_jobs/jobs_poster.jsonl", "w").write("".join(json.dumps(j, ensure_ascii=False) + "\n" for j in J))
    fs = {r[5:] for j in J for r in j["refs"]}
    for f in fs:
        n = f[:-4]; src = f"{ROOT}/assets/img/cover_index.webp" if n == "pixel_cover" else f"{ROOT}/assets/img/{n}.webp"
        Image.open(src if os.path.exists(src) else f"{ROOT}/assets/refs/{f}").convert("RGB").save(f"{O}/refs/{f}")
    print(len(J), "jobs", len(fs), "refs")
