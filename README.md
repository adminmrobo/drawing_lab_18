# 구조 먼저 그리기 연구실 18 · 포즈·격투 편 — 네 개의 문과 몬스터

연구소 식구끼리 대련하고 관 끝마다 몬스터와 싸우며 살아 있는 포즈의 원리 열한 가지를 배우는 해설 사이트입니다.

- 사이트: https://adminmrobo.github.io/drawing_lab_18/
- 글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)

## 첫 화면
`index.html`은 영화 포스터 형식의 소개 페이지이고, 1부 목차는 `part1.html`입니다(예전 `#source`, `#parts` 같은 주소는 자동으로 이어집니다).
- 빌드 `build/page_home.py`(`build2.py`가 마지막에 부름) · 포스터 16장(1부·2부) 요청문 `build/requests_poster.py` → `docs/gpt_jobs/jobs_poster.jsonl`
- `assets/img/poster_*.webp`가 있으면 새 포스터를, 없으면 이미 있는 그림을 잘라 씁니다. 제목과 크레딧은 그림이 아니라 페이지에 적습니다.

- 요약표와 수업 안내 `summary.html`(`build/page_summary.py`): 각 장의 정리 표 모음, 15주 수업과 두 시간 특강 예시
- 휴대폰 실험 화면 `build/js_fit.js`: 그림 옆 글자 단을 아래로 내리고 조절 막대에 지금 값을 적습니다
- 페르소나 검사 기록 `docs/persona_review.md` · 실제 독자용 인쇄 시험지 `reader_test.html`
- 실습 45개의 한글 프롬프트 `build/ko_prompts.py`. 영어판과 견준 45쌍은 `ko_en.html`, 요청문은 `docs/gpt_jobs/jobs_ko_sample.jsonl`(8장)과 `jobs_ko_rest.jsonl`(37장), 한 줄씩 고쳐 다시 만든 `jobs_ko_fix.jsonl`(8장)

## 1부 포즈·격투
| 관 | 장 |
|---|---|
| 1관 버티는 몸 | 1 콘트라포스토 · 2 S자 · 3 관절과 근육 |
| 2관 다가오는 몸 | 4 과장 원근 · 5 실루엣 · 6 무게중심 |
| 3관 살아 있는 몸 | 7 머리와 옷 · 8 감정 포즈 · 9 액션 |
| 4관 빛나는 몸 | 10 필살기 · 11 마법 · 12 실패 실험실 |
| 마지막 장 | 13 실전 연습장(포즈 교정소 · 실루엣 대기실 · 필살기 문장 공방 · 진단 데스크) |

