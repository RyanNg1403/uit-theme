import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

MD, MM, ML, BELLY = "#4f8a4a", "#6fae5c", "#9ad27a", "#f4ecc8"  # spirit: shade, moss, light, belly
OUT = "#2c4a30"


def outline(c: Canvas, col: str = OUT) -> Canvas:
    pts = set(c.px)
    for x, y in pts:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in pts:
                c.px.setdefault((x + dx, y + dy), col)
    return c


def cumulus(c: Canvas, cx: float, base: int, w: float, h: float, rng: random.Random) -> None:
    """A towering summer cloud: stacked billows, lit from the upper left, flat underneath."""
    t = Canvas()
    levels = 9
    for i in range(levels):
        k = i / (levels - 1)
        y = base - h * k * 0.9
        half = w * 0.5 * (1 - 0.8 * k) ** 0.8
        t.ellipse(cx + k * w * 0.08, y, half * 0.8 + 3, h / levels, "#eaf4fa")
        n = max(2, round(half / 5))
        for j in range(n):
            x = cx + k * w * 0.08 + (-half + 2 * half * (j + rng.uniform(0.2, 0.8)) / n)
            canopy(t, x, y + rng.uniform(-3, 3), rng.uniform(7, 11) * (1 - 0.25 * k), rng, "#bcd8ee", "#eaf4fa", "#ffffff", blobs=3)
    for (x, y), col in t.px.items():
        if y <= base:
            c.set(x, y, "#a4c8e4" if y > base - 3 else col)


def spirit(breath: bool) -> Canvas:
    """The forest spirit asleep, sitting upright: a mossy round body, a cream belly with
    leaf veins, long leaf ears, twig antlers. About 56 wide, sitting on y=176."""
    c = Canvas()
    cx, by = 44, 177
    ry = 28 if breath else 27
    cy = by - ry
    # Fern-curl tail on the right.
    for i in range(26):
        a = i / 25 * math.pi * 1.6
        r = 9 - i * 0.26
        c.ellipse(cx + 27 + math.cos(a - 1.2) * r, by - 8 - math.sin(a - 1.2) * r, 2.2, 2.2, MD)
    # Ears: long leaves drooping outward.
    top = cy - ry
    for d in (-1, 1):
        ex, ey = cx + d * 15, top + 8
        c.poly([(ex, ey + 4), (ex + d * 8, ey - 6), (ex + d * 22, ey - 2), (ex + d * 12, ey + 6)], MM)
        c.line(ex + d * 2, ey + 3, ex + d * 19, ey - 2, MD)
        c.poly([(ex + d * 6, ey - 4), (ex + d * 20, ey - 3), (ex + d * 10, ey - 6)], ML)
    c.ellipse(cx, cy, 29, ry, MM)
    c.ellipse(cx - 8, cy - 10, 14, 9, ML)
    c.ellipse(cx + 12, cy + 8, 12, 14, MD)
    c.ellipse(cx, cy, 27, ry - 2, MM)
    c.ellipse(cx - 9, cy - 12, 10, 5, ML)
    # Belly with leaf veins.
    c.ellipse(cx - 1, by - 15, 18, 14, BELLY)
    for k in range(4):
        yy = by - 22 + k * 5
        c.line(cx - 1, yy + 3, cx - 9 + k, yy, "#cfd8a0")
        c.line(cx - 1, yy + 3, cx + 7 - k, yy, "#cfd8a0")
    c.vline(cx - 1, by - 24, 20, "#cfd8a0")
    # Feet and folded paws.
    for d in (-1, 1):
        c.ellipse(cx + d * 14, by - 2, 7, 3, MD)
        c.ellipse(cx + d * 13, by - 3, 5, 1.6, MM)
        c.ellipse(cx - 1 + d * 13, by - 20, 4, 6, MD)
    # Moss freckles.
    for dx, dy in ((-18, -6), (-20, 2), (17, -12), (20, -3), (-14, -18), (12, -20)):
        c.set(cx + dx, cy + dy, ML)
        c.set(cx + dx + 1, cy + dy, ML)
    outline(c)
    # Twig antlers with a leaf each.
    for d in (-1, 1):
        ax = cx + d * 6
        c.line(ax, top + 1, ax + d * 3, top - 7, "#7a5636")
        c.line(ax + d * 2, top - 4, ax + d * 6, top - 6, "#7a5636")
        c.set(ax + d * 7, top - 7, "#9ad27a")
        c.set(ax + d * 3, top - 8, "#9ad27a")
        c.set(ax + d * 4, top - 9, "#6fae5c")
    # Sleeping face: closed eyes, a small nose, blush.
    fy = cy - 12
    for d in (-1, 1):
        ex = cx + d * 11
        c.hline(ex - 2, fy + 1, 5, "#1c2a1e")
        c.hline(ex - 2, fy + 2, 5, "#1c2a1e")
        c.rect(ex - 4, fy - 1, 2, 2, "#1c2a1e")
        c.rect(ex + 3, fy - 1, 2, 2, "#1c2a1e")
        c.rect(ex - 1 + d * 5, fy + 5, 4, 2, "#f0a0a0")
    c.rect(cx - 2, fy + 3, 4, 2, "#3a2a26")
    c.hline(cx - 1, fy + 5, 2, "#3a2a26")
    c.hline(cx - 3, fy + 8, 6, OUT) if not breath else c.rect(cx - 2, fy + 8, 4, 2, "#7a3a3a")
    return c


