import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403
from rig import sprite  # noqa: E402

import math  # noqa: E402
import random  # noqa: E402

STONE, STONE_D, STONE_L = "#4a4684", "#34316a", "#6a66a8"
ROOF, ROOF_D = "#3c4a92", "#2a326e"
WARM = ["#ffd27a", "#ffe2a0", "#f6b850"]


def turret(c: Canvas, x: int, top: int, base: int, w: int, rng, cone: int = 14) -> None:
    """A round stone turret under a witch-hat roof with a pennant pole."""
    c.rect(x, top, w, base - top, STONE)
    c.vline(x, top, base - top, STONE_L)
    c.vline(x + w - 1, top, base - top, STONE_D)
    c.hline(x - 1, top, w + 2, STONE_L)
    for i in range(-1, w + 1, 2):
        c.set(x + i, top - 1, STONE_L)
    for y in range(top + 5, base - 6, 9):
        c.rect(x + w // 2 - 1, y, 2, 4, rng.choice(WARM))
        c.set(x + w // 2 - 1, y, STONE_D), c.set(x + w // 2, y, STONE_D)
    cx = x + w / 2
    for i in range(cone):
        half = (w / 2 + 1.5) * (i + 1) / cone
        y = top - 1 - cone + i
        c.hline(math.floor(cx - half), y, max(1, math.ceil(2 * half)), ROOF if i % 3 else ROOF_D)
        c.set(math.floor(cx - half), y, STONE_L)
    c.vline(math.floor(cx), top - cone - 5, 5, "#9a96d0")


def owl(body: str, belly: str, wing: str) -> tuple[Canvas, Canvas]:
    a, b = Canvas(), Canvas()
    for c, up in ((a, True), (b, False)):
        c.rect(0, 0, 4, 3, body)
        c.hline(1, 2, 2, belly)
        c.set(0, -1, body), c.set(3, -1, body)
        c.set(1, 0, "#ffd34a"), c.set(2, 0, "#ffd34a")
        if up:
            for i in range(4):
                c.set(-1 - i, -i, wing), c.set(4 + i, -i, wing), c.set(-1 - i, 1 - i, wing), c.set(4 + i, 1 - i, wing)
        else:
            for i in range(4):
                c.set(-1 - i, 1 + i // 2, wing), c.set(4 + i, 1 + i // 2, wing), c.set(-1 - i, 2 + i // 2, wing), c.set(4 + i, 2 + i // 2, wing)
    return a, b


def flyer(robe: str, scarf: str, skin: str, hair: str, style: str) -> Canvas:
    """A robed student riding a broomstick, flying left; origin at the broom's middle."""
    c = Canvas()
    c.hline(-11, 0, 20, "#9a6a3c")
    c.hline(-11, 1, 20, "#6a4426")
    for i in range(7):
        c.vline(9 + i, -1 - min(i, 2), 3 + 2 * min(i, 2), "#e8b858" if i % 2 else "#b88838")
    look = Look(skin=skin, hair=hair, hair_style=style, gown=robe, stole=scarf, pants="#14122a", shoes="#0c0a1c")
    c.merge(sprite(1, seat_feet(14, -1), 14, look, ride(arms=62, elbows=24, legs=62, knees=70), facing=-1))
    for i in range(8):  # scarf streaming behind
        c.set(3 + i, -9 + (i // 2) % 2, scarf if (i // 2) % 2 else "#f4ecd4")
    return c


def build() -> int:
    rng = random.Random(31)
    s = Scene(seed=31, bg="#090a2c", shade="#04051a", roll="#ffe6b0")
    m = Motion(s)
    s.style(
        ".fl2{animation:fl2 ease-in-out infinite alternate}@keyframes fl2{from{transform:translateY(2px)}to{transform:translateY(-3px)}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.75}}",
        ".fk{animation:fk steps(1) infinite}@keyframes fk{0%,100%{opacity:1}40%{opacity:.55}70%{opacity:.85}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#090a2c"), (50, "#141652"), (100, "#2a2478"), (140, "#4a3490"), (168, "#6a4a9e")])
    m.static(sky)

    for i in range(54):
        c = Canvas()
        x, y = rng.randint(0, W - 1), rng.randint(2, 110)
        col = rng.choice(["#fff6dc", "#d6e0ff", "#ffffff", "#ffe6a0"])
        c.set(x, y, col)
        if rng.random() < 0.16:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                c.set(x + dx, y + dy, mix(col, "#141652", 0.55))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Full moon behind the castle, with a few craters.
    mx, my = 66, 40
    m.glow(mx, my, 34, "#fff1c4", "br", 10, 0, peak=0.32)
    moon = Canvas()
    moon.ellipse(mx, my, 13, 13, "#fff3cc")
    moon.ellipse(mx - 4, my - 3, 2.5, 2, "#e8d8a8"), moon.ellipse(mx + 5, my + 4, 3, 2.5, "#e8d8a8"), moon.ellipse(mx + 3, my - 7, 1.5, 1.5, "#e8d8a8")
    m.static(moon)

    # Thin night clouds.
    far = Canvas(wrap=True)
    for i in range(7):
        streak(far, int(i * 55 + rng.uniform(0, 30)), rng.randint(60, 118), rng.randint(22, 50), "#4a3c94", "#342c7a")
    m.scroll(far, 380, rng.uniform(0, 300), opacity=0.8)

    # Distant hills and forest.
    hills = Canvas()
    for x in range(W):
        h = 150 - 9 * math.sin(x / 41) - 6 * math.sin(x / 17 + 2) - 3 * math.sin(x / 7)
        hills.vline(x, int(h), 172 - int(h), "#2c2470")
    for x in range(0, W, 5):
        hy = int(152 - 9 * math.sin(x / 41) - 6 * math.sin(x / 17 + 2))
        hills.poly([(x - 3, hy + 6), (x + rng.uniform(-0.5, 0.5), hy - rng.randint(3, 8)), (x + 3, hy + 6)], "#221a5c")
    m.static(hills)

    # The castle: Building A's domed halls between turrets; Tower E as the astronomy tower.
    win = lambda r: r.choice(WARM + ["#2c2a60", "#ffd27a"])  # noqa: E731
    bld = Canvas()
    turret(bld, 6, 112, 172, 10, rng, 16)
    turret(bld, 104, 98, 172, 11, rng, 20)
    turret(bld, 54, 104, 140, 8, rng, 13)
    wins = hall(bld, 16, 136, 90, 36, STONE, STONE_D, ROOF, ROOF_D, win, rng, dome=("#3a8a9a", "#7ad0d0"))
    turret(bld, 216, 128, 172, 8, rng, 13)
    wins += hall(bld, 126, 148, 92, 24, "#444080", STONE_D, ROOF, ROOF_D, win, rng, dome=("#34808e", "#6ac4c4"))
    # Battlements along the hall eaves.
    for x in range(16, 106, 4):
        bld.rect(x, 134, 2, 2, STONE_L)
    for x in range(126, 218, 4):
        bld.rect(x, 146, 2, 2, STONE_L)
    # Great door.
    bld.rect(57, 158, 9, 14, "#2a1c38"), bld.ellipse(61.5, 158, 4.5, 4, "#2a1c38", top_only=True)
    bld.vline(61, 156, 16, "#6a4a3a")
    panes = tower_e(bld, 292, 82, 172, "#3a3c94", "#22246a", "#5a58a8", STONE, STONE_D, STONE_L, lit=0.42, rng=rng)
    # Observatory dome with an open slit and a brass telescope.
    bld.ellipse(334, 78, 22, 17, "#3a8a9a", top_only=True)
    bld.ellipse(328, 72, 10, 8, "#5ab0b8", top_only=True)
    bld.poly([(336, 62), (341, 62), (347, 77), (338, 77)], "#0c0d30")
    bld.hline(311, 77, 46, STONE_L)
    bld.line(340, 74, 352, 58, "#d8a850"), bld.line(341, 74, 353, 58, "#a87830")
    bld.rect(352, 56, 3, 3, "#ffe2a0")
    turret(bld, 368, 120, 172, 9, rng, 14)
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#2e2c66")
            m.wrap("off", c.svg(), rng.uniform(26, 50), rng.uniform(0, 50))
    glint(m, panes, 26, 9)
    m.glow(353, 57, 7, "#ffe6a0", "br", 4, 0, peak=0.8)
    # Pennants on the turret poles.
    for px, py, col in [(11, 91, "#c8323a"), (109, 73, "#e8b830"), (58, 86, "#3a6ad0"), (220, 110, "#3a9a5a"), (372, 101, "#c8323a")]:
        a, b = Canvas(), Canvas()
        a.poly([(px + 1, py), (px + 7, py + 1.5), (px + 1, py + 3)], col)
        b.poly([(px + 1, py), (px + 6, py + 2.5), (px + 1, py + 3)], col), b.set(px + 6, py + 1, col)
        m.xfade(a, b, rng.uniform(1.2, 2), rng.uniform(0, 2))

    # Dark firs and one gnarled old tree.
    trees = Canvas()
    crowns = []
    for cx in (120, 232, 250, 268, 284):
        crowns.append(canopy(trees, cx + rng.uniform(-2, 2), 164 + rng.uniform(-2, 2), rng.uniform(7, 10), rng, "#151a44", "#20305a", "#2e4a70"))
    for fx, fh in [(2, 30), (236, 24), (262, 30), (378, 22)]:
        for i in range(fh):
            half = 1 + (i % 6) * 0.9 + i * 0.12
            trees.hline(int(fx - half), 172 - fh + i, int(2 * half) + 1, "#141a40" if i % 6 else "#22345c")
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#4a709a", share=0.05)

    # Shore path and the lake.
    ground = Canvas()
    ground.rect(0, 172, W, 12, "#3a3670")
    ground.hline(0, 172, W, "#5a56a0")
    for x in range(0, W, 9):
        ground.hline(x + (3 if (x // 9) % 2 else 0), 176 + (x // 9) % 3 * 2, 4, "#2e2b60")
    ground.hline(0, 183, W, "#1c1a4a")
    ground.grad(0, 184, W, H, [(184, "#232a78"), (200, "#161a58"), (216, "#0c0e3a")], step=5)
    lamps = [28, 124, 226, 318]
    for lx in lamps:
        ground.vline(lx, 157, 16, "#16143a")
        ground.rect(lx - 1, 153, 3, 4, "#ffe6a0")
        ground.hline(lx - 2, 152, 5, "#16143a"), ground.set(lx, 151, "#16143a")
    m.static(ground)
    for lx in lamps:
        m.glow(lx + 0.5, 155, 9, "#ffd27a", "br", rng.uniform(4, 7), rng.uniform(0, 7), peak=0.65)
        ref = Canvas()
        for y in range(186, 214, 2):
            ref.hline(lx + rng.randint(-2, 1), y, rng.randint(1, 3), "#b08a70")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))
    # The moon on the water, breaking up in the ripples.
    for k in range(2):
        ref = Canvas()
        for y in range(186 + k, 215, 2):
            w = max(2, int(13 - abs(y - 196) * 0.5 + rng.randint(-2, 2)))
            ref.hline(mx - w // 2 + rng.randint(-2, 2), y, w, "#e8dcae" if y < 200 else "#a8a4c0")
        m.wrap("shim", ref.svg(), 2.6 + k, k * 1.3)
    rip = Canvas(wrap=True)
    for _ in range(26):
        rip.hline(rng.randint(0, W - 1), rng.randrange(187, 215, 2), rng.randint(3, 9), "#3a44a0")
    m.scroll(rip, 90, 0, opacity=0.7)
    # A little boat with a lantern, crossing slowly.
    boat = Canvas()
    boat.poly([(-9, 0), (9, 0), (6, 4), (-6, 4)], "#3a2434"), boat.hline(-9, 0, 19, "#6a4a4a")
    boat.vline(5, -7, 7, "#6a4a4a"), boat.rect(4, -9, 3, 3, "#ffe2a0")
    boat.rect(-3, -5, 4, 5, "#1a1838"), boat.rect(-2, -8, 3, 3, "#d39a74"), boat.hline(-3, -9, 4, "#1a1626")
    gl = m.glow_def("#ffd27a", 0.6)
    m.keyframed(f'<g class="bob" style="animation-duration:2.2s"><circle cx="5.5" cy="-7.5" r="7" fill="url(#{gl})"/>{boat.svg(clip=False)}</g>', "0%{transform:translate(400px,204px)}100%{transform:translate(-20px,204px)}", 140, 60)

    # Floating candles at the sky's edges.
    for i in range(16):
        side = i % 2
        x = rng.randint(118, 200) if i >= 12 else (rng.randint(4, 46) if side == 0 else rng.randint(238, 296))
        y = rng.randint(96, 126) if i >= 12 else (rng.randint(58, 96) if side == 0 else rng.randint(24, 104))
        c = Canvas()
        c.rect(x, y, 2, 5, "#f4ecd4"), c.vline(x + 1, y, 5, "#c8bc9c")
        f = Canvas()
        f.rect(x, y - 2, 2, 2, "#ffb040"), f.set(x, y - 3, "#fff2b8")
        gid = m.glow_def("#ffc860", 0.7)
        body = f'<circle cx="{x + 1}" cy="{y - 1}" r="6" fill="url(#{gid})" {m.st("br", rng.uniform(1.5, 3), rng.uniform(0, 3))}/>{c.svg()}<g {m.st("fk", rng.uniform(0.5, 1.1), rng.uniform(0, 1))}>{f.svg()}</g>'
        m.wrap("fl2", body, rng.uniform(3, 6), rng.uniform(0, 6))

    # Owls crossing; students on broomsticks high up, trailing sparks.
    for y, dur, delay, right, cols in [(52, 70, 10, False, ("#d8d4e8", "#ffffff", "#a8a4c8")), (108, 85, 50, True, ("#8a6a4a", "#c8a880", "#5a4230"))]:
        a, b = owl(*cols)
        x0 = -12 if right else W + 12
        m.keyframed(
            f'<g transform="translate({x0} {y})"><g class="la" style="animation-duration:.7s">{a.svg(clip=False)}</g><g class="lb" style="animation-duration:.7s;animation-delay:-.35s">{b.svg(clip=False)}</g></g>',
            f"0%{{transform:translate(0,0)}}35%{{transform:translate({210 if right else -210}px,-16px)}}70%,100%{{transform:translate({420 if right else -420}px,6px)}}",
            dur,
            delay,
        )
    for y, dur, delay, look in [(30, 44, 5, ("#2a2858", "#c8323a", SKIN[0], HAIR[0], "short")), (74, 58, 30, ("#2a2858", "#2a8a5a", SKIN[3], HAIR[3], "long"))]:
        fl = flyer(*look)
        sp = Canvas()
        for i in range(9):
            sp.set(18 + i * 3 + rng.randint(0, 1), rng.randint(-2, 2), rng.choice(["#ffe6a0", "#ffd34a", "#ffffff"]))
        m.keyframed(
            f'<g transform="translate({W + 20} {y})"><g class="bob" style="animation-duration:1.1s">{fl.svg(clip=False)}</g><g {m.st("tw", 0.5, 0)}>{sp.svg(clip=False)}</g></g>',
            "0%{transform:translate(0,0)}30%{transform:translate(-200px,-10px)}60%,100%{transform:translate(-450px,8px)}",
            dur,
            delay,
        )

    # Robed students out after curfew, wand tips lit.
    cast = Cast(m, "w")
    for i, (stole, wand, right, hstyle) in enumerate([("#c8323a", "#bfe8ff", True, "short"), ("#2a8a5a", "#c8ffc8", False, "long"), ("#3a6ad0", "#bfe8ff", True, "bob"), ("#e8b830", "#ffe6a0", False, "pony"), ("#c8323a", "#ffd0f0", False, "short")]):
        look = Look(skin=rng.choice(SKIN), hair=rng.choice(HAIR), hair_style=hstyle, gown="#262452", stole=stole, pants="#14122a", shoes="#0c0a1c", prop="lantern", extra={"lantern": wand})
        hh = rng.choice([14, 15, 15])
        g = m.glow_def(wand, 0.5)
        lead = f'<circle cx="{4 if right else -4}" cy="{-hh - 1}" r="7" fill="url(#{g})"/>'
        cast.walker(look, hh, 182, right, i / 5 + rng.uniform(0, 0.08), period=1.15, gap=70, n=6, arms=(118, -10), elbows=(-62, 14), lead=lead)

    # Magic rising off the castle and the water.
    for _ in range(22):
        c = Canvas()
        x = rng.choice([rng.randint(4, 118), rng.randint(290, 380)])
        c.set(x, rng.randint(120, 200), rng.choice(["#ffe6a0", "#ffd34a", "#bfe8ff", "#ffffff"]))
        m.wrap("rise", c.svg(), rng.uniform(7, 13), rng.uniform(0, 13), f"--d:-{rng.randint(30, 70)}px;--dx:{rng.randint(-10, 10)}px")

    return write(s, "wizard", "UIT as a school of wizardry by the lake")


if __name__ == "__main__":
    print(build() // 1024, "KB")
