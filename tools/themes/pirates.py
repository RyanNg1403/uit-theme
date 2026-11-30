import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

WOOD, WOOD_D, WOOD_L = "#5a3424", "#3a2018", "#7a4a30"
SAIL, SAIL_S = "#f0e2c0", "#c8b48c"
WL = 174  # the ship's waterline


def ship() -> Canvas:
    """A three-masted galleon, bow to the right, anchored."""
    c = Canvas()
    # Hull: high stern castle on the left, sweeping down to the bow.
    c.poly([(14, 150), (38, 150), (38, 157), (104, 157), (118, 152), (112, WL), (22, WL), (14, 160)], WOOD)
    c.poly([(12, 142), (38, 142), (38, 150), (14, 150)], WOOD_L)
    c.hline(12, 142, 27, "#e8b84a")
    c.hline(14, 150, 24, "#e8b84a")
    c.hline(38, 157, 67, "#e8b84a")
    for y in (162, 167):
        c.hline(18, y, 96 - (y - 162), WOOD_D)
    c.poly([(22, WL - 3), (112, WL - 3), (112, WL), (22, WL)], WOOD_D)
    for x in range(46, 100, 12):  # gun ports
        c.rect(x, 161, 3, 3, "#140c0a")
    for x in (18, 25, 32):  # stern windows, lit
        c.rect(x, 145, 4, 3, "#ffd27a")
    # Bowsprit.
    c.line(116, 152, 136, 142, WOOD_D)
    # Masts and yards.
    for mx, top in ((40, 86), (68, 70), (96, 90)):
        c.rect(mx, top, 2, 157 - top, WOOD_D)
        c.rect(mx - 1, top + 6, 4, 2, WOOD)  # crow's nest
    for mx, y, hw in ((40, 100, 12), (40, 122, 14), (68, 86, 13), (96, 104, 11), (96, 124, 13)):
        c.hline(mx - hw + 1, y, hw * 2, WOOD_D)
        # Furled sail lashed along the yard.
        c.hline(mx - hw + 2, y + 1, hw * 2 - 2, SAIL)
        c.hline(mx - hw + 3, y + 2, hw * 2 - 4, SAIL_S)
        for x in range(mx - hw + 4, mx + hw - 2, 5):
            c.set(x, y + 1, SAIL_S)
    c.hline(68 - 17, 108, 36, WOOD_D)  # main yard carrying the open sail
    # Rigging.
    rig = "#2a1a14"
    for a, b in (((41, 88), (14, 142)), ((69, 72), (41, 100)), ((69, 72), (97, 92)), ((97, 92), (134, 143)), ((69, 72), (112, 155)), ((41, 88), (30, 150))):
        c.line(*a, *b, rig)
    return c


def main_sail(bulge: float) -> Canvas:
    c = Canvas()
    top, bot = 109, 140
    for y in range(top, bot):
        t = (y - top) / (bot - top)
        b = math.sin(t * math.pi) * bulge
        x0, x1 = 68 - 15 - t * 2, 68 + 17 + t * 2 + b
        for x in range(int(x0), int(x1)):
            c.set(x, y, SAIL if (x - x0) > 3 else SAIL_S)
        c.set(int(x1), y, SAIL_S)
    for y in range(top + 6, bot, 7):  # seams
        t = (y - top) / (bot - top)
        c.hline(int(68 - 15 - t * 2) + 1, y, 30, SAIL_S)
    return c


def flag(f: int) -> Canvas:
    c = Canvas()
    for x in range(10):
        dy = [0, 0, 1, 1, 0, 0, -1, -1, 0, 0][(x + f * 3) % 10]
        for y in range(6):
            c.set(71 + x, 62 + y + dy, "#0c0a10")
    dy = [0, 1][f]
    c.rect(74, 63 + dy, 3, 2, "#f0ece0")
    c.rect(75, 65 + dy, 1, 1, "#f0ece0")
    c.set(73, 66 + dy, "#f0ece0")
    c.set(77, 66 + dy, "#f0ece0")
    return c


