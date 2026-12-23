# -*- coding: utf-8 -*-
"""2부 검산과 연습장 미션 판정 (로컬 서버 8765)"""
import asyncio, json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from playwright.async_api import async_playwright
from make_requests2 import CHS
from meta18_p2 import BENCH
bad = 0
def k(n, a, b, t=.006):
    global bad; o = abs(a - b) <= t; bad += not o; print("OK " if o else "BAD", n, round(a, 4), b)
h = math.hypot
k("1-1 1m 발", h(1, .3), 1.04); k("1-1 1m 머리", h(1, 1.2), 1.56); k("1-1 비", h(1, .3) / h(1, 1.2), .67); k("1-1 3m", h(3, .3) / h(3, 1.2), .93); k("1-1 3m 발", h(3, .3), 3.01); k("1-1 3m 머리", h(3, 1.2), 3.23)
c, s = lambda d: math.cos(math.radians(d)), lambda d: math.sin(math.radians(d))
k("cos20", c(20), .94); k("sin20", s(20), .34); k("cos50", c(50), .64); k("sin50", s(50), .77)
k("2-2", 1.6 ** 2, 2.56); k("3-1 37도", math.degrees(math.atan(3 / 4)), 37, .5); k("3-1 61도", math.degrees(math.atan(16 / 9)), 61, .5); k("3-3", 196 / 280, .7)
f = lambda z: 10 * abs(1 / z - .5)
k("5-2 1m", f(1), 5); k("5-2 3m", f(3), 1.7, .05); k("5-2 5m", f(5), 3); k("6-3", 22 / 300 * 163, 12, .5); k("7-1", 1.3 ** 2, 1.69); k("7-1b", 1.15 ** 2, 1.32); k("7-3", 3.24 / 8.24, .39); k("7-3b", 1 / 6, .17); k("8-1", .9 ** 14, .23); k("8-1b", .95 ** 14, .49)
k("9-1 전신", 5 / 220, .023); k("9-1 허리", 5 / 120, .042); k("9-1 손", 5 / 50, .1); at = lambda a, b: math.degrees(math.atan(a / b)); k("9-4", at(15, 60), 14, .5); k("9-4b", at(15, 20), 37, .5); k("9-4c", at(5, 20), 14, .5)
import re
for P in CHS:
    J = P["meet"]; t = " ".join(x[2] for x in J["result"]); m = re.search(r"(\d+) 대 (\d+)", t); k(f"{P['no']}장 A", sum(J["a"][1]), int(m[1])); k(f"{P['no']}장 B", sum(J["b"][1]), int(m[2]))
async def main():
    global bad
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"]); g = await b.new_page(viewport={"width": 390, "height": 900}); await g.route("**/fonts.g*/**", lambda r: r.abort())
        await g.goto("http://localhost:8765/part2/practice.html"); await g.wait_for_timeout(1500)
        n = lambda i: g.locator(f"#{i} .missions li.done").count()
        z = [await n(i) for i in ("build", "one", "desk2")]; print("처음", z); bad += sum(z) != 0
        for o in "abc":
            await g.select_option("#build [name=order]", o)
            for key, vals in BENCH["order"][o]["ok"].items(): await g.select_option(f"#build [name={key}]", vals[0])
        await g.locator("#build .panel").screenshot(path="/tmp/bench.png")
        await g.click(".tabs [data-t=one]")
        for _ in range(8): await g.click(f"#one .deskopts button[data-k='{await g.get_attribute('#one', 'data-ans')}']")
        await g.click(".tabs [data-t=desk2]")
        for _ in range(8): await g.click(f"#desk2 .deskopts button[data-k='{await g.get_attribute('#desk2', 'data-ans')}']")
        z = [await n(i) for i in ("build", "one", "desk2")]; print("끝", z); bad += z != [3, 3, 3]
        await b.close()
asyncio.run(main()); print("BAD", bad)
