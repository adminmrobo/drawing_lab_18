# -*- coding: utf-8 -*-
"""2부 본문 도우미"""
from dsl import D, M, W, T
def R(n, lab, a, b, st, v): return f'<label>{lab} <input type="range" name="{n}" min="{a}" max="{b}" step="{st}" value="{v}"></label>'
def S(n, lab, opts, v=None): return f'<label>{lab} <select name="{n}">' + "".join(f'<option value="{k}"{" selected" if k == v else ""}>{t}</option>' for k, t in opts) + "</select></label>"
def C(n, lab, on=False): return f'<label><input type="checkbox" name="{n}"{" checked" if on else ""}> {lab}</label>'
def ST(no, i, title, sub, how, day, why, easy, daily, field, talk, note, ctrl, solve, weak, strong, A, ai, limit, quiz, B=None, math=None):
    """weak = 흐릿한 말, strong = (보이는 말 영어, 뜻) · A = (그림 설명, [인물], 영어 장면, 비율) · B = (제목, 그림 설명, 바꿀 한 가지, [확인 3])"""
    return dict(no=no, i=i, id=f"s{i}", key=f"q{no}_{i}", title=title, sub=sub, how="방법: " + how, day="일상: " + day, why=why, easy=easy, daily=daily, field=field, talk=D(talk), note=note, ctrl=ctrl, solve=solve, weak=weak, strong=strong, A=A, ai=ai, limit=limit, quiz=quiz, B=B, math=math)
def PT(no, slug, title, short, who, desc, lead, three, cover, intro, steps, meet, summary, outro):
    return dict(no=no, slug=slug, file=f"part2/{no:02d}_{slug}.html", title=title, short=short, who=who, desc=desc, lead=lead, three=three, cover=cover, intro=D(intro), steps=steps, meet=meet, summary=summary, outro=D(outro))
def MEET(setup, q, items, a, b, comments, result): return dict(setup=D(setup), q=q, items=items, a=a, b=b, comments=D(comments), result=D(result))
