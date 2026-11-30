import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E702,F403

import math
import random

G_DARK, G_MID, G_LIGHT, G_PALE = "#2f6a3a", "#4f9a4a", "#86c456", "#b4dc7a"
RUST, RUST_D = "#c06a3c", "#8a4a2c"

DEER = {"b": "#b87a42", "d": "#7e4e2a", "w": "#f2e6cc", "k": "#2a1a14", "a": "#e8dab4", "e": "#d09a62"}
DEER_UP = [
    "..............a.a.",
    "..............aaa.",
    ".............ebb..",
    ".............bbkb.",
    ".............bbbbk",
    ".............bb...",
    "w.bbbbbbbbbbbbb...",
    "wbbbbbbbbbbbbbb...",
    ".bbbbbbbbbbbbbb...",
    ".bbwwwwwwwwwbbb...",
    ".bd.d.....bd.d....",
    ".b..d.....b..d....",
    ".b..d.....b..d....",
    ".d..d.....d..d....",
]
DEER_FLICK = [r if i != 2 else "............e.bb.." for i, r in enumerate(DEER_UP)]
DEER_DOWN = [
    "..................",
    "..................",
    "..................",
    "..................",
    "..................",
    "..................",
    "w.bbbbbbbbbbbbb...",
    "wbbbbbbbbbbbbbbb..",
    ".bbbbbbbbbbbbbbbb.",
    ".bbwwwwwwwwwbbbbbe",
    ".bd.d.....bd.d.bb.",
    ".b..d.....b..d.bkb",
    ".b..d.....b..d.bbb",
    ".d..d.....d..d..bk",
]
FAWN_UP = [
    ".........eb.",
    ".........bkb",
    ".........bb.",
    "w.bbbbbbbb..",
    "wbbwbbwbbb..",
    ".bbbbbbbbb..",
    ".bd....bd...",
    ".b.d...b.d..",
    ".d.d...d.d..",
]
FAWN_DOWN = [
    "............",
    "............",
    "............",
    "w.bbbbbbbb..",
    "wbbwbbwbbbb.",
    ".bbbbbbbbbbe",
    ".bd....bd.bb",
    ".b.d...b.dbk",
    ".d.d...d.d.b",
]
DOG = {"b": "#d8c8a0", "d": "#a08a62", "k": "#2a1a14", "r": "#c84a3a"}
DOG_A = ["........b.", "d......bbk", "bbbbbbrbb.", ".bbbbbbb..", ".b.d..b.d.", ".b.d..b.d."]
DOG_B = ["........b.", ".d.....bbk", "bbbbbbrbb.", ".bbbbbbb..", "..bd.b.d..", ".b..d...d."]
BUTTERFLY = (["yy.yy", "yybyy", ".y.y."], [".y.y.", ".yby.", "..b.."])


def vine(c: Canvas, x: int, y: int, n: int, rng: random.Random) -> None:
    """A hanging creeper: a wandering stem with leaves either side."""
    for i in range(n):
        if rng.random() < 0.25:
            x += rng.choice([-1, 1])
        c.set(x, y + i, G_DARK if i % 3 else G_MID)
        if rng.random() < 0.45:
            c.set(x + rng.choice([-1, 1]), y + i, rng.choice([G_MID, G_LIGHT]))
    c.set(x, y + n, G_LIGHT)


def tuft(c: Canvas, x: int, y: int, rng: random.Random, lean: int, cols=(G_DARK, G_MID, G_LIGHT)) -> None:
    for k in range(rng.randint(2, 4)):
        h = rng.randint(3, 7)
        c.line(x + k * 2, y, x + k * 2 + lean + rng.choice([-1, 0, 1]), y - h, rng.choice(cols))


