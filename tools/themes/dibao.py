import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

RED, RED_D, GOLD = "#e0262e", "#a8161f", "#ffd84a"


def flag(ripple: int) -> Canvas:
    """A red flag with a gold star on a pole; the pole foot is at (0, 0)."""
    c = Canvas()
    c.line(0, 0, 3, -21, "#d8c8a8")
    for i in range(17):
        dy = round(math.sin((i + ripple * 3) / 2.6) * 1.3)
        x = 4 + i
        for y in range(11):
            c.set(x, -21 + dy + y, RED if (i + ripple * 3) % 6 < 4 else RED_D)
    dy = round(math.sin((8 + ripple * 3) / 2.6) * 1.3)
    for dx, yy in ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, 1), (1, 1)):
        c.set(12 + dx, -16 + dy + yy, GOLD)
    return c


def burst(m: Motion, cx: int, cy: int, r: int, cols, rng, dur: float, delay: float) -> None:
    """A firework: a rocket trail, then rings of sparks stepping outward and fading."""
    frames = []
    trail = Canvas()
    for k in range(7):
        trail.set(cx, cy + 6 + k * 2, mix(cols[0], "#2a0a14", k / 8))
    frames.append(trail.svg())
    rays = [(math.cos(a) * k, math.sin(a) * k) for k, n, o in ((1, 16, 0), (0.58, 10, 0.3)) for a in [o + i * math.tau / n for i in range(n)]]
    for f in range(1, 7):
        c = Canvas()
        t = 1 - (1 - f / 6) ** 1.8
        for i, (dx, dy) in enumerate(rays):
            for back in range(0, 2 if f > 1 else 1):
                rr = r * t - back * 2.2 * math.hypot(dx, dy)
                if rr > 0:
                    col = mix(cols[i % len(cols)], "#30101c", 0.5 if back or f == 6 else 0)
                    c.set(cx + dx * rr, cy + dy * rr * 0.92 + t * t * 3, col)
        if f == 1:
            c.rect(cx - 1, cy - 1, 2, 2, "#fff6d8")
        frames.append(c.svg())
    name = m._name("fw")
    n = len(frames)
    share = 30 / n  # the burst plays in the first 22% of the cycle
    m.s.style(f"@keyframes {name}{{0%,{round(share, 2)}%{{opacity:1}}{round(share + 0.01, 2)}%,100%{{opacity:0}}}}")
    for i, svg in enumerate(frames):
        d = round(i * dur * share / 100 - dur - delay, 2)
        m.add(f'<g style="opacity:0;animation:{name} {dur}s steps(1,end) infinite;animation-delay:{d}s">{svg}</g>')
    m.s.style(".fwg{animation:fwg linear infinite}@keyframes fwg{0%,3%{opacity:0}6%{opacity:.7}30%,100%{opacity:0}}") if not any(".fwg{" in r for r in m.s.css) else None
    gid = m.glow_def(cols[0], 0.5)
    m.add(f'<circle class="fwg" style="animation-duration:{dur}s;animation-delay:{round(-dur - delay, 2)}s" cx="{cx}" cy="{cy}" r="{r + 8}" fill="url(#{gid})"/>')


