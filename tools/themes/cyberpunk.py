"""UIT 2077: the campus as a neon-noir city block in the rain."""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

import random

CY, MG, YL = "#3af0ff", "#ff3ad0", "#f2ee2a"


def flying_car(m: Motion, y: int, right: bool, dur: float, delay: float, body: str, light: str) -> None:
    """A hover car crossing its sky lane, a light trail behind."""
    c = Canvas()
    x = -14 if right else W + 6
    f = 1 if right else -1
    nose = x + (8 if right else 0)
    c.hline(x, y, 9, body)
    c.hline(x + 2, y - 1, 5, mix(body, "#ffffff", 0.3))
    c.hline(x + 1, y + 1, 7, mix(body, "#000000", 0.4))
    c.set(nose, y, "#ffffff")
    c.set(nose - 8 * f, y, light)
    back = nose - 8 * f
    tr = "".join(
        f'<path stroke="{light}" opacity="{op}" d="M{min(back - f * (1 + i * 9), back - f * (10 + i * 9)) + (1 if right else 0)} {y}.5h9"/>' for i, op in enumerate((0.6, 0.38, 0.2, 0.09))
    )
    under = f'<ellipse cx="{x + 4.5}" cy="{y + 2.5}" rx="5" ry="1.5" fill="url(#{m.glow_def(light, 0.7)})"/>'
    dx = 480 if right else -480
    m.keyframed(tr + under + c.svg(clip=False), f"0%{{transform:translate(0,0)}}70%,100%{{transform:translate({dx}px,{-6 if right else 8}px)}}", dur, delay)


