"""UIT Atlantis: the campus under the sea after the king tide to end all king tides.

usage: uv run python tools/themes/atlantis.py
"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

import math
import random

FISH = (["x..xx.", ".xxxxo", "x..xx."], [".x.xx.", ".xxxxo", ".x.xx."])


def school(m: Motion, y: int, fish, body: str, eye: str, dur: float, delay: float, right: bool = False, rise: int = -10) -> None:
    """Small fish crossing together, tails flicking."""
    a, b = Canvas(), Canvas()
    x0 = -40 if right else W + 10
    for fx, fy in fish:
        for c, art in ((a, FISH[0]), (b, FISH[1])):
            c.sprite(art, {"x": body, "o": eye}, x0 + fx, y + fy, flip=not right)
    dx = 480 if right else -480
    m.keyframed(
        f'<g class="la" style="animation-duration:.5s">{a.svg(clip=False)}</g><g class="lb" style="animation-duration:.5s;animation-delay:-.25s">{b.svg(clip=False)}</g>',
        f"0%{{transform:translate(0,0)}}75%,100%{{transform:translate({dx}px,{rise}px)}}", dur, delay,
    )


def kelp(c: Canvas, x: int, base: int, h: int, ph: float, dark: str, light: str, amp: float = 2.2) -> None:
    for i in range(h):
        t = i / h
        xx = x + math.sin(i * 0.33 + ph) * amp * t
        c.set(xx, base - i, dark)
        c.set(xx + 1, base - i, light if i % 4 < 2 else dark)
        if i % 5 == 2 and i > 3:
            c.set(xx + (2 if (i // 5) % 2 else -1), base - i, light)


def coral(c: Canvas, x: int, base: int, h: int, rng, col: str, tip: str) -> None:
    """A branching coral fan."""
    def branch(bx: float, by: float, a: float, ln: float, depth: int) -> None:
        ex, ey = bx + math.cos(a) * ln, by - math.sin(a) * ln
        c.line(bx, by, ex, ey, col)
        if depth:
            for da in (-0.55, 0.5):
                branch(ex, ey, a + da + rng.uniform(-0.15, 0.15), ln * 0.7, depth - 1)
        else:
            c.set(ex, ey, tip)
    branch(x, base, math.pi / 2, h * 0.45, 2)


def build() -> int:
    rng = random.Random(77)
    s = Scene(seed=77, bg="#04122c", shade="#020a1c", roll="#a8f0ff")
    m = Motion(s)
    s.style(
        ".shaft{animation:shaft ease-in-out infinite alternate}@keyframes shaft{from{opacity:.05}to{opacity:.2}}",
        ".puls{animation:puls ease-in-out infinite alternate}@keyframes puls{from{transform:translateY(0) scaleY(1)}to{transform:translateY(-5px) scaleY(.86)}}",
    )

    sea = Canvas()
    sea.grad(0, 0, W, 174, [(0, "#2aa6b4"), (22, "#1a8498"), (60, "#11607e"), (104, "#0c4368"), (146, "#082c52"), (172, "#06203e")])
    m.static(sea)

    # The surface far above, wavering.
    sa, sb = Canvas(), Canvas()
    for c_, ph in ((sa, 0.0), (sb, 2.4)):
        for x in range(0, W, 2):
            yy = round(1.5 + math.sin(x * 0.11 + ph) * 1.4 + math.sin(x * 0.043 + ph * 2) * 1.2)
            c_.hline(x, max(0, yy), 2, "#9ff0ea")
            if (x // 2) % 5 == 0:
                c_.hline(x, yy + 3, 3, "#58cfd0")
    m.xfade(sa, sb, 3.4, 0)

    # Light shafts slanting down at the left and right.
    for x, w, ln, dur, dl in [(10, 16, 150, 9, 0), (48, 9, 120, 12, 4), (84, 12, 96, 10, 7), (286, 10, 104, 11, 2), (320, 18, 150, 9, 5), (362, 10, 126, 13, 8)]:
        dx = ln * 0.3 * (1 if x < 192 else -1)
        m.add(f'<path {m.st("shaft", dur, dl)} fill="#b8fff0" d="M{x} 0h{w}l{dx:.0f} {ln}h-{w + 8}z"/>')

    # Something huge gliding by, far off.
    wh = Canvas()
    wx, wy = W + 20, 74
    wh.ellipse(wx + 34, wy, 34, 9, "#093456")
    wh.poly([(wx + 60, wy - 3), (wx + 84, wy - 1), (wx + 96, wy - 9), (wx + 93, wy + 1), (wx + 98, wy + 8), (wx + 84, wy + 2), (wx + 60, wy + 5)], "#093456")
    wh.poly([(wx + 22, wy + 6), (wx + 32, wy + 17), (wx + 36, wy + 6)], "#072a48")
    wh.hline(wx + 6, wy + 5, 40, "#072a48")
    wh.set(wx + 9, wy - 1, "#7ac8d8")
    wh.hline(wx + 12, wy - 8, 36, "#12506e")
    m.keyframed(f'<g {m.st("bob", 4, 0)}>{wh.svg(clip=False)}</g>', "0%{transform:translate(0,0)}70%,100%{transform:translate(-560px,22px)}", 150, 30)

    # Far reef and drowned city blocks.
    far = Canvas()
    for x in range(0, W, 9):
        far.ellipse(x + rng.uniform(-3, 3), 164 + rng.uniform(-3, 3), rng.uniform(6, 11), rng.uniform(5, 9), "#0a3558")
    for x, w, h in [(112, 12, 26), (128, 9, 18), (226, 14, 30), (246, 10, 20), (268, 9, 14)]:
        far.rect(x, 172 - h, w, h, "#0a3558")
        for yy in range(172 - h + 3, 168, 5):
            far.set(x + 2 + (yy % 3), yy, "#1a5a7a")
    far.rect(0, 166, W, 8, "#0a3558")
    m.static(far)

    school(m, 46, [(0, 0), (9, 4), (16, -3), (24, 3), (31, -1), (12, 10), (26, 11)], "#ffb04a", "#fff2c0", 70, 10)
    school(m, 100, [(0, 0), (8, 5), (15, -2), (22, 4), (5, -7)], "#7ae8f0", "#e8ffff", 85, 50, right=True, rise=8)

    # ------------------------------------------------------------ the campus
    win = lambda r: r.choice(["#ffd98a", "#ffe6a8", "#3a6a84", "#2a5674", "#ffd98a", "#7af0e0"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 18, 134, 88, 38, "#6aa6b0", "#3a7088", "#c4605a", "#8a4050", win, rng, dome=("#2a9a94", "#6ad8c8"))
    wins += hall(bld, 124, 146, 84, 26, "#5e98a6", "#346680", "#b4585a", "#7c3a4c", win, rng, dome=("#2a8c8a", "#5cc8ba"))
    panes = tower_e(bld, 292, 70, 172, "#27a0a0", "#0e4a66", "#3ab4b0", "#7ab0b8", "#42788c", "#a8dcd8", lit=0.35, rng=rng)
    m.static(bld)
    for wx_, wy_, ww, wh_ in wins + panes:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx_, wy_, ww, wh_ - (1 if (wx_, wy_, ww, wh_) in panes else 0), "#1e4a66")
            m.wrap("off", c.svg(), rng.uniform(26, 50), rng.uniform(0, 50))
    glint(m, panes, 26, 9)

    # Growth on the buildings: barnacle patches, moss, coral on the roofs.
    grow = Canvas()
    for _ in range(90):
        bx = rng.choice([rng.randint(18, 106), rng.randint(124, 208), rng.randint(292, 366)])
        by = rng.randint(120, 171) if bx < 210 else rng.randint(72, 171)
        if bld.get(bx, by):
            col = rng.choice(["#2a8a6a", "#1e6e5e", "#e87a8a", "#3ab08a"])
            grow.set(bx, by, col)
            if rng.random() < 0.5:
                grow.set(bx + 1, by, col)
            if rng.random() < 0.3:
                grow.set(bx, by + 1, col)
    for x in range(292, 368, 2):
        grow.vline(x, 172 - rng.randint(2, 9), 9, rng.choice(["#1e6e5e", "#2a8a6a"]))
    for x, base, h, col, tip in [(30, 123, 12, "#f0788a", "#ffc0c8"), (96, 122, 9, "#ff9a5a", "#ffd8a0"), (142, 138, 10, "#f0788a", "#ffc0c8"), (192, 138, 8, "#c88af0", "#e8c8ff"), (300, 71, 11, "#ff9a5a", "#ffd8a0"), (346, 65, 13, "#f0788a", "#ffc0c8"), (364, 70, 9, "#c88af0", "#e8c8ff")]:
        coral(grow, x, base, h, rng, col, tip)
    m.static(grow)
    # Weed streaming off the tower's roof and balconies.
    for x, base, h in [(312, 65, 18), (330, 65, 24), (362, 100, 12), (296, 76, 12)]:
        a, b = Canvas(), Canvas()
        kelp(a, x, base, h, 0.0, "#1e7a5e", "#4ac88a")
        kelp(b, x, base, h, 1.7, "#1e7a5e", "#4ac88a")
        m.xfade(a, b, rng.uniform(3, 5), rng.uniform(0, 4))

    # ------------------------------------------------------------ the sea floor
    ground = Canvas()
    ground.rect(0, 172, W, 8, "#3f8a8a")
    ground.hline(0, 172, W, "#7ac8b8")
    ground.grad(0, 180, W, H, [(180, "#1c5a70"), (216, "#0c2c4c")], step=6)
    for x in range(0, W, 24):
        ground.hline(x, 197, 12, "#3a8296")
    for _ in range(40):
        x, y = rng.randint(0, W - 3), rng.randint(174, 214)
        ground.hline(x, y, rng.randint(2, 5), "#2a6e80" if y > 180 else "#5aa8a0")
    # Rocks, shells and a starfish.
    for x, y, r in [(8, 214, 7), (64, 215, 4), (230, 215, 5), (376, 213, 8)]:
        ground.ellipse(x, y, r * 1.5, r, "#123c58")
        ground.hline(round(x - r), y - r + 1, r, "#2a6480")
    for x, y in [(92, 205), (178, 210), (300, 204)]:
        ground.sprite([".x.x.", "xxxxx", ".xxx.", "x...x"], {"x": "#ff8a6a"}, x, y)
    # The lamp posts, still standing.
    lamps = [56, 148, 244, 348]
    for lx in lamps:
        ground.vline(lx, 150, 24, "#1e4660")
        ground.hline(lx - 1, 149, 4, "#1e4660")
        ground.rect(lx + 2, 149, 2, 2, "#fff2b8" if lx != 244 else "#3a6a80")
        ground.set(lx, 160 + lx % 7, "#3ab08a")
    # A sunken scooter, tipped against a rock.
    ground.ellipse(214, 189, 4, 4, "#0a1c30")
    ground.ellipse(214, 189, 2, 2, "#3a6a80")
    ground.ellipse(232, 190, 4, 4, "#0a1c30")
    ground.ellipse(232, 190, 2, 2, "#3a6a80")
    ground.poly([(210, 185), (222, 181), (226, 187), (212, 189)], "#c84a4a")
    ground.hline(212, 184, 9, "#f08a7a")
    ground.rect(215, 180, 8, 2, "#122438")
    ground.line(228, 189, 232, 177, "#8a3a40")
    ground.hline(229, 177, 5, "#122438")
    ground.set(221, 183, "#3ab08a")
    ground.set(226, 186, "#3ab08a")
    m.static(ground)
    for lx in lamps:
        if lx != 244:
            m.glow(lx + 3, 150, 11, "#ffe08a", "br", rng.uniform(5, 8), rng.uniform(0, 8), peak=0.6)

    # Kelp forests and coral in place of the trees.
    beds = [(4, 172, 46), (12, 174, 60), (22, 173, 38), (112, 173, 30), (118, 174, 22), (216, 173, 34), (224, 174, 24), (276, 173, 40), (284, 174, 28), (372, 173, 56), (380, 174, 40)]
    ka, kb = Canvas(), Canvas()
    for x, base, h in beds:
        ph = rng.uniform(0, 6)
        kelp(ka, x, base, h, ph, "#14644e", "#3aa878")
        kelp(kb, x, base, h, ph + 1.6, "#14644e", "#3aa878")
    m.xfade(ka, kb, 4.4, 1)
    front = Canvas()
    for x, base, h, col, tip in [(40, 180, 16, "#f0788a", "#ffc0c8"), (128, 178, 12, "#ff9a5a", "#ffd8a0"), (262, 179, 14, "#c88af0", "#e8c8ff"), (336, 180, 12, "#f0788a", "#ffc0c8"), (180, 177, 9, "#f0788a", "#ffc0c8")]:
        coral(front, x, base, h, rng, col, tip)
    for x, y, r, cols in [(76, 178, 5, ("#8a3a6a", "#c85a8a", "#f08ab0")), (312, 178, 6, ("#1e6e6e", "#2a9a94", "#6ad8c8")), (160, 178, 4, ("#8a5a2a", "#d88a3a", "#ffc06a"))]:
        canopy(front, x, y - r * 0.6, r, rng, *cols, blobs=4)
    m.static(front)
    for x, y in [(41, 166), (262, 167), (336, 170), (128, 168)]:
        m.glow(x, y, 6, "#ff9ab0", "br", rng.uniform(4, 7), rng.uniform(0, 6), peak=0.35)

    # Jellyfish near the edges.
    for jx, jy, col, lite in [(26, 62, "#f08ad0", "#ffd0f0"), (64, 96, "#7af0e0", "#e0fffa"), (352, 44, "#7af0e0", "#e0fffa"), (372, 104, "#f08ad0", "#ffd0f0"), (298, 40, "#c8a0ff", "#f0e0ff")]:
        bell = Canvas()
        bell.ellipse(jx, jy, 5, 4, col, top_only=True)
        bell.hline(jx - 3, jy - 3, 3, lite)
        bell.hline(jx - 5, jy, 10, lite)
        ta, tb = Canvas(), Canvas()
        for k in range(-4, 5, 2):
            for i in range(1, 9 + (k % 3)):
                ta.set(jx + k + round(math.sin(i * 0.8 + k) * 0.9), jy + i, col)
                tb.set(jx + k + round(math.sin(i * 0.8 + k + 2) * 0.9), jy + i, col)
        dur, dl = rng.uniform(2.6, 3.8), rng.uniform(0, 3)
        m.add(
            f'<g {m.st("puls", dur, dl, f"transform-origin:{jx}px {jy}px")}><circle cx="{jx}" cy="{jy}" r="11" fill="url(#{m.glow_def(col, 0.4)})"/>'
            f'<g opacity=".7"><g {m.st("xa", dur, dl)}>{ta.svg()}</g><g {m.st("xb", dur, dl)}>{tb.svg()}</g></g>{bell.svg()}</g>'
        )

    # A sea turtle paddling over the halls.
    frames = []
    for k in range(2):
        t = Canvas()
        tx, ty = -30, 112
        t.ellipse(tx, ty, 7, 4, "#3a8a5a")
        t.ellipse(tx, ty - 1, 5, 2.5, "#6ac87a")
        t.hline(tx - 3, ty - 1, 6, "#2a6a4a")
        t.rect(tx + 7, ty - 2, 4, 3, "#8ad08a")
        t.set(tx + 10, ty - 2, "#0a2030")
        t.set(tx - 8, ty, "#8ad08a")
        if k:
            t.line(tx + 3, ty + 3, tx + 7, ty + 7, "#8ad08a")
            t.line(tx - 4, ty + 3, tx - 7, ty + 5, "#8ad08a")
        else:
            t.line(tx + 3, ty + 3, tx - 1, ty + 8, "#8ad08a")
            t.line(tx - 4, ty + 3, tx - 5, ty + 6, "#8ad08a")
        frames.append(t.svg(clip=False))
    m.keyframed(
        f'<g class="la" style="animation-duration:1.6s">{frames[0]}</g><g class="lb" style="animation-duration:1.6s;animation-delay:-.8s">{frames[1]}</g>',
        "0%{transform:translate(0,0)}80%,100%{transform:translate(460px,-26px)}", 96, 18,
    )

    cast = Cast(m, "at")
    # The yellow mini-submarine on its rounds.
    sub = Canvas()
    sub.ellipse(0, -9, 15, 7, "#f2c030")
    sub.ellipse(0, -11, 12, 4, "#ffe070")
    sub.hline(-11, -4, 22, "#b88418")
    sub.rect(-5, -21, 8, 6, "#f2c030")
    sub.hline(-5, -21, 8, "#ffe070")
    sub.vline(0, -26, 5, "#b88418")
    sub.hline(0, -26, 4, "#b88418")
    for cx in (-7, 0, 7):
        sub.ellipse(cx + 0.5, -9.5, 2.5, 2.5, "#0e4a66")
        sub.set(cx, -11, "#a8f0ff")
    sub.poly([(-15, -12), (-21, -16), (-21, -3), (-15, -6)], "#d89a20")
    sub.rect(14, -11, 3, 4, "#fff2b8")
    sub.rect(-8, -2, 16, 2, "#8a6414")
    pa, pb = Canvas(), Canvas()
    pa.vline(-23, -15, 11, "#e8e0d0")
    pb.vline(-23, -11, 3, "#e8e0d0")
    prop = f'<g class="la" style="animation-duration:.3s"><use href="#{cast.raw("pa", pa)}"/></g><g class="lb" style="animation-duration:.3s;animation-delay:-.15s"><use href="#{cast.raw("pb", pb)}"/></g>'
    beam = f'<path fill="#fff2b8" opacity=".16" d="M16 -9l46 -12v26z"/><circle cx="17" cy="-9" r="7" fill="url(#{m.glow_def("#fff2b8", 0.8)})"/>'
    cast.vehicle(cast.raw("sub", sub), [prop], None, 142, False, 52, 0.25, gap=260, glow=f'<g {m.st("bob", 2.6, 0)}>{beam}</g>')

    # A student in scuba gear swimming home, and one walking the road in a diving suit.
    diver = Look(skin=SKIN[3], hair="#14121e", shirt="#ff7a3a", sleeves="long", pants="#24344e", shoes="#ffd34a", bag="#ffd34a")
    kicks = []
    for k in range(4):
        a = math.sin(k * math.pi / 2) * 22
        kicks.append(cast.sid(diver, 21, Pose(legs=(a, -a), knees=(10, 10), arms=(150, 120), elbows=(14, 30))))
    swim = cast.steps(kicks, 1.2, 0)
    m.keyframed(
        f'<g transform="translate(-20 126)"><g {m.st("bob", 1.8, 0)}><g transform="rotate(90)">{swim}</g></g></g>',
        "0%{transform:translate(0,0)}85%,100%{transform:translate(440px,18px)}", 74, 40,
    )
    walker = Look(skin=SKIN[1], helmet="#e8b04a", shirt="#d8c8a0", sleeves="long", pants="#b8a880", shoes="#3a3a4a", bag="#8a8a9a")
    cast.walker(walker, 16, 186, False, 0.35, period=2.0, stride=0.8, gap=80)
    student = Look(skin=SKIN[0], hair=HAIR[1], hair_style="long", shirt="#eef2fa", pants="#22263e", bag="#f0788a", helmet="#a8f0ff")
    cast.walker(student, 15, 187, True, 0.7, period=1.9, stride=0.8, gap=120)

    # A near school of fish across the road, and bubbles everywhere.
    school(m, 190, [(0, 0), (8, 4), (15, -2), (23, 3)], "#ff7a8a", "#fff2f4", 60, 22, right=True, rise=-6)
    streams = [(34, 170), (104, 150), (150, 132), (222, 188), (250, 150), (300, 66), (340, 64), (372, 170), (60, 150), (8, 120)]
    for sx, sy in streams:
        for k in range(4):
            c = Canvas()
            x, y = sx + rng.randint(-2, 2), sy - rng.randint(0, 8)
            if rng.random() < 0.4:
                c.rect(x, y, 2, 2, "#a8f0f0")
                c.set(x, y, "#f0ffff")
            else:
                c.set(x, y, rng.choice(["#c8ffff", "#8ae0e8"]))
            dur = rng.uniform(6, 11)
            m.wrap("rise", f'<g {m.st("sw", rng.uniform(1.5, 2.5), rng.uniform(0, 2))}>{c.svg()}</g>', dur, rng.uniform(0, dur), f"--d:{-rng.randint(50, 110)}px;--dx:{rng.randint(-6, 10)}px")
    for _ in range(14):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(20, 200), "#8ae8e0")
        m.wrap("mote", c.svg(), rng.uniform(10, 18), rng.uniform(0, 18), f"--d:{rng.randint(-14, 10)}px;--dx:{rng.randint(-30, 30)}px")

    return write(s, "atlantis", "UIT under the sea")


if __name__ == "__main__":
    print(build() // 1024, "KB")
