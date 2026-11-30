import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E702,F403

import math
import random

HERO = [
    "....hhhr....",
    "....hhhr....",
    "....hhhr....",
    "...bbbbbr...",
    "..bbbbbbbr..",
    ".bbbbbbbbbr.",
    ".bb.bbbbr.br",
    ".bb.bbbbr.br",
    ".b..bbbbr..b",
    "....bbbbr...",
    "....bb.br...",
    "....bb.br...",
    "...bbb..br..",
    "...bb...br..",
    "...bb...br..",
    "..bbb...bbr.",
]
CAPE_A = ["....cc", "...ccc", "..cccc", "..cccc", ".ccccc", ".cccc.", ".cccc.", "cccc..", "ccc...", ".cc...", ".c...."]
CAPE_B = [".....ccc", "...ccccc", "..cccccc", ".cccccc.", "cccccc..", "ccccc...", "ccc.....", "cc......"]
CAPE_C = ["......cc", "....cccc", "..cccccc", "cccccccc", "ccccc...", ".cc....."]
FLYER = ["........bb..", "ccccbbbbbbhh", ".cccbbbbbbhh", "..cc....b..."]


def bolt(rng: random.Random, x: float, y: float, n: int, col: str, core: str, lean: float = 0) -> Canvas:
    """A jagged lightning stroke running down from (x, y): a 2px trunk with a white
    core, and thinner branches forking off it."""
    c = Canvas()

    def run(x, y, n, thick):
        pts = [(x, y)]
        for _ in range(n):
            x += rng.uniform(-6, 6) + lean
            y += rng.uniform(5, 9)
            pts.append((x, y))
        for a, b in zip(pts, pts[1:]):
            c.line(*a, *b, col)
            if thick:
                c.line(a[0] + 1, a[1], b[0] + 1, b[1], col)
        return pts

    trunk = run(x, y, n, True)
    for k in (n // 3, n // 2, 2 * n // 3):
        fx, fy = trunk[k]
        d = rng.choice([-1, 1])
        twig = [(fx, fy)]
        for _ in range(rng.randint(2, 4)):
            fx += d * rng.uniform(3, 7)
            fy += rng.uniform(3, 7)
            twig.append((fx, fy))
        for a, b in zip(twig, twig[1:]):
            c.line(*a, *b, col)
    for a, b in zip(trunk[: 2 * n // 3], trunk[1:]):
        c.line(*a, *b, core)
    return c


def build() -> int:
    rng = random.Random(42)
    s = Scene(seed=42, bg="#030b0c", shade="#010405", roll="#7dffb0")
    m = Motion(s)
    s.style(
        ".spin{animation:spin linear infinite;transform-origin:62px 40px}@keyframes spin{to{transform:rotate(360deg)}}",
        ".zap{animation:zap linear infinite;opacity:0}@keyframes zap{0%,86%{opacity:0}87%{opacity:1}89%{opacity:.15}91%{opacity:1}94%{opacity:.5}98%,100%{opacity:0}}",
        ".beam{animation:beam 5s ease-in-out infinite alternate}@keyframes beam{from{opacity:.45}to{opacity:.95}}",
        ".sweep{animation:sweep ease-in-out infinite alternate}@keyframes sweep{from{transform:rotate(var(--a,-28deg))}to{transform:rotate(var(--b,24deg))}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
    )
    PX, PY = 70, 50

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#030b0c"), (50, "#06181a"), (100, "#0a2a2a"), (140, "#123c36"), (168, "#1c5244")])
    m.static(sky)

    # A few stars where the storm leaves gaps.
    for _ in range(22):
        c = Canvas()
        c.set(rng.randint(120, W - 1), rng.randint(2, 70), rng.choice(["#c8ffe0", "#e0f0ff", "#9adfc0"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Storm clouds overhead and long ones drifting across the horizon.
    storm = Canvas(wrap=True)
    for i in range(6):
        cloud(storm, int(i * 64 + rng.uniform(0, 30)), rng.randint(8, 20), rng.randint(40, 70), rng, "#16443c", "#0e2e2c", "#081c1e", h=9)
    m.scroll(storm, 300, rng.uniform(0, 300), opacity=0.85)
    low = Canvas(wrap=True)
    for i in range(7):
        streak(low, int(i * 55 + rng.uniform(0, 30)), rng.randint(104, 140), rng.randint(26, 56), "#2a6a54", "#17483e")
    m.scroll(low, 220, rng.uniform(0, 200), right=True, opacity=0.8)

    # The portal: a wide halo that lights the cloud undersides, many turning rings, a bright core.
    m.glow(PX, PY, 96, "#2bd47a", "br", 11, 0, peak=0.36)
    m.glow(PX, PY, 62, "#8a4ae0", "br", 7, 3, peak=0.45)
    m.add(f'<ellipse class="br" style="animation-duration:5s" cx="{PX + 6}" cy="19" rx="78" ry="9" fill="url(#{m.glow_def("#58f0a0", 0.5)})"/>')
    rings = [
        (56, 33, "#14603f", "12 9", 60, False, 2),
        (50, 29.5, "#5a2ea8", "20 8", 47, True, 2),
        (44, 26, "#1f8a5a", "9 5", 38, False, 3),
        (38, 22, "#7a3fd0", "16 6", 30, True, 2),
        (32, 18.5, "#35e08a", "7 4", 24, False, 3),
        (26, 15, "#b07af6", "12 4", 18, True, 2),
        (20, 11.5, "#58f0a0", "5 3", 13, False, 2),
        (14, 8, "#d0b0ff", "7 3", 9, True, 2),
        (9, 5, "#c8ffe0", "3 2", 6, False, 2),
    ]
    for rx, ry, col, dash, dur, rev, sw in rings:
        m.add(
            f'<g transform="rotate(-18 {PX} {PY})"><ellipse cx="{PX}" cy="{PY}" rx="{rx}" ry="{ry}" stroke="{col}" stroke-width="{sw}" stroke-dasharray="{dash}" '
            f'style="animation:dash{int(rev)} {dur}s linear infinite"/></g>'
        )
    s.style("@keyframes dash0{to{stroke-dashoffset:-420}}@keyframes dash1{to{stroke-dashoffset:420}}")
    eye = Canvas()
    eye.ellipse(PX, PY, 6, 3.4, "#8dffc0")
    eye.ellipse(PX, PY, 4, 2, "#f0fff6")
    m.add(f'<g transform="rotate(-18 {PX} {PY})">{eye.svg()}</g>')
    m.glow(PX, PY, 16, "#e6fff0", "tw", 2.2, 0, peak=0.95)
    m.glow(PX, PY, 30, "#58f0a0", "br", 3.4, 1, peak=0.55)

    # Lightning out of the portal, each stroke with its own flash.
    for i, (bx, by, n) in enumerate([(44, 74, 9), (96, 70, 9), (22, 60, 8), (118, 56, 8)]):
        b = bolt(rng, bx, by, n, "#58f0a0", "#f0fff6", lean=(bx - PX) / 30)
        dur = rng.uniform(5, 9)
        delay = rng.uniform(0, 9)
        flash = f'<rect class="zap" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s" width="384" height="172" fill="#3adf8a" opacity="0"/>' if i < 2 else ""
        m.add(f'<g class="zap" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s">{b.svg()}</g>')
        if flash:
            m.add(f'<g opacity=".16">{flash}</g>')

    # Debris and embers pulled up into the portal, shrinking as they go.
    s.style(".suck{animation:suck ease-in infinite}@keyframes suck{0%{transform:translate(0,0);opacity:0}12%{opacity:1}85%{opacity:.9}100%{transform:translate(var(--dx),var(--d));opacity:0}}")
    for i in range(30):
        c = Canvas()
        x, y = rng.randint(0, 170), rng.randint(96, 170)
        col = rng.choice(["#8dffc0", "#b07af6", "#ffd27a", "#58f0a0", "#2a5a54"])
        c.set(x, y, col)
        if i % 3 == 0:
            c.set(x + 1, y, col), c.set(x, y + 1, mix(col, "#030b0c", 0.4))
        m.wrap("suck", c.svg(), rng.uniform(6, 13), rng.uniform(0, 13), f"--d:{PY - y}px;--dx:{PX - x}px")

    # Skyline ridge.
    far = Canvas()
    for x in range(0, W, 9):
        hgt = rng.randint(4, 14)
        far.rect(x, 162 - hgt, 9, hgt + 12, "#0b2624")
        if rng.random() < 0.4:
            far.set(x + rng.randint(1, 7), 164 - hgt + rng.randint(0, 3), "#3a8a6a")
    m.static(far)

    # The domed halls under the portal, Tower E on the right.
    win = lambda r: r.choice(["#ffd27a", "#f6c060", "#1a4a44", "#1a4a44", "#8dffc0"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 14, 134, 86, 32, "#3d6a66", "#25484a", "#8a3a3e", "#5c2630", win, rng, dome=("#1f8a6a", "#5ad8a4"))
    wins += hall(bld, 112, 146, 84, 22, "#35605e", "#204244", "#7c3238", "#52222c", win, rng, dome=("#1c7c62", "#4cc496"))
    panes = tower_e(bld, 292, 76, 172, "#1a7a6a", "#0c3a3c", "#249080", "#6a9a94", "#3a625e", "#9ad0c4", lit=0.4, rng=rng)
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.18:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#123a38")
            m.wrap("off", c.svg(), rng.uniform(22, 44), rng.uniform(0, 44))
    glint(m, panes, 18, 5)

    # The beam from Tower E's roof, and the hero on the pergola.
    bx = 334
    s.defs.append('<linearGradient id="bm" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d8ffe8" stop-opacity=".95"/><stop offset=".5" stop-color="#58f0a0" stop-opacity=".5"/><stop offset="1" stop-color="#58f0a0" stop-opacity="0"/></linearGradient>')
    m.add(f'<g class="beam"><rect x="{bx - 4}" y="0" width="9" height="71" fill="url(#bm)" opacity=".5"/><rect x="{bx - 1}" y="0" width="3" height="71" fill="url(#bm)"/></g>')
    m.glow(bx + 0.5, 70, 10, "#8dffc0", "br", 2.4, 0, peak=0.9)
    for i in range(7):
        c = Canvas()
        c.set(bx + rng.randint(-3, 3), 68, "#e6fff0")
        m.wrap("rise", c.svg(), rng.uniform(2.5, 4.5), rng.uniform(0, 4), f"--d:-{rng.randint(50, 68)}px;--dx:0px")
    hx, hy = 308, 55
    body = Canvas()
    body.sprite(HERO, {"h": "#2c5a52", "b": "#1e4640", "r": "#7ae8b0"}, hx, hy)
    capes = []
    for art, ox in ((CAPE_A, -3), (CAPE_B, -6), (CAPE_C, -7), (CAPE_B, -6)):
        c = Canvas()
        for dy, row in enumerate(art):
            for dx, ch in enumerate(row):
                if ch == "c":
                    c.set(hx + ox + dx, hy + 3 + dy, "#e23a48" if dy < 2 else "#c8283a" if (dx + dy) % 5 else "#8a1a2a")
        capes.append(c.svg())
    m.frames(capes, 0.8, 0)
    m.static(body)

    # Another hero crossing the sky on a long trail of light.
    fl = Canvas()
    fl.sprite(FLYER, {"b": "#2a5a54", "h": "#e0a982", "c": "#e23a48"}, 0, -2)
    tg = m.glow_def("#ffd27a", 0.7)
    trail = "".join(f'<path stroke="#ffd27a" stroke-width="{w}" opacity="{op}" d="M{-8 - i * 9} 0h9"/>' for i, (op, w) in enumerate(((0.9, 2), (0.7, 2), (0.5, 1), (0.36, 1), (0.24, 1), (0.14, 1), (0.07, 1))))
    trail += f'<ellipse cx="-14" cy="0" rx="22" ry="4" fill="url(#{tg})"/><path stroke="#fff6d8" d="M-10 0h8"/>'
    m.keyframed(f'<g transform="translate(-30 96) scale(2)">{trail}{fl.svg(clip=False)}</g>', "0%{transform:translate(0,0)}22%{transform:translate(250px,-50px)}32%,100%{transform:translate(520px,-84px)}", 44, 9)

    # Trees.
    trees = Canvas()
    crowns = []
    for cx in list(range(204, 290, 20)) + [104, 372]:
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 166 + rng.uniform(-2, 2), rng.uniform(7, 10), rng, "#0a2624", "#123a32", "#1f5a46"))
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#3a8a6a", share=0.06)
    for px, base, h, lean in [(6, 172, 40, 0.4), (200, 172, 36, -0.3), (280, 172, 42, 0.25)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#3a4a48", "#243434", "#0e2c28", "#236050", sway=-0.1)
        palm(b, px, base, h, lean, "#3a4a48", "#243434", "#0e2c28", "#236050", sway=0.1)
        m.xfade(a, b, rng.uniform(2.2, 3.4), rng.uniform(0, 3))

    # Plaza, the red carpet, the road.
    ground = Canvas()
    ground.rect(0, 172, W, 12, "#1c3c3a")
    ground.hline(0, 172, W, "#3a6a62")
    ground.grad(0, 184, W, H, [(184, "#0e2426"), (216, "#071416")], step=6)
    for x in range(0, W, 24):
        ground.hline(x, 201, 12, "#2a5a54")
    ground.rect(110, 174, 172, 9, "#a81e30")
    ground.hline(110, 174, 172, "#d83a48")
    ground.hline(110, 182, 172, "#6a1422")
    posts = list(range(112, 284, 21))
    for px in posts:
        ground.vline(px, 168, 6, "#d8b45a")
        ground.set(px, 167, "#fff0b0")
    for a, b in zip(posts, posts[1:]):
        for k in range(1, b - a):
            ground.set(a + k, 169 + round(2 * math.sin(math.pi * k / (b - a))), "#7a1a2a")
    m.static(ground)

    # Searchlights sweeping from the plaza.
    s.defs.append('<linearGradient id="sl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#eafff2" stop-opacity=".32"/><stop offset="1" stop-color="#eafff2" stop-opacity="0"/></linearGradient>')
    for lx, a, b, dur in [(104, -62, -30, 9), (288, 22, 52, 11), (150, -74, -48, 13), (244, 44, 70, 10)]:
        lamp = Canvas()
        lamp.rect(-2, -3, 5, 3, "#2a4a48")
        lamp.hline(-1, -4, 3, "#eafff2")
        m.add(
            f'<g transform="translate({lx} 172)">{lamp.svg(clip=False)}<g class="sweep" style="--a:{a}deg;--b:{b}deg;animation-duration:{dur}s;animation-delay:-{rng.uniform(0, 9):.1f}s">'
            f'<path fill="url(#sl)" d="M-1.5 -4L-9 -120h18L1.5 -4z"/></g></g>'
        )

    cast = Cast(m, "d")
    # The premiere crowd behind the rope, phones up; a few cheering.
    def fan(**kw) -> Look:
        base = dict(skin=rng.choice(SKIN), hair=rng.choice(HAIR), shirt=rng.choice(["#e8f4ee", "#2a8a6a", "#c8283a", "#3a4a6a"]), pants=rng.choice(["#16222a", "#22303a"]))
        base.update(kw)
        return Look(**base)

    looks = [fan(prop="phone"), fan(hair_style="long", prop="phone", shirt="#e8f4ee"), fan(hair_style="bob"), fan(hair_style="pony", shirt="#ffd27a")]
    lift = [Pose(arms=(118 if i != 3 else 124, -4), elbows=(-20, 10), blink=i == 4) for i in range(6)]
    spots = [124, 137, 150, 166, 226, 240, 254, 268]
    for i, x in enumerate(spots):
        look = looks[i % 4]
        feet = 173 + (i % 2)
        if look.prop:
            cast.stay(look, 13, x, feet, lift, rng.uniform(4, 6), rng.uniform(0, 6), facing=1 if x < 196 else -1)
            m.glow(x + (4 if x < 196 else -4), feet - 16, 3, "#d8ffe8", "tw", rng.uniform(1.5, 3), rng.uniform(0, 3), peak=0.8)
        else:
            cast.stay(look, 13, x, feet, cheer(), rng.uniform(0.9, 1.3), rng.uniform(0, 1), facing=0)
    # Camera flashes in the crowd.
    for _ in range(6):
        c = Canvas()
        x, y = rng.choice(spots) + rng.randint(-3, 3), rng.randint(158, 166)
        c.rect(x, y, 1, 1, "#ffffff")
        m.add(f'<g class="zap" style="animation-duration:{rng.uniform(3, 7):.1f}s;animation-delay:-{rng.uniform(0, 7):.1f}s">{c.svg()}<circle cx="{x}" cy="{y}" r="4" fill="url(#{m.glow_def("#ffffff", 0.8)})"/></g>')

    # Someone walking the carpet in a cape, and late arrivals on the pavement.
    star = Look(skin=SKIN[3], hair="#14121e", shirt="#1a2a2a", sleeves="long", pants="#101a1c", shoes="#c8283a", bag="#c8283a")
    cast.walker(star, 16, 181, True, 0.35, period=1.3, gap=140)
    cast.walker(fan(bag="#2a8a6a"), 15, 190, False, 0.7, gap=80)

    head = m.glow_def("#fff2b8", 0.7)
    tail = m.glow_def("#ff3b30", 0.6)
    lights = f'<circle cx="11" cy="-14" r="5" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3" fill="url(#{tail})"/>'
    for i, (col, feet, right, dur) in enumerate([("#c8283a", 199, False, 21), ("#e8f4ee", 211, True, 17), ("#1a2a2a", 211, True, 24)]):
        bk, fr = scooter(col)
        rid = Look(skin=rng.choice(SKIN), helmet=rng.choice(["#e8f4ee", "#c8283a", "#2a8a6a"]), shirt=rng.choice(["#3a4a6a", "#e8f4ee"]), sleeves="long", pants="#16222a")
        people = [f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rid, 15, ride())}"/></g>']
        cast.vehicle(cast.raw(f"sb{col}", bk), people, cast.raw(f"sf{col}", fr), feet, right, dur, i / 3 + 0.1, gap=120, glow=lights)

    # Embers drifting down over everything.
    for _ in range(10):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(96, 150), rng.choice(["#58f0a0", "#ffd27a", "#b07af6"]))
        m.wrap("mote", c.svg(), rng.uniform(8, 14), rng.uniform(0, 14), f"--d:{rng.randint(-40, -10)}px;--dx:{rng.randint(-30, 30)}px")

    return write(s, "doomsday", "UIT under a doomsday portal on premiere night")


if __name__ == "__main__":
    print(build() // 1024, "KB")
