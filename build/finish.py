# -*- coding: utf-8 -*-
"""모든 페이지에 '본문 바로 가기'를 넣는다(글쇠와 화면 낭독기 사용자용). build2.py가 마지막에 부른다."""
import glob, os
from build import ROOT
def run():
    n = 0
    for p in ["*.html", "practice/*.html", "part2/*.html", "img/*.html", "part2/img/*.html"]:
        for f in glob.glob(os.path.join(ROOT, p)):
            s = open(f).read()
            if 'class="skip"' in s or "<body" not in s or "</nav>" not in s: continue
            i = s.index(">", s.index("<body")) + 1
            s = s[:i] + '\n<a class="skip" href="#main">본문 바로 가기</a>' + s[i:]
            s = s.replace("</nav>", '</nav>\n<div id="main" tabindex="-1"></div>', 1)
            open(f, "w").write(s); n += 1
    print("skip link", n)
