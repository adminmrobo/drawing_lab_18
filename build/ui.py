# -*- coding: utf-8 -*-
"""조작판 HTML 조각 도우미."""
def R(name, lab, mn, mx, st, v):
    return f'<label>{lab} <input type="range" name="{name}" min="{mn}" max="{mx}" step="{st}" value="{v}"></label>'
def S(name, lab, opts, sel=None):
    o = "".join(f'<option value="{v}"{" selected" if v == sel else ""}>{t}</option>' for v, t in opts)
    return f'<label>{lab} <select name="{name}">{o}</select></label>'
def CB(name, lab, on=False):
    return f'<label><input type="checkbox" name="{name}"{" checked" if on else ""}> {lab}</label>'
def BT(pairs, on=0):
    return "".join(f'<button type="button" data-v="{v}"{" class=on" if i == on else ""}>{t}</button>' for i, (v, t) in enumerate(pairs))

def G(key, note, ctrl, **spec):
    """공용 표정 패널(P.gen). spec: m·base·sel·on·rng·keys·tip·gauges·fx·cmp·post"""
    return dict(key=key, note=note, ctrl=ctrl, spec=spec)
def SEL(name, lab, opts, sel=None):
    """opts: [(값, 글, 부품dict)] → (조작판 HTML, sel 사전)"""
    return S(name, lab, [(v, t) for v, t, _ in opts], sel or opts[0][0]), {name: {v: p for v, _, p in opts}}
