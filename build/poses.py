# -*- coding: utf-8 -*-
"""포즈 구조도: 자세 이름·읽는 법·프롬프트. 자세 값은 js_poses.js, 그림은 make_pose.py가 assets/pose/에 만든다."""
# 키: (이름, 부, 단계 키, 대조 그림, [볼 곳 2개], 영어 자세 문장)
POSES = {
"attn": ("차렷(비교용)", 1, "b1_1", "b1_1_b", ["어깨선과 골반선이 모두 수평이다", "비율을 재는 기준 자세로 쓴다"], "standing straight at attention, arms at the sides, weight evenly on both feet"),
"guard": ("겨눔", 1, "b1_1", "b1_1", ["골반선과 어깨선이 서로 반대로 기운다", "두 주먹의 높이가 다르다"], "fighting guard stance, feet apart one forward one back, hips tilted, shoulders tilted the opposite way, both fists raised at different heights"),
"jump": ("뛰어오르기", 1, "b1_3", "b1_3", ["한 무릎은 접고 한 다리는 길게 뻗는다", "든 팔에서 뻗은 발까지 비스듬한 선 하나"], "jumping up, one fist thrust overhead, one knee raised, the other leg extended diagonally down and back"),
"sdodge": ("S자 피하기", 2, "b2_1", "b2_1", ["골반은 오른쪽, 가슴은 왼쪽으로 밀려 곡선이 된다", "고개는 가슴과 반대로 세운다"], "dodging with an S-curve body, hips pushed to one side, chest leaning far to the other side, head turned toward the attacker, arms low and open"),
"spin": ("한 발로 돌기", 2, "b2_2", "b2_2", ["버틴 발 위에 머리가 온다", "두 팔이 비스듬한 선 하나로 이어진다"], "spinning on the ball of one foot, the other leg bent behind, arms spread in one diagonal line"),
"block": ("막기", 3, "b3_1", "b3_1", ["팔꿈치는 안쪽으로만 굽는다", "두 무릎이 발끝 쪽을 향한다"], "low horse stance, one forearm raised vertically to block at head height, the other fist in front of the belly"),
"chamber": ("옆차기 준비", 3, "b3_2", None, ["무릎부터 들어 올린다", "버티는 발끝은 바깥으로 돌린다"], "standing on one leg, the other knee raised to hip height and chambered for a side kick, both fists up"),
"kick": ("옆차기", 3, "b3_2", "b3_2", ["골반이 크게 기울어 다리가 올라간다", "몸통은 발의 반대쪽으로 눕는다"], "high side kick, kicking leg fully extended horizontally, torso leaning away from the kick, supporting foot turned outward"),
"punchcam": ("화면 앞 주먹", 4, "b4_1", "b4_1", ["뼈 길이는 그대로인데 화면에서만 짧다", "카메라를 바짝 붙여 주먹을 키운다"], "punching straight toward the camera with strong foreshortening, wide low stance, torso leaning forward, the other fist by the chin"),
"palmcam": ("손바닥 내밀기", 4, "b4_3", "b4_3", ["앞손은 크게, 뒷손은 작게 보인다", "두 팔이 앞뒤로 한 줄이다"], "reaching an open palm toward the camera, the other arm stretched far behind, wide stance, strong near-far size contrast"),
"triangle": ("삼각형으로 서기", 5, "b5_1", "b5_1", ["팔과 허리 사이에 빈 곳이 생긴다", "다리 사이가 삼각형이다"], "standing with legs wide apart, one fist raised diagonally overhead, the other fist on the hip"),
"ypose": ("Y자 환호", 5, "b5_2", "b5_2", ["두 팔과 몸이 Y자가 된다", "발을 모아 아래를 좁힌다"], "both arms raised in a Y shape, feet together, body straight"),
"low": ("낮게 버티기", 6, "b6_1", "b6_1", ["중심선이 두 발 한가운데로 떨어진다", "골반이 낮을수록 단단하다"], "very low wide stance, one palm pushing out to the side, the other fist guarding, center of gravity between the feet"),
"load": ("짐 지고 오르기", 6, "b6_2", "b6_2", ["짐이 뒤에 있으니 몸을 앞으로 숙인다", "앞무릎이 굽고 뒷다리가 민다"], "carrying a heavy load on the back, torso leaning forward, both hands gripping shoulder straps, front knee bent, rear leg pushing"),
"dash": ("돌진", 6, "b6_3", "b6_3", ["중심선이 디딘 발의 바깥에 있어도 된다", "접은 뒷발이 다음 걸음을 알려 준다"], "dashing forward, torso almost horizontal, front leg deeply bent, rear leg kicked up behind, one arm forward one arm back"),
"lunge": ("달려들기", 7, "b7_1", "b7_1", ["앞발에서 뒷발까지 길게 벌어진다", "머리카락은 가는 쪽의 반대로 흐른다"], "long running lunge in side view, front knee bent, rear leg stretched far behind, fists pumping"),
"crossed": ("팔짱", 7, "b7_3", "b7_3", ["팔이 몸 안으로 들어가 실루엣이 뭉친다", "빈자리는 머리카락과 띠로 채운다"], "standing with legs apart, arms crossed over the chest, calm and confident"),
"joy": ("기쁨(뒷모습)", 8, "b8_1", "b8_1", ["어깨와 두 손이 모두 올라간다", "가슴이 펴진다"], "seen from behind, both arms thrown up and open, chest lifted, legs apart, joyful body language"),
"sad": ("슬픔(뒷모습)", 8, "b8_1", "b8_1", ["고개와 어깨가 함께 떨어진다", "팔에 힘이 없다"], "seen from behind, head dropped, shoulders rounded and lowered, arms hanging limply, feet close together, sad body language"),
"wind": ("당기기", 9, "b9_1", None, ["가슴이 돌아가며 주먹을 뒤로 당긴다", "발은 이미 앞으로 나가 있다"], "winding up for a punch, torso twisted away, punching fist pulled back to the ribs, front foot already stepped forward"),
"mid": ("지르는 도중", 9, "b9_1", "b9_1", ["팔꿈치가 아직 굽어 있다", "가장 빠른 순간이다"], "mid-punch, elbow still slightly bent, front knee bent deeply, rear leg pushing, body rotating"),
"full": ("다 뻗은 주먹", 9, "b9_1", "b9_1_b", ["팔이 곧게 펴지고 몸이 멈춘다", "도중과 견주어 본다"], "punch at full extension, arm completely straight, deep front stance"),
"hit": ("맞고 무너지기", 9, "b9_3", "b9_3", ["몸이 때린 쪽의 반대로 넘어간다", "한 발이 뜨고 팔이 뒤로 날린다"], "knocked off balance, body tilting backward away from the impact, one foot leaving the floor, one arm blocking, the other flung out, no injury"),
"charge": ("필살기 직전", 10, "b10_1", "b10_1", ["힘을 모으는 주먹이 허리 뒤에 있다", "앞 주먹은 얼굴 앞에서 멈춘다"], "just before a special move, one fist pulled back beside the hip gathering power, the other fist raised in front, feet apart"),
"kneel": ("필살기 직후", 10, "b10_1", "b10_1_b", ["한 무릎과 주먹이 바닥에 닿는다", "고개를 숙여 끝난 느낌을 준다"], "just after a special move, kneeling on one knee, one fist resting on the floor, head bowed, still"),
"quiet": ("고요하게 서기", 10, "b10_3", "b10_3", ["거의 움직이지 않는다", "대신 배경과 빛으로 말한다"], "standing completely still and relaxed, arms loosely at the sides, feet shoulder-width apart"),
"cast": ("마법 쏘기", 11, "b11_2", "b11_2", ["손바닥에서 빛이 시작된다", "뒷발에서 손까지 비스듬히 이어진다"], "side view, casting magic with one arm stretched forward and palm open, the other fist at the hip, long front stance"),
"wand": ("지팡이 들고 한 발", 11, "b11_3", "b11_3", ["골반과 어깨가 반대로 기운다", "든 손에서 뜬 발까지 S자로 흐른다"], "standing on one leg on tiptoe, one arm raised holding a short wand, the other arm stretched out to the side, the free leg bent behind"),
}
BY_STEP = {}
for k, v in POSES.items(): BY_STEP.setdefault(v[2], []).append(k)
def prompt(k):
    return ("Use reference image 1 for the pose only (a body mannequin or a colored stick figure; red-orange = her left arm, yellow = her right arm, blue = her left leg, purple = her right leg). "
            f"Pose: {POSES[k][5]}. Copy the joint angles, the tilt of the hips and shoulders and the camera angle from image 1. Do not draw the mannequin, the colored lines or the dots. "
            "Use reference image 2 for the character: face, hair, outfit and colors. Adult proportions of about 7 heads tall.")
# 비율표: (이름, 키에 대한 비율, cm(키 162.85), 설명)
S0 = 162.85
RATIO = [("머리 끝~턱", .134, None, "그리기에서 쓰는 7.5등신 기준"), ("어깨 너비(뼈끝 사이)", 36.53 / S0, 36.53, "머리 높이의 약 1.7배"), ("엉덩이 너비", 35.38 / S0, 35.38, "어깨뼈 너비와 거의 같다"), ("위팔", 31.12 / S0, 31.12, "어깨 → 팔꿈치"), ("아래팔", 24.13 / S0, 24.13, "팔꿈치 → 손목"), ("손", 18.11 / S0, 18.11, "턱에서 이마 가운데까지와 비슷"),
         ("다리(엉덩이 옆뼈~바닥)", 84.54 / S0, 84.54, "키의 절반을 조금 넘는다"), ("무릎 높이", 44.90 / S0, 44.90, "무릎뼈 가운데"), ("발 길이", 24.63 / S0, 24.63, "아래팔과 거의 같다")]
