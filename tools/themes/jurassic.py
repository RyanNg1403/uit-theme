import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

DG, DM, DL, DB = "#3f7a52", "#5a9c66", "#86c07e", "#d8e6a8"  # sauropod: shade, body, light, belly
OUT = "#274a38"


def outline(c: Canvas, col: str = OUT) -> Canvas:
    pts = set(c.px)
    for x, y in pts:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in pts:
                c.px.setdefault((x + dx, y + dy), col)
    return c


def neck(sway: float, chew: bool) -> Canvas:
    """The sauropod's neck and head, from the shoulder at (66,128) up and to the right."""
    c = Canvas()
    hx = hy = 0.0
    for i in range(60):
        t = i / 59
        x = 66 + 34 * t + sway * t * t + 6 * math.sin(t * math.pi)
        y = 128 - 70 * t - 6 * math.sin(t * math.pi)
        r = 6.5 - 3.4 * t
        c.ellipse(x, y, r, r, DM)
        c.ellipse(x - r * 0.3, y - r * 0.3, r * 0.5, r * 0.5, DL)
        hx, hy = x, y
    # Head: a soft wedge looking right.
    c.ellipse(hx + 4, hy - 1, 6, 3.6, DM)
    c.ellipse(hx + 3, hy - 2, 4, 1.6, DL)
    c.ellipse(hx + 8, hy + (1.5 if chew else 0.5), 3.5, 1.6, DG if chew else DM)
    outline(c)
    for (x, y), col in list(c.px.items()):  # no seam where the neck meets the body
        if col == OUT and ((x - 46) / 30) ** 2 + ((y - 133) / 18) ** 2 < 1:
            c.px[(x, y)] = DM
    c.set(hx + 5, hy - 2, "#1a2420")
    c.set(hx + 5, hy - 3, "#ffffff")
    c.set(hx + 10, hy - 1, OUT)
    if chew:
        for dx, dy in ((10, 3), (12, 2), (11, 4)):
            c.set(hx + dx, hy + dy, "#4fa04a")
    else:
        for dx, dy in ((11, 1), (13, 0), (12, 2), (14, 2)):
            c.set(hx + dx, hy + dy, "#4fa04a")
    return c


def sauropod_body() -> Canvas:
    c = Canvas()
    # Tail trailing left along the water.
    for i in range(40):
        t = i / 39
        c.ellipse(34 - 38 * t, 138 + 12 * t * t, 6 - 4.6 * t, 5 - 3.8 * t, DM)
    # Far legs first, then the barrel body, then the near legs.
    for x in (33, 64):
        c.poly([(x, 140), (x + 9, 140), (x + 8, 167), (x + 1, 167)], DG)
    c.ellipse(46, 133, 29, 17, DM)
    c.ellipse(42, 123, 18, 4, DL)
    c.ellipse(48, 146, 19, 4, DB)
    for x in (22, 54):
        c.poly([(x - 1, 138), (x + 11, 138), (x + 9, 152), (x + 10, 167), (x, 167), (x + 1, 152)], DM)
        c.vline(x + 1, 142, 24, DL)
        for k in (1, 4, 7):
            c.set(x + k, 166, DB)
    for k in range(6):  # spots along the back
        c.ellipse(24 + k * 8, 121 + (k % 2) * 2, 1.6, 1, DG)
    return outline(c)


def trike(chew: bool) -> Canvas:
    """A small three-horned grazer, side view facing left, feet on y=0, about 30 wide."""
    c = Canvas()
    b, bl, bd, fr = "#c88a3e", "#e6b060", "#9a6428", "#e8744a"
    c.ellipse(4, -9, 11, 6, b)
    c.ellipse(3, -12, 8, 2.5, bl)
    c.poly([(13, -11), (24, -6), (13, -5)], b)  # tail
    for x, col in ((-4, bd), (8, bd), (-7, b), (5, b)):
        c.rect(x, -5, 4, 5, col)
    hy = 2 if chew else 0
    c.ellipse(-9, -15 + hy, 5, 6, fr)  # frill
    c.ellipse(-9, -15 + hy, 3, 4, "#f6a878")
    c.ellipse(-13, -9 + hy, 5, 3.6, b)
    c.poly([(-18, -9 + hy), (-21, -6 + hy), (-16, -6 + hy)], bd)  # beak
    outline(c, "#5a3a1a")
    for hx, hl in ((-13, 5), (-10, 6)):
        for k in range(hl):
            c.set(hx - k * 0.7, -12 + hy - k, "#fff6dc")
    c.set(-18, -11 + hy, "#fff6dc")
    c.set(-13, -10 + hy, "#1a1410")
    return c


