import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import random

ROT = ["#a9cc9c", "#b4d0a8", "#9cc0a0", "#bccb9a"]


def shamble(cast: Cast, look: Look, h: int, feet: int, right: bool, phase: float, period: float, stride: float = 0.34, drag: bool = False, gap: float = 0) -> None:
    """A slow walker with both arms held out; `drag` keeps the far leg trailing stiff."""
    n = 8
    poses = []
    for i in range(n):
        p = walk(i / n)
        p.arms, p.elbows, p.lean = (74 + (5 if i % 4 < 2 else 0), 56), (10, 24), 5
        if drag:
            p.legs, p.knees = (p.legs[0] * 0.7, -20), (p.knees[0], 3)
        poses.append(p)
    ids = [cast.sid(look, h, p, 1) for p in poses]
    v = stride * h / period
    margin = h // 2 + 6
    dist = W + 2 * margin + gap
    dur = round(dist / v, 1)
    x0 = -margin if right else W + margin
    wd = dist if right else -dist
    flip = "" if right else ' transform="scale(-1 1)"'
    delay = phase * dur
    cast.m.add(
        f'<g transform="translate({x0} {feet})"><g class="wk" style="--wd:{wd}px;animation-duration:{dur}s;animation-delay:-{round(delay, 2)}s;animation-timing-function:steps({int(dist)})">'
        f"<g{flip}>{cast.steps(ids, period, delay)}</g></g></g>"
    )


def chopper(body: str, dark: str) -> tuple[Canvas, Canvas, Canvas]:
    c = Canvas()
    c.rect(0, 2, 9, 4, body)
    c.rect(2, 1, 5, 1, body)
    c.hline(9, 3, 8, dark)
    c.vline(16, 1, 3, dark)
    c.rect(1, 3, 3, 2, "#b8d8c8")
    c.hline(1, 7, 7, dark)
    c.vline(4, 0, 1, dark)
    a, b = Canvas(), Canvas()
    a.hline(-4, 0, 17, "#aebcb4")
    b.hline(2, 0, 5, "#aebcb4")
    return c, a, b


def crow(c: Canvas, x: int, y: int, col: str = "#0a1012") -> None:
    c.rect(x, y, 3, 2, col)
    c.set(x + 3, y, col)
    c.set(x - 1, y + 1, col)
    c.set(x + 4, y, "#8a7a4a")