def rowboat(f: int) -> Canvas:
    c = Canvas()
    c.poly([(-9, -3), (10, -3), (7, 1), (-7, 1)], WOOD_L)
    c.hline(-9, -3, 20, WOOD_D)
    for px, shirt in ((-3, "#c83a3a"), (3, "#e8dcc0")):
        c.rect(px, -8, 3, 5, shirt)
        c.rect(px, -11, 3, 3, "#d39a74")
        c.hline(px, -12, 3, "#1a1626" if shirt != "#c83a3a" else "#2a5ab0")
    # Oars.
    if f == 0:
        c.line(-1, -5, -8, 2, "#c8a878")
        c.line(5, -5, -2, 2, "#c8a878")
    else:
        c.line(-1, -5, 3, 2, "#c8a878")
        c.line(5, -5, 9, 2, "#c8a878")
    return c


def bird(m: Motion, y: int, body: str, wing: str, dur: float, delay: float, right: bool, n: int = 1, tail: str | None = None) -> None:
    a, b = Canvas(), Canvas()
    x0 = -24 if right else W + 12
    d = 1 if right else -1
    for i in range(n):
        x, yy = x0 - d * i * 7, y + (i * 5) % 7 - 2
        for c, up in ((a, True), (b, False)):
            c.hline(x - 1, yy, 3, body)
            c.set(x + 2 * d, yy, tail or body) if tail is None else c.set(x - 2 * d, yy, tail)
            if up:
                c.set(x - 1, yy - 1, wing), c.set(x + 1, yy - 1, wing), c.set(x - 2, yy - 2, wing), c.set(x + 2, yy - 2, wing)
            else:
                c.set(x - 1, yy + 1, wing), c.set(x + 1, yy + 1, wing)
    dx = 440 * d
    m.keyframed(
        f'<g class="la" style="animation-duration:.5s">{a.svg(clip=False)}</g><g class="lb" style="animation-duration:.5s;animation-delay:-.25s">{b.svg(clip=False)}</g>',
        f"0%{{transform:translate(0,0)}}60%,100%{{transform:translate({dx}px,-10px)}}",
        dur,
        delay,
    )