def raptor(i: int) -> Canvas:
    """A feathered little runner, side view facing right, feet on y=0; 4 trot frames."""
    c = Canvas()
    b, bl, bd = "#3a9ab0", "#7accd6", "#1e6a80"
    bob = (0, -1, 0, -1)[i]
    c.poly([(-4, -8 + bob), (-14, -11 + bob), (-4, -5 + bob)], b)  # tail
    c.set(-14, -11 + bob, "#f08a4a")
    c.set(-13, -12 + bob, "#f08a4a")
    c.ellipse(0, -7 + bob, 4.5, 3, b)
    c.ellipse(0, -8 + bob, 3, 1.3, bl)
    c.line(3, -8 + bob, 6, -12 + bob, b)
    c.line(4, -8 + bob, 7, -12 + bob, b)
    c.ellipse(8, -13 + bob, 2.6, 1.8, b)
    c.hline(9, -13 + bob, 3, bl)
    c.set(6, -15 + bob, "#f08a4a")
    c.set(7, -15 + bob, "#f08a4a")
    c.line(2, -6 + bob, 4, -4 + bob, bd)  # little arm
    legs = [((-1, 3), (2, -3)), ((1, 0), (0, 0)), ((2, -3), (-1, 3)), ((0, 0), (1, 0))][i]
    for (kx, fx), col in zip(legs, (b, bd)):
        c.line(0, -5 + bob, kx, -2, col)
        c.line(kx, -2, kx + fx * 0.6, 0, col)
        c.set(kx + fx * 0.6 + 1, 0, col)
    outline(c, "#123a48")
    c.set(8, -14 + bob, "#1a1410")
    return c


def fern(c: Canvas, x: float, base: float, r: float, dark: str, light: str, n: int = 7) -> None:
    for k in range(n):
        a = -math.pi * (0.12 + 0.76 * k / (n - 1))
        for i in range(int(r)):
            t = i / r
            fx, fy = x + math.cos(a) * i, base + math.sin(a) * i + 5 * t * t
            c.set(fx, fy, light if k % 2 else dark)
            if i % 2:
                c.set(fx, fy + 1, dark)
                c.set(fx + (1 if math.cos(a) > 0 else -1), fy - 1, light)


def cycad(c: Canvas, x: int, base: int, h: int) -> None:
    c.rect(x - 2, base - h, 5, h, "#8a6238")
    for y in range(base - h, base, 2):
        c.hline(x - 2, y, 5, "#6a4826")
    fern(c, x + 0.5, base - h, 13, "#2f7a3a", "#5cb04e", n=9)