def build() -> int:
    rng = random.Random(77)
    s = Scene(seed=77, bg="#060d0d", shade="#020505", roll="#a8e0b0")
    m = Motion(s)
    s.style(
        ".spin{transform-origin:327px 66px;animation:spin 3.4s linear infinite}@keyframes spin{0%{transform:scaleX(1);opacity:.34}25%{transform:scaleX(.02);opacity:.1}50%{transform:scaleX(-1);opacity:.34}75%{transform:scaleX(-.02);opacity:.15}100%{transform:scaleX(1);opacity:.34}}",
        ".sir{animation:sir 1.8s steps(1) infinite}@keyframes sir{50%{opacity:0}}",
        ".flick{animation:flick 7s steps(1) infinite}@keyframes flick{0%{opacity:1}41%{opacity:.15}43%{opacity:1}47%{opacity:.1}50%{opacity:.9}52%{opacity:.2}56%{opacity:1}83%{opacity:.3}85%{opacity:1}}",
        ".cone{transform-box:fill-box;transform-origin:100% 50%;animation:cone 7s ease-in-out infinite alternate}@keyframes cone{from{transform:rotate(-13deg)}to{transform:rotate(11deg)}}",
        ".swing{transform-origin:62px 141px;animation:swing 3.2s ease-in-out infinite alternate}@keyframes swing{from{transform:rotate(-16deg)}to{transform:rotate(16deg)}}",
        ".heli{animation:heli ease-in-out infinite alternate}@keyframes heli{from{transform:translate(0,0)}to{transform:translate(var(--hx,-60px),var(--hy,8px))}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
        ".tox{animation:tox 5s ease-in-out infinite alternate}@keyframes tox{from{opacity:.55}to{opacity:1}}",
        ".fly{animation:fly 46s linear infinite}@keyframes fly{0%,70%{transform:translate(0,0);opacity:0}71%{opacity:1}86%{opacity:1}88%,100%{transform:translate(-170px,-110px);opacity:0}}",
        ".perch{animation:perch 46s steps(1) infinite}@keyframes perch{0%{opacity:1}71%{opacity:0}96%{opacity:1}}",
        ".sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 4s ease-in-out infinite alternate}@keyframes sway{from{transform:rotate(-2deg)}to{transform:rotate(3deg)}}",
    )
    s.defs.append('<linearGradient id="fog" x2="0" y2="1"><stop offset="0" stop-color="#9fb8a6" stop-opacity="0"/><stop offset=".55" stop-color="#9fb8a6" stop-opacity=".34"/><stop offset="1" stop-color="#9fb8a6" stop-opacity=".05"/></linearGradient>')

    # Sickly sky, a hazy moon on the left.
    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#060d0d"), (40, "#0c1a18"), (90, "#182c26"), (130, "#2a4236"), (160, "#465c48"), (172, "#5a6e54")])
    m.static(sky)
    for _ in range(12):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 50), rng.choice(["#9ab8a8", "#c4d8c8"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))
    m.glow(64, 36, 46, "#c8dca0", "br", 9, 0, peak=0.38)
    moon = Canvas()
    moon.ellipse(64, 36, 11, 11, "#cfdcae")
    moon.ellipse(60, 33, 3, 2, "#b4c498")
    moon.ellipse(68, 40, 2, 2, "#b4c498")
    moon.set(63, 42, "#b4c498")
    m.static(moon)
    for deck, (ys, cols, dur, op) in enumerate([((22, 50), ("#22362e", "#1a2a24", "#12201c"), 260, 0.85), ((8, 30), ("#162420", "#101c18", "#0a1412"), 380, 0.9)]):
        cl = Canvas(wrap=True)
        for i in range(6):
            cloud(cl, int(i * 64 + rng.uniform(0, 30)), rng.randint(*ys), rng.randint(40, 74), rng, *cols, h=8)
        m.scroll(cl, dur, rng.uniform(0, dur), opacity=op, right=bool(deck))

    # A dead city behind: dark blocks, a few fires' worth of windows.
    city = Canvas()
    x = 0
    while x < W:
        w, h = rng.randint(10, 22), rng.randint(12, 34)
        city.rect(x, 166 - h, w, h + 6, "#1c2e28")
        for _ in range(rng.randint(0, 2)):
            city.set(x + rng.randint(1, w - 2), 166 - h + rng.randint(2, h - 2), rng.choice(["#6a7a4a", "#8a5a3a"]))
        x += w + rng.randint(0, 5)
    m.static(city)
    smoke = m.glow_def("#2a3a30", 0.7)
    for sx in (148, 242):
        for k in range(4):
            m.wrap("rise", f'<circle cx="{sx}" cy="138" r="{5 + k}" fill="url(#{smoke})"/>', 14, k * 3.5, f"--d:-{60 + k * 6}px;--dx:{18 + k * 3}px")

    # Helicopter working a searchlight at the right edge of the sky.
    hb, ra, rb = chopper("#2a3c38", "#0c1414")
    hsvg = hb.svg() + f'<g class="la" style="animation-duration:.16s">{ra.svg()}</g><g class="lb" style="animation-duration:.16s;animation-delay:-.08s">{rb.svg()}</g>'
    inner = f'<g transform="translate(262 26)">{hsvg}<rect class="sir" style="animation-duration:1s" x="16" y="1" width="1" height="1" fill="#ff4a3a"/><path class="cone" style="transform-origin:0 0;animation-duration:5s" fill="#d8f0c8" opacity=".13" d="M1 6l-22 60h20z"/></g>'
    m.add(f'<g {m.st("heli", 19, 4, "--hx:86px;--hy:10px")}><g {m.st("bob", 1.4, 0)}>{inner}</g></g>')

    # The campus: halls dark and boarded, Tower E the lab.
    ft = Canvas()
    for x in range(0, W, 7):
        ft.ellipse(x + rng.uniform(-2, 2), 160 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#12221e")
    ft.rect(0, 160, W, 12, "#12221e")
    m.static(ft)

    dark_win = lambda r: r.choice(["#14201f", "#14201f", "#1c2c2a", "#101a1a"])  # noqa: E731
    bld = Canvas()
    wins1 = hall(bld, 18, 136, 86, 30, "#5d6f66", "#3f4f48", "#6a4038", "#4a2c28", dark_win, rng, dome=("#2c5e58", "#4f8c80"))
    wins2 = hall(bld, 120, 144, 92, 24, "#55675f", "#3a4a44", "#623a34", "#442826", dark_win, rng, dome=("#28564f", "#467e74"))
    # Boards nailed over some windows.
    for wx, wy, ww, wh in wins1 + wins2:
        k = rng.random()
        if k < 0.4:
            bld.hline(wx - 1, wy + 1, ww + 2, "#7a5c3c")
            if k < 0.2:
                bld.line(wx - 1, wy, wx + ww, wy + wh - 1, "#6a4e34")
    # Grime streaks and a couple of dark red smears.
    for _ in range(14):
        gx = rng.choice([rng.randint(20, 100), rng.randint(122, 208)])
        bld.vline(gx, rng.randint(150, 158), rng.randint(3, 8), "#465850")
    for sx, sy in [(92, 160), (136, 162)]:
        bld.rect(sx, sy, 3, 2, "#5a1e1e")
        bld.vline(sx + 1, sy + 2, 4, "#5a1e1e")
    # The safe room: one warm window in the second hall.
    safe = wins2[len(wins2) // 2 + 3]
    bld.rect(safe[0], safe[1], safe[2], safe[3], "#ffc870")
    bld.set(safe[0] + 1, safe[1] + 2, "#7a5a3a")
    bld.rect(163, 156, 7, 12, "#ffb860")
    bld.rect(164, 157, 5, 11, "#ffe0a0")
    bld.hline(161, 155, 11, "#2c3a36")
    # Door of the first hall, chained.
    bld.rect(57, 153, 10, 13, "#1a2422")
    bld.vline(62, 153, 13, "#2c3a36")
    bld.hline(58, 159, 8, "#8a8a7a")
    panes = tower_e(bld, 292, 76, 172, "#1c3c40", "#0e2226", "#28484a", "#7c8e84", "#4f6058", "#9aaa9c", lit=0.05, rng=rng)
    # One floor of the lab glows toxic green; a few panes are smashed.
    lab = [p for p in panes if p[1] == panes[0][1] + 6 * 5]
    for wx, wy, ww, wh in lab:
        bld.rect(wx, wy, ww, wh - 1, "#7dff8a" if (wx // 6) % 3 else "#b8ffc0")
    for wx, wy, ww, wh in rng.sample([p for p in panes if p not in lab], 5):
        bld.rect(wx, wy, ww, wh - 1, "#050a0a")
        bld.line(wx, wy + wh - 2, wx + 2, wy + 1, "#3a6a64")
        bld.set(wx + 3, wy + 2, "#3a6a64")
    m.static(bld)
    m.glow(safe[0] + 2, safe[1] + 1, 12, "#ffb050", "br", 4, 0, peak=0.7)
    m.glow(166, 162, 16, "#ffb050", "br", 5, 1, peak=0.6)
    m.add(f'<g class="tox"><rect x="306" y="{lab[0][1] - 4}" width="48" height="13" fill="url(#{m.glow_def("#58ff7a", 0.5)})"/></g>')
    m.glow(330, lab[0][1] + 2, 30, "#58ff7a", "br", 5, 1, peak=0.4)
    for wx, wy, ww, wh in panes:
        if (wx, wy, ww, wh) not in lab and rng.random() < 0.06:
            c = Canvas()
            c.rect(wx, wy, ww, wh - 1, rng.choice(["#d8e8b0", "#ffd98a"]))
            m.add(f'<g class="flick" style="animation-duration:{rng.uniform(4, 9):.1f}s;animation-delay:-{rng.uniform(0, 9):.1f}s">{c.svg()}</g>')
    # Green vapour leaking from the lab floor.
    for _ in range(9):
        c = Canvas()
        c.set(rng.randint(308, 352), lab[0][1] + rng.randint(-1, 4), rng.choice(["#7dff8a", "#b8ffc0"]))
        m.wrap("rise", c.svg(), rng.uniform(5, 9), rng.uniform(0, 9), f"--d:-{rng.randint(20, 44)}px;--dx:{rng.randint(-10, 10)}px")
    # Rotating emergency beacon.
    m.add('<g class="spin"><path fill="#ff3a2a" d="M327 66l-64 -9v18z"/><path fill="#ff3a2a" opacity=".55" d="M327 66l40 -6v12z"/></g>')
    m.glow(327, 66, 10, "#ff3a2a", "br", 1.7, 0, peak=0.95)
    bc = Canvas()
    bc.rect(325, 64, 4, 3, "#ff6a5a")
    bc.rect(326, 67, 2, 2, "#4f6058")
    m.static(bc)

    # The swinging porch lamp.
    lampc = Canvas()
    lampc.vline(62, 141, 6, "#1a2422")
    lampc.rect(61, 147, 3, 2, "#ffe6a0")
    m.add(f'<g class="swing"><circle class="flick" cx="62.5" cy="148" r="9" fill="url(#{m.glow_def("#ffd27a", 0.6)})"/>{lampc.svg()}</g>')

    # Dead trees and tired palms.
    trees = Canvas()
    crowns = []
    for cx in (112, 218, 284, 376):
        crowns.append(canopy(trees, cx + rng.uniform(-2, 2), 165, rng.uniform(7, 9), rng, "#0e1e1a", "#172c26", "#244036", blobs=5))
    for tx, base in [(10, 172), (222, 172)]:
        trees.vline(tx, base - 30, 30, "#1a1614")
        trees.vline(tx + 1, base - 24, 24, "#241e1a")
        for dx, dy, ln in [(-1, -1, 12), (1, -1, 14), (-1, -0.4, 9), (1, -0.5, 8)]:
            y0 = base - rng.randint(14, 26)
            trees.line(tx, y0, tx + dx * ln, y0 + dy * ln, "#1a1614")
            trees.line(tx + dx * ln * 0.6, y0 + dy * ln * 0.6, tx + dx * ln * 0.9, y0 + dy * ln * 0.6 - 5, "#1a1614")
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#3a5a48", dur=(3, 6), share=0.05)
    for px, base, h, lean in [(112, 172, 34, -0.3), (276, 172, 42, -0.2)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#3c4a44", "#262f2c", "#12241e", "#2a4a3a", sway=-0.05)
        palm(b, px, base, h, lean, "#3c4a44", "#262f2c", "#12241e", "#2a4a3a", sway=0.06)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))

    # Far fog bank over the lawn.
    fogA = Canvas(wrap=True)
    for i in range(10):
        streak(fogA, int(i * 39 + rng.uniform(0, 20)), rng.randint(150, 168), rng.randint(34, 66), "#8aa494", "#6c8678")
    m.scroll(fogA, 170, rng.uniform(0, 100), right=True, opacity=0.4)

    # Plaza, road.
    g = Canvas()
    g.rect(0, 172, W, 9, "#44564e")
    g.hline(0, 172, W, "#62766a")
    for x in range(0, W, 16):
        g.vline(x + 5, 173, 8, "#3a4a44")
    g.grad(0, 181, W, H, [(181, "#28383a"), (216, "#18262a")], step=6)
    g.hline(0, 181, W, "#1a2628")
    for x in range(0, W, 24):
        g.hline(x, 199, 12, "#55685e")
    for sx, sy, sw in [(60, 190, 9), (66, 191, 5), (300, 205, 8), (176, 208, 6)]:
        g.hline(sx, sy, sw, "#4a2222")
    # Cracks and litter.
    for _ in range(18):
        cx, cy = rng.randint(0, W), rng.randint(184, 214)
        g.hline(cx, cy, rng.randint(2, 5), "#101c1e")
    for _ in range(9):
        g.rect(rng.randint(0, W), rng.randint(183, 214), 2, 1, "#b4c0b0")
    # Lamp posts: the one by the tent flickers; the crows sit on the left one.
    lamps = [40, 136, 328]
    for lx in lamps:
        g.vline(lx, 150, 22, "#0e1616")
        g.hline(lx - 1, 149, 5, "#0e1616")
        g.rect(lx + 2, 150, 2, 2, "#e8f0c0")
    # Chain-link fence with blank hazard plates at the far left.
    for x in range(0, 36, 3):
        g.line(x, 172, x + 3, 164, "#5a6c62")
        g.line(x + 3, 172, x, 164, "#5a6c62")
    g.hline(0, 163, 36, "#7c8e84")
    for x in (0, 17, 35):
        g.vline(x, 162, 10, "#2a3632")
    g.rect(20, 165, 7, 5, "#e8c020")
    g.hline(20, 167, 7, "#14181a")
    m.static(g)
    for i, lx in enumerate(lamps):
        cls = "flick" if i == 1 else "br"
        dur = f"animation-duration:{5 if i == 1 else rng.uniform(4, 7):.1f}s"
        m.add(f'<circle class="{cls}" style="{dur}" cx="{lx + 3}" cy="151" r="11" fill="url(#{m.glow_def("#d8ecb0", 0.55)})"/>')
        ref = Canvas()
        for y in range(184, 214, 2):
            ref.hline(lx + 2 + rng.randint(-1, 1), y, rng.randint(1, 3), "#7c8c6a")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))

    # Crows: perched on the first lamp, lifting off now and then.
    perch = Canvas()
    crow(perch, 36, 147)
    crow(perch, 42, 147)
    stay = Canvas()
    crow(stay, 133, 147)
    m.add(f'<g class="perch">{perch.svg()}</g>' + stay.svg())
    fa, fb = Canvas(), Canvas()
    for bx, by in [(38, 146), (45, 143)]:
        fa.set(bx, by, "#0a1012"), fa.set(bx + 1, by + 1, "#0a1012"), fa.set(bx + 2, by, "#0a1012"), fa.set(bx + 3, by - 1, "#0a1012"), fa.set(bx - 1, by - 1, "#0a1012")
        fb.set(bx, by + 1, "#0a1012"), fb.set(bx + 1, by, "#0a1012"), fb.set(bx + 2, by + 1, "#0a1012"), fb.set(bx + 3, by + 2, "#0a1012"), fb.set(bx - 1, by + 2, "#0a1012")
    m.add(f'<g class="fly"><g class="la" style="animation-duration:.5s">{fa.svg()}</g><g class="lb" style="animation-duration:.5s;animation-delay:-.25s">{fb.svg()}</g></g>')

    # Quarantine tent, lit from inside, a hazmat figure's shadow on the wall.
    tent = Canvas()
    tx, ty = 226, 150
    tent.poly([(tx - 2, ty + 8), (tx + 22, ty), (tx + 46, ty + 8)], "#dfe8dc")
    tent.poly([(tx - 2, ty + 8), (tx + 22, ty), (tx + 22, ty + 8)], "#f2f8ec")
    tent.rect(tx, ty + 8, 44, 16, "#e9f2d8")
    tent.hline(tx - 2, ty + 8, 48, "#aebca8")
    for k in range(0, 44, 11):
        tent.vline(tx + k, ty + 8, 16, "#b9c6b0")
    tent.rect(tx + 15, ty + 3, 14, 3, "#c83030")
    tent.rect(tx + 33, ty + 12, 9, 12, "#fff6c0")
    tent.vline(tx + 37, ty + 12, 12, "#c9d2b0")
    m.glow(tx + 22, ty + 16, 30, "#f0f6b8", "br", 6, 2, peak=0.42)
    m.static(tent)
    hz = Canvas()
    hx, hy = tx + 9, ty + 12
    hz.rect(hx, hy, 5, 4, "#5c6e5c")
    hz.rect(hx - 1, hy + 4, 7, 6, "#5c6e5c")
    hz.rect(hx, hy + 10, 2, 2, "#5c6e5c")
    hz.rect(hx + 3, hy + 10, 2, 2, "#5c6e5c")
    hz.rect(hx + 5, hy + 5, 3, 2, "#5c6e5c")
    hz.rect(hx + 1, hy + 1, 3, 2, "#8ea088")
    m.add(f'<g class="sway">{hz.svg()}</g>')

    # Biohazard drums by the lab door, leaking a glow.
    drums = Canvas()
    for dx in (303, 310, 372):
        drums.rect(dx, 164, 6, 9, "#d8b020")
        drums.hline(dx, 166, 6, "#14181a")
        drums.hline(dx, 170, 6, "#14181a")
        drums.hline(dx, 164, 6, "#f2d040")
    drums.rect(316, 170, 8, 3, "#58ff7a")
    m.static(drums)
    m.glow(319, 171, 12, "#58ff7a", "br", 3.5, 0, peak=0.6)

    cast = Cast(m, "o")

    # Survivors holding the line behind the barricade.
    torch = Look(skin=SKIN[1], hair=HAIR[0], shirt="#b8502a", sleeves="long", pants="#2a3440", bag="#3a4a3a", prop="phone")
    m.add('<path class="cone" fill="#f4f8c8" opacity=".2" d="M188 163l-70 -13v38z"/>')
    cast.stay(torch, 19, 196, 181, [Pose(arms=(84, -6), elbows=(8, 12), lean=1, blink=i == 4) for i in range(6)], 4, 0, facing=-1)
    m.glow(188, 163, 4, "#fffbe0", "br", 2, 0, peak=0.95)
    crouch = Look(skin=SKIN[3], hair=HAIR[1], hair_style="pony", shirt="#3a6a8a", sleeves="long", pants="#22303a", bag="#7a3a2a")
    cast.stay(crouch, 18, 212, 182, [Pose(legs=(78, 70), knees=(118, 112), arms=(40, 30), elbows=(70, 60), lean=8, blink=i == 3, bob=1 if i == 5 else 0) for i in range(6)], 3.5, 1, facing=-1)

    # The barricade: concrete blocks, sandbags, striped barriers, razor wire.
    bar = Canvas()
    for bx in (150, 172, 262):
        bar.rect(bx, 174, 16, 8, "#8c988e")
        bar.hline(bx, 174, 16, "#b4c0b4")
        bar.rect(bx + 2, 172, 12, 2, "#9aa69c")
        bar.hline(bx, 181, 16, "#55625a")
    for row, (y, xs) in enumerate([(178, range(190, 258, 7)), (175, range(194, 254, 7)), (172, range(205, 240, 7))]):
        for bx in xs:
            bar.rect(bx, y, 6, 3, "#a89468" if (bx + row) % 2 else "#94825a")
            bar.hline(bx, y, 6, "#c4b080")
            bar.set(bx, y + 2, "#6c5e40")
    for bx in (132, 280):
        bar.rect(bx, 173, 14, 3, "#e8c020")
        for k in range(0, 14, 4):
            bar.rect(bx + k, 173, 2, 3, "#14181a")
        bar.vline(bx + 1, 176, 6, "#8a8a7a")
        bar.vline(bx + 12, 176, 6, "#8a8a7a")
        bar.hline(bx - 1, 181, 5, "#8a8a7a")
        bar.hline(bx + 10, 181, 5, "#8a8a7a")
    for x in range(150, 190, 2):
        bar.set(x, 171 - (x // 2) % 2, "#b4c0b4")
    m.static(bar)
    for bx in (133, 293):
        m.add(f'<circle class="sir" style="animation-duration:2.4s;animation-delay:-{bx % 3}s" cx="{bx}.5" cy="172" r="4" fill="url(#{m.glow_def("#ffb020", 0.9)})"/>')

    # The abandoned police car, door open, lights still turning over.
    car = Canvas()
    cx0, cy0 = 70, 176
    car.rect(cx0, cy0, 40, 8, "#d5ddd6")
    car.hline(cx0 + 1, cy0 - 1, 38, "#e6ece4")
    car.rect(cx0 + 9, cy0 - 7, 21, 6, "#b8c4bc")
    car.rect(cx0 + 11, cy0 - 6, 8, 5, "#101a1c")
    car.rect(cx0 + 21, cy0 - 6, 8, 5, "#101a1c")
    car.line(cx0 + 22, cy0 - 5, cx0 + 26, cy0 - 2, "#5a6a6a")
    car.rect(cx0, cy0 + 3, 40, 2, "#22364a")
    car.rect(cx0 + 16, cy0 - 9, 8, 2, "#3a4448")
    car.rect(cx0 + 5, cy0 + 6, 7, 5, "#080c0c")
    car.rect(cx0 + 28, cy0 + 6, 7, 5, "#080c0c")
    car.rect(cx0 + 7, cy0 + 8, 3, 2, "#5a6464")
    car.rect(cx0 + 30, cy0 + 8, 3, 2, "#5a6464")
    car.rect(cx0 + 39, cy0 + 1, 1, 2, "#fff2b8")
    car.rect(cx0, cy0 + 1, 1, 2, "#c83030")
    car.poly([(cx0 + 19, cy0 - 1), (cx0 + 12, cy0 + 8), (cx0 + 15, cy0 + 8), (cx0 + 20, cy0)], "#9aa6a0")
    m.static(car)
    for x, col, d in [(cx0 + 17, "#ff3a2a", 0), (cx0 + 22, "#3a7aff", 0.9)]:
        m.add(f'<circle class="sir" style="animation-delay:-{d}s" cx="{x}" cy="{cy0 - 9}" r="10" fill="url(#{m.glow_def(col, 0.8)})"/>')
        px = Canvas()
        px.rect(x - 1, cy0 - 9, 3, 2, col)
        m.add(f'<g class="sir" style="animation-delay:-{d}s">{px.svg()}</g>')

    # A scooter on its side.
    bk, fr = scooter("#c8ccc4")
    m.add(f'<g transform="translate(352 179) rotate(4) scale(1 -1)"><use href="#{cast.raw("sbx", bk)}"/><use href="#{cast.raw("sfx", fr)}"/></g>')

    # The shamblers.
    def rot(**kw) -> Look:
        base = dict(skin=rng.choice(ROT), hair=rng.choice(["#2a2a24", "#3a3428", "#1c2020"]), shirt="#7a8478", pants="#566270", shoes="#1a1e1e")
        base.update(kw)
        return Look(**base)

    shamble(cast, rot(shirt="#b09a80", hair_style="bald"), 20, 194, True, 0.16, 2.6)
    shamble(cast, rot(shirt="#b8c0b4", sleeves="long", pants="#4a4038", hair_style="long"), 19, 199, True, 0.52, 3.0, drag=True)
    shamble(cast, rot(shirt="#8ab0c0", pants="#56626e"), 21, 208, True, 0.34, 2.4)
    shamble(cast, rot(shirt="#9a5a4a", sleeves="long", hair_style="bob"), 21, 213, False, 0.2, 2.8, drag=True)
    shamble(cast, rot(shirt="#d0d0b8", pants="#5a626a"), 20, 203, False, 0.72, 2.5)

    # Near fog, papers on the wind, drifting ash.
    m.add('<rect class="br" style="animation-duration:11s" y="150" width="384" height="66" fill="url(#fog)"/>')
    fogB = Canvas(wrap=True)
    for i in range(8):
        streak(fogB, int(i * 48 + rng.uniform(0, 24)), rng.randint(176, 212), rng.randint(40, 80), "#a4bcaa", "#86a092")
    m.scroll(fogB, 95, rng.uniform(0, 90), opacity=0.3)
    for _ in range(9):
        c = Canvas()
        px0, py0 = rng.randint(0, 330), rng.randint(176, 212)
        c.rect(px0, py0, 2, 1, "#e8eee0")
        c.set(px0 + 1, py0 - 1, "#c8d2c4")
        m.wrap("mote", c.svg(), rng.uniform(7, 13), rng.uniform(0, 13), f"--dx:{rng.randint(40, 90)}px;--d:-{rng.randint(4, 22)}px")
    for _ in range(12):
        c = Canvas()
        c.set(rng.choice([rng.randint(0, 100), rng.randint(280, 383)]), rng.randint(20, 150), "#8a9a8c")
        m.wrap("fall", c.svg(), rng.uniform(10, 18), rng.uniform(0, 18), f"--d:{rng.randint(30, 60)}px;--dx:-{rng.randint(6, 20)}px")

    return write(s, "outbreak", "a quarantined UIT on a foggy outbreak night")


if __name__ == "__main__":
    print(build() // 1024, "KB")
