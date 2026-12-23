# -*- coding: utf-8 -*-
"""겹쳐 보기 장면 12개: 자세 + 카메라. 네 사람(하루·시아·모아·작화선생)이 같은 뼈대, 같은 카메라로 나온다.
yaw 옆 회전(+ 는 카메라가 화면 오른쪽으로 돎), pitch 위아래(+ 는 위에서 내려다봄), dist 카메라 거리(키 = 1, 가까울수록 광각 느낌)"""
CAST = [
 dict(id="c01", pose="guard", yaw=30, pitch=0, dist=3.2, shot="눈높이 · 비스듬한 앞", why="기준이 되는 화면입니다. 어깨선과 골반선의 기울기가 가장 정직하게 보입니다.", en="eye-level shot, three-quarter front view, normal lens"),
 dict(id="c02", pose="jump", yaw=-15, pitch=-27, dist=1.15, shot="로우 앵글 · 가까이", why="아래에서 올려다보면 발밑의 바닥이 멀어져 더 높이 뛴 것처럼 보입니다.", en="low-angle shot looking up from near the floor, wide lens, her lower body is closer to the camera"),
 dict(id="c03", pose="sdodge", yaw=-20, pitch=28, dist=2.2, shot="하이 앵글 · 비스듬한 앞", why="위에서 보면 몸이 휜 S자와 두 발의 자리가 함께 보입니다.", en="high-angle shot looking down, three-quarter view, her head is closer to the camera"),
 dict(id="c04", pose="kick", yaw=0, pitch=-9, dist=2.4, shot="낮은 눈높이 · 정면", why="카메라를 낮추면 뻗은 발이 더 높아 보입니다.", en="slightly low camera at knee height, straight front view of the side kick"),
 dict(id="c05", pose="punchcam", yaw=6, pitch=4, dist=0.78, shot="눈높이 · 아주 가까이", why="카메라가 주먹 바로 앞에 있어 주먹이 얼굴만큼 커집니다.", en="extreme close wide-angle lens at chest height, strong foreshortening, the punching fist is very large and nearest to the camera"),
 dict(id="c06", pose="low", yaw=25, pitch=38, dist=2.2, shot="하이 앵글 · 많이 내려다봄", why="두 발이 넓게 디딘 자리가 바닥에 그대로 드러납니다.", en="strong high-angle shot looking down about 40 degrees, three-quarter view, the floor area between her feet is clearly visible"),
 dict(id="c07", pose="dash", yaw=-40, pitch=-15, dist=1.0, shot="로우 앵글 · 달려오는 앞", why="카메라 쪽으로 돌려 놓으면 앞다리와 머리가 커지고 뒷다리는 작아집니다.", en="low-angle wide shot, she dashes diagonally toward the camera, front leg and head large, rear leg small in the distance"),
 dict(id="c08", pose="joy", yaw=150, pitch=12, dist=2.8, shot="뒤에서 · 비스듬히", why="얼굴이 거의 안 보여도 어깨와 손으로 기쁨이 읽힙니다.", en="rear three-quarter view from behind and slightly above, her face is mostly hidden"),
 dict(id="c09", pose="charge", yaw=-25, pitch=-24, dist=0.95, shot="강한 로우 앵글 · 가까이", why="영웅처럼 커 보이는 화면입니다. 다리가 길고 머리가 작아집니다.", en="dramatic low-angle hero shot from the floor, wide lens, legs large and head smaller because of perspective"),
 dict(id="c10", pose="kneel", yaw=35, pitch=42, dist=2.0, shot="하이 앵글 · 위에서", why="내려다보면 끝난 뒤의 고요함과 바닥에 닿은 세 곳이 잘 보입니다.", en="high-angle shot looking down about 40 degrees at the kneeling figure, three-quarter view"),
 dict(id="c11", pose="cast", yaw=55, pitch=-8, dist=1.25, shot="손 앞에서 · 가까이", why="손바닥 앞으로 카메라를 옮기면 옆모습 자세가 다가오는 자세로 바뀝니다.", en="wide-angle shot from in front of the outstretched palm, the open hand is large and near, the rear leg small and far"),
 dict(id="c12", pose="wand", yaw=20, pitch=16, dist=2.6, shot="조금 위에서 · 비스듬한 앞", why="들어 올린 손과 뜬 발이 한 화면에 들어옵니다.", en="slightly high camera, three-quarter front view"),
]
XWHO = [("x1", "X1"), ("x2", "X2"), ("x3", "X3")]
WHO = [("haru", "하루"), ("sia", "시아"), ("moa", "모아"), ("teacher", "작화선생")]
FACE = {"c01": "focused, calm confident look", "c02": "excited shout", "c03": "surprised but sharp eyes", "c04": "battle cry", "c05": "fierce shout toward the viewer", "c06": "determined, mouth closed", "c07": "determined shout", "c08": "joyful, face mostly hidden", "c09": "intense confident stare", "c10": "calm, eyes lowered", "c11": "focused stare past the palm", "c12": "gentle smile"}
# 받은 그림이 뼈대와 조금 어긋나면 뼈대를 맞춘다: {"c01_haru": (배율, 가로 이동, 세로 이동)} — 기준 화면 1024×1536
FIT = {}