def build() -> int:
    rng = random.Random(88)
    s = Scene(seed=88, bg="#0c0c30", shade="#05051a", roll="#ffd9a8")
    m = Motion(s)
    s.style(
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.75}}",
        ".hull{animation:hull 5s ease-in-out infinite alternate}@keyframes hull{from{transform:translateY(0) rotate(-.4deg)}to{transform:translateY(-1.5px) rotate(.5deg)}}.hull{transform-box:fill-box;transform-origin:50% 100%}",
        ".lh{transform-box:fill-box;animation:lh 9s linear infinite}@keyframes lh{0%{transform:scaleX(1);opacity:.11}25%{transform:scaleX(0);opacity:.3}50%{transform:scaleX(-1);opacity:.11}75%{transform:scaleX(0);opacity:.02}100%{transform:scaleX(1);opacity:.11}}",
        ".can{animation:can 26s linear infinite}@keyframes can{0%,80%{opacity:0;transform:translate(0,0) scale(.4)}81%{opacity:.9}100%{opacity:0;transform:translate(26px,-12px) scale(2.2)}}.can{transform-box:fill-box;transform-origin:0 50%}",
        ".cfl{animation:cfl 26s linear infinite}@keyframes cfl{0%,79.6%{opacity:0}80%{opacity:1}81.5%,100%{opacity:0}}",
        ".row{animation:row 70s linear infinite}@keyframes row{0%{transform:translateX(0)}70%,100%{transform:translateX(150px)}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 152, [(0, "#0c0c30"), (36, "#1c1a52"), (72, "#3c2a70"), (100, "#7a3c78"), (122, "#c45a6a"), (138, "#f08a52"), (150, "#ffc070")])
    m.static(sky)
    for _ in range(34):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 70), rng.choice(["#fff6dc", "#d6e0ff", "#ffffff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # A low moon over the far shore.
    m.glow(158, 112, 26, "#ffe6b0", "br", 8, 0, peak=0.4)
    moon = Canvas()
    moon.ellipse(158, 112, 10, 10, "#fff0c8")
    moon.ellipse(155, 109, 2, 2, "#ecd8a8")
    moon.ellipse(161, 116, 2.5, 2.5, "#ecd8a8")
    m.static(moon)

    far = Canvas(wrap=True)
    for i in range(7):
        streak(far, int(i * 55 + rng.uniform(0, 30)), rng.randint(46, 84), rng.randint(20, 46), "#5a3a80", "#40286a")
    m.scroll(far, 420, rng.uniform(0, 400), opacity=0.8)
    near = Canvas(wrap=True)
    for i in range(6):
        streak(near, int(i * 64 + rng.uniform(0, 30)), rng.randint(94, 128), rng.randint(30, 60), "#ffa870", "#c4587a")
    m.scroll(near, 260, rng.uniform(0, 250))

    # Lighthouse beam, turning.
    lx, ly = 340, 60
    s.defs.append('<linearGradient id="lhg" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff2c4" stop-opacity="0"/><stop offset="1" stop-color="#fff2c4"/></linearGradient><linearGradient id="lhh" x1="1" x2="0" y1="0" y2="0"><stop offset="0" stop-color="#fff2c4" stop-opacity="0"/><stop offset="1" stop-color="#fff2c4"/></linearGradient>')
    for sign, delay in ((1, 0), (-1, 4.5)):
        m.add(f'<g transform="translate({lx} {ly})"><path class="lh" style="transform-origin:{100 if sign == 1 else 0}% 50%;animation-delay:-{delay}s" fill="url(#{'lhg' if sign == 1 else 'lhh'})" d="M0 0l{-140 * sign} -14v28z"/></g>')

    # Far shore: hills, the tavern hall, the tower as a lighthouse.
    hills = Canvas()
    for x in range(0, W, 7):
        hills.ellipse(x + rng.uniform(-2, 2), 148 + rng.uniform(-2, 2) - (6 if x > 180 else 0), rng.uniform(5, 9), rng.uniform(4, 7), "#2a1c4a")
    hills.rect(0, 148, W, 6, "#2a1c4a")
    m.static(hills)

    win = lambda r: r.choice(["#ffd27a", "#ffb850", "#ffe2a0", "#5a4470"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 196, 132, 76, 22, "#8a6a7a", "#6a4c60", "#a84a3a", "#7a3230", win, rng, dome=("#3a8a8a", "#6ac8c0"))
    bld.rect(228, 143, 7, 11, "#3a2018")  # tavern door
    bld.rect(229, 144, 5, 10, "#ffb850")
    panes = tower_e(bld, 296, 74, 158, "#3a6a90", "#22406a", "#4a7aa0", "#d8c8c0", "#9a8490", "#ecdcd0", lit=0.3, rng=rng)
    # Lantern room on the roof.
    bld.rect(332, 54, 16, 15, "#3a2a40")
    bld.rect(334, 56, 12, 9, "#fff2c4")
    for x in (337, 341):
        bld.vline(x, 56, 9, "#3a2a40")
    bld.poly([(330, 54), (340, 46), (350, 54)], "#a84a3a")
    bld.vline(340, 42, 4, "#3a2a40")
    for y in range(86, 158, 24):  # lighthouse bands on the slab
        bld.rect(296, y, 14, 10, "#c84a3a")
    m.static(bld)
    m.glow(lx, ly, 20, "#fff2c4", "br", 2.2, 0, peak=0.9)
    m.glow(232, 149, 10, "#ffb850", "br", 3, 1, peak=0.6)
    glint(m, panes, 24, 6)
    for wx, wy, ww, wh in wins:
        if rng.random() < 0.25:
            c = Canvas()
            c.rect(wx, wy, ww, wh, "#5a4470")
            m.wrap("off", c.svg(), rng.uniform(14, 30), rng.uniform(0, 30))

    # Shore palms.
    for px, base, h, lean in [(186, 154, 30, -0.3), (284, 156, 36, 0.25), (372, 158, 34, -0.3)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#5a4050", "#3a2840", "#1a2a34", "#2e5a4a", sway=-0.06)
        palm(b, px, base, h, lean, "#5a4050", "#3a2840", "#1a2a34", "#2e5a4a", sway=0.06)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))

    # The lake.
    water = Canvas()
    water.rect(176, 152, W - 176, 6, "#4a3a50")  # far bank
    water.hline(176, 152, W - 176, "#6a5468")
    water.grad(0, 152, 176, 158, [(152, "#c8705a"), (158, "#8a4a6a")], step=2)
    water.grad(0, 158, W, 200, [(158, "#6a3c70"), (172, "#3a2a66"), (200, "#1a1a4a")], step=5)
    m.static(water)
    for _ in range(40):
        c = Canvas()
        x, y = rng.randint(0, W - 12), rng.randint(160, 198)
        col = "#ffb070" if y < 172 else rng.choice(["#6a5aa0", "#8a6ab0", "#4a4a8a"])
        c.hline(x, y, rng.randint(4, 12), col)
        m.wrap("shim", c.svg(), rng.uniform(2, 5), rng.uniform(0, 5))
    # Moon and lighthouse on the water.
    for cx, col, n in ((158, "#ffe6b0", 12), (340, "#fff2c4", 12), (232, "#ffb850", 6)):
        ref = Canvas()
        for i in range(n):
            y = 159 + i * 3
            ref.hline(cx - rng.randint(1, 4), y, rng.randint(3, 8), col)
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3), rng.uniform(0, 3))

    # The galleon at anchor.
    hull = ship()
    sail = f'<g {m.st("xa", 5, 0)}>{main_sail(3).svg()}</g><g {m.st("xb", 5, 0)}>{main_sail(6).svg()}</g>'
    flg = f'<g class="la" style="animation-duration:.9s">{flag(0).svg()}</g><g class="lb" style="animation-duration:.9s;animation-delay:-.45s">{flag(1).svg()}</g>'
    lant = m.glow_def("#ffb040", 0.85)
    lamps = "".join(f'<circle {m.st("br", rng.uniform(2, 4), rng.uniform(0, 3))} cx="{x}" cy="{y}" r="7" fill="url(#{lant})"/>' for x, y in ((12, 140), (38, 140), (118, 150)))
    lpx = Canvas()
    for x, y in ((11, 139), (37, 139), (117, 149)):
        lpx.rect(x, y, 2, 3, "#ffe08a")
    m.add(f'<g class="hull">{hull.svg()}{sail}{flg}{lamps}{lpx.svg()}</g>')
    # Anchor chain, waterline foam, lantern reflections.
    fx = Canvas()
    fx.line(110, 166, 124, 178, "#8a8a9a")
    for x in range(20, 116, 5):
        fx.hline(x + rng.randint(0, 2), WL + rng.randint(0, 1), rng.randint(2, 4), "#b8a0c8")
    m.static(fx)
    for cx in (12, 38, 118):
        ref = Canvas()
        for i in range(7):
            ref.hline(cx - rng.randint(0, 2), WL + 3 + i * 3, rng.randint(2, 5), "#ffb040")
        m.wrap("shim", ref.svg(), rng.uniform(1.6, 2.8), rng.uniform(0, 3))
    # A cannon shot now and then.
    smoke = m.glow_def("#e8e0f0", 0.9)
    m.add(f'<circle class="cfl" cx="104" cy="162" r="6" fill="url(#{m.glow_def("#ffd27a", 1)})"/>')
    for i, r in enumerate((5, 7, 4)):
        m.add(f'<g transform="translate(104 {161 + i * 2})"><circle class="can" style="animation-delay:{i * 0.25}s" r="{r}" fill="url(#{smoke})"/></g>')

    # The longboat rowing for the shore.
    oars = f'<g class="la" style="animation-duration:1.6s">{rowboat(0).svg(clip=False)}</g><g class="lb" style="animation-duration:1.6s;animation-delay:-.8s">{rowboat(1).svg(clip=False)}</g>'
    wake = '<path stroke="#b8a0c8" opacity=".6" d="M-22 1.5h10m-18 2h8"/>'
    m.add(f'<g class="row" style="animation-delay:-20s"><g transform="translate(140 190)"><g {m.st("bob", 1.6, 0)}>{wake}{oars}</g></g></g>')

    # Gulls and a parrot.
    bird(m, 44, "#e8e4f0", "#c8c4d8", 80, 10, False, n=4)
    bird(m, 80, "#e8e4f0", "#c8c4d8", 110, 70, True, n=3)
    bird(m, 132, "#e23a3a", "#3ac86a", 48, 20, True, tail="#3a7ae0")

    # The near bank: sand, the chest, the shore party.
    bank = Canvas()
    for x in range(W):
        top = 199 + round(math.sin(x / 23) * 1.5 + math.sin(x / 7) * 0.6)
        for y in range(top, H):
            bank.set(x, y, "#b8925e" if y == top else "#8e6c48" if y < top + 5 else "#6e5238")
    for _ in range(50):
        bank.set(rng.randint(0, W - 1), rng.randint(203, 215), rng.choice(["#a4845a", "#5c4430"]))
    # Treasure chest, lid open.
    cx0 = 60
    bank.rect(cx0, 198, 16, 9, "#6a3c20")
    bank.rect(cx0, 198, 16, 2, "#ffd34a")
    bank.vline(cx0, 198, 9, "#c8962a"), bank.vline(cx0 + 15, 198, 9, "#c8962a"), bank.rect(cx0 + 7, 201, 2, 3, "#ffd34a")
    bank.poly([(cx0, 198), (cx0 + 2, 190), (cx0 + 18, 190), (cx0 + 16, 198)], "#7a4826")
    bank.hline(cx0 + 2, 190, 16, "#c8962a")
    for x, y in ((cx0 + 3, 197), (cx0 + 6, 196), (cx0 + 9, 197), (cx0 + 12, 196), (cx0 + 20, 206), (cx0 - 4, 207), (cx0 + 24, 208), (cx0 + 18, 208)):
        bank.rect(x, y, 2, 1, "#ffe07a")
    m.static(bank)
    m.glow(cx0 + 8, 196, 14, "#ffd34a", "br", 3, 0, peak=0.7)
    for _ in range(8):
        c = Canvas()
        c.set(cx0 + rng.randint(1, 15), rng.randint(191, 197), "#fff6c0")
        m.wrap("tw", c.svg(), rng.uniform(0.8, 2), rng.uniform(0, 2))

    # Bank palms in the corners.
    for px, base, h, lean in [(10, 204, 58, 0.35), (366, 206, 52, -0.4)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#4a3040", "#2e1c30", "#10202a", "#1e4a40", sway=-0.07)
        palm(b, px, base, h, lean, "#4a3040", "#2e1c30", "#10202a", "#1e4a40", sway=0.07)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))

    cast = Cast(m, "p")
    captain = Look(skin=SKIN[1], hair="#2a1e1a", hair_style="long", cap="#16101c", shirt="#8a2430", sleeves="long", pants="#2a2030", shoes="#1a1014", prop="lantern", extra={"lantern": "#ffb040"})
    cast.stay(captain, 22, 96, 209, [Pose(arms=(70, -6), elbows=(40, 10), blink=i == 5, sway=0.5 if i in (2, 3) else 0) for i in range(8)], 6, 0, facing=-1)
    m.glow(88, 196, 12, "#ffb040", "br", 2.4, 0, peak=0.55)
    mate = Look(skin=SKIN[2], helmet="#c83a3a", shirt="#e8dcc0", pants="#3a3050", shoes="#1a1014")
    cast.stay(mate, 20, 44, 210, cheer(), 1.6, 0.3)
    hand = Look(skin=SKIN[0], helmet="#2a5ab0", shirt="#e8dcc0", sleeves="short", pants="#5a3a2a", shoes="#1a1014", bag="#6a4a2a")
    cast.walker(hand, 20, 212, True, 0.5, period=1.2, gap=140)
    deck = Look(skin=SKIN[3], helmet="#c83a3a", shirt="#2a2030", pants="#2a2030")
    cast.stay(deck, 11, 82, 157, idle(), 5, 1)

    # Fireflies over the bank.
    for _ in range(12):
        c = Canvas()
        c.set(rng.randint(120, 370), rng.randint(186, 208), "#e8ff9a")
        m.wrap("mote", c.svg(), rng.uniform(5, 9), rng.uniform(0, 9), f"--d:-{rng.randint(6, 18)}px;--dx:{rng.randint(-14, 14)}px")

    return write(s, "pirates", "a galleon anchored on the UIT lake")


if __name__ == "__main__":
    print(build() // 1024, "KB")
