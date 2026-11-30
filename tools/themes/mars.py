"""UIT Mars Campus: habitat domes, Tower E with solar panels, a rocket on the pad.

usage: uv run python tools/themes/mars.py
"""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

import math
import random


def ring(c: Canvas, cx: float, cy: float, rx: float, ry: float, col: str, ymax: float) -> None:
    """The upper arc of an ellipse outline, 1px."""
    steps = int(rx * 8)
    for i in range(steps + 1):
        a = math.pi * i / steps
        x, y = cx - math.cos(a) * rx, cy - math.sin(a) * ry
        if y <= ymax:
            c.set(x, y, col)


def habitat(m: Motion, cx: float, base: int, rx: float, ry: float, rng) -> None:
    """A glass pressure dome: faint fill, ribs, a bright rim and a moving glint."""
    fill = Canvas()
    fill.ellipse(cx, base, rx, ry, "#9fe6f0", top_only=True)
    m.add(f'<g opacity=".13">{fill.svg()}</g>')
    ribs = Canvas()
    ring(ribs, cx, base, rx, ry, "#bfeef4", base)
    for k in (0.45, 0.78):
        ring(ribs, cx, base, rx * k, ry, "#6fb8c8", base)
    for k in (0.42, 0.74):
        yy = base - ry * k
        half = rx * math.sqrt(1 - k * k)
        ribs.hline(round(cx - half), round(yy), round(2 * half), "#6fb8c8")
    m.add(f'<g opacity=".55">{ribs.svg()}</g>')
    hi = Canvas()
    for i in range(int(rx * 0.5)):
        a = math.pi * (0.22 + 0.2 * i / (rx * 0.5))
        hi.set(cx - math.cos(a) * (rx - 2), base - math.sin(a) * (ry - 2), "#ffffff")
    m.wrap("br", hi.svg(), rng.uniform(5, 8), rng.uniform(0, 6))


