import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E702,F403

import math
import random

# Three home-made creatures, two frames each: a one-eyed jelly trailing tentacles, a
# horned beetle, and a little saucer-crab with antennae and claws.
ALIENS = {
    "c": (
        ["..xxxxx..", ".xxxxxxx.", "xxxoooxxx", "xxxopoxxx", "xxxoooxxx", ".xxxxxxx.", "x.x.x.x.x", "x.x.x.x.x", ".x..x..x."],
        ["..xxxxx..", ".xxxxxxx.", "xxxoooxxx", "xxxopoxxx", "xxxoooxxx", ".xxxxxxx.", ".x.x.x.x.", "x.x.x.x.x", "x...x...x"],
    ),
    "b": (
        ["x.......x", "xx.....xx", ".xx...xx.", "..xxxxx..", ".xoxxxox.", "xxxxpxxxx", "xxxxpxxxx", ".xxxpxxx.", "x.x...x.x"],
        ["xx.....xx", ".x.....x.", ".xx...xx.", "..xxxxx..", ".xoxxxox.", "xxxxpxxxx", "xxxxpxxxx", ".xxxpxxx.", ".x.x.x.x."],
    ),
    "a": (
        ["o...x...o", ".x.xxx.x.", "..xwxwx..", ".xxxxxxx.", "xxoxoxoxx", "pxxxxxxxp", ".p.x.x.p.", "pp.....pp", "........."],
        [".o..x..o.", ".x.xxx.x.", "..xwxwx..", ".xxxxxxx.", "xxoxoxoxx", "pxxxxxxxp", "p..x.x..p", ".pp...pp.", "........."],
    ),
}
COLS = {"c": ("#4fe0ff", "#f4fbff", "#0a1a30"), "b": ("#ff4fc8", "#ffe08a", "#a0206a"), "a": ("#5cff8a", "#ffc23a", "#1f9a5a")}
SAUCER = ["...xxxxxx...", ".xxxxxxxxxx.", "xxoxxoxxoxxo", ".xxxxxxxxxx.", "..x..xx..x.."]
BOOM = (["..x..", ".xox.", "xooox", ".xox.", "..x.."], ["x.x.x", ".....", "x.o.x", ".....", "x.x.x"], ["x...x", ".....", ".....", ".....", "x...x"])