def build() -> int:
    rng = random.Random(2077)
    s = Scene(seed=2077, bg="#07041a", shade="#030110", roll="#3af0ff", scan_opacity=0.26)
    m = Motion(s)
    s.style(
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.12}to{opacity:.75}}",
        ".flk{animation:flk steps(1) infinite}@keyframes flk{0%,40%,45%,70%,74%,100%{opacity:1}41%,71%{opacity:.25}43%{opacity:.6}}",
        ".neon{animation:neon ease-in-out infinite alternate}@keyframes neon{0%{opacity:.4}60%{opacity:1}70%{opacity:.65}100%{opacity:1}}",
        "@keyframes rna{to{transform:translate(-16px,48px)}}@keyframes rnb{to{transform:translate(-32px,96px)}}",
    )
    s.defs.append(f'<pattern id="rna" width="16" height="48" patternUnits="userSpaceOnUse"><path stroke="#9ae4ff" d="M5 2l-2 6M13 25l-2 6"/><path stroke="{MG}" d="M9 40l-1 4"/></pattern>')
    s.defs.append('<pattern id="rnb" width="32" height="96" patternUnits="userSpaceOnUse"><path stroke="#6a8ad8" d="M7 6l-1 4M23 30l-1 4M14 55l-1 4M29 78l-1 4M3 84l-1 4"/></pattern>')

    sky = Canvas()
    sky.grad(0, 0, W, 173, [(0, "#07041a"), (60, "#100830"), (110, "#24104e"), (146, "#48186a"), (172, "#6e2080")], step=8)
    m.static(sky)
    m.glow(192, 176, 150, "#b02a9a", "br", 14, 0, peak=0.28)

    for _ in range(14):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 46), rng.choice(["#b8a8f0", "#8ad8ff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    smog = Canvas(wrap=True)
    for i in range(6):
        streak(smog, int(i * 64 + rng.uniform(0, 30)), rng.randint(74, 128), rng.randint(40, 70), "#3a1668", "#2a104e")
    m.scroll(smog, 300, rng.uniform(0, 300), opacity=0.8)

    # The megacity behind: towers stacked high at the sides, low in the middle.
    city = Canvas()
    lights = []
    x = 0
    while x < W:
        w = rng.randint(7, 15)
        edge = min(x, W - x - w)
        h = rng.randint(64, 104) - edge * 0.55 if edge < 110 else rng.randint(14, 26)
        h = int(max(12, h))
        col = rng.choice(["#150c36", "#1a1040", "#120a2e"])
        city.rect(x, 172 - h, w, h, col)
        if rng.random() < 0.4:
            city.vline(x + w // 2, 172 - h - rng.randint(4, 9), 9, col)
        for _ in range(h * w // 16):
            lx, ly = rng.randint(x + 1, x + w - 2), rng.randint(172 - h + 2, 170)
            lc = rng.choice([CY, MG, "#ffd98a", "#7a5ad0", "#7a5ad0"])
            (lights.append((lx, ly, lc)) if rng.random() < 0.12 else city.set(lx, ly, mix(lc, "#150c36", 0.35)))
        x += w + rng.randint(0, 2)
    m.static(city)
    for lx, ly, lc in lights:
        c = Canvas()
        c.set(lx, ly, lc)
        m.wrap("tw", c.svg(), rng.uniform(2, 6), rng.uniform(0, 6))

    # Hover traffic in two sky lanes.
    for y, right, dur, d, body, light in [
        (52, False, 22, 3, "#4a4478", CY), (55, False, 31, 17, "#5a3a6a", MG), (50, False, 27, 24, "#3a4a70", YL),
        (84, True, 26, 8, "#4a4478", MG), (88, True, 19, 14, "#3a4a70", CY), (86, True, 34, 1, "#5a3a6a", YL),
    ]:
        flying_car(m, y, right, dur, d, body, light)

    # A megatower at the far left with a tall blank sign.
    bld = Canvas()
    bld.rect(0, 58, 24, 115, "#1c1442")
    bld.vline(23, 58, 115, "#2c2260")
    for yy in range(62, 168, 5):
        for xx in range(2, 21, 4):
            if rng.random() < 0.5:
                bld.rect(xx, yy, 2, 2, rng.choice(["#2c2260", "#2c2260", "#ffd98a", CY]))
    bld.rect(24, 76, 9, 56, "#0c0824")
    # The domed halls, dark, and Tower E grown taller.
    win = lambda r: r.choice([CY, MG, YL, "#1a1438", "#1a1438", "#ffd98a"])  # noqa: E731
    wins = hall(bld, 34, 140, 80, 32, "#2a2052", "#171034", "#3c2c70", "#1e1644", win, rng, dome=("#143850", "#1e6a84"))
    wins += hall(bld, 128, 148, 84, 24, "#241c4a", "#151030", "#362866", "#1c1440", win, rng, dome=("#143850", "#1e6a84"))
    panes = tower_e(bld, 296, 46, 172, "#1a5a7c", "#0c1c3c", "#16405e", "#2c2456", "#1a1438", "#40387a", lit=0.22, rng=rng)
    neon_win = {"#ffd98a": "#8af4ff", "#ffe6a8": "#ff7ae0", "#f6c66a": YL}
    for p_, c_ in list(bld.px.items()):
        if p_[0] >= 310 and c_ in neon_win:
            bld.px[p_] = neon_win[c_]
    for ax, ah in ((318, 16), (343, 24), (360, 11)):
        bld.vline(ax, 41 - ah, ah, "#40387a")
        bld.hline(ax - 1, 41 - ah + 4, 3, "#40387a")
    # Billboard frames on the tower.
    bld.rect(318, 62, 38, 28, "#0c0824")
    bld.rect(298, 60, 10, 62, "#0c0824")
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.16:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#12102c")
            m.wrap("off", c.svg(), rng.uniform(20, 44), rng.uniform(0, 44))
    for (ax, ah), col, dur in zip(((318, 16), (343, 24), (360, 11)), ("#ff3b4a", YL, "#ff3b4a"), (1.6, 2.3, 1.1)):
        m.glow(ax + 0.5, 41 - ah, 4, col, "br", dur, rng.uniform(0, 2), peak=0.95)
        c = Canvas()
        c.set(ax, 41 - ah, col)
        m.static(c)

    # Holograms: blank panels trading places, flickering.
    a, b = Canvas(), Canvas()
    a.rect(319, 63, 36, 26, "#d02aa8")
    a.rect(322, 66, 12, 20, MG)
    a.rect(337, 66, 15, 5, YL)
    a.rect(337, 74, 15, 3, "#ff9ae8")
    a.rect(337, 80, 9, 3, "#ff9ae8")
    b.rect(319, 63, 36, 26, "#1090b4")
    b.ellipse(337, 76, 9, 9, CY)
    b.ellipse(337, 76, 5, 5, "#1090b4")
    b.rect(321, 85, 32, 2, "#b8faff")
    m.glow(337, 76, 40, MG, "br", 6, 0, peak=0.42)
    m.add('<g class="flk" style="animation-duration:6.3s">')
    m.xfade(a, b, 6, 0)
    m.add("</g>")
    sign = Canvas()
    for i in range(5):
        sign.rect(299, 62 + i * 12, 8, 9, YL)
        sign.rect(301, 64 + i * 12, 4, 2 + (i * 2) % 5, "#8a8612")
    m.wrap("flk", sign.svg(), 8.3, 3)
    left = Canvas()
    for i in range(6):
        left.rect(25, 78 + i * 9, 7, 7, MG if i % 2 else CY)
        left.rect(27, 80 + i * 9, 3, 3, "#0c0824")
    m.glow(29, 104, 24, MG, "br", 5, 2, peak=0.3)
    m.wrap("flk", left.svg(), 5.5, 1)
    # Neon rings round the domes and along the eaves.
    for cx, top, rx, ry, col, dur in [(74, 129, 15, 12, CY, 4.2), (170, 140, 16, 9, MG, 5.4)]:
        m.glow(cx, top, rx + 12, col, "br", dur * 2, rng.uniform(0, 4), peak=0.3)
        m.wrap("neon", f'<path stroke="{col}" d="M{cx - rx} {top}.5a{rx} {ry} 0 0 1 {2 * rx} 0M{cx - rx - 4} {top + 3}.5h{2 * rx + 8}"/>', dur, rng.uniform(0, 4))
    m.wrap("neon", f'<path stroke="{MG}" d="M31 140.5h86"/><path stroke="{CY}" d="M125 148.5h90M310 172.5h66"/>', 3.8, 1)

    # The street: wet pavement, a road like black glass.
    ground = Canvas()
    ground.rect(0, 173, W, 8, "#221a46")
    ground.hline(0, 173, W, "#40387a")
    ground.hline(0, 180, W, "#0e0a26")
    ground.grad(0, 181, W, H, [(181, "#140e30"), (216, "#090618")], step=6)
    for x in range(0, W, 30):
        ground.hline(x, 199, 14, "#1e7a90")
    lamps = [56, 122, 222, 290, 352]
    for lx in lamps:
        ground.vline(lx, 150, 23, "#0e0a26")
        ground.hline(lx - 3, 150, 7, "#0e0a26")
        ground.hline(lx - 3, 151, 7, "#ff8ae8")
    for vx in (150, 204):
        ground.hline(vx - 3, 175, 7, "#0e0a26")
        ground.hline(vx - 3, 177, 7, "#0e0a26")
    m.static(ground)
    for lx in lamps:
        m.glow(lx, 152, 10, MG, "br", rng.uniform(4, 7), rng.uniform(0, 7), peak=0.55)
    # Neon lying in the puddles.
    for gx, spread, col, n in [(56, 3, MG, 1), (122, 3, MG, 1), (222, 3, MG, 1), (290, 3, MG, 1), (352, 3, MG, 1), (337, 16, MG, 2), (337, 16, CY, 2), (303, 5, YL, 1), (74, 14, CY, 2), (170, 14, MG, 1), (28, 5, MG, 1)]:
        for _ in range(n):
            ref = Canvas()
            for y in range(182, 215, 2):
                if rng.random() < 0.8:
                    ref.hline(gx + rng.randint(-spread, spread) - 1, y, rng.randint(1, 2 + spread // 3), mix(col, "#140e30", 0.3 + (y - 182) / 80))
            m.wrap("shim", ref.svg(), rng.uniform(1.6, 3.2), rng.uniform(0, 3))

    # Steam off the vents.
    for vx in (150, 204):
        for _ in range(5):
            c = Canvas()
            c.ellipse(vx + rng.uniform(-2, 2), 173, rng.uniform(1.5, 2.6), rng.uniform(1.2, 2), "#a898d8")
            m.wrap("rise", f'<g opacity=".4">{c.svg()}</g>', rng.uniform(4, 7), rng.uniform(0, 7), f"--d:{-rng.randint(24, 40)}px;--dx:{rng.randint(-8, 3)}px")

    cast = Cast(m, "c")
    # The night food cart: awning, lantern, a pot steaming; the vendor and one customer.
    vendor = Look(skin=SKIN[1], hair=HAIR[0], shirt="#e8e6f4", sleeves="long", pants="#1a1438")
    cast.stay(vendor, 15, 262, 179, idle(), 6, 1, facing=-1)
    cart = Canvas()
    cart.rect(240, 168, 20, 8, "#3a2c6a")
    cart.hline(240, 168, 20, "#6a5aa8")
    cart.hline(240, 175, 20, "#1a1438")
    cart.rect(243, 170, 6, 3, YL)
    cart.rect(251, 170, 6, 3, MG)
    for wx in (243, 256):
        cart.ellipse(wx + 0.5, 177.5, 2.4, 2.4, "#0a0618")
        cart.set(wx, 177, "#6a5aa8")
    cart.vline(240, 154, 14, "#6a5aa8")
    cart.vline(259, 154, 14, "#6a5aa8")
    for i in range(12):
        cart.vline(237 + i * 2, 152, 3, YL if i % 2 else "#1a1438")
        cart.vline(238 + i * 2, 152, 3, YL if i % 2 else "#1a1438")
    cart.hline(237, 155, 24, "#8a8612")
    cart.rect(250, 165, 5, 3, "#8a86a8")
    cart.hline(249, 165, 7, "#c8c4e0")
    cart.vline(242, 156, 2, "#6a5aa8")
    cart.rect(241, 158, 3, 4, "#ff5a2a")
    cart.hline(241, 158, 3, "#ffb04a")
    m.static(cart)
    m.glow(242.5, 160, 9, "#ff7a2a", "br", 2.4, 0, peak=0.8)
    for _ in range(3):
        c = Canvas()
        c.rect(251 + rng.randint(0, 2), 163, 2, 1, "#d8d0f0")
        m.wrap("rise", f'<g opacity=".6">{c.svg()}</g>', rng.uniform(2.4, 3.6), rng.uniform(0, 3), f"--d:{-rng.randint(8, 12)}px;--dx:{rng.randint(-3, 1)}px")
    cust = Look(skin=SKIN[3], hair="#3ae0d0", hair_style="bob", shirt="#1a1438", sleeves="long", pants="#2a2052", prop="phone", shoes="#f2ee2a")
    cast.stay(cust, 15, 230, 180, phone(), 7, 2)
    m.glow(233, 170, 4, CY, "br", 3, 0, peak=0.5)

    # Walkers under umbrellas.
    for i, (col, right, feet, shirt) in enumerate([(YL, True, 178, "#241c4a"), (MG, False, 179, "#1a2a4a"), (CY, True, 179, "#2a1a3a")]):
        look = Look(skin=rng.choice(SKIN), hair="#120c22", hair_style=["short", "long", "bob"][i], shirt=shirt, sleeves="long", pants="#100c26", shoes="#0a0618", prop="umbrella", extra={"umbrella": col})
        cast.walker(look, 15, feet, right, [0.12, 0.5, 0.8][i], period=1.25, gap=90, n=6, arms=(40, -10), elbows=(95, 14))

    # A delivery scooter, box on the back, and a slow ground car.
    head = m.glow_def("#d8f6ff", 0.75)
    tail = m.glow_def("#ff2a4a", 0.65)
    lights = f'<circle cx="11" cy="-14" r="6" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3.5" fill="url(#{tail})"/>'
    bk, fr = scooter(YL, lamp="#d8f6ff")
    box = Canvas()
    box.rect(-15, -20, 7, 7, "#e8e6f4")
    box.hline(-15, -20, 7, "#ffffff")
    box.rect(-13, -18, 3, 3, MG)
    bk.merge(box)
    rider = Look(skin=SKIN[0], helmet=YL, shirt="#1a1438", sleeves="long", pants="#100c26")
    sit = f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rider, 15, ride())}"/></g>'
    cast.vehicle(cast.raw("dbk", bk), [sit], cast.raw("dfr", fr), 195, False, 15, 0.3, gap=160, glow=lights)
    cast.vehicle(cast.raw("dbk", bk), [sit], cast.raw("dfr", fr), 211, True, 12, 0.75, gap=240, glow=lights)
    car = Canvas()
    car.poly([(-19, -8), (-14, -12), (6, -12), (14, -8), (19, -7), (19, -2), (-19, -2)], "#5a4aa8")
    car.hline(-13, -12, 19, "#9a8ae0")
    car.poly([(-12, -8), (-10, -11), (4, -11), (9, -8)], "#0c0824")
    car.hline(-19, -5, 39, CY)
    car.hline(-19, -2, 39, "#0c0824")
    car.rect(18, -7, 1, 2, "#d8f6ff")
    car.rect(-19, -8, 1, 3, "#ff2a4a")
    for cx in (-11, 11):
        car.ellipse(cx + 0.5, -2.5, 3.2, 3.2, "#07041a")
        car.ellipse(cx + 0.5, -2.5, 1.4, 1.4, MG)
    clights = f'<ellipse cx="0" cy="0" rx="18" ry="2.5" fill="url(#{m.glow_def(CY, 0.6)})"/><circle cx="20" cy="-6" r="6" fill="url(#{head})"/><circle cx="-20" cy="-6" r="3.5" fill="url(#{tail})"/>'
    cast.vehicle(cast.raw("car", car), [], None, 211, True, 14, 0.25, gap=300, glow=clights)

    # Rain, slanting, two depths; splashes on the road.
    m.add('<g style="animation:rnb 1.5s linear infinite" opacity=".3"><rect y="-96" width="420" height="320" fill="url(#rnb)"/></g>')
    m.add('<g style="animation:rna .62s linear infinite" opacity=".34"><rect y="-48" width="404" height="268" fill="url(#rna)"/></g>')
    for _ in range(22):
        c = Canvas()
        x, y = rng.randint(0, W - 3), rng.randint(175, 214)
        c.hline(x, y, 2, "#9ae4ff")
        m.wrap("tw", f'<g opacity=".6">{c.svg()}</g>', rng.uniform(0.5, 1.3), rng.uniform(0, 2))

    return write(s, "cyberpunk", "UIT 2077 in neon rain")


if __name__ == "__main__":
    print(build() // 1024, "KB")
