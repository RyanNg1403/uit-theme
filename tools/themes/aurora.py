import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E702,F403

import math
import random

BANDS = [("#c8ffd8", 0.85), ("#44e890", 0.8), ("#22c0a8", 0.62), ("#4a78e0", 0.5), ("#a050e0", 0.4)]
CUTS = [0.04, 0.36, 0.6, 0.82, 1.0]


def env(x: float) -> float:
    """How strong the aurora is at x: full at both sides, faint over the middle."""
    left = math.exp(-((x - 48) / 62) ** 2)
    right = math.exp(-((x - 338) / 58) ** 2)
    return max(left, right * 0.95, 0.07)


VIOLET = ["#f0dcff", "#c080f0", "#9060e0", "#6a50c8", "#5040a8"]
GREEN = [c for c, _ in BANDS]
KEEP = [1.0, 0.72, 0.5, 0.36, 0.25]  # share of columns each band keeps: rays thin out upward
TIERS = [0.22, 0.4, 0.6, 0.8, 1.0]


def curtain(rng: random.Random, base, reach: float, ph: float, cols=GREEN) -> str:
    """One aurora curtain: a thin bright lower edge and upright rays thinning out as they
    rise. Columns fall into opacity tiers by how strong the aurora is there, dithered
    between neighbours, so the light fades toward the middle without a seam."""
    tiers = [[Canvas() for _ in cols] for _ in TIERS]
    ray = 0.6
    for x in range(-8, W + 8):
        ray = min(1.0, max(0.2, ray + rng.uniform(-0.25, 0.25)))
        if rng.random() < 0.07:
            ray = rng.uniform(0.8, 1)
        e = env(x)
        lvl = min(len(TIERS) - 1, max(0, int(e * len(TIERS) - 0.5 + rng.random())))
        hgt = int(3 + reach * (0.12 + 0.88 * e) * ray)
        yb = int(base(x) + 3 * math.sin(x / 9 + ph))
        seed = rng.random()
        for i in range(hgt):
            t = i / hgt
            k = next(j for j, cut in enumerate(CUTS) if t <= cut)
            if i >= 2 and seed > KEEP[k]:
                break
            tiers[lvl][0 if i < 1 else k if k else 1].set(x, yb - i, cols[k if i >= 1 else 0])
    out = []
    for cs, op in zip(tiers, TIERS):
        body = "".join(c.svg(f'opacity="{o}"') for c, (_, o) in zip(cs, BANDS) if c.px)
        if body:
            out.append(f'<g opacity="{op}">{body}</g>' if op < 1 else body)
    return "".join(out)


def shift(c: Canvas, dx: int, dy: int, flip: bool = False) -> Canvas:
    out = Canvas()
    out.px = {((-x - 1 if flip else x) + dx, y + dy): col for (x, y), col in c.px.items()}
    return out


