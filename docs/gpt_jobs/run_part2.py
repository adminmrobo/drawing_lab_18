# -*- coding: utf-8 -*-
"""한 번에 실행: 옛 의상 그림은 out_old 로 옮기고, 없는 그림만 새로 만든다.  python run.py"""
import os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out"); MARK = os.path.join(OUT, "sportswear_v2.done")
OLD = ['ref_haru_suit', 'ref_sia_suit', 'ref_moa_suit', 'ref_teacher_suit', 'p2_cover_index', 'p2_cover_02', 'q2_1', 'q2_1_b', 'q2_2', 'q2_2_b', 'q2_3', 'p2_cover_03', 'q3_1', 'q3_1_b', 'q3_2', 'q3_2_b', 'q3_3', 'q3_3_b', 'p2_cover_04', 'q4_1', 'q4_1_b', 'q4_2', 'q4_3', 'q4_3_b', 'q4_4', 'p2_cover_05', 'q5_1', 'q5_1_b', 'q5_2', 'q5_2_b', 'q5_3', 'q5_4', 'q5_4_b', 'p2_cover_07', 'q7_1', 'q7_1_b', 'q7_2', 'q7_2_b', 'q7_3', 'p2_cover_08', 'q8_1', 'q8_2', 'q8_2_b', 'q8_3', 'q8_3_c', 'q8_3_b', 'p2_cover_09']
if not os.path.exists(MARK):
    os.makedirs(OUT, exist_ok=True); n = 0
    for k in OLD:
        p = os.path.join(OUT, k + ".png")
        if os.path.exists(p):
            os.makedirs(os.path.join(H, "out_old"), exist_ok=True); shutil.move(p, os.path.join(H, "out_old", k + ".png")); n += 1
    open(MARK, "w").write("ok"); print("옛 의상 그림", n, "장을 out_old 폴더로 옮겼습니다.")
sys.exit(subprocess.call([sys.executable, os.path.join(H, "gpt_images.py")] + sys.argv[1:], cwd=H))