def build() -> int:
    rng = random.Random(42)
    s = Scene(seed=42, bg="#160810", shade="#0c0408", roll="#ffd2a0")
    m = Motion(s)
    s.style(
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.2}to{opacity:.8}}",
        ".bl{animation:bl 2.4s steps(1) infinite}@keyframes bl{0%,60%{opacity:1}61%,100%{opacity:0}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#160810"), (34, "#33121c"), (70, "#6a2428"), (104, "#a8482e"), (134, "#d07c3e"), (156, "#e8a65a"), (170, "#f4c682")])
    m.static(sky)

    for i in range(34):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 58), rng.choice(["#ffe9d0", "#ffffff", "#ffd0b0"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Earth, small and blue, and the two moons.
    m.glow(318, 24, 12, "#6ab8ff", "br", 8, 0, peak=0.45)
    earth = Canvas()
    earth.ellipse(318, 24, 3, 3, "#4a9af0")
    earth.set(317, 23, "#bfe4ff")
    earth.set(319, 25, "#3ac88a")
    earth.set(316, 25, "#2a6ac8")
    earth.set(322, 21, "#d8d8e0")
    earth.rect(40, 30, 2, 2, "#e8c8a8")
    earth.set(40, 31, "#a8805a")
    earth.set(86, 14, "#d8b898")
    m.static(earth)

    # Meteors at the sky's edges.
    for x, y, dur, dl in [(70, 6, 17, 2), (350, 40, 23, 9), (20, 50, 29, 15)]:
        tr = "".join(f'<path stroke="#ffe2c0" opacity="{op}" d="M{x + i * 3} {y - i * 2 + .5}h3"/>' for i, op in enumerate((1, 0.6, 0.35, 0.15)))
        m.keyframed(tr, "0%{transform:translate(0,0);opacity:0}2%{opacity:1}9%{opacity:1}11%,100%{transform:translate(-46px,30px);opacity:0}", dur, dl)

    # Far volcano and mesas.
    far = Canvas()
    far.poly([(150, 172), (214, 112), (222, 110), (232, 112), (300, 172)], "#c47442")
    far.poly([(214, 112), (222, 110), (232, 112), (228, 116), (218, 116)], "#e8a060")
    for x in range(176, 276, 3):
        yy = 116 + abs(x - 223) * 0.9
        if yy < 166:
            far.vline(x, int(yy) + 3, rng.randint(2, 6), "#ac5c36")
    m.static(far)
    for _ in range(7):
        c = Canvas()
        c.rect(rng.randint(219, 226), 108, 2, 2, rng.choice(["#e8b890", "#d8a078"]))
        m.wrap("rise", c.svg(), rng.uniform(9, 15), rng.uniform(0, 15), f"--d:{-rng.randint(20, 34)}px;--dx:{rng.randint(6, 22)}px")
    mesa = Canvas()
    for x0, x1, top in [(-6, 58, 138), (70, 104, 150), (228, 286, 146), (330, 392, 134)]:
        mesa.poly([(x0 - 6, 172), (x0, top + 3), (x0 + 3, top), (x1 - 4, top), (x1, top + 4), (x1 + 8, 172)], "#8a3c2a")
        mesa.hline(x0 + 3, top, x1 - x0 - 7, "#b4583a")
        for y in range(top + 5, 172, 6):
            mesa.hline(x0 + rng.randint(0, 6), y, x1 - x0 - rng.randint(4, 14), "#7a3226")
    m.static(mesa)

    # Dust haze sliding past, two decks.
    for ys, col, dur, op in [((112, 146), "#f0b070", 300, 0.42), ((150, 168), "#f8d090", 190, 0.5)]:
        hz = Canvas(wrap=True)
        for i in range(6):
            streak(hz, int(i * 64 + rng.uniform(0, 30)), rng.randint(*ys), rng.randint(34, 70), col, col)
        m.scroll(hz, dur, rng.uniform(0, dur), opacity=op)

    # A dust devil wandering along the plain.
    da, db = Canvas(), Canvas()
    for i in range(22):
        w = 1 + i * 0.28
        for c_, ph in ((da, 0), (db, 2.2)):
            off = math.sin(i * 0.7 + ph) * 1.6
            c_.hline(round(200 + off - w), 170 - i, max(1, round(2 * w)), "#e8b478" if (i + (ph > 0)) % 3 else "#f8d8a0")
    m.keyframed(
        f'<g opacity=".6"><g class="la" style="animation-duration:.7s">{da.svg()}</g><g class="lb" style="animation-duration:.7s;animation-delay:-.35s">{db.svg()}</g></g>',
        "0%{transform:translateX(-90px);opacity:0}10%{opacity:1}50%{transform:translateX(40px);opacity:1}60%,100%{transform:translateX(70px);opacity:0}", 64, 20, "ease-in-out",
    )

    # ------------------------------------------------------------ the campus
    win = lambda r: r.choice(["#ffd27a", "#ffe2a0", "#7aeaa0", "#54687e", "#ffd27a"])  # noqa: E731
    bld = Canvas()
    # Launch pad and gantry on the far left.
    bld.rect(2, 168, 40, 4, "#5a3a3a")
    bld.hline(2, 168, 40, "#8a6258")
    for y in range(112, 168, 6):
        bld.hline(6, y, 7, "#4a2a30")
        bld.line(6, y, 12, y + 6, "#4a2a30")
    bld.vline(6, 110, 58, "#6a4044")
    bld.vline(12, 110, 58, "#6a4044")
    bld.hline(12, 126, 8, "#6a4044")
    bld.hline(12, 148, 8, "#6a4044")
    # Rocket.
    rx = 26
    bld.poly([(rx - 5, 166), (rx - 5, 122), (rx, 106), (rx + 5, 122), (rx + 5, 166)], "#ece6e0")
    bld.poly([(rx + 2, 166), (rx + 2, 114), (rx, 106), (rx + 5, 122), (rx + 5, 166)], "#b8a8a8")
    bld.poly([(rx - 3, 116), (rx, 106), (rx + 3, 116)], "#d8483a")
    bld.rect(rx - 5, 138, 10, 3, "#d8483a")
    bld.rect(rx - 2, 126, 4, 4, "#3ac8e0")
    bld.set(rx - 2, 126, "#bff4ff")
    bld.poly([(rx - 5, 152), (rx - 11, 168), (rx - 5, 166)], "#d8483a")
    bld.poly([(rx + 5, 152), (rx + 11, 168), (rx + 5, 166)], "#a8302a")
    bld.rect(rx - 3, 166, 6, 2, "#3a2a30")

    wins = hall(bld, 52, 142, 66, 30, "#e0d2c4", "#a89088", "#c8583a", "#983c2c", win, rng, dome=("#3aa8a8", "#8ae0d8"))
    wins += hall(bld, 140, 150, 56, 22, "#d6c6b8", "#a08880", "#c05234", "#903828", win, rng, dome=("#3a9a9a", "#7acec4"))
    # Airlock tube between the halls.
    bld.rect(118, 160, 22, 7, "#c8c0bc")
    bld.hline(118, 160, 22, "#f0ece8")
    bld.hline(118, 166, 22, "#8a807e")
    for x in range(121, 140, 5):
        bld.vline(x, 160, 7, "#8a807e")
    # Greenhouse.
    bld.rect(212, 158, 50, 14, "#c8c0bc")
    bld.poly([(210, 158), (218, 150), (256, 150), (264, 158)], "#9ad8c0")
    gh = []
    for x in range(215, 259, 6):
        bld.rect(x, 161, 4, 8, "#3ac87a")
        bld.set(x + 1, 163, "#b8f8c8")
        bld.set(x + 2, 166, "#1a8a4a")
        gh.append((x, 161, 4, 8))
        bld.vline(x - 1, 151, 7, "#6aa898")
    bld.hline(210, 158, 54, "#f0ece8")
    panes = tower_e(bld, 292, 82, 172, "#2a8aa0", "#1a4a66", "#3a9ab0", "#e0d2c4", "#a89088", "#f0e6dc", lit=0.4, rng=rng)
    # Solar panels on the roof and a mast for the dish.
    for x in (304, 320, 336):
        bld.poly([(x, 76), (x + 12, 70), (x + 12, 73), (x, 79)], "#2a5ab8")
        bld.line(x, 76, x + 12, 70, "#8ac0ff")
        bld.vline(x + 6, 75, 3, "#5a4048")
    bld.vline(298, 66, 22, "#8a7078")
    m.static(bld)

    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#5a3a40")
            m.wrap("off", c.svg(), rng.uniform(26, 50), rng.uniform(0, 50))
    for (x, y, w, h) in gh[::2]:
        m.glow(x + 2, y + 4, 7, "#5af09a", "br", rng.uniform(4, 7), rng.uniform(0, 6), peak=0.5)
    glint(m, panes, 24, 6)
    habitat(m, 85, 172, 46, 54, rng)
    habitat(m, 168, 172, 38, 40, rng)

    # The dish turning: three frames.
    dish = []
    for k, (w, tilt) in enumerate([(7, 0), (5, 1), (2, 0), (5, -1)]):
        d = Canvas()
        for i in range(-w, w + 1):
            top = 60 + round((1 - (i * i) / (w * w + 0.01)) * 4)
            d.vline(298 + i, top - 1, 2, "#a89aa0")
            d.set(298 + i, top - 2, "#f4ece4")
        d.line(298, 62, 298 + tilt * 3, 55, "#c8c0bc")
        d.set(298 + tilt * 3, 54, "#ff5a4a")
        dish.append(d.svg())
    m.frames(dish, 9)

    # Lights on the rocket and the gantry; steam venting at its foot.
    for x, y, col, dl in [(26, 105, "#ff4a3a", 0), (6, 109, "#ffd34a", 1.2), (12, 109, "#ffd34a", 0.6), (359, 70, "#ff4a3a", 0.3)]:
        c = Canvas()
        c.rect(x, y, 2, 2, col)
        m.add(f'<g class="bl" style="animation-delay:-{dl}s">{c.svg()}</g>')
        m.glow(x + 1, y + 1, 5, col, "br", 2.4, dl, peak=0.8)
    for _ in range(12):
        c = Canvas()
        x = rng.choice([rng.randint(13, 20), rng.randint(32, 40)])
        c.rect(x, rng.randint(160, 167), rng.choice([1, 2, 2]), rng.choice([1, 2]), rng.choice(["#fff4e8", "#f0d8c0", "#e0c0a8"]))
        m.wrap("rise", c.svg(), rng.uniform(4, 8), rng.uniform(0, 8), f"--d:{-rng.randint(14, 30)}px;--dx:{rng.randint(-8, 8)}px")

    # Every so often a small ship climbs away on its flame.
    ship = Canvas()
    ship.poly([(60, 150), (62, 144), (64, 150), (64, 156), (60, 156)], "#ece6e0")
    ship.set(62, 145, "#d8483a")
    ship.rect(61, 156, 3, 2, "#ffd34a")
    ship.rect(61, 158, 3, 3, "#ff8a3a")
    ship.set(62, 161, "#ff5a2a")
    trail = "".join(f'<rect x="61" y="{162 + i * 6}" width="3" height="6" fill="#ffe2c0" opacity="{op}"/>' for i, op in enumerate((0.5, 0.3, 0.18, 0.08)))
    m.keyframed(
        f'<circle cx="62" cy="159" r="7" fill="url(#{m.glow_def("#ffb04a", 0.8)})"/>' + trail + ship.svg(),
        "0%,62%{transform:translate(-50px,30px);opacity:0}64%{transform:translate(-50px,20px);opacity:1}78%{transform:translate(-44px,-60px)}96%{transform:translate(0px,-190px);opacity:1}100%{transform:translate(4px,-200px);opacity:0}",
        46, 6, "ease-in",
    )

    # ------------------------------------------------------------ the ground
    ground = Canvas()
    ground.grad(0, 172, W, H, [(172, "#b85c34"), (186, "#8e3e2a"), (216, "#5a2220")], step=5)
    ground.hline(0, 172, W, "#e09a5a")
    for _ in range(46):
        x, y = rng.randint(0, W - 3), rng.randint(176, 214)
        w = rng.randint(2, 5)
        ground.hline(x, y, w, "#6a2a22")
        ground.hline(x, y - 1, max(1, w - 1), "#d0784a")
    # Rover tracks.
    for x in range(0, W, 4):
        ground.set(x, 198, "#6a2a22")
        ground.set(x + 1, 203, "#6a2a22")
    # Landing lights along the path.
    lamps = [70, 134, 198, 262, 326]
    for lx in lamps:
        ground.vline(lx, 166, 8, "#4a3038")
        ground.rect(lx - 1, 164, 3, 2, "#7af0ff")
    m.static(ground)
    for lx in lamps:
        m.glow(lx + 0.5, 165, 7, "#5ae0f0", "br", rng.uniform(4, 7), rng.uniform(0, 6), peak=0.6)

    # A planted flag by Tower E, and the student who planted it.
    fa, fb = Canvas(), Canvas()
    for c_, k in ((fa, 0), (fb, 1)):
        for i in range(9):
            yy = 160 + (((i + k * 2) // 3) % 2)
            c_.vline(274 + i, yy, 5, "#3f78e0" if i < 6 else "#2a58b8")
            c_.set(274 + i, yy + 2, "#ffffff")
    pole = Canvas()
    pole.vline(273, 158, 22, "#e8e0d8")
    m.static(pole)
    m.xfade(fa, fb, 1.6, 0)

    cast = Cast(m, "ms")

    def suit(col: str, pack: str, trim: str = "#d8d0c4") -> Look:
        return Look(skin=rng.choice(SKIN), helmet=col, shirt="#ece6de", sleeves="long", pants=trim, shoes="#7a7482", bag=pack)

    planter = suit("#f4f4fa", "#c8c8d0")
    cast.stay(planter, 16, 264, 181, [Pose(arms=(60, 20), elbows=(40, 10)), Pose(arms=(60, 20), elbows=(40, 10)), Pose(arms=(66, 20), elbows=(30, 10)), Pose(arms=(60, 20), elbows=(40, 10))], 3.2, 0, cls="bob")
    for look, hh, feet, right, ph in [
        (suit("#f4f4fa", "#e8743a"), 16, 184, True, 0.1),
        (suit("#ffd34a", "#c8c8d0", "#c8c0d0"), 15, 183, False, 0.42),
        (suit("#3ac8e0", "#8a8a9a"), 16, 185, True, 0.68),
    ]:
        cast.walker(look, hh, feet, right, ph, period=1.9, stride=1.05, gap=50)

    # The rover.
    rv = Canvas()
    for cx in (-11, -1, 10):
        rv.ellipse(cx, -3.5, 3.6, 3.6, "#1e161c")
        rv.ellipse(cx, -3.5, 2, 2, "#8a8290")
        rv.set(cx, -4, "#e8e0d8")
    rv.rect(-14, -11, 28, 5, "#e8e0d8")
    rv.hline(-14, -7, 28, "#a89aa0")
    rv.hline(-14, -11, 28, "#ffffff")
    rv.poly([(2, -11), (5, -18), (13, -18), (15, -11)], "#3ac8e0")
    rv.line(5, -18, 3, -11, "#e8e0d8")
    rv.hline(5, -18, 9, "#e8e0d8")
    rv.set(8, -16, "#bff4ff")
    rv.set(9, -15, "#bff4ff")
    rv.poly([(-14, -13), (-2, -15), (-2, -13), (-14, -11)], "#2a5ab8")
    rv.line(-14, -13, -2, -15, "#8ac0ff")
    rv.rect(14, -10, 2, 2, "#fff2b8")
    rv.set(-15, -9, "#ff3b30")
    ant = Canvas()
    ant.line(-8, -15, -10, -24, "#c8c0bc")
    ant.set(-10, -25, "#ff5a4a")
    head = m.glow_def("#fff2b8", 0.7)
    aid = cast.raw("ant", ant)
    cast.vehicle(cast.raw("rover", rv), [f'<g {m.st("sw", 0.5, 0)}><use href="#{aid}"/></g>'], None, 204, True, 38, 0.3, gap=140, glow=f'<circle cx="16" cy="-9" r="6" fill="url(#{head})"/>')
    # Dust kicked up along the tracks.
    for _ in range(10):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(180, 212), rng.choice(["#f0b070", "#e8a060"]))
        m.wrap("mote", c.svg(), rng.uniform(7, 13), rng.uniform(0, 13), f"--d:{-rng.randint(4, 14)}px;--dx:{rng.randint(16, 40)}px")

    return write(s, "mars", "UIT Mars campus")


if __name__ == "__main__":
    print(build() // 1024, "KB")