def build() -> int:
    rng = random.Random(21)
    s = Scene(seed=21, bg="#03051a", shade="#01020c", roll="#9affc8")
    m = Motion(s)
    s.style(
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.12}to{opacity:.8}}",
        ".au{animation:au ease-in-out infinite alternate}@keyframes au{from{transform:translateX(-7px)}to{transform:translateX(7px)}}",
        ".pulse{animation:pulse ease-in-out infinite alternate}@keyframes pulse{from{opacity:.35}to{opacity:1}}",
        ".bk{animation:bk 2.4s steps(1) infinite}@keyframes bk{0%,60%{opacity:1}61%,100%{opacity:.12}}",
        ".fly{animation:fly ease-in-out infinite}@keyframes fly{0%,100%{opacity:0}50%{opacity:1}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 166, [(0, "#03051a"), (50, "#060a2a"), (100, "#0a1440"), (140, "#0e2452"), (164, "#14385e")], step=12)
    m.static(sky)

    # The milky band and the dense still stars, then the ones that twinkle.
    still = Canvas()
    for _ in range(170):
        t = rng.uniform(0, 1)
        x = int(t * W + rng.gauss(0, 14))
        y = int(96 - t * 110 + rng.gauss(0, 13))
        if 0 <= y < 130:
            still.set(x, y, rng.choice(["#2a3470", "#2a3470", "#3c4a90"]))
    for _ in range(120):
        still.set(rng.randint(0, W - 1), int(rng.uniform(0, 1) ** 1.4 * 150), rng.choice(["#8a98d0", "#c8d4ff", "#5a68a8"]))
    m.static(still)
    for _ in range(34):
        c = Canvas()
        x, y = rng.randint(0, W - 1), rng.randint(2, 120)
        col = rng.choice(["#ffffff", "#dfe8ff", "#fff4d8"])
        c.set(x, y, col)
        if rng.random() < 0.22:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c.set(x + dx, y + dy, "#5a68a8")
        m.wrap("tw", c.svg(), rng.uniform(2.5, 7), rng.uniform(0, 7))

    # Shooting stars: a quick streak, then a long wait.
    for i, (x, y, dur, dl) in enumerate([(250, 14, 23, 4), (150, 30, 37, 19), (96, 8, 31, 11)]):
        name = m._name("ss")
        s.style(f"@keyframes {name}{{0%{{transform:translate(0,0);opacity:0}}1%{{opacity:1}}5%{{transform:translate(-64px,26px);opacity:0}}100%{{transform:translate(-64px,26px);opacity:0}}}}")
        tr = "".join(f'<path stroke="#ffffff" opacity="{op}" d="M{x + k * 3} {y - k + .5}h3"/>' for k, op in enumerate((1, 0.6, 0.35, 0.15)))
        m.add(f'<g style="opacity:0;animation:{name} {dur}s linear infinite;animation-delay:-{dl}s">{tr}</g>')

    # The aurora: soft light behind, then curtains that trade places and drift.
    m.glow(40, 92, 96, "#2ad88a", "br", 11, 0, peak=0.3)
    m.glow(346, 84, 88, "#2ad88a", "br", 13, 5, peak=0.26)
    m.glow(96, 40, 70, "#7a44c8", "br", 17, 3, peak=0.2)
    m.glow(300, 30, 60, "#7a44c8", "br", 15, 9, peak=0.18)
    low_a = lambda x: 112 + 20 * math.sin(x / 58 + 0.4) + 10 * math.sin(x / 23)  # noqa: E731
    low_b = lambda x: 106 + 22 * math.sin(x / 52 + 2.2) + 8 * math.sin(x / 19 + 1)  # noqa: E731
    high = lambda x: 66 + 16 * math.sin(x / 70 + 1.3) + 7 * math.sin(x / 27 + 2)  # noqa: E731
    a = curtain(rng, low_a, 74, 0.0)
    b = curtain(rng, low_b, 80, 1.7)
    c3 = curtain(rng, high, 50, 3.1, cols=VIOLET)
    m.add(f'<g {m.st("au", 23, 4)}><g {m.st("pulse", 9, 2)}>{c3}</g></g>')
    m.add(f'<g {m.st("au", 17, 9)}><g {m.st("xa", 14, 0)}>{a}</g><g {m.st("xb", 14, 0)}>{b}</g></g>')

    # The far shore: a treeline, a few far lights.
    far = Canvas()
    for x in range(0, W, 6):
        far.ellipse(x + rng.uniform(-2, 2), 160 + rng.uniform(-2, 1), rng.uniform(4, 7), rng.uniform(3, 6), "#081830")
    far.rect(0, 160, W, 6, "#081830")
    lights = [x + rng.randint(0, 6) for x in range(104, 286, 13) if rng.random() < 0.65]
    for x in lights:
        far.set(x, 162, rng.choice(["#ffd27a", "#f6c060"]))
    m.static(far)

    # The lake, and the sky's colours in it.
    lake = Canvas()
    lake.grad(0, 166, W, 200, [(166, "#0e2a4c"), (176, "#0a1c3c"), (200, "#050e26")], step=6)
    m.static(lake)
    for g in range(6):
        ref = Canvas()
        for _ in range(22):
            x = rng.choice([rng.randint(98, 170), rng.randint(220, 290), rng.randint(98, 290)])
            y = rng.randint(168, 197)
            col = rng.choice(["#2ad88a", "#1e9a80", "#1e9a80", "#6a58d8", "#8a50d0", "#144a5a"])
            if rng.random() < 0.08:
                col = "#b8ffd0"
            ref.hline(x, y, rng.randint(2, 6 + (y - 166) // 5), col)
        m.wrap("shim", ref.svg(), rng.uniform(2.4, 5), rng.uniform(0, 5))
    for k in range(2):
        ref = Canvas()
        for x in lights:
            for y in range(167 + k, 180, 2):
                if rng.random() < 0.8 - (y - 167) * 0.05:
                    ref.hline(x + rng.randint(-1, 0), y, rng.randint(1, 2), "#c89a58" if y < 172 else "#8a6a48")
        m.wrap("shim", ref.svg(), rng.uniform(1.6, 2.6), k * 1.1)

    # The banks: halls on the left, Tower E on the right, dark against the sky.
    land = Canvas()
    land.poly([(0, 170), (84, 170), (98, 176), (104, 186), (96, 200), (0, 200)], "#0a1c2a")
    land.poly([(W, 170), (296, 170), (284, 177), (280, 188), (290, 200), (W, 200)], "#0a1c2a")
    land.hline(0, 170, 85, "#16344a")
    land.hline(296, 170, 88, "#16344a")
    for _ in range(90):
        x = rng.choice([rng.randint(0, 96), rng.randint(288, W - 1)])
        y = rng.randint(173, 197)
        if land.get(x, y) == "#0a1c2a":
            land.hline(x, y, rng.randint(1, 3), rng.choice(["#102a30", "#143a34", "#0e2430"]))
    m.static(land)

    win = lambda r: r.choice(["#121c3c", "#121c3c", "#121c3c", "#16244a", "#ffd27a"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 4, 136, 76, 34, "#26386a", "#18264e", "#34406a", "#222c54", win, rng, dome=("#268c88", "#5ad8b8"))
    panes = tower_e(bld, 300, 70, 170, "#123a5a", "#0a2040", "#184666", "#26365e", "#18244a", "#34487a", lit=0.07, rng=rng)
    m.static(bld)
    # The aurora's green on the glass and the dome.
    tint = Canvas()
    for wx, wy, ww, wh in panes:
        if rng.random() < 0.3:
            tint.rect(wx, wy, ww, wh - 1, rng.choice(["#2a9a7a", "#1e7a78", "#3ab88a"]))
    m.wrap("shim", tint.svg(), 7, 2)
    for wx, wy, ww, wh in wins:
        if rng.random() < 0.1:
            c = Canvas()
            c.rect(wx, wy, ww, wh, "#ffd27a")
            m.wrap("off", c.svg(), rng.uniform(30, 50), rng.uniform(0, 50))
    m.glow(334, 61, 5, "#ff4a3a", "br", 2.4, 0, peak=0.95)
    beacon = Canvas()
    beacon.rect(333, 60, 2, 2, "#ff5a4a")
    m.add(f'<g class="bk">{beacon.svg()}</g>')

    # Trees on the banks, palms, leaves catching the light.
    trees = Canvas()
    crowns = []
    for cx, cy, r in [(88, 160, 10), (70, 164, 7), (290, 160, 9), (378, 158, 11)]:
        crowns.append(canopy(trees, cx, cy, r, rng, "#06141e", "#0c2430", "#164038"))
    trees.rect(87, 166, 2, 8, "#06101a")
    trees.rect(289, 166, 2, 8, "#06101a")
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#2a8a6a", share=0.05)
    for px, base, h, lean in [(26, 172, 46, 0.35), (58, 172, 34, -0.3), (372, 172, 40, -0.3)]:
        pa, pb = Canvas(), Canvas()
        palm(pa, px, base, h, lean, "#182a3a", "#0c1826", "#081a22", "#14403a", sway=-0.06)
        palm(pb, px, base, h, lean, "#182a3a", "#0c1826", "#081a22", "#14403a", sway=0.06)
        m.xfade(pa, pb, rng.uniform(4, 6), rng.uniform(0, 4))

    # The near bank and its path.
    bank = Canvas()
    bank.rect(0, 198, W, 18, "#0e2a2c")
    for x in range(0, W):
        bank.vline(x, 197 - (1 if math.sin(x / 11) + math.sin(x / 5.3) > 0.6 else 0), 2, "#143a34")
    bank.rect(0, 207, W, 6, "#22344c")
    bank.hline(0, 207, W, "#3a5674")
    for x in range(4, W, 22):
        bank.hline(x, 210, 9, "#2c4260")
    m.static(bank)

    # Reeds along the water's edge.
    for x0, n in [(100, 9), (150, 5), (206, 7), (262, 9)]:
        ra, rb = Canvas(), Canvas()
        for _ in range(n):
            x = x0 + rng.randint(0, 22)
            h = rng.randint(7, 14)
            col = rng.choice(["#1e5a48", "#16463e", "#2a7a58"])
            for cv, tip in ((ra, -2), (rb, 2)):
                cv.line(x, 198, x + tip, 198 - h, col)
                if h > 10:
                    cv.rect(x + tip, 198 - h - 2, 1, 3, "#5a4a36")
        m.xfade(ra, rb, rng.uniform(3, 5), rng.uniform(0, 4))

    # Parked: a scooter and a bicycle.
    parked = Canvas()
    bk, fr = scooter("#3a5ab0")
    parked.merge(shift(bk, 56, 207)).merge(shift(fr, 56, 207))
    bike = bicycle("#c83a3a").recolor(lambda p, c: "#56688c" if c == "#1a1a24" else c)
    parked.merge(shift(bike, 330, 207, flip=True))
    # The tripod and its camera.
    for dx in (-3, 0, 3):
        parked.line(134, 196, 134 + dx, 206, "#4a5670")
    parked.rect(132, 193, 5, 3, "#56648a")
    parked.set(137, 194, "#8ad8ff")
    m.static(parked)
    m.add('<rect class="fly" style="animation-duration:5s" x="132" y="192" width="1" height="1" fill="#ff4a3a"/>')

    cast = Cast(m, "u")
    # The photographer bent to the viewfinder.
    shooter = Look(skin=SKIN[1], hair=HAIR[0], shirt="#3a4a7a", sleeves="long", pants="#1a2038", bag="#222838")
    look_in = Pose(arms=(62, 50), elbows=(40, 40), lean=3)
    cast.stay(shooter, 16, 125, 207, [look_in] * 6 + [Pose(arms=(20, 10), elbows=(30, 20))] * 2, 12, 0)
    # Watchers from behind: one points up, friends beside them.
    pointer = Look(skin=SKIN[0], hair=HAIR[1], hair_style="pony", shirt="#e8eef8", pants="#22263e", bag="#b04a3a")
    up = [Pose(arms=(150, 4), elbows=(e, 8)) for e in (10, 10, 4, 10)] + [Pose(arms=(20, 4), elbows=(30, 8))] * 2
    cast.stay(pointer, 15, 196, 208, up, 7, 0, facing=2)
    cast.stay(Look(skin=SKIN[2], hair=HAIR[2], shirt="#5a8a6a", pants="#2a3050"), 16, 206, 208, idle(sway=0.6, blink=False), 6, 2, facing=2)
    cast.stay(Look(skin=SKIN[3], hair=HAIR[3], hair_style="long", shirt="#f4c4d4", skirt="#2a3a6a", prop="phone"), 15, 172, 208, phone(), 5, 1, facing=1)
    # A pair sitting on the bank, feet over the edge.
    sit = Pose(legs=(86, 82), knees=(84, 80), arms=(-20, -24), elbows=(8, 8), lean=-2)
    sit2 = Pose(legs=(86, 82), knees=(84, 80), arms=(60, -24), elbows=(60, 8), lean=-2)
    one = Look(skin=SKIN[0], hair=HAIR[0], hair_style="long", shirt="#eef2fa", pants="#2a3050")
    two = Look(skin=SKIN[2], hair=HAIR[1], shirt="#c84a4a", pants="#22263e")
    cast.stay(one, 15, 236, int(seat_feet(15, 199)), [sit] * 8, 9, 0)
    cast.stay(two, 16, 246, int(seat_feet(16, 199)), [sit] * 5 + [sit2] * 3, 9, 4)
    # Someone still arriving.
    cast.walker(Look(skin=SKIN[3], hair=HAIR[2], hair_style="bob", shirt="#dfe6f5", pants="#22263e", bag="#3a8a6a"), 15, 212, True, 0.2, period=1.2, gap=220)

    # Fireflies over the grass.
    for _ in range(16):
        x, y = rng.choice([rng.randint(4, 110), rng.randint(270, 380), rng.randint(110, 270)]), rng.randint(178, 206)
        gid = m.glow_def("#d8ff7a", 0.55)
        body = f'<circle cx="{x}.5" cy="{y}.5" r="2.5" fill="url(#{gid})"/><rect x="{x}" y="{y}" width="1" height="1" fill="#f0ffb0"/>'
        m.wrap("mote", f'<g {m.st("fly", rng.uniform(1.6, 3), rng.uniform(0, 3))}>{body}</g>', rng.uniform(9, 16), rng.uniform(0, 16), f"--d:{rng.randint(-14, 4)}px;--dx:{rng.randint(-18, 18)}px")

    return write(s, "aurora", "aurora over the UIT lake")


if __name__ == "__main__":
    print(build() // 1024, "KB")