def build() -> int:
    rng = random.Random(26)
    s = Scene(seed=26, bg="#120818", shade="#07030c", roll="#ffc8b0")
    m = Motion(s)
    s.style(".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}")

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#120818"), (50, "#1e0c2c"), (100, "#3a1238"), (140, "#6a1a3a"), (166, "#a02a36")])
    m.static(sky)
    for i in range(34):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 90), rng.choice(["#fff6dc", "#ffd6c8", "#ffffff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Smoke drifting across from the flares.
    haze = Canvas(wrap=True)
    for i in range(6):
        streak(haze, int(i * 64 + rng.uniform(0, 30)), rng.randint(104, 150), rng.randint(34, 70), "#8a2a44", "#5a1a3a")
    m.scroll(haze, 180, rng.uniform(0, 180), opacity=0.7)

    # Fireworks at the edges of the sky.
    shows = [(36, 36, 26, [GOLD, "#fff2b0"]), (78, 70, 17, ["#ff5a5a", "#ffb0a0"]), (346, 32, 27, ["#ff5a5a", GOLD]), (300, 46, 16, [GOLD, "#ffffff"]), (14, 86, 15, ["#ff9a4a", GOLD]), (368, 100, 13, ["#ffe680", "#ff7a6a"]), (104, 28, 14, ["#ff7a6a", "#ffe680"])]
    for i, (x, y, r, cols) in enumerate(shows):
        burst(m, x, y, r, cols, rng, rng.choice([5, 6.5, 8]), i * 1.3 + rng.uniform(0, 1))

    far_trees = Canvas()
    for x in range(0, W, 7):
        far_trees.ellipse(x + rng.uniform(-2, 2), 158 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#2a0e2a")
    far_trees.rect(0, 158, W, 14, "#2a0e2a")
    m.static(far_trees)

    win = lambda r: r.choice(["#ffd27a", "#ffe2a0", "#f6b050", "#ffd27a", "#7a4a6a"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 16, 132, 88, 34, "#c8a8c0", "#96789a", "#d8603e", "#a84434", win, rng, dome=("#3a9a8a", "#7ad0b8"))
    wins += hall(bld, 120, 144, 92, 24, "#bc9cb6", "#8c6e90", "#cc583c", "#9c3e32", win, rng, dome=("#348c80", "#6ac0aa"))
    panes = tower_e(bld, 292, 76, 172, "#3a5a80", "#22284e", "#4a6a90", "#d8c4d0", "#987a94", "#ecdce4", lit=0.5, rng=rng)
    # The big flag hanging down the service slab.
    bld.rect(294, 88, 10, 64, RED)
    bld.vline(294, 88, 64, RED_D)
    bld.vline(303, 88, 64, RED_D)
    for dx, dy in ((0, -2), (-1, -1), (0, -1), (1, -1), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-1, 1), (1, 1), (-2, 2), (2, 2)):
        bld.set(299 + dx, 116 + dy, GOLD)
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.25:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#4a3058")
            m.wrap("off", c.svg(), rng.uniform(6, 18), rng.uniform(0, 18))
    m.glow(326, 66, 5, "#ff4a3a", "br", 3.2, 0, peak=0.95)
    # Bunting from the hall to the tower.
    bunt = Canvas()
    for i in range(0, 84):
        x = 208 + i
        y = 138 + round(8 * math.sin(math.pi * i / 84))
        bunt.set(x, y, "#4a2a3a")
        if i % 6 == 3:
            col = RED if (i // 6) % 2 else GOLD
            bunt.rect(x - 1, y + 1, 3, 2, col)
            bunt.set(x, y + 3, col)
    m.static(bunt)

    trees = Canvas()
    crowns = []
    for cx in range(116, 290, 22):
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 166 + rng.uniform(-3, 2), rng.uniform(8, 10), rng, "#1a2a34", "#28404a", "#3e6a5e"))
    m.static(trees)
    for pts in crowns[::2]:
        rustle(m, pts, rng, "#6aa08a", share=0.06)
    for px, base, h, lean in [(46, 172, 42, 0.4), (106, 172, 34, -0.3), (268, 172, 42, -0.2)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#6a4a52", "#4a3040", "#1e3434", "#3a6450", sway=-0.06)
        palm(b, px, base, h, lean, "#6a4a52", "#4a3040", "#1e3434", "#3a6450", sway=0.06)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))

    ground = Canvas()
    ground.rect(0, 172, W, 8, "#5a3a5a")
    ground.hline(0, 172, W, "#7a5674")
    ground.grad(0, 180, W, H, [(180, "#341a3c"), (216, "#1e0e28")], step=6)
    for x in range(0, W, 24):
        ground.hline(x, 197, 12, "#6a4a6a")
    lamps = [22, 150, 214, 342]
    for lx in lamps:
        ground.vline(lx, 152, 20, "#261426")
        ground.hline(lx - 1, 151, 4, "#261426")
        ground.rect(lx + 2, 151, 2, 2, "#ffe6a0")
    m.static(ground)
    for lx in lamps:
        m.glow(lx + 3, 152, 9, "#ffd27a", "br", rng.uniform(5, 8), rng.uniform(0, 8), peak=0.6)
        ref = Canvas()
        for y in range(182, 214, 2):
            ref.hline(lx + 2 + rng.randint(-1, 1), y, rng.randint(1, 3), "#c07050")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))

    # Flares on the kerb: red glow, sparks and smoke.
    for fx in (72, 258, 362):
        m.glow(fx, 166, 34, "#ff3030", "br", rng.uniform(0.9, 1.6), rng.uniform(0, 2), peak=0.7)
        c = Canvas()
        c.rect(fx - 1, 168, 2, 5, "#f4f0e8")
        c.rect(fx - 1, 166, 2, 2, "#ffe0d0")
        m.static(c)
        m.glow(fx, 166, 5, "#fff0e0", "tw", 0.5, rng.uniform(0, 1), peak=1)
        for k in range(10):
            p = Canvas()
            sz = rng.choice([2, 3, 3, 4])
            p.rect(fx - sz // 2 + rng.randint(-1, 1), 160, sz + 1, sz, rng.choice(["#ff6a6a", "#d84a5a", "#c08a94", "#f0a8a8"]))
            m.wrap("rise", p.svg(), rng.uniform(5, 8), rng.uniform(0, 8), f"--d:-{rng.randint(46, 78)}px;--dx:{rng.randint(-14, 22)}px")

    cast = Cast(m, "d")

    def fan(**kw) -> Look:
        base = dict(skin=rng.choice(SKIN), hair=rng.choice(HAIR), shirt=RED, pants=rng.choice(["#22263e", "#2a2030"]), shoes="#f0f0f4")
        base.update(kw)
        return Look(**base)

    # Fans on the sidewalk: cheering, clapping, waving, one banging a pot lid.
    cast.stay(fan(hair_style="long"), 18, 126, 179, cheer(), 0.9, 0.2, facing=0)
    cast.stay(fan(shirt="#f4f0e8"), 17, 138, 179, clap(), 0.6, 0, facing=0)
    cast.stay(fan(hair_style="bob", shirt=GOLD), 17, 232, 179, wave(), 0.8, 0.3, facing=0)
    cast.stay(fan(), 18, 244, 179, cheer(), 1.0, 0.6, facing=0)
    pot = Look(skin=SKIN[1], hair=HAIR[0], shirt=RED, pants="#22263e", prop="folder", extra={"folder": "#c8ccd4"})
    bang = [Pose(arms=(70, 30 if i % 2 else 62), elbows=(40, 60 if i % 2 else 30)) for i in range(4)]
    cast.stay(pot, 18, 186, 179, bang, 0.5, 0, facing=1)
    # A runner with a flag on the sidewalk.
    f0, f1 = cast.raw("fl0", flag(0)), cast.raw("fl1", flag(1))
    waving = (
        '<g class="fw0" style="animation-duration:.9s">'
        f'<g class="la" style="animation-duration:.5s"><use href="#{f0}"/></g><g class="lb" style="animation-duration:.5s;animation-delay:-.25s"><use href="#{f1}"/></g></g>'
    )
    s.style(".fw0{animation:fw0 ease-in-out infinite alternate;transform-origin:0 0}@keyframes fw0{from{transform:rotate(-14deg)}to{transform:rotate(12deg)}}")
    cast.walker(fan(), 16, 178, True, 0.35, period=0.6, stride=0.95, gap=70, arms=(150, -20), elbows=(10, 30), lead=f'<g transform="translate(3 -19)">{waving}</g>')

    # The storm itself: scooters both ways, flags flying.
    head = m.glow_def("#fff2b8", 0.7)
    tail = m.glow_def("#ff3b30", 0.6)
    lights = f'<circle cx="11" cy="-14" r="5" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3" fill="url(#{tail})"/>'
    bikes = []
    for col in ["#e8e8f4", "#c83a3a", "#2a5ab0", "#1e1e2a"]:
        bk, fr = scooter(col)
        bikes.append((cast.raw(f"sb{col}", bk), cast.raw(f"sf{col}", fr)))
    riders = [Look(skin=SKIN[i % 4], helmet=h, shirt=sh, sleeves="short", pants="#22263e") for i, (h, sh) in enumerate([(RED, RED), ("#f4f4fa", RED), (GOLD, "#f4f0e8"), ("#1e1e2a", RED)])]
    pillion = [Look(skin=SKIN[(i + 1) % 4], hair=HAIR[i % 4], hair_style=hs, shirt=sh, pants="#2a3050") for i, (hs, sh) in enumerate([("long", RED), ("short", RED), ("pony", GOLD)])]
    hh = 15
    up = Pose(legs=(80, 74), knees=(78, 74), arms=(160, 150), elbows=(8, 12))
    for feet, right, n, speed in [(192, False, 5, (13, 17)), (209, True, 6, (11, 14))]:
        for i in range(n):
            bk, fr = bikes[(i + (0 if right else 2)) % 4]
            people = []
            if i % 3 != 2:
                pas = pillion[(i + right) % 3]
                people.append(f'<g transform="translate(-8 {seat_feet(hh, -13):.1f})"><g transform="translate(1 -{hh + 2})">{waving}</g><use href="#{cast.sid(pas, hh, up)}"/></g>')
            people.append(f'<g transform="translate(-3 {seat_feet(hh, -13):.1f})"><use href="#{cast.sid(riders[(i * 3 + right) % 4], hh, ride())}"/></g>')
            cast.vehicle(bk, people, fr, feet, right, rng.uniform(*speed), i / n + rng.uniform(0, 0.5 / n), glow=lights)

    # Confetti in red and gold, mostly down the sides.
    for i in range(30):
        c = Canvas()
        x = rng.choice([rng.randint(0, 110), rng.randint(274, 383), rng.randint(0, 383)])
        c.set(x, rng.randint(60, 150), rng.choice([RED, GOLD, "#ff7a6a", "#fff2b0"]))
        m.wrap("fall", f'<g {m.st("sw", rng.uniform(1.6, 3), rng.uniform(0, 3))}>{c.svg()}</g>', rng.uniform(7, 12), rng.uniform(0, 12), f"--d:{rng.randint(40, 80)}px;--dx:{rng.randint(-10, 14)}px")

    return write(s, "dibao", "the city going storming past UIT after a football win")


if __name__ == "__main__":
    print(build() // 1024, "KB")