def build() -> int:
    rng = random.Random(1978)
    s = Scene(seed=1978, bg="#04061a", shade="#010210", roll="#5cff8a", scan_opacity=0.28)
    m = Motion(s)
    s.style(
        ".mx{animation:mx 7s steps(7) infinite alternate}@keyframes mx{from{transform:translateX(-7px)}to{transform:translateX(7px)}}",
        ".my{animation:my 48s steps(4) infinite}@keyframes my{from{transform:translateY(0)}to{transform:translateY(8px)}}",
        ".zap{animation:zap linear infinite;opacity:0}@keyframes zap{0%,90%{opacity:0}91%,96%{opacity:1}97%,100%{opacity:0}}",
        ".bolt{animation:bolt linear infinite}@keyframes bolt{0%{transform:translateY(0);opacity:1}80%{opacity:1}100%{transform:translateY(var(--d,-60px));opacity:0}}",
        ".bomb{animation:bomb linear infinite}@keyframes bomb{0%{transform:translateY(0);opacity:0}6%{opacity:1}92%{opacity:1}100%{transform:translateY(var(--d,60px));opacity:0}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#04061a"), (70, "#070a2a"), (120, "#0d1140"), (150, "#1a1658"), (170, "#2c1c6a")])
    m.static(sky)

    # Starfield, two decks sliding at different speeds.
    for dur, n, cols in [(240, 60, ["#3a4a8a", "#5a5ab0"]), (120, 34, ["#d6e0ff", "#ffffff", "#9af0ff"])]:
        st = Canvas(wrap=True)
        for _ in range(n):
            st.set(rng.randint(0, W - 1), rng.randint(2, 150), rng.choice(cols))
        m.scroll(st, dur, rng.uniform(0, dur))
    for _ in range(10):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 110), "#ffffff")
        m.wrap("tw", c.svg(), rng.uniform(2, 5), rng.uniform(0, 5))

    # The formation: sprites kept in defs, marching sideways and stepping down.
    for k, (fa, fb) in ALIENS.items():
        body, eye, dark = COLS[k]
        for tag, art in (("0", fa), ("1", fb)):
            c = Canvas()
            c.sprite(art, {"x": body, "o": eye, "p": dark, "w": "#f4fbff"}, 0, 0)
            s.defs.append(f'<g id="al{k}{tag}">{c.svg(clip=False)}</g>')
    spots = []
    for row, kind in enumerate("cbbaa"):
        y = 5 + row * 12
        for col in range(7):
            for x0 in (10, 288):
                spots.append((x0 + col * 13, y, kind))
    spots += [(142, 5, "c"), (188, 5, "c"), (234, 5, "c")]
    gone = set(rng.sample(range(len(spots) - 3), 14))
    fa = "".join(f'<use href="#al{k}0" x="{x}" y="{y}"/>' for i, (x, y, k) in enumerate(spots) if i not in gone)
    fb = "".join(f'<use href="#al{k}1" x="{x}" y="{y}"/>' for i, (x, y, k) in enumerate(spots) if i not in gone)

    # Explosions in the gaps, marching with the formation.
    booms = []
    for art in BOOM:
        c = Canvas()
        c.sprite(art, {"x": "#ffc23a", "o": "#ffffff"}, 0, 0)
        s.defs.append(f'<g id="bm{len(booms)}">{c.svg(clip=False)}</g>')
        booms.append(f"bm{len(booms)}")
    bangs = ""
    for i in sorted(gone)[::2]:
        x, y, _ = spots[i]
        per = rng.uniform(4, 8)
        d0 = rng.uniform(0, per)
        for k, b_ in enumerate(booms):
            bangs += f'<use href="#{b_}" x="{x + 2}" y="{y + 2}" style="opacity:0;animation:bmc{k} {per:.1f}s steps(1,end) infinite;animation-delay:-{d0:.1f}s"/>'
    s.style("".join(f"@keyframes bmc{k}{{0%,{k * 3}%{{opacity:0}}{k * 3 + 0.1}%,{k * 3 + 3}%{{opacity:1}}{k * 3 + 3.1}%,100%{{opacity:0}}}}" for k in range(3)))
    m.add(f'<g class="my"><g class="mx"><g class="la" style="animation-duration:1s">{fa}</g><g class="lb" style="animation-duration:1s;animation-delay:-.5s">{fb}</g>{bangs}</g></g>')

    # A saucer crossing the top now and then.
    sc = Canvas()
    sc.sprite(SAUCER, {"x": "#ff4a5a", "o": "#ffe08a"}, -16, 3)
    gid = m.glow_def("#ff4a5a", 0.5)
    m.keyframed(f'<circle cx="-10" cy="6" r="9" fill="url(#{gid})"/>' + sc.svg(clip=False), "0%{transform:translateX(0)}30%,100%{transform:translateX(420px)}", 44, 8)

    # Bombs dropping on the two flanks.
    for _ in range(9):
        c = Canvas()
        x = rng.choice([rng.randint(14, 108), rng.randint(284, 372)])
        y = rng.randint(74, 88)
        for k in range(4):
            c.set(x + (k % 2), y + k, "#ff4fc8")
        m.wrap("bomb", c.svg(), rng.uniform(4, 7), rng.uniform(0, 7), f"--d:{rng.randint(40, 58)}px")

    # Far skyline in phosphor outline.
    far = Canvas()
    x = 0
    while x < W:
        w, hgt = rng.randint(8, 18), rng.randint(5, 16)
        far.rect(x, 164 - hgt, w, hgt + 10, "#0c1038")
        far.hline(x, 164 - hgt, w, "#2a2f8a")
        x += w
    m.static(far)

    # The halls under their shields, Tower E as the cannon.
    win = lambda r: r.choice(["#ffc23a", "#5cff8a", "#12164a", "#12164a", "#4fe0ff"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 18, 136, 84, 30, "#2a2f7a", "#1a1e58", "#b0388a", "#7a2468", win, rng, dome=("#1fa0b8", "#7af0ff"))
    wins += hall(bld, 118, 146, 82, 22, "#262a70", "#181c52", "#a03080", "#6c2060", win, rng, dome=("#1c90a8", "#6ae0f0"))
    panes = tower_e(bld, 292, 92, 172, "#1a4a9a", "#0c1c54", "#2a6ac0", "#5a60b8", "#30348a", "#8a90e8", lit=0.4, rng=rng)
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#12164a")
            m.wrap("off", c.svg(), rng.uniform(18, 40), rng.uniform(0, 40))
    glint(m, panes, 20, 6)

    # Shield bunkers: thick arcs, with bites that come and go.
    for cx, cy, rx, ry in [(60, 128, 44, 22), (159, 140, 40, 18)]:
        arc = Canvas()
        pts = []
        for a in range(0, 181):
            t = math.radians(a)
            for d in range(3):
                p = (round(cx + (rx - d) * math.cos(t)), round(cy - (ry - d) * math.sin(t)))
                arc.set(*p, "#5cff8a" if d == 0 else "#2fbf6a")
                pts.append(p)
        m.wrap("br", arc.svg(), rng.uniform(4, 6), rng.uniform(0, 5))
        for _ in range(9):
            bx, by = rng.choice(pts)
            bite = Canvas()
            for dx in range(-2, 3):
                for dy in range(-2, 2):
                    if (bx + dx, by + dy) in arc.px and abs(dx) + abs(dy) < 4:
                        bite.set(bx + dx, by + dy, "#0d1140")
            m.wrap("off", bite.svg(), rng.uniform(14, 30), rng.uniform(0, 30))

    # The cannon on Tower E's roof and its bolts; a muzzle flash.
    tx = 332
    gun = Canvas()
    gun.rect(tx - 5, 83, 11, 4, "#4fe0ff")
    gun.rect(tx - 2, 80, 5, 3, "#4fe0ff")
    gun.rect(tx, 76, 1, 4, "#c8f8ff")
    gun.hline(tx - 5, 86, 11, "#1fa0b8")
    m.static(gun)
    m.glow(tx + 0.5, 76, 6, "#4fe0ff", "tw", 0.7, 0, peak=0.9)
    for i in range(5):
        c = Canvas()
        c.rect(tx, 70, 1, 5, "#c8f8ff")
        m.wrap("bolt", c.svg(), 2.1, i * 0.42, "--d:-70px")
    # Bolts from the halls' domes too, slower.
    for hx, hy in [(60, 116), (159, 132)]:
        for i in range(2):
            c = Canvas()
            c.rect(hx, hy, 1, 4, "#5cff8a")
            m.wrap("bolt", c.svg(), 3.4, i * 1.7 + rng.uniform(0, 1), f"--d:-{hy - 74}px")

    # Trees, in arcade greens.
    trees = Canvas()
    crowns = []
    for cx in list(range(206, 290, 20)) + [106, 374, 8]:
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 166 + rng.uniform(-2, 2), rng.uniform(7, 10), rng, "#0c2a4a", "#12506a", "#1f8a7a"))
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#5cff8a", share=0.05)

    # Plaza and road with a phosphor baseline.
    ground = Canvas()
    ground.rect(0, 172, W, 12, "#161a5a")
    ground.hline(0, 172, W, "#5cff8a")
    ground.hline(0, 173, W, "#1f7a5a")
    ground.grad(0, 184, W, H, [(184, "#0c0e3a"), (216, "#06071e")], step=6)
    for x in range(0, W, 24):
        ground.hline(x, 200, 12, "#3a3f9a")
    # Spare cannons parked by the kerb, like lives left.
    for k in range(3):
        lx = 10 + k * 14
        ground.rect(lx, 179, 9, 3, "#4fe0ff")
        ground.rect(lx + 3, 177, 3, 2, "#4fe0ff")
        ground.set(lx + 4, 176, "#c8f8ff")
    lamps = [116, 204, 284]
    for lx in lamps:
        ground.vline(lx, 154, 18, "#1a1e58")
        ground.rect(lx - 1, 152, 3, 2, "#ffc23a")
    m.static(ground)
    for lx in lamps:
        m.glow(lx + 0.5, 153, 8, "#ffc23a", "br", rng.uniform(4, 7), rng.uniform(0, 7), peak=0.55)
        ref = Canvas()
        for y in range(186, 214, 2):
            ref.hline(lx + rng.randint(-1, 1), y, rng.randint(1, 3), "#8a6a3a")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))

    cast = Cast(m, "i")

    def student(**kw) -> Look:
        base = dict(skin=rng.choice(SKIN), hair=rng.choice(HAIR), shirt=rng.choice(["#eef2fa", "#4fe0ff", "#ff4fc8", "#ffc23a"]), pants=rng.choice(["#1a1e4a", "#22265a"]))
        base.update(kw)
        return Look(**base)

    point = [Pose(arms=(128 if i % 2 else 122, -4), elbows=(-6, 10), lean=-2, blink=i == 3) for i in range(4)]
    crowd = [
        (student(bag="#ff4fc8"), 130, cheer(), 0, 1.0),
        (student(hair_style="long", skirt="#2a2f7a"), 142, wave(), 0, 1.4),
        (student(hair_style="bob"), 226, point, 1, 2.6),
        (student(hair_style="pony", bag="#4fe0ff"), 240, cheer(), 0, 1.2),
        (student(), 254, wave(), 0, 1.6),
        (student(hair_style="short", shirt="#eef2fa"), 268, point, 1, 3.1),
    ]
    for look, x, poses, facing, per in crowd:
        cast.stay(look, 14, x, 181 + rng.randint(0, 2), poses, per, rng.uniform(0, per), facing=facing)
    # One running for cover, one strolling with a phone out to film it.
    cast.walker(student(bag="#ffc23a", shirt="#eef2fa"), 15, 194, True, 0.2, period=0.5, stride=1.0, gap=160)
    cast.walker(student(prop="phone", hair_style="long"), 15, 192, False, 0.6, gap=70, arms=(60, -4), elbows=(60, 10))

    head = m.glow_def("#fff2b8", 0.7)
    tail = m.glow_def("#ff3b30", 0.6)
    lights = f'<circle cx="11" cy="-14" r="5" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3" fill="url(#{tail})"/>'
    for i, (col, right, dur) in enumerate([("#ff4fc8", True, 15), ("#4fe0ff", False, 19)]):
        bk, fr = scooter(col)
        rid = Look(skin=rng.choice(SKIN), helmet=["#ffc23a", "#eef2fa"][i], shirt="#eef2fa", sleeves="long", pants="#1a1e4a")
        people = [f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rid, 15, ride())}"/></g>']
        cast.vehicle(cast.raw(f"sb{col}", bk), people, cast.raw(f"sf{col}", fr), 211 if right else 202, right, dur, 0.3 + i * 0.4, gap=140, glow=lights)

    # Sparks drifting down from the hits.
    for _ in range(10):
        c = Canvas()
        c.set(rng.choice([rng.randint(10, 112), rng.randint(280, 376)]), rng.randint(30, 90), rng.choice(["#ffc23a", "#ff4fc8", "#5cff8a"]))
        m.wrap("fall", c.svg(), rng.uniform(6, 11), rng.uniform(0, 11), f"--d:{rng.randint(40, 70)}px;--dx:{rng.randint(-8, 8)}px")

    return write(s, "invaders", "pixel invaders over UIT, Tower E firing back")


if __name__ == "__main__":
    print(build() // 1024, "KB")