def fox_bus() -> Canvas:
    """A fox-shaped bus on wheels, heading left: wheels on y=0, about 64 long."""
    c = Canvas()
    o, od, cr, dk = "#f08a3a", "#c8642a", "#fff4dc", "#3a2418"
    # Bushy tail at the back (right).
    for i in range(18):
        t = i / 17
        c.ellipse(30 + t * 14, -14 - t * 12 + 4 * t * t, 5.5 - 2 * abs(t - 0.5), 5 - 2 * abs(t - 0.5), o)
    c.ellipse(43, -24, 4, 4, cr)
    # Long body.
    c.poly([(-22, -4), (-26, -12), (-20, -24), (26, -24), (32, -16), (32, -4)], o)
    c.rect(-22, -8, 54, 4, od)
    c.hline(-20, -24, 46, "#ffb060")
    # Head: snout to the left, cream muzzle, ears.
    c.poly([(-22, -24), (-36, -14), (-38, -9), (-26, -6), (-20, -8)], o)
    c.poly([(-38, -10), (-30, -12), (-26, -6), (-36, -7)], cr)
    c.poly([(-24, -24), (-22, -33), (-17, -24)], o)
    c.poly([(-16, -24), (-13, -32), (-9, -24)], od)
    c.set(-22, -30, dk), c.set(-13, -29, dk)
    # Windows.
    for k in range(4):
        c.rect(-12 + k * 8, -21, 6, 8, "#fff0b8")
        c.hline(-12 + k * 8, -21, 6, "#ffffff")
    c.rect(-12, -11, 42, 2, cr)
    c.rect(21, -21, 6, 15, "#c8642a")
    c.rect(22, -20, 4, 7, "#fff0b8")
    outline(c, dk)
    c.rect(-39, -11, 2, 2, dk)  # nose
    c.rect(-29, -17, 3, 3, "#fff6a0")  # lantern eye
    c.set(-28, -16, dk)
    for wx in (-14, 4, 22):
        c.ellipse(wx, -3, 4, 4, dk)
        c.ellipse(wx, -3, 1.6, 1.6, "#c8b89a")
    return c


