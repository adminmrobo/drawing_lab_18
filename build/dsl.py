# -*- coding: utf-8 -*-
"""본문 도우미. 단계 하나의 그림(A)과 비교 그림(B)을 함께 적어, 페이지와 그림 요청이 같은 원본을 쓰게 한다."""
from panels_ctrl import PC
def D(s):
    """'박사:e07|말' 여러 줄 → 대화 목록"""
    K = {"박사": "doctor", "하루": "haru", "시아": "sia", "모아": "moa", "선생": "teacher", "주판": "jupanbot", "초파": "fruitfly", "X1": "x1", "X2": "x2", "X3": "x3", "탕": "tang", "미키": "miki", "상현": "sanghyun", "준서": "junseo"}
    E = {"박사": "e08", "하루": "e13", "시아": "e13", "모아": "e13", "선생": "e13", "주판": "e16", "초파": "e09", "X1": "e09", "X2": "e16", "X3": "e04", "탕": "e13", "미키": "e13", "상현": "e13", "준서": "e13"}
    out = []
    for l in s.strip().split("\n"):
        h, t = l.strip().split("|", 1); n, _, e = h.partition(":"); out.append((K[n], e or E[n], t))
    return out
def M(ask, words, tries, school, formula, pieces, comment):
    return dict(ask=ask, words=words, tries=tries, school=school, formula=formula, pieces=pieces, comment=comment)
def ST(no, i, title, sub, how, day, why, easy, daily, field, talk, solve, A, ai, limit, quiz, B=None, math=None):
    """A = (그림 설명, [인물], 영어 장면, 비율) · B = (제목, 그림 설명, 영어로 바꿀 한 가지, [확인할 것 3개])"""
    return dict(id=f"s{i}", title=title, sub=sub, how="방법: " + how, day="일상: " + day, why=why, easy=easy, daily=daily, field=field, talk=D(talk), panel=PC(f"p{no}_{i}" if no < 12 else "p12_order"), solve=solve,
                key=f"b{no}_{i}", A=A, B=B, img=(f"b{no}_{i}", A[0], A[3]), ai=ai, limit=limit, quiz=quiz, math=math)
def PART(no, slug, title, short, kicker, desc, lead, three, cover, intro, steps, match, judge, summary, outro):
    return dict(no=no, file=f"{no:02d}_{slug}.html", og=f"og_{no:02d}.jpg", cover_key=f"cover_{no:02d}", title=title, short=short, kicker=kicker, desc=desc, lead=lead, three=three,
                cover_cap=cover[0], cover_who=cover[1], cover_en=cover[2], cover_cast=cover[3], intro=D(intro), steps=steps, match=match, judge=judge, summary=summary, outro=D(outro))
def J(title, setup, items, a, b, comments, result):
    return dict(title=title, setup=D(setup), items=items, a=a, b=b, comments=D(comments), result=D(result))
W, T = "16/9", "2/3"
