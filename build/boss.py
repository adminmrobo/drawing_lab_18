# -*- coding: utf-8 -*-
"""관 끝의 몬스터 전투. 공격(그림) → 받아칠 원리 고르기. 요청 그림 boss_NN도 여기서 가져간다."""
from dsl import D
def R(fig, atk, opts, ans, ok, no, link): return dict(fig=fig, atk=atk, opts=opts, ans=ans, ok=ok, no=no, link=link)
BOSS = {
3: dict(name="몬스터 주판봇", who=["jupanbot"], hp="1관 문지기", title="1관 문지기 — 몬스터 주판봇",
  img=("1관 전투 — 거대한 몬스터 주판봇의 곧은 주먹을 하루·시아·박사가 받아치는 장면", ["botm", "haru", "sia", "doctor"], "boss battle in a bright arena in front of a big round gate: the big monster AbaBot throws a perfectly straight stiff punch; Haru slips under it with tilted hips and shoulders, Sia bends away in a flowing S-curve, the Professor answers with a high side kick; playful, nobody is hurt"),
  intro="주판:e01|1관의 문지기, 몬스터 주판봇입니다! 모두 저처럼 뻣뻣해지십시오!\nX1|1부에서 3부까지 배운 원리로 받아치면 돼요!\nX3|틀려도 괜찮아요. 제가 회복시켜 드릴게요.",
  rounds=[R(0, "차렷 저주! 하루의 어깨와 골반이 수평으로 굳었습니다.", ["주먹을 더 높이 든다", "골반을 기울이고 어깨는 반대로 기울인다", "표정을 무섭게 바꾼다"], 1, "두 선이 반대로 기울자 하루가 움직입니다!", "팔과 얼굴은 멀쩡합니다. 어깨선과 골반선을 보세요.", ("01_contrapposto.html#s1", "1부 두 선")),
          R("bend", "꺾기 저주! 시아가 허리에서만 뚝 꺾였습니다.", ["허리를 더 세게 꺾는다", "머리부터 발끝까지 곡선 하나로 잇는다", "다리를 곧게 붙인다"], 1, "곡선이 이어지자 시아가 물처럼 빠져나갑니다!", "한 곳만 꺾여서 끊겨 보입니다. 온몸을 함께 써 보세요.", ("02_s_curve.html#s1", "2부 S자")),
          R(1, "역관절 저주! 박사의 팔꿈치가 반대로 돌아갔습니다.", ["팔꿈치를 안쪽으로 굽힌다", "팔을 더 굵게 그린다", "반대쪽 팔도 똑같이 꺾는다"], 0, "0°에서 멈추고 안쪽으로 굽히자 막기 자세가 완성됩니다!", "팔꿈치는 경첩입니다. 접히는 쪽이 하나뿐이에요.", ("03_joints.html#s1", "3부 경첩"))],
  win="주판:e15|제, 제 저주가 전부 풀리다니…! 새 갑옷을 입고 돌아오겠습니다!\nX1:e01|1관 문이 열렸어요!"),
6: dict(name="몬스터 초파리", who=["fruitfly"], hp="2관 문지기", title="2관 문지기 — 몬스터 초파리",
  img=("2관 전투 — 붉은 눈을 빛내며 날아드는 거대한 몬스터 초파리와 맞서는 모아·작화선생·하루", ["flym", "moa", "teacher", "haru"], "boss battle in a bright arena in front of a big round gate: the big monster Fruit Fly swoops down with glowing red eyes, pointing one leg at the heroes; Moa punches toward the viewer with a large foreshortened fist, the Drawing Teacher holds a clear wide stance, Haru stands firm with her feet planted apart; playful, nobody is hurt"),
  intro="초파:e08|나는 힘으로 안 싸워. 약한 곳이 보이니까.\n박사:e24|조심해라. 저 녀석이 찌르는 곳은 모두 진짜 약점이다.\nX2|그러니 찌른 곳을 고치면 이깁니다.",
  rounds=[R(2, "네 주먹, 어깨에서 손까지 굵기가 똑같아. 막대기야?", ["주먹·아래팔·위팔을 따로 키운다", "팔 전체를 똑같이 두 배로 키운다", "주먹을 주머니에 넣는다"], 0, "주먹 2.5배, 팔꿈치 1.43배! 초파리가 뒤로 물러납니다.", "가까운 곳과 먼 곳의 배율이 같으면 납작해 보입니다.", ("04_overpers.html#s1", "4부 세 덩어리")),
          R("blob", "검게 칠해 봐. 하루의 팔이 어디 갔지?", ["옷의 무늬를 더 그린다", "팔을 몸 밖으로 꺼내 빈 곳을 만든다", "몸을 더 까맣게 칠한다"], 1, "팔과 몸 사이에 빈 곳이 생기자 동작이 읽힙니다!", "검게 칠하면 안쪽은 보이지 않습니다. 바깥 모양을 바꿔 보세요.", ("05_silhouette.html#s1", "5부 빈 곳")),
          R(3, "네 중심선, 발 밖이야. 톡 건드리면 넘어져.", ["그대로 버틴다", "몸을 더 기울인다", "기운 쪽으로 발을 내디딘다"], 2, "중심선이 두 발 사이로 들어왔습니다. 이제 안 넘어집니다!", "점선이 떨어지는 곳에 무엇이 있어야 할까요?", ("06_balance.html#s1", "6부 중심선"))],
  win="초파:e14|…고쳤네. 세 군데 다.\n초파|3관으로 가 봐. 주판봇이 갑옷을 새로 맞췄다더라.\nX3|방금 알려 준 거죠? 친절한 몬스터네요."),
9: dict(name="강화 몬스터 주판봇", who=["jupanbot"], hp="3관 문지기", title="3관 문지기 — 갑옷을 입은 주판봇",
  img=("3관 전투 — 저주 그림을 던지는 갑옷 주판봇과 달려드는 시아·모아·하루", ["botm", "sia", "moa", "haru"], "boss battle in a bright arena in front of a big round gate: the big monster AbaBot, now with extra shiny shoulder armor, throws glowing blank picture cards; Sia, Moa and Haru dash at it in mid-motion, long hair and belts streaming behind them, fists halfway extended; playful, nobody is hurt"),
  intro="주판:e01|갑옷도 새로 맞추고 저주 카메라도 샀습니다! 이번에는 움직임을 멈춰 드리죠!\n시아:e24|1관에서 만난 분이네요.\nX1|7부에서 9부까지 배운 걸 떠올려요!",
  rounds=[R(4, "역풍 저주! 왼쪽으로 달리는 하루의 머리카락이 앞으로 날립니다.", ["머리카락을 짧게 자른다", "머리카락을 가는 쪽의 반대로 흘린다", "달리기를 멈춘다"], 1, "머리카락이 뒤로 흐르자 속도가 살아납니다!", "하루는 왼쪽으로 갑니다. 하루가 맞는 바람은 어느 쪽으로 불까요?", ("07_hair_cloth.html#s1", "7부 반대쪽")),
          R(5, "가면 저주! 화난 모아의 얼굴에 웃음을 붙였습니다.", ["얼굴과 몸을 같은 감정으로 맞춘다", "더 크게 웃긴다", "주먹을 하나 더 그린다"], 0, "눈썹과 어깨가 같은 말을 하자 모아의 기합이 통합니다!", "몸은 화났는데 얼굴은 웃습니다. 무엇을 맞춰야 할까요?", ("08_emotion.html#s3", "8부 맞춤과 어긋남")),
          R("end", "정지 저주! 하루가 팔을 다 뻗은 채 기념사진이 되었습니다.", ["팔을 더 길게 늘인다", "뻗는 도중의 순간으로 되돌린다", "배경에 기념비를 세운다"], 1, "한가운데는 속도 100%! 카메라가 따라오지 못합니다.", "다 뻗은 순간의 속도는 얼마였죠?", ("09_action.html#s1", "9부 한가운데"))],
  win="주판:e15|갑옷이… 너무 무거웠습니다…\nX3:e01|수고했어요. 회복 주스 드릴까요? 몬스터도 마셔도 돼요.\n주판|…딸기 맛으로 부탁드립니다."),
12: dict(name="최종 보스 초파리·주판봇", who=["jupanbot", "fruitfly"], hp="마지막 문", title="최종 보스 — 힘과 눈이 합쳐지다",
  img=("최종 전투 — 합체한 주판봇과 초파리에게 다섯 사람이 함께 맞서는 장면", ["boss", "haru", "sia", "moa", "teacher", "doctor"], "final boss battle in a large bright arena: the giant combined monster (the Fruit Fly riding on armored AbaBot's shoulders) looms in the center; Haru, Sia, Moa, the Drawing Teacher and the Professor attack together from both sides, each in a different clearly readable dynamic pose, soft golden light gathering around Haru's fist; playful, nobody is hurt"),
  intro="주판:e01|힘은 제가!\n초파:e08|눈은 내가. 이번에는 다섯 줄을 한꺼번에 무너뜨릴 거야.\n박사:e24|모두 자세 잡아라! 위에서부터 한 줄씩이다!\n하루:e24|네!",
  rounds=[R(0, "① 기울기 공격 — 겨눔 자세가 차렷으로 굳는다!", ["\"왼쪽 골반은 올리고 어깨는 반대로 기울인다\"", "\"더 멋있고 강하게\"", "\"주먹에 번개를 두른다\""], 0, "첫 줄 회복. 하루가 자세를 잡습니다.", "무엇을 어떻게 기울일지 적힌 문장을 찾으세요.", ("12_failure_lab.html#f1", "실패 1")),
          R(2, "② 원근 공격 — 모아의 주먹이 막대로 변한다!", ["\"주먹을 아주 자세하게 그린다\"", "\"팔에 무늬를 넣는다\"", "\"주먹은 가장 크게, 아래팔은 작게, 위팔은 가장 작게\""], 2, "둘째 줄 회복. 모아의 주먹이 화면을 가득 채웁니다.", "세 덩어리의 크기가 적힌 문장을 찾으세요.", ("12_failure_lab.html#f3", "실패 3")),
          R(3, "③ 무게 공격 — 시아가 허공에 기댄다!", ["\"벽을 투명하게 그린다\"", "\"한 발을 옆으로 내디뎌 중심이 두 발 사이에 온다\"", "\"더 여유로운 표정\""], 1, "셋째 줄 회복. 시아가 단단히 디디고 섭니다.", "발의 자리가 적힌 문장을 찾으세요.", ("12_failure_lab.html#f4", "실패 4")),
          R(4, "④ 흐름 공격 — 머리카락이 거꾸로 날린다!", ["\"왼쪽으로 달리고, 머리카락은 오른쪽으로 흐른다\"", "\"머리카락이 아름답게 날린다\"", "\"머리카락을 더 길게\""], 0, "넷째 줄 회복. 하루가 바람을 가릅니다.", "두 방향이 모두 적힌 문장이어야 합니다.", ("12_failure_lab.html#f5", "실패 5")),
          R(6, "⑤ 효과 공격 — 빛이 작화선생의 얼굴을 덮는다!", ["\"빛을 두 배로 늘린다\"", "\"빛은 등 뒤와 허리 앞으로만 지나가고 얼굴은 비운다\"", "\"얼굴을 지운다\""], 1, "마지막 줄 회복! 하루의 주먹이 빛나고, 다섯 사람이 함께 뛰어듭니다!", "빛이 지나가도 되는 곳이 적힌 문장을 찾으세요.", ("12_failure_lab.html#f7", "실패 7"))],
  win="주판:e15|졌습니다! 완벽한 패배입니다!\n초파|합격. 다섯 줄 다 봤네.\n하루:e04|…합격이요?\n박사:e19|후후. 이 둘에게 몬스터 역할을 맡긴 사람이 나다. 연습 상대가 있어야 실력이 늘지.\n초파:e13|약점을 알려 주는 게 몬스터의 일이거든.\nX3:e01|모두 수고했어요. 회복 주스, 이번에는 일곱 잔이에요!"),
}
for b in BOSS.values(): b["intro"], b["win"] = D(b["intro"]), D(b["win"])