def ivy(c: Canvas, x0: int, x1: int, top: int, bottom: int, rng: random.Random, density: float = 0.55) -> None:
    for x in range(x0, x1):
        if rng.random() > density:
            continue
        y = bottom
        stop = top + rng.randint(0, max(1, (bottom - top) // 2))
        while y > stop:
            c.set(x + rng.choice([0, 0, 1, -1]), y, rng.choice(["#3e8a3e", "#5aa84e", "#7cc45e"]))
            y -= rng.choice([1, 1, 2])


def tuft(c: Canvas, x: int, y: int, lean: int, cols) -> None:
    for k, (dx, hh) in enumerate(((-2, 3), (0, 5), (2, 4), (4, 2))):
        for i in range(hh):
            c.set(x + dx + (lean if i > hh // 2 else 0), y - i, cols[k % 2])


def build() -> int:
    rng = random.Random(77)
    s = Scene(seed=77, bg="#4a9ee0", shade="#f4efd8", roll="#ffffff", scan_opacity=0.08)
    m = Motion(s)
    s.style(
        ".ear{animation:ear 7s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 100%}@keyframes ear{0%,86%,100%{transform:rotate(0)}90%{transform:rotate(-7deg)}94%{transform:rotate(4deg)}}",
        ".hop{animation:hop ease-in-out infinite}@keyframes hop{0%,60%,100%{transform:translate(0,0)}70%{transform:translate(2px,-5px)}80%{transform:translate(4px,0)}90%{transform:translate(2px,-3px)}}",
        ".zz{animation:zz 5s ease-out infinite;transform-box:fill-box;transform-origin:0 100%}@keyframes zz{0%{transform:scale(.2);opacity:0}15%{opacity:.9}80%{transform:scale(1);opacity:.8}90%,100%{transform:scale(1.15);opacity:0}}",
        ".flap{animation:flap ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 0}@keyframes flap{from{transform:skewX(-8deg)}to{transform:skewX(9deg)}}",
        ".rays{animation:rays 16s ease-in-out infinite alternate}@keyframes rays{from{opacity:.04}to{opacity:.15}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#3a8ad8"), (50, "#5aa8e8"), (100, "#8cc8f0"), (140, "#c4e6f4"), (168, "#eef6e0")])
    m.static(sky)
    m.add('<g class="rays" fill="#fffbe0"><path d="M0 0h44l80 150h-30z"/><path d="M70 0h20l70 130h-14z"/></g>')

    # Towering cumulus at both sides, drifting very slowly; small clouds crossing far off.
    cl = Canvas()
    cumulus(cl, 44, 150, 130, 118, rng)
    cumulus(cl, 352, 152, 110, 100, rng)
    cumulus(cl, 262, 154, 60, 34, rng)
    m.wrap("sw", cl.svg(), 40, 0)
    sky_clouds(m, rng, 3, (20, 44), (16, 28), ("#ffffff", "#f2f8fc", "#cfe2f2"), 420, opacity=0.9)

    flock(m, 40, [(0, 0), (5, 3), (10, -1)], "#3a5a7a", 110, 30, right=True)

    # Far hills, terraced in rice green.
    far = Canvas()
    for x in range(0, W, 8):
        far.ellipse(x + rng.uniform(-2, 2), 156 + rng.uniform(-4, 2) - 6 * math.sin(x / 60), rng.uniform(8, 12), rng.uniform(6, 9), "#7cba8a")
    far.rect(0, 156, W, 18, "#7cba8a")
    for x in range(0, W, 6):
        far.ellipse(x + rng.uniform(-2, 2), 164 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#5ea66a")
    far.rect(0, 166, W, 8, "#5ea66a")
    m.static(far)

    # The domed hall with ivy and front steps, Tower E on the right softened with green.
    bld = Canvas()
    hall(bld, 124, 134, 84, 32, "#fbf4e2", "#dccfb4", "#d8664a", "#b24e38", "#7ab8d0", rng, dome=("#4aa27a", "#8ad2a6"))
    ivy(bld, 124, 150, 136, 165, rng, 0.5)
    ivy(bld, 196, 208, 136, 165, rng, 0.6)
    bld.rect(160, 152, 10, 14, "#7a4e30")  # door
    bld.rect(161, 153, 8, 5, "#ffe6a8")
    for k in range(3):  # steps
        bld.rect(154 - k * 2, 166 + k * 2, 22 + k * 4, 2, "#e6dcc4")
        bld.hline(154 - k * 2, 167 + k * 2, 22 + k * 4, "#c8bc9e")
    panes = tower_e(bld, 296, 62, 166, "#9adce6", "#4aa4b8", "#b6e8ee", "#f6eeda", "#cfc4a2", "#ffffff")
    ivy(bld, 296, 310, 80, 165, rng, 0.75)
    ivy(bld, 358, 370, 110, 165, rng, 0.5)
    for vx in range(312, 360, 5):  # creepers hanging from the pergola
        for y in range(58, 58 + rng.randint(4, 16)):
            bld.set(vx + rng.choice([0, 1]), y, rng.choice(["#3e8a3e", "#7cc45e"]))
    m.static(bld)
    glint(m, panes, 24, 6)

    # Laundry line from the hall to a pole, shirts swaying.
    line = Canvas()
    line.vline(240, 148, 24, "#8a6a4a")
    for x in range(208, 241):
        line.set(x, 150 + round(3 * math.sin((x - 208) / 32 * math.pi)), "#6a5a4a")
    m.static(line)
    for i, (x, col) in enumerate(((213, "#ffffff"), (220, "#f2a0a8"), (227, "#ffe08a"), (234, "#9ad0f0"))):
        sh = Canvas()
        y = 151 + round(3 * math.sin((x - 208) / 32 * math.pi))
        sh.rect(x - 2, y, 5, 6, col)
        sh.hline(x - 3, y, 7, col)
        m.wrap("flap", sh.svg(), rng.uniform(1.6, 2.6), i * 0.4)

    # Trees: the big flame tree the spirit sleeps under, camphor trees by the hall.
    trees = Canvas()
    trees.rect(88, 122, 6, 52, "#6a4630")
    trees.vline(88, 122, 52, "#8a6240")
    trees.line(90, 132, 70, 114, "#6a4630")
    trees.line(92, 130, 108, 114, "#6a4630")
    flame = set()
    for fx, fy, fr in ((66, 104, 15), (110, 102, 14), (88, 90, 18), (48, 112, 11), (124, 112, 9), (76, 116, 9), (102, 114, 9)):
        flame |= canopy(trees, fx, fy, fr, rng, "#b02a2e", "#e04a36", "#ff7a4a", blobs=5)
    for x, y in list(flame):
        if rng.random() < 0.05:
            trees.set(x, y, "#3e8a3e")
    crowns = [canopy(trees, cx, 158 + rng.uniform(-2, 2), r, rng, "#2e7a46", "#48a058", "#86cc6a") for cx, r in ((114, 11), (218, 9), (282, 12), (380, 12))]
    for cx in (114, 218, 282, 380):
        trees.rect(cx - 1, 164, 3, 9, "#6a4630")
    m.static(trees)
    rustle(m, flame, rng, "#ffb070", share=0.05)
    for pts in crowns:
        rustle(m, pts, rng, "#b6ec8a", share=0.06)

    # Ground: lawn, the dirt road, the near meadow.
    g = Canvas()
    g.rect(0, 172, W, 9, "#7cc862")
    g.hline(0, 172, W, "#a6e07e")
    g.grad(0, 181, W, 199, [(181, "#ecd9a6"), (199, "#dcc48e")], step=5)
    g.hline(0, 181, W, "#f8ecc4")
    for _ in range(30):
        g.hline(rng.randint(0, W - 4), rng.randint(184, 197), rng.randint(2, 5), "#ccb47e")
    g.grad(0, 199, W, H, [(199, "#6cbc56"), (216, "#4a9c46")], step=5)
    g.hline(0, 199, W, "#96d874")
    for _ in range(70):
        x, y = rng.randint(0, W - 1), rng.randint(201, 215)
        g.set(x, y, rng.choice(["#ffffff", "#ffe680", "#f08aa0", "#96d874", "#96d874"]))
    # Bus stop: a post with a round sign and a bench.
    g.vline(262, 158, 23, "#5a4a3a")
    g.ellipse(262.5, 156, 3.5, 3.5, "#e85a4a")
    g.ellipse(262.5, 156, 1.8, 1.8, "#fff4dc")
    g.rect(268, 174, 14, 2, "#8a6240")
    g.vline(269, 176, 4, "#6a4630"), g.vline(280, 176, 4, "#6a4630")
    m.static(g)

    # The spirit under the flame tree: breathing, ears twitching, a sleep bubble.
    m.add('<ellipse cx="44" cy="177" rx="33" ry="3" fill="#3e8a3e" opacity=".45"/>')
    m.xfade(spirit(False), spirit(True), 3.4, 0)
    leaf = Canvas()
    leaf.hline(42, 118, 5, "#e04a36"), leaf.hline(43, 117, 3, "#ff7a4a"), leaf.set(47, 119, "#7a5636")
    m.wrap("bob", leaf.svg(), 3.4, 0)
    m.add('<circle class="zz" cx="52" cy="134" r="4" fill="#ffffff" fill-opacity=".35" stroke="#ffffff" stroke-width=".6"/>')

    # Soot-ball sprites hopping on the hall steps and in the spirit's shade.
    for x, y in ((150, 171), (158, 169), (171, 167), (178, 171), (84, 177), (92, 178)):
        sp = Canvas()
        sp.rect(x, y - 2, 3, 3, "#1e1a22")
        sp.hline(x - 1, y - 1, 5, "#1e1a22")
        sp.set(x + 1, y - 3, "#1e1a22")
        sp.set(x, y - 1, "#ffffff"), sp.set(x + 2, y - 1, "#ffffff")
        m.wrap("hop", sp.svg(), rng.uniform(2.4, 4.5), rng.uniform(0, 4))

    cast = Cast(m, "g")
    girl = Look(skin=SKIN[3], hair=HAIR[0], hair_style="bob", shirt="#ffffff", skirt="#e8a03a", pants="#f4e6d0", shoes="#b04a3a", prop="umbrella", extra={"umbrella": "#e2362e"})
    cast.stay(girl, 15, 256, 180, [Pose(arms=(40, 0), elbows=(95, 8), blink=i == 5) for i in range(8)], 5, 0, facing=-1)
    # The fox bus: pulls in from the right, waits at the stop, trots off to the left.
    head = m.glow_def("#fff2a0", 0.7)
    bus = f'<circle cx="-28" cy="-16" r="6" fill="url(#{head})"/>' + fox_bus().svg(clip=False)
    m.add(f'<g transform="translate(0 192)">')
    m.keyframed(f'<g class="bob" style="animation-duration:.5s">{bus}</g>', "0%{transform:translateX(450px)}22%,50%{transform:translateX(304px)}78%,100%{transform:translateX(-70px)}", 44, 4, timing="ease-in-out")
    m.add("</g>")

    # A girl with a red umbrella waiting at the stop; a child in a straw hat; others passing.
    kid = Look(skin=SKIN[0], hair=HAIR[1], helmet="#ecd48a", shirt="#f6f0dc", pants="#5a7ab0", shoes="#8a5a3a", bag="#c8642a")
    cast.walker(kid, 12, 188, True, 0.2, period=0.75, stride=0.85, gap=90)
    gran = Look(skin=SKIN[2], hair="#d8d8dc", hair_style="bob", shirt="#7a9a6a", sleeves="long", pants="#4a4a5a", prop="folder", extra={"folder": "#c8a05a"})
    cast.walker(gran, 14, 194, False, 0.55, period=1.4, gap=80)
    cyc = bicycle("#3a8a6a")
    rider = Look(skin=SKIN[1], hair=HAIR[2], hair_style="pony", shirt="#ffffff", pants="#2a3a6a", bag="#e2362e")
    pedals = cast.steps([cast.sid(rider, 16, pedal(k)) for k in range(4)], 0.8, 0)
    cast.vehicle(cast.raw("cyc", cyc), [f'<g transform="translate(-4 {seat_feet(16, -13):.1f})">{pedals}</g>'], None, 197, True, 38, 0.72, gap=140)
    # Two friends on the lawn watching the spirit from a safe distance.
    cast.stay(Look(skin=SKIN[0], hair=HAIR[3], hair_style="long", shirt="#f2a0a8", pants="#2a3a6a"), 14, 112, 181, wave(), 1.3, 0, facing=-1)

    # Meadow grass rippling in the foreground.
    for ph in range(3):
        a, b = Canvas(), Canvas()
        for x in range(4 + ph * 5, W, 15):
            y = 215 - (x * 7 + ph * 3) % 9
            tuft(a, x, y, -1, ("#3e8a3e", "#86cc6a"))
            tuft(b, x, y, 1, ("#3e8a3e", "#86cc6a"))
        m.xfade(a, b, 2.6 + ph * 0.5, ph * 0.9)

    # Dandelion seeds and butterflies.
    for _ in range(14):
        c = Canvas()
        x, y = rng.randint(0, W), rng.randint(110, 210)
        c.set(x, y, "#ffffff")
        c.set(x, y + 1, "#e6e2d0")
        m.wrap("mote", c.svg(), rng.uniform(9, 16), rng.uniform(0, 16), f"--d:-{rng.randint(16, 40)}px;--dx:{rng.randint(20, 50)}px")
    for x, y, col in ((108, 168, "#ffe680"), (300, 190, "#ffffff"), (226, 204, "#f08aa0")):
        a, b = Canvas(), Canvas()
        a.set(x, y, col), a.set(x + 2, y, col), a.set(x + 1, y + 1, "#3a2a26")
        b.set(x, y + 1, col), b.set(x + 2, y + 1, col), b.set(x + 1, y + 1, "#3a2a26")
        m.add(f'<g {m.st("hop", rng.uniform(3, 5), rng.uniform(0, 4))}><g class="la" style="animation-duration:.3s">{a.svg()}</g><g class="lb" style="animation-duration:.3s;animation-delay:-.15s">{b.svg()}</g></g>')

    return write(s, "ghibli", "a forest spirit asleep on the UIT campus, light")


if __name__ == "__main__":
    print(build() // 1024, "KB")