def build() -> int:
    rng = random.Random(65)
    s = Scene(seed=65, bg="#7cc4ee", shade="#f6eed8", roll="#ffffff", scan_opacity=0.08)
    m = Motion(s)
    s.style(
        ".rays{animation:rays 14s ease-in-out infinite alternate}@keyframes rays{from{opacity:.03}to{opacity:.16}}",
        ".bf{animation:bf ease-in-out infinite}@keyframes bf{0%{transform:translate(0,0)}25%{transform:translate(9px,-5px)}50%{transform:translate(15px,1px)}75%{transform:translate(6px,4px)}100%{transform:translate(0,0)}}",
        ".rip{animation:rip ease-out infinite}@keyframes rip{0%{transform:scaleX(.3);opacity:.9}100%{transform:scaleX(1.6);opacity:0}}.rip{transform-box:fill-box;transform-origin:50% 50%}",
        ".graze{animation:graze 9s ease-in-out infinite}@keyframes graze{0%,100%{transform:translateX(0)}50%{transform:translateX(-5px)}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 170, [(0, "#6cbcec"), (60, "#8fd0f2"), (110, "#bfe4f4"), (150, "#f2eccc"), (168, "#fbe6b0")])
    m.static(sky)
    m.glow(366, 12, 50, "#fff6c8", "br", 10, 0, peak=0.75)
    m.add('<g class="rays" fill="#fffbe0"><path d="M384 0h-40l-70 140h26z"/><path d="M326 0h-18l-60 120h12z"/></g>')
    sky_clouds(m, rng, 5, (16, 46), (18, 32), ("#ffffff", "#f2f8fc", "#d4e8f2"), 400, opacity=0.9)
    sky_clouds(m, rng, 3, (64, 100), (30, 52), ("#ffffff", "#f6f6ee", "#e2e6d4"), 240)

    # Pterosaurs gliding along the sky's edges.
    def ptero(y: int, dur: float, delay: float, right: bool, n: int) -> None:
        a, b = Canvas(), Canvas()
        x0 = -40 if right else W + 12
        d = 1 if right else -1
        for k in range(n):
            x, yy = x0 + k * 13 * -d, y + (k % 2) * 6 + k * 2
            for cv, wing in ((a, -3), (b, 2)):
                cv.hline(x - 1, yy, 4, "#6a4a3a")
                cv.set(x + 3 * d + (0 if d > 0 else 1), yy - 1, "#6a4a3a")
                cv.set(x + 4 * d + (0 if d > 0 else 1), yy - 1, "#e8744a")
                cv.line(x, yy, x - 4, yy + wing, "#8a6a52")
                cv.line(x + 1, yy, x + 5, yy + wing, "#8a6a52")
        dx = 480 if right else -480
        m.keyframed(f'<g class="la" style="animation-duration:1.2s">{a.svg()}</g><g class="lb" style="animation-duration:1.2s;animation-delay:-.6s">{b.svg()}</g>', f"0%{{transform:translate(0,0)}}70%,100%{{transform:translate({dx}px,-10px)}}", dur, delay)

    ptero(22, 70, 12, True, 3)
    ptero(52, 90, 55, False, 2)

    # Far hills and tree line.
    far = Canvas()
    for x in range(0, W, 9):
        far.ellipse(x + rng.uniform(-2, 2), 152 + rng.uniform(-3, 2), rng.uniform(7, 11), rng.uniform(5, 8), "#8cc0a0")
    far.rect(0, 152, W, 20, "#8cc0a0")
    m.static(far)

    # The campus: a domed hall mid-left behind the lake shore, Tower E on the right.
    bld = Canvas()
    hall(bld, 136, 132, 88, 28, "#f8f2e4", "#d8cdb8", "#e8744a", "#c0583a", "#74b4d0", rng, dome=("#3a9a6a", "#7acc9a"))
    panes = tower_e(bld, 292, 60, 164, "#8ed8e2", "#44a0b4", "#aee4ec", "#f2ead4", "#cabf9e", "#ffffff")
    # Vines climbing the service slab.
    for vx in (293, 297, 302):
        y = 164
        while y > 60 + rng.randint(10, 60):
            bld.set(vx + rng.choice([0, 0, 1, -1]), y, rng.choice(["#3e9a46", "#2f7a3a", "#6cc05a"]))
            if rng.random() < 0.3:
                bld.set(vx + rng.choice([2, -1]), y, "#6cc05a")
            y -= 1
    m.static(bld)
    glint(m, panes, 22, 9)

    # Lake on the left with the sauropod wading in it.
    lake = Canvas()
    lake.grad(0, 156, 128, 174, [(156, "#8fd4e4"), (174, "#5aaccc")], step=4)
    for x in range(118, 136):
        for y in range(156, 174):
            if x - 118 < (y - 156) * 0.9 + 2:
                lake.set(x, y, "#5aaccc" if y > 166 else "#7cc6dc")
    for _ in range(14):
        lake.hline(rng.randint(0, 110), rng.randint(158, 172), rng.randint(3, 8), "#c4eef4")
    lake.hline(0, 156, 124, "#6aa888")
    lake.hline(0, 157, 122, "#a8e0ea")
    m.static(lake)

    m.static(sauropod_body())
    m.xfade(neck(-3, False), neck(4, True), 6, 1)
    # Its reflection legs and ripples.
    for x in (28, 34, 60, 66):
        m.add(f'<rect {m.st("rip", rng.uniform(2.5, 4), rng.uniform(0, 4))} x="{x - 6}" y="164" width="12" height="1" fill="#eafcff"/>')
    for _ in range(5):
        m.add(f'<rect {m.st("rip", rng.uniform(4, 7), rng.uniform(0, 7))} x="{rng.randint(80, 116)}" y="{rng.randint(160, 171)}" width="9" height="1" fill="#eafcff"/>')

    # Palms the sauropod is browsing, ferns and cycads, lawn trees.
    for px, base, h, lean in [(118, 172, 62, 0.25), (132, 172, 46, -0.2), (268, 172, 50, 0.3), (376, 172, 56, -0.3)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#a8845a", "#7a5c3a", "#2f7a3a", "#6cc05a", sway=-0.06)
        palm(b, px, base, h, lean, "#a8845a", "#7a5c3a", "#2f7a3a", "#6cc05a", sway=0.06)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))
    trees = Canvas()
    crowns = []
    for cx in (150, 228, 248):
        crowns.append(canopy(trees, cx, 160 + rng.uniform(-2, 2), rng.uniform(9, 11), rng, "#2a7a3a", "#3e9a46", "#6cc05a"))
    cycad(trees, 286, 172, 14)
    cycad(trees, 170, 172, 10)
    cycad(trees, 356, 172, 12)
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#a6e27a", share=0.06)

    # Lawn, path, foreground grass.
    g = Canvas()
    g.rect(0, 172, W, 8, "#7cc45e")
    g.hline(0, 172, 136, "#e8dcae")
    g.hline(136, 172, W - 136, "#9ad870")
    g.grad(0, 180, W, 200, [(180, "#ecdcb0"), (200, "#dcc898")], step=5)
    g.hline(0, 180, W, "#f8eccc")
    g.grad(0, 200, W, H, [(200, "#6cb854"), (216, "#4e9a44")], step=5)
    g.hline(0, 200, W, "#8ed06a")
    for _ in range(60):
        x, y = rng.randint(0, W - 1), rng.randint(202, 215)
        g.set(x, y, rng.choice(["#8ed06a", "#3e8a3a", "#ffe680", "#ffffff", "#f08a9a"]) if rng.random() < 0.3 else "#8ed06a")
    for _ in range(26):
        g.hline(rng.randint(0, W - 4), rng.randint(183, 198), rng.randint(2, 4), "#cdb888")
    m.static(g)

    # Triceratops grazing on the lawn by the hall.
    t0, t1 = trike(False), trike(True)
    shadow = '<ellipse cx="2" cy="0" rx="14" ry="1.5" fill="#3e8a3a" opacity=".5"/>'
    m.add(f'<g transform="translate(250 179)"><g class="graze">{shadow}<g {m.st("xa", 2.2, 0)}>{t0.svg(clip=False)}</g><g {m.st("xb", 2.2, 0)}>{t1.svg(clip=False)}</g></g></g>')

    cast = Cast(m, "j")
    # A student walking a raptor on a leash.
    keeper = Look(skin=SKIN[1], hair=HAIR[0], hair_style="pony", shirt="#ffffff", pants="#2a3a6a", bag="#e8744a")
    s.style(".r4{opacity:0;animation:r4 .5s steps(1,end) infinite}@keyframes r4{0%,25%{opacity:1}25.001%,100%{opacity:0}}@media (prefers-reduced-motion: reduce){.r4:first-child{opacity:1}}")
    trot = "".join(f'<g class="r4" style="animation-delay:{round(i * 0.125 - 0.5, 3)}s">{raptor(i).svg(clip=False)}</g>' for i in range(4))
    lead = f'<g transform="translate(22 0)">{trot}</g><path stroke="#b04a3a" stroke-width=".6" d="M5 -8L24 -8"/>'
    cast.walker(keeper, 16, 192, True, 0.35, period=1.0, gap=90, arms=(40, -10), elbows=(30, 10), lead=lead)
    # Others on the path.
    cast.walker(Look(skin=SKIN[3], hair=HAIR[1], shirt="#eef2fa", pants="#22263e", bag="#2f5fb0"), 16, 190, False, 0.1, gap=70)
    cast.walker(Look(skin=SKIN[0], hair=HAIR[2], hair_style="long", shirt="#ffd98a", skirt="#2a3a6a", pants="#22263e", bag="#3a8a6a"), 15, 194, False, 0.62, gap=70)
    # A photographer aiming at the sauropod, and a friend waving at it.
    cast.stay(Look(skin=SKIN[2], hair=HAIR[3], shirt="#e8744a", pants="#3a4a5a", prop="camera"), 16, 150, 182, [Pose(arms=(96, 80), elbows=(70, 60), lean=-2, blink=i == 4) for i in range(6)], 4, 0, facing=-1)
    cast.stay(Look(skin=SKIN[0], hair=HAIR[0], hair_style="bob", shirt="#ffffff", pants="#2a3a6a", bag="#f2b830"), 15, 163, 183, wave(), 1.2, 0)
    m.add('<rect class="tw" style="animation-duration:2.5s" x="141" y="167" width="2" height="2" fill="#ffffff"/>')
    # A cyclist.
    cyc = bicycle("#e8744a")
    cl = Look(skin=SKIN[3], hair_style="short", helmet="#ffffff", shirt="#3a8ad8", pants="#22263e")
    pedals = cast.steps([cast.sid(cl, 16, pedal(k)) for k in range(4)], 0.8, 0)
    cast.vehicle(cast.raw("cyc", cyc), [f'<g transform="translate(-4 {seat_feet(16, -13):.1f})">{pedals}</g>'], None, 198, True, 34, 0.8, gap=120)

    # Giant ferns in the foreground corners.
    fg = Canvas()
    for x, r in ((4, 30), (26, 20), (48, 12), (336, 12), (356, 22), (380, 32)):
        fern(fg, x, 216, r, "#1f5a2c", "#3e9a46", n=11)
        fern(fg, x + 2, 216, r * 0.7, "#2a6a34", "#7cc45e", n=7)
    m.wrap("sw", fg.svg(), 5, 0)

    # Dragonflies and drifting seeds.
    for x, y in [(96, 150), (60, 100), (250, 150), (330, 176), (20, 186)]:
        a, b = Canvas(), Canvas()
        for cv, wy in ((a, -1), (b, 1)):
            cv.hline(x, y, 3, "#2a8ab0")
            cv.set(x + 3, y, "#e8744a")
            cv.set(x + 1, y + wy, "#ffffff")
            cv.set(x + 2, y + wy, "#ffffff")
        m.add(f'<g {m.st("bf", rng.uniform(5, 9), rng.uniform(0, 9))}><g class="la" style="animation-duration:.2s">{a.svg()}</g><g class="lb" style="animation-duration:.2s;animation-delay:-.1s">{b.svg()}</g></g>')
    for _ in range(9):
        c = Canvas()
        c.set(rng.randint(0, W), rng.randint(120, 200), "#ffffff")
        m.wrap("mote", c.svg(), rng.uniform(9, 16), rng.uniform(0, 16), f"--d:-{rng.randint(14, 30)}px;--dx:{rng.randint(14, 34)}px")

    return write(s, "jurassic", "dinosaurs on the UIT campus, light")


if __name__ == "__main__":
    print(build() // 1024, "KB")
