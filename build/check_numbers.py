# -*- coding: utf-8 -*-
"""본문 숫자 검산. python3 build/check_numbers.py"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from make_requests import PARTS
ok = True
def chk(n, got, want, tol=0.006):
    global ok; g = abs(got - want) <= tol; ok &= g; print("OK " if g else "XX ", n, round(got, 4), "기대", want)
t = lambda a: math.tan(math.radians(a)); c = lambda a: math.cos(math.radians(a))
chk("tan6", t(6), .105, .001); chk("tan8", t(8), .141, .001); d = 14 * (t(6) + t(8)); chk("접힌 옆구리", 30 - d, 26.6, .05); chk("늘어난 옆구리", 30 + d, 33.4, .05); chk("차이", 2 * d, 6.9, .05)
chk("S자 폭 0.6", 8 + .6 * 42, 33, .3); chk("33/165", 33 / 165, .2); chk("12% 26% 순서", .12 < .2 < .26, True)
for e, z, w in [(3.5, 3, 117), (3.5, 12, 29), (1.2, 3, 40), (1.2, 12, 10)]: chk(f"눈높이 {e}/{z}", 100 * e / z, w, .5)
chk("벌어짐 3.5", 350 / 3 - 350 / 12, 88, .6)
h = lambda a: 90 - 90 * c(a); chk("발 45", h(45), 26, .5); chk("발 90", h(90), 90); chk("발 105", h(105), 113, .5); chk("cos105", c(105), -.259, .001)
chk("주먹 60", 100 / 40, 2.5); chk("팔꿈치 30", 100 / 70, 1.43); chk("퀴즈 50", 100 / 50, 2); chk("선 1.8×2.4", 1.8 * 2.4, 4.3, .05); chk("2.6/.6", 2.6 / .6, 4.3, .05); chk("2/.6", 2 / .6, 3.3, .05); chk("2/.5", 2 / .5, 4)
chk("빈 곳", 1 - 6480 / (90 * 180), .6); chk("무게중심", .08 * 20 + .5 * 6 + .42 * -2, 3.76); chk("질량 합", .081 + .497 + 2 * (.028 + .022) + 2 * (.1 + .061), 1.0, .001); chk("짐20", 500 / 60, 8.3, .05); chk("짐40", 1000 / 60, 16.7, .05)
chk("바람", -10 + 6, -4); chk("채움 80·3.2·90", .34 + 80 / 90 * 3.2 / 3.4 * .36 + .9 * .22, .84, .005)
f = lambda x: (1 - math.cos(math.pi * x)) / 2; chk("뻗음 .25", f(.25), .15, .005); chk("뻗음 .5", f(.5), .5); chk("뻗음 .75", f(.75), .85, .005)
chk("효과선 20", 20 * 4 / 360, .22, .003); chk("효과선 52", 52 * 4 / 360, .58, .003); chk("밝기", .95 - .15, .8)
W = {1: (27, 19), 2: (26, 23), 3: (27, 24), 4: (27, 23), 5: (28, 25), 6: (28, 27), 7: (28, 26), 8: (28, 27), 9: (25, 26), 10: (28, 26), 11: (28, 28), 12: (13, 28)}
for P in PARTS: chk(f"{P['no']}장 점수", sum(P["judge"]["a"][1]), W[P["no"]][0]); chk(f"{P['no']}장 점수 b", sum(P["judge"]["b"][1]), W[P["no"]][1])
chk("결승 합계 하루", 25 + 28, 53); chk("결승 합계 시아", 26 + 26, 52)
import re
_b = dict(re.findall(r"(\w+):([.\d]+)", re.search(r"var B=\{(.*?)\}", open(os.path.join(os.path.dirname(__file__), "js_pose3d.js")).read()).group(1)))
for n, cm in dict(ua=31.12, fa=24.13, hand=18.11, foot=24.63, ank=6.27).items(): chk("인형 " + n, float(_b[n]), cm / 162.85, .001)
chk("인형 다리", float(_b["th"]) + float(_b["sh"]) + float(_b["ank"]), 84.54 / 162.85, .001); chk("인형 무릎", float(_b["sh"]) + float(_b["ank"]), (44.90 + 43.78) / 2 / 162.85, .001)
print("숫자 검산 통과" if ok else "숫자 검산 실패"); sys.exit(not ok)