def build() -> int:
    rng = random.Random(44)
    s = Scene(seed=44, bg="#8ecbe6", shade="#f2efdc", roll="#ffffff")
    m = Motion(s)
    s.style(
        ".rays{animation:rays 13s ease-in-out infinite alternate}@keyframes rays{from{opacity:.04}to{opacity:.2}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.2}to{opacity:.95}}",
        ".bf{animation:bf ease-in-out infinite}@keyframes bf{0%{transform:translate(0,0)}25%{transform:translate(9px,-7px)}50%{transform:translate(15px,1px)}75%{transform:translate(6px,6px)}100%{transform:translate(0,0)}}",
        ".ba,.bb{animation:st .5s steps(1) infinite}.bb{animation-delay:-.25s}",
        ".flow{animation:flow linear infinite}@keyframes flow{from{transform:translateY(0)}to{transform:translateY(6px)}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#8ecbe6"), (60, "#aedcec"), (110, "#d2ecea"), (150, "#eef2d4"), (170, "#f8eec4")], step=10)
    m.static(sky)
    m.glow(24, 12, 52, "#fffbe0", "br", 10, 0, peak=0.8)
    m.add('<g class="rays" fill="#fffbe8"><path d="M0 0h36l80 150h-28z"/><path d="M56 0h18l66 130h-12z"/><path d="M96 0h10l50 104h-8z"/></g>')
    sky_clouds(m, rng, 5, (16, 46), (18, 34), ("#ffffff", "#f0f8fa", "#d4e8ee"), 420, opacity=0.9)
    sky_clouds(m, rng, 4, (62, 104), (30, 54), ("#ffffff", "#f4faf6", "#dcecea"), 260)
    flock(m, 40, [(0, 0), (6, 3), (11, -1), (16, 4), (21, 1), (27, 5)], "#4a6a7a", 90, 20)
    flock(m, 84, [(0, 0), (6, 2), (10, -1)], "#5a7a8a", 130, 70, right=True)

    # Far off: the haze-pale city, then forest.
    far = Canvas()
    for x, w, h in [(96, 12, 30), (112, 9, 20), (132, 14, 38), (176, 10, 26), (204, 16, 34), (236, 9, 22), (254, 12, 30)]:
        far.rect(x, 166 - h, w, h, "#b6d6d2")
        for k in range(3):
            far.rect(x + rng.randint(0, w - 3), 166 - h - rng.randint(0, 3), 3, 4, "#b6d6d2")
        for _ in range(w * h // 14):
            far.set(x + rng.randint(0, w - 1), 166 - rng.randint(0, h - 1), "#9cc4b4")
    for x in range(0, W, 6):
        far.ellipse(x + rng.uniform(-2, 2), 162 + rng.uniform(-3, 1), rng.uniform(5, 8), rng.uniform(4, 7), "#8cbc92")
    far.rect(0, 163, W, 10, "#8cbc92")
    m.static(far)

    # What is left of the lake.
    lake = Canvas()
    lake.rect(96, 166, 196, 7, "#6ec4d6")
    lake.hline(96, 166, 196, "#a8e2e8")
    m.static(lake)
    for _ in range(3):
        c = Canvas()
        for _ in range(12):
            c.hline(rng.randint(100, 280), rng.randint(167, 171), rng.randint(2, 6), "#e4fafa")
        m.wrap("shim", c.svg(), rng.uniform(2, 4), rng.uniform(0, 4))

    # The halls, cracked and mossed; Tower E, half its glass gone.
    win = lambda r: r.choice(["#34443e", "#4a6a5a", "#2a3630", "#6a9a6a", "#34443e"])  # noqa: E731
    bld = Canvas()
    hall(bld, 10, 130, 86, 42, "#dcd8b8", "#aaa888", "#b8684a", "#8e4c36", win, rng, dome=("#5a9a8a", "#8cc8b0"))
    hall(bld, 108, 146, 64, 26, "#d0ccae", "#a09e80", "#ae6046", "#864832", win, rng)
    # The second hall's roof has fallen in where a tree came through.
    for x in range(132, 150):
        for y in range(134, 148 + rng.randint(0, 3)):
            bld.px.pop((x, y), None)
    panes = tower_e(bld, 292, 76, 172, "#7cc0c0", "#4a8a94", "#5a9a9c", "#e0dcbc", "#aeac8c", "#eeeacc")
    for x in range(350, 374):
        for y in range(68, 80 + int(6 * math.sin(x / 3)) + (x - 350) // 3):
            bld.px.pop((x, y), None)
    for wx, wy, ww, wh in panes:
        if bld.get(wx, wy) is None:
            continue
        r = rng.random()
        if r < 0.2:
            bld.rect(wx, wy, ww, wh, "#2e4a4a")
        elif r < 0.3:
            bld.rect(wx, wy, ww, wh, "#d2ecea")
        elif r < 0.44:
            bld.rect(wx, wy + rng.randint(1, 3), ww, wh, G_MID)
            bld.set(wx + rng.randint(0, ww - 1), wy + 2, G_LIGHT)
    # Rust stains and cracks.
    for _ in range(14):
        x, y = rng.choice([rng.randint(12, 94), rng.randint(110, 170), rng.randint(293, 304)]), rng.randint(100, 150)
        for i in range(rng.randint(4, 10)):
            if bld.get(x, y + i) in ("#dcd8b8", "#d0ccae", "#e0dcbc"):
                bld.set(x, y + i, "#c8a882" if i % 2 else "#b89a78")
    for _ in range(8):
        x, y = rng.choice([rng.randint(14, 90), rng.randint(110, 168)]), rng.randint(134, 160)
        for i in range(rng.randint(4, 9)):
            x += rng.choice([-1, 0, 1])
            if bld.get(x, y + i):
                bld.set(x, y + i, "#6a6a56")
    m.static(bld)

    # Green over everything: moss on roofs, creepers down the walls, trees on the tower.
    grow = Canvas()
    for x in range(4, 100):
        if rng.random() < 0.55:
            grow.vline(x, 129, rng.randint(1, 4), rng.choice([G_MID, G_DARK, G_LIGHT]))
    for x in range(106, 174):
        if rng.random() < 0.6:
            grow.vline(x, 145, rng.randint(1, 4), rng.choice([G_MID, G_DARK, G_LIGHT]))
    for _ in range(60):
        x, y = rng.randint(8, 98), rng.randint(118, 130)
        if bld.get(x, y):
            grow.hline(x, y, rng.randint(1, 3), rng.choice([G_MID, G_LIGHT]))
    for x, y, n in [(14, 132, 30), (30, 132, 18), (52, 132, 26), (78, 132, 34), (92, 132, 22), (112, 148, 18), (166, 148, 20)]:
        vine(grow, x, y, n, rng)
    for x in range(293, 370, 4):
        if rng.random() < 0.75:
            vine(grow, x + rng.randint(0, 2), rng.choice([72, 78, 82, 96, 110]), rng.randint(12, 54), rng)
    for x in (294, 298, 302, 304):
        vine(grow, x, 82, rng.randint(40, 80), rng)
    for x0, x1, top in [(10, 96, 132), (108, 172, 148)]:
        hgt = 3.0
        for x in range(x0, x1):
            hgt = min(16, max(1, hgt + rng.uniform(-2.2, 2.2)))
            for i in range(int(hgt)):
                if rng.random() < 0.85 - i * 0.04:
                    grow.set(x, 171 - i, rng.choice([G_DARK, G_MID, G_MID, G_LIGHT]))
    grow.line(50, 116, 54, 122, "#2e5a50")
    grow.line(54, 122, 52, 128, "#2e5a50")
    m.static(grow)

    trees = Canvas()
    crowns = []
    trees.rect(139, 132, 3, 22, "#6a4a30")
    trees.line(140, 140, 134, 132, "#6a4a30")
    crowns.append(canopy(trees, 140, 124, 13, rng, G_DARK, G_MID, G_LIGHT, blobs=7))
    trees.rect(322, 62, 2, 10, "#6a4a30")
    crowns.append(canopy(trees, 323, 58, 9, rng, G_DARK, G_MID, G_LIGHT))
    crowns.append(canopy(trees, 350, 66, 6, rng, G_DARK, G_MID, G_LIGHT, blobs=4))
    for by in (96, 120, 144):
        crowns.append(canopy(trees, 366 + rng.randint(-2, 3), by, 5, rng, G_DARK, G_MID, G_LIGHT, blobs=3))
    # Big trees at both edges and a hedge gone wild along the horizon.
    trees.rect(2, 150, 4, 24, "#5a4028")
    crowns.append(canopy(trees, 4, 138, 19, rng, "#27603a", G_MID, G_LIGHT, blobs=8))
    trees.rect(377, 156, 4, 18, "#5a4028")
    crowns.append(canopy(trees, 380, 150, 15, rng, "#27603a", G_MID, G_LIGHT, blobs=7))
    for cx in range(182, 292, 17):
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 166 + rng.uniform(-2, 2), rng.uniform(6, 9), rng, G_DARK, G_MID, G_LIGHT, blobs=4))
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, G_PALE, share=0.07)
    for px, base, h, lean in [(100, 174, 40, 0.35), (284, 174, 44, -0.3)]:
        pa, pb = Canvas(), Canvas()
        palm(pa, px, base, h, lean, "#8a6a48", "#6a4e34", G_DARK, G_LIGHT, sway=-0.06)
        palm(pb, px, base, h, lean, "#8a6a48", "#6a4e34", G_DARK, G_LIGHT, sway=0.06)
        m.xfade(pa, pb, rng.uniform(3.5, 5), rng.uniform(0, 4))

    # The meadow that was the main road: slabs heaved apart, grass between.
    turf = Canvas()
    turf.grad(0, 172, W, H, [(172, "#8cc45c"), (190, "#62a84c"), (216, "#3f8644")], step=6)
    m.static(turf)
    ground = Canvas()
    x = -4
    while x < W:
        w = rng.randint(14, 34)
        y = 193 + rng.randint(-1, 1)
        if rng.random() < 0.85:
            ground.rect(x, y, w, 7, "#a4a494")
            ground.hline(x, y, w, "#c4c4b0")
            ground.hline(x + 1, y + 6, w - 1, "#7e7e70")
            if w > 20:
                ground.hline(x + 6, y + 3, 7, "#e4dca0")
            for _ in range(w // 6):
                ground.set(x + rng.randint(0, w - 1), y + rng.randint(0, 1), G_MID)
        x += w + rng.randint(2, 9)
    for _ in range(150):
        gx, gy = rng.randint(0, W - 1), rng.randint(174, 215)
        ground.set(gx, gy, rng.choice([G_LIGHT, G_PALE, G_DARK, G_MID]))
    # The stream from the lake, over a ledge of old kerbstones, under a slab bridge.
    banks = [(172, 184, 200), (186, 176, 204), (187, 170, 208), (216, 150, 222)]
    def edge(y: float) -> tuple[float, float]:
        for (y0, a0, b0), (y1, a1, b1) in zip(banks, banks[1:]):
            if y0 <= y <= y1:
                t = (y - y0) / (y1 - y0)
                return a0 + (a1 - a0) * t, b0 + (b1 - b0) * t
        return banks[-1][1:]
    water = []
    for y in range(172, H):
        a, b = edge(y)
        a += math.sin(y / 3) * 1.5
        b += math.sin(y / 4 + 1) * 1.5
        col = "#5ab4cc" if y < 186 else "#7acce0" if y < 190 else "#4aa4c0"
        ground.hline(int(a), y, int(b - a), col)
        ground.set(int(a) - 1, y, "#3a7a4a")
        ground.set(int(b), y, "#3a7a4a")
        water.append((int(a), y, int(b - a)))
    ground.rect(174, 185, 32, 2, "#8a8a7a")
    ground.hline(174, 185, 32, "#b4b4a0")
    ground.rect(146, 206, 82, 4, "#a4a494")
    ground.hline(146, 206, 82, "#c8c8b4")
    ground.hline(146, 209, 82, "#70705e")
    m.static(ground)
    # The fall: white threads running down, foam at the foot, glints on the stream.
    fall = Canvas()
    for x in range(176, 205, 2):
        for y in range(180, 198):
            if (y + x) % 6 < 3:
                fall.set(x + (1 if rng.random() < 0.2 else 0), y, "#e8fafc")
    cid = m.clip([(174, 187, 32, 5)])
    m.add(f'<g clip-path="url(#{cid})"><g class="flow" style="animation-duration:.7s">{fall.svg()}</g></g>')
    for k in range(2):
        foam = Canvas()
        for x in range(172, 208):
            if rng.random() < 0.5:
                foam.set(x, 192 + rng.randint(0, 1), "#ffffff")
        m.wrap("shim", foam.svg(), 0.8, k * 0.4)
    for k in range(3):
        c = Canvas()
        for ax, y, w in water:
            if w > 6 and rng.random() < 0.3 and not 186 < y < 194 and not 205 < y < 210:
                c.hline(ax + rng.randint(1, w - 5), y, rng.randint(2, 4), "#d4f4f8")
        m.wrap("shim", c.svg(), rng.uniform(1.6, 3), rng.uniform(0, 3))

    # The campus bus, rusting where it stopped, and a scooter in the weeds.
    wreck = Canvas()
    bx, by, bw = 228, 174, 60
    wreck.rect(bx, by, bw, 18, "#c89a3a")
    wreck.hline(bx, by, bw, "#e0b858")
    wreck.rect(bx, by + 12, bw, 5, RUST_D)
    wreck.hline(bx, by + 11, bw, "#e8e0c0")
    for k in range(7):
        wreck.rect(bx + 3 + k * 8, by + 3, 6, 6, "#3a4e4a" if k % 3 else "#8ab8b0")
    wreck.rect(bx + bw - 3, by + 3, 3, 9, "#8ab8b0")
    for _ in range(90):
        wreck.set(bx + rng.randint(0, bw - 1), by + rng.randint(1, 16), rng.choice([RUST, RUST_D, RUST]))
    for wx in (bx + 8, bx + 44):
        wreck.rect(wx, by + 15, 8, 5, "#3a3a34")
        wreck.rect(wx + 2, by + 16, 4, 2, "#6a6a5e")
    for x_ in range(bx - 2, bx + bw + 2, 5):
        vine(wreck, x_ + rng.randint(0, 2), by - 1, rng.randint(3, 14), rng)
    wreck.hline(bx - 1, by - 1, bw + 2, G_MID)
    for x_ in range(bx - 1, bx + bw + 1, 3):
        wreck.set(x_, by - 2, G_LIGHT)
    bush = canopy(wreck, bx + bw - 2, by + 13, 8, rng, G_DARK, G_MID, G_LIGHT, blobs=4)
    bush |= canopy(wreck, bx + 2, by + 17, 5, rng, G_DARK, G_MID, G_LIGHT, blobs=3)
    bk, fr = scooter(RUST, seat="#4a3a2a", lamp="#a8a890")
    for part in (bk, fr):
        for (x_, y_), col in part.px.items():
            wreck.set(x_ + 62, y_ + 203, col)
    bush |= canopy(wreck, 54, 200, 6, rng, G_DARK, G_MID, G_LIGHT, blobs=3)
    vine(wreck, 66, 190, 8, rng)
    for x_ in range(50, 76, 3):
        tuft(wreck, x_, 204, rng, 0)
    m.static(wreck)
    rustle(m, bush, rng, G_PALE, share=0.08)

    # Wildflowers, and tall grass that leans with the breeze.
    flowers = Canvas()
    for _ in range(70):
        fx, fy = rng.randint(0, W - 1), rng.randint(176, 214)
        if ground.get(fx, fy) in ("#5ab4cc", "#7acce0", "#4aa4c0"):
            continue
        flowers.set(fx, fy, rng.choice(["#ffffff", "#ffe060", "#ff9ac0", "#c8a0f0", "#ffb04a"]))
        flowers.set(fx, fy + 1, G_DARK)
    m.static(flowers)
    for g in range(4):
        ga, gb = Canvas(), Canvas()
        for _ in range(11):
            gx, gy = rng.randint(0, W - 8), rng.choice([rng.randint(178, 188), rng.randint(199, 215)])
            a, b = edge(gy)
            if a - 8 < gx < b + 2:
                continue
            st = rng.getstate()
            tuft(ga, gx, gy, rng, -1)
            rng.setstate(st)
            tuft(gb, gx, gy, rng, 1)
        m.xfade(ga, gb, rng.uniform(3, 5), rng.uniform(0, 4))

    fore = Canvas()
    fb_ = canopy(fore, 6, 214, 12, rng, "#27603a", G_MID, G_LIGHT, blobs=5)
    fb_ |= canopy(fore, 376, 213, 13, rng, "#27603a", G_MID, G_LIGHT, blobs=5)
    fb_ |= canopy(fore, 300, 216, 7, rng, "#27603a", G_MID, G_LIGHT, blobs=3)
    for fx in (16, 22, 290, 362):
        for k, col in enumerate(["#ff9ac0", "#ffffff", "#ffe060"]):
            fore.rect(fx + k * 3, 205 + (k % 2) * 2, 2, 2, col)
    m.static(fore)
    rustle(m, fb_, rng, G_PALE, share=0.07)

    # The deer: a doe and a stag grazing, a fawn close by.
    def deer(x: int, feet: int, flip: bool, period: float, delay: float, order: str) -> None:
        arts = {"u": DEER_UP, "d": DEER_DOWN, "f": DEER_FLICK}
        made = {}
        for k in set(order):
            c = Canvas()
            art = arts[k] if flip else [r if "a" not in r else "." * len(r) for r in arts[k]]
            c.sprite(art, DEER, x, feet - 14, flip=flip)
            made[k] = c.svg()
        m.frames([made[k] for k in order], period, delay)

    deer(104, 204, True, 14, 0, "dddduufu")
    deer(128, 201, False, 17, 5, "ddudddfu")
    fa, fb = Canvas(), Canvas()
    fa.sprite(FAWN_UP, DEER, 122, 204)
    fb.sprite(FAWN_DOWN, DEER, 122, 204)
    m.frames([fb.svg(), fb.svg(), fa.svg(), fb.svg(), fa.svg(), fa.svg()], 11, 2)

    # One traveller passing through, a dog trotting ahead.
    cast = Cast(m, "o")
    gap = 150
    trav = Look(skin=SKIN[1], hair=HAIR[1], hair_style="pony", shirt="#b85a3a", sleeves="long", pants="#4a5a48", shoes="#3a2a20", bag="#6a7a4a")
    dur = cast.walker(trav, 18, 210, True, 0.3, period=1.1, gap=gap)
    da, db = Canvas(), Canvas()
    da.sprite(DOG_A, DOG, -5, -6)
    db.sprite(DOG_B, DOG, -5, -6)
    ia, ib = cast.raw("doga", da), cast.raw("dogb", db)
    cast.px[ia], cast.px[ib] = da.px, db.px
    cast.vehicle(ia, [cast.steps([ia, ib], 0.4, 0)], None, 211, True, dur, 0.3 + 30 / (W + 28 + gap), gap=gap - 24)

    # Butterflies, birds on the bus roof, seeds on the air.
    for i, (x_, y_) in enumerate([(70, 186), (150, 180), (214, 196), (300, 184), (26, 196)]):
        cmap = {"y": ["#ffe060", "#ffffff", "#ff9ac0", "#ffb04a", "#ffffff"][i], "b": "#3a2a20"}
        a_, b_ = Canvas(), Canvas()
        a_.sprite(BUTTERFLY[0], cmap, x_, y_)
        b_.sprite(BUTTERFLY[1], cmap, x_, y_)
        m.wrap("bf", f'<g class="ba">{a_.svg()}</g><g class="bb">{b_.svg()}</g>', rng.uniform(7, 12), rng.uniform(0, 10))
    for _ in range(18):
        c = Canvas()
        c.set(rng.randint(0, W - 30), rng.randint(110, 206), rng.choice(["#ffffff", "#fff6c8"]))
        m.wrap("mote", c.svg(), rng.uniform(10, 18), rng.uniform(0, 18), f"--d:{rng.randint(-30, -8)}px;--dx:{rng.randint(16, 44)}px")

    return write(s, "overgrown", "UIT twenty years overgrown")


if __name__ == "__main__":
    print(build() // 1024, "KB")