## 2부 구도와 프롬프트
[part2/](https://adminmrobo.github.io/drawing_lab_18/part2/index.html) — 대회 뒤 화보집을 만들며 화면을 배웁니다. 1 카메라 · 2 큰 모양 · 3 화면 나누기 · 4 눈길 · 5 깊이와 자르기 · 6 담는 범위 · 7 여럿 · 8 네 덩어리로 나눠 적기 · 9 특집 촬영(포옹·키스 장면) · 10 연습장.
- 본문 `build/p2_a.py`(1~4장) · `p2_b.py`(5~8장) · `p2_c.py`(5장 4단계, 9장, 촬영 뒤, 단계별 용사물 장면) · 자료 `meta18_p2.py` · 실험 `js_part2.js` · 빌드 `build2.py`(`build.py` 다음에 실행)
- 그림 상세 화면 `part2/img/*.html` 91쪽과 모아 보기 `part2/gallery.html`: 한 장을 열 가지로 나눠 읽고 A·B를 다섯 항목으로 견줍니다. 측정 `analyze_part2.py` → `analysis_part2.json`, 보고 적은 값 `cards_part2.py`, 쪽 만들기 `details.py`
- 1부도 같습니다. 상세 화면 `img/*.html` 86쪽과 모아 보기 `gallery.html`(실패 그림과 고친 그림도 견줌): 측정 `analyze_part2.py <모델> assets/img 1` → `analysis_part1.json`, 보고 적은 값 `cards_part1.py`, 쪽 만들기 `details1.py`(build2.py가 함께 부름), 점검 `check_details.py`
- 1부 겹쳐 보기 `cast.html`(도복, 12장면). 2부는 1부와 짝이 되는 두 자료실을 둡니다. 구도 구조도 `part2/poses.html`(카메라·자리를 바꿔 보는 30단계)과 구도 겹쳐 보기 `part2/cast.html`(식구 그림, 겹치지 않은 것과 겹친 것). 30단계는 2부 전체 흐름 1~9장을 따릅니다: 장면 `comp30.py`, 자세 `js_poses2.js`, 그리기와 구도 선 `js_comp.js`, 화면 조작 `js_compview.js` → `make_comp.py`(자료, `part2/comp/`) → `requests_comp.py`(요청문 58장) → `page_cast2.py`(두 페이지, `build2.py`가 부름) → `check_comp.py`. 9단계는 먼저 받은 그림(`cast2.py`, `part2/cast/`), 21단계는 `part2/comp/`의 58장(`s1_3_all.webp` 꼴)을 씁니다
- 1부·2부 목차의 움직이는 썸네일: `python3 build/make_thumbs.py [gallery|poses|cast|p1_gallery|p1_poses|p1_cast]` → `assets/thumb/`(움직임 `.webp`, 멈춘 그림 `_still.webp`)
- 그림 요청 `make_requests2.py` → `docs/gpt_jobs/jobs_part2.jsonl` · 검산과 미션 판정 `check_part2.py`
- 스킨십·포옹·키스 장면의 상대역은 [AI 손님 방명록](https://github.com/adminmrobo/ahn_boat_reviewer_lab)의 남성 손님 넷이 대역으로 맡습니다: 탕(하루) · 니시우치 미키(시아) · 박상현(모아) · 조준서(작화선생)
- 실험 속 인물은 `make_sprites.py`·`make_camframes.py`로 미리 그려 `part2/sp`, `part2/cam`에 둡니다.

## 역할
| 역할 | 인물 |
|---|---|
| 파티원 | 하루 · 시아 · 모아 · 작화선생 · 박사 |
| 몬스터 | 주판봇(1관·3관) · 초파리(2관) · 둘의 합체(최종) |
| NPC | X1 길 안내·상점 · X2 원리 담당 · X3 회복소 |

몬스터 전투는 3·6·9·12장 끝에 있습니다(`build/boss.py`, `build/js_boss.js`).

## 포즈 구조도
[poses.html](https://adminmrobo.github.io/drawing_lab_18/poses.html) — 여성 실측 비율(ANSUR II 2012 여성 평균)의 입체 인형과 관절점 17개 뼈대. 주요 자세 28개와 이어지는 동작 5가지를 돌려 보고 PNG·JSON으로 내려받습니다.

인형 자리에 타이즈를 입은 X1·X2·X3가 **같은 크기, 같은 자세**로 섭니다(`build/js_tights3d.js`). 카메라 앵글(옆 회전·위아래·거리·기울기·담는 범위·인물 자리)을 정하면 「프롬프트 분해」(`build/js_promptlab.js`)가 그 장면을 **자세 · 구도 · 화풍과 느낌 · 세부** 네 덩어리 문장으로 나누고 다시 합칩니다. 구도 틀 12가지, 하나만 바꿔 견주는 A·B 문장을 포함합니다.
- 자세 값 `build/js_poses.js` · 엔진 `build/js_pose3d.js` · 화면 `build/js_viewer.js` · 이름과 문장 `build/poses.py`
- 자세를 고치면 `python3 build/make_pose.py`(로컬 서버 8765 필요) 다음에 `build.py`

## 겹쳐 보기
[cast.html](https://adminmrobo.github.io/drawing_lab_18/cast.html) — 자세와 카메라(옆 회전·위아래·거리)를 정한 장면 12개에 X1·X2·X3를 세우고 뼈대를 겹쳐 봅니다.
- 장면 값 `build/cast.py` → `make_cast.py` → `make_requests.py` → `build.py`
- 받은 그림은 `assets/cast/{장면}_{사람}.webp`(800×1200)로 넣고, 뼈대 자리가 어긋나면 `cast.py`의 `FIT`으로 맞춥니다.

## 다시 만들기
```
python3 build/make_requests.py   # 그림 요청 docs/gpt_jobs/jobs.jsonl
python3 build/build.py           # 페이지 + assets/panels.js
python3 build/check_numbers.py   # 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 -m http.server 8765 &    # 아래 두 점검에 필요
python3 build/check_pages.py     # 390·1280px 넘침, 오류
python3 build/check_missions.py  # 연습장 미션 판정
python3 build/check_boss.py      # 몬스터 전투 판정
```
- 본문: `build/content_a.py`(1~4장) · `content_b.py`(5~8장) · `content_c.py`(9~12장)
- 격투 인형 엔진: `build/js_fig.js`, 실험: `js_panels1.js`·`js_panels2.js`, 연습장: `js_practice.js`
- 그림 108장은 GPT로 만들었습니다(2026-12-23). `assets/img/{키}.webp`에 있고, 실제 결과는 `build/img_notes.py`에 적었습니다.

## 출처
シカタシヨミ(시카타 시요미), 『デジタルイラストの「構図・ポーズ」事典 キャラクターを引き立てる絵作りの秘訣40』, SBクリエイティブ, 2017, ISBN 978-4-7973-8963-0의 Part 1 구도(p.6~118)와 Part 2 포즈(p.119~170)의 원리를 참고했습니다. 그림·문장·도식은 옮기지 않았고 저장소에도 넣지 않았습니다. 무게중심 계산은 Winter(2009)의 몸 부위별 무게 비율을 씁니다.

캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.
