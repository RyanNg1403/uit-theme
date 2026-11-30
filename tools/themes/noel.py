import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math  # noqa: E402
import random  # noqa: E402

SNOW, SNOW_S, SNOW_D = "#f4f8ff", "#c4d6f0", "#8aa6d0"
BULBS = ["#ff4a4a", "#ffd34a", "#4ad08a", "#4aa8ff", "#ff7ac0"]


def snow_cap(c: Canvas, rng, depth: int = 2, share: float = 1.0, box=None) -> None:
    """Snow settled on every pixel of the canvas that has open sky above it."""
    tops = [(x, y) for (x, y) in c.px if (x, y - 1) not in c.px and (box is None or (box[0] <= x < box[2] and box[1] <= y < box[3]))]
    for x, y in tops:
        if rng.random() > share:
            continue
        c.set(x, y - 1, SNOW)
        c.set(x, y, SNOW if depth > 1 else SNOW_S)
        if depth > 1 and (x, y + 1) in c.px and rng.random() < 0.6:
            c.set(x, y + 1, SNOW_S)


def build() -> int:
    rng = random.Random(25)
    s = Scene(seed=25, bg="#081a34", shade="#030c1c", roll="#d8ecff")
    m = Motion(s)
    s.style(
        ".sn{animation:sn linear infinite}@keyframes sn{from{transform:translateY(-216px)}to{transform:translateY(0)}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
        ".bk{animation:bk steps(1) infinite}@keyframes bk{0%,49%{opacity:1}50%,100%{opacity:.15}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#081a34"), (50, "#0e2a4e"), (100, "#17406a"), (140, "#25587e"), (170, "#3a7090")])
    m.static(sky)
    for i in range(30):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 70), rng.choice(["#eaf4ff", "#ffffff", "#bcd8ff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Heavy snow clouds drifting.
    sky_clouds(m, rng, 5, (26, 60), (40, 70), ("#3a5a82", "#2a4870", "#1e3a5e"), 300, opacity=0.4)
    sky_clouds(m, rng, 4, (78, 112), (50, 84), ("#4a6e94", "#36587e", "#28486c"), 210, opacity=0.38, right=True)

    # Far trees, frosted.
    far = Canvas()
    for x in range(0, W, 7):
        far.ellipse(x + rng.uniform(-2, 2), 158 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#1a3a5a")
    far.rect(0, 158, W, 14, "#1a3a5a")
    snow_cap(far, rng, depth=1, share=0.7)
    m.static(far)

    # Building A's halls and Tower E, all under snow.
    win = lambda r: r.choice(["#ffd27a", "#ffe2a0", "#f6c060", "#34507a", "#ffd27a"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 20, 132, 88, 40, "#b4c8e8", "#7e98c4", "#c8584a", "#9a3e3a", win, rng, dome=("#3aa0a8", "#7ad8d0"))
    wins += hall(bld, 122, 144, 96, 28, "#a8bee0", "#7890bc", "#c05048", "#923a38", win, rng, dome=("#34949c", "#6accc4"))
    # A chimney for the smoke.
    bld.rect(90, 112, 6, 12, "#8a4a48"), bld.hline(89, 112, 8, "#6a3636")
    panes = tower_e(bld, 292, 76, 172, "#2a86a0", "#184c6e", "#3a98b0", "#c4d4ee", "#869cc4", "#dce8fa", lit=0.45, rng=rng)
    snow_cap(bld, rng, box=(0, 0, W, 150))
    # Icicles under the eaves.
    for x in list(range(18, 112, 3)) + list(range(120, 222, 3)):
        y = 133 if x < 115 else 145
        for k in range(rng.randint(1, 3)):
            bld.set(x, y + k, "#dcecff")
    # Wreaths with a red bow on each hall.
    for wx, wy in [(64, 139), (170, 150)]:
        bld.ellipse(wx, wy, 3.5, 3.5, "#2a8a4a"), bld.ellipse(wx, wy, 1.5, 1.5, "#b4c8e8"), bld.rect(wx - 1, wy + 2, 2, 2, "#e83a3a")
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#30486e")
            m.wrap("off", c.svg(), rng.uniform(26, 50), rng.uniform(0, 50))
    glint(m, panes, 24, 8)
    m.glow(326, 66, 5, "#ff4a3a", "br", 3.2, 0, peak=0.95)
    # Fairy lights down the tower's edge and along the eaves, blinking in two sets.
    for k in range(2):
        c = Canvas()
        pts = [(x, 135 + (1 if x % 8 > 3 else 0)) for x in range(20 + k * 4, 108, 8)] + [(x, 147 + (1 if x % 8 > 3 else 0)) for x in range(124 + k * 4, 218, 8)] + [(291, y) for y in range(84 + k * 5, 170, 10)]
        for i, (x, y) in enumerate(pts):
            c.set(x, y, BULBS[(i + k * 2) % 5])
        m.add(f'<g class="bk" style="animation-duration:1.6s;animation-delay:-{k * 0.8}s">{c.svg()}</g>')
    # Chimney smoke.
    for i in range(6):
        c = Canvas()
        c.rect(91 + rng.randint(0, 2), 108, 2 + i % 2, 2, "#c4d6f0")
        m.wrap("rise", c.svg(), 9, i * 1.5, f"--d:-{rng.randint(34, 48)}px;--dx:{rng.randint(10, 22)}px")

    # Roadside trees and palms, dusted white.
    trees = Canvas()
    crowns = []
    for cx in (118, 140, 196, 218):
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 166 + rng.uniform(-3, 2), rng.uniform(8, 10), rng, "#123a40", "#1c5050", "#2e7268"))
    snow_cap(trees, rng, share=0.85)
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#dcecff", share=0.04)
    for px, base, h, lean in [(44, 172, 44, 0.4), (112, 172, 34, -0.3), (280, 172, 42, -0.2)]:
        a, b = Canvas(), Canvas()
        for cv, sw in ((a, -0.05), (b, 0.05)):
            palm(cv, px, base, h, lean, "#5a5a70", "#3e3e58", "#1a4040", "#2e6a5a", sway=sw)
            snow_cap(cv, random.Random(px), depth=1, share=0.8, box=(0, 0, W, base - h + 14))
        m.xfade(a, b, rng.uniform(4, 6), rng.uniform(0, 4))

    # Snowy sidewalk, ploughed road.
    ground = Canvas()
    ground.rect(0, 172, W, 9, SNOW)
    for x in range(W):
        if rng.random() < 0.5:
            ground.set(x, 171, SNOW)
        ground.set(x, 180, SNOW_S if rng.random() < 0.7 else SNOW)
    for _ in range(30):
        ground.hline(rng.randint(0, W), rng.randint(174, 179), rng.randint(2, 6), SNOW_S)
    ground.grad(0, 181, W, H, [(181, "#27466e"), (216, "#122a4c")], step=6)
    for x in range(0, W, 24):
        ground.hline(x, 197, 12, "#5a7aa0")
    for _ in range(24):  # slush
        ground.hline(rng.randint(0, W), rng.randint(183, 215), rng.randint(2, 7), rng.choice(["#3a5a84", "#1c3a60"]))
    for x in range(0, W, 3):  # snowbank at the kerb and the near edge
        ground.vline(x, 181, rng.randint(1, 2), SNOW_S)
        ground.rect(x, 214 - rng.randint(0, 2), 3, 4, SNOW)
    lamps = [20, 84, 148, 212, 276, 340]
    for lx in lamps:
        ground.vline(lx, 150, 23, "#1a2c48")
        ground.hline(lx - 1, 149, 4, "#1a2c48")
        ground.hline(lx - 1, 148, 4, SNOW)
        ground.rect(lx + 2, 150, 2, 2, "#ffe6a0")
        for k in range(0, 20, 4):  # candy-cane ribbon
            ground.set(lx, 154 + k, "#e83a3a"), ground.set(lx, 155 + k, "#e83a3a")
    m.static(ground)
    for lx in lamps:
        m.glow(lx + 3, 151, 10, "#ffd27a", "br", rng.uniform(5, 8), rng.uniform(0, 8), peak=0.6)
        ref = Canvas()
        for y in range(184, 212, 2):
            ref.hline(lx + 2 + rng.randint(-1, 1), y, rng.randint(1, 3), "#b09a80")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))
    # String lights sagging from lamp to lamp.
    wire = Canvas()
    sets = [Canvas(), Canvas(), Canvas()]
    n = 0
    for a, b in zip(lamps, lamps[1:]):
        if 230 < (a + b) / 2 < 270:
            continue  # the big tree stands here
        for x in range(a + 1, b):
            t = (x - a) / (b - a)
            y = 153 + round(7 * 4 * t * (1 - t))
            wire.set(x, y, "#16263e")
            if (x - a) % 6 == 3:
                sets[n % 3].rect(x, y + 1, 1, 2, BULBS[n % 5])
                n += 1
    m.static(wire)
    for k, c in enumerate(sets):
        m.wrap("tw", c.svg(), 1.8, k * 1.2)

    # The big tree on the plaza.
    tx, tb, th = 250, 174, 62
    tree = Canvas()
    tree.rect(tx - 2, tb - 5, 5, 6, "#5a3a2a")
    tiers = 6
    for t in range(tiers):
        y0 = tb - 6 - th + 8 + t * (th - 8) / tiers
        hh = (th - 8) / tiers + 5
        half = 5 + t * 3.3
        tree.poly([(tx + 0.5, y0 - 3), (tx + 0.5 + half, y0 + hh), (tx + 0.5 - half, y0 + hh)], "#1a6a48")
        tree.poly([(tx + 0.5, y0 - 3), (tx + 0.5 - half * 0.25, y0 + hh), (tx + 0.5 - half, y0 + hh)], "#248a58")
        for x in range(int(tx - half), int(tx + half) + 1, 2):
            tree.set(x, int(y0 + hh) - 1, "#0e4a36")
    body = set(tree.px)
    snow_cap(tree, rng, depth=1, share=0.45)
    # Garlands and baubles.
    for t in range(1, tiers):
        yb = tb - 6 - th + 8 + t * (th - 8) / tiers + 3
        half = 3 + t * 3.1
        for x in range(int(tx - half), int(tx + half) + 1):
            y = int(yb + (x - (tx - half)) * 0.28)
            if (x, y) in body and x % 2:
                tree.set(x, y, "#ffd34a")
    m.static(tree)
    spots = [p for p in sorted(body) if p[1] < tb - 8 and rng.random() < 0.075]
    for k in range(3):
        c = Canvas()
        for i, (x, y) in enumerate(spots[k::3]):
            c.set(x, y, BULBS[(i + k) % 5])
        m.add(f'<g class="bk" style="animation-duration:{1.2 + k * 0.5}s;animation-delay:-{k * 0.4}s">{c.svg()}</g>')
    star = Canvas()
    sy = tb - th - 3
    star.vline(tx, sy - 3, 7, "#ffe680"), star.hline(tx - 3, sy, 7, "#ffe680"), star.rect(tx - 1, sy - 1, 3, 3, "#fff6c4")
    star.set(tx - 2, sy - 2, "#ffd34a"), star.set(tx + 2, sy - 2, "#ffd34a"), star.set(tx - 2, sy + 2, "#ffd34a"), star.set(tx + 2, sy + 2, "#ffd34a")
    m.glow(tx + 0.5, sy + 0.5, 12, "#ffe680", "br", 2.4, 0, peak=0.8)
    m.static(star)
    m.glow(tx, tb - 26, 34, "#ffd27a", "br", 5, 1, peak=0.16)
    # Presents under it.
    gifts = Canvas()
    for gx, gw, gh, col, rib in [(228, 6, 5, "#e83a3a", "#ffd34a"), (235, 5, 4, "#3a8ad8", "#ffffff"), (262, 6, 6, "#2a9a5a", "#e83a3a"), (269, 5, 4, "#ffd34a", "#e83a3a"), (241, 4, 3, "#ff7ac0", "#ffffff")]:
        gifts.rect(gx, 178 - gh, gw, gh, col), gifts.vline(gx + gw // 2, 178 - gh, gh, rib), gifts.hline(gx, 178 - gh, gw, mix(col, "#ffffff", 0.4))
    m.static(gifts)

    # A snowman in a nón lá, by the second hall.
    sm = Canvas()
    sx, sf = 131, 180
    sm.ellipse(sx, sf - 5, 6, 5.5, SNOW), sm.ellipse(sx, sf - 13, 4.5, 4, SNOW), sm.ellipse(sx, sf - 19.5, 3.4, 3.2, SNOW)
    for (x, y), col in list(sm.px.items()):
        if x > sx + 1 and (x - sx) + (y - (sf - 12)) * 0.2 > 3:
            sm.set(x, y, SNOW_S)
    for (x, y) in list(sm.px):
        if any((x + dx, y + dy) not in sm.px for dx, dy in ((1, 0), (-1, 0), (0, 1))):
            sm.set(x, y, SNOW_D)
    sm.poly([(sx - 7, sf - 21), (sx, sf - 27), (sx + 7, sf - 21)], "#e8d08a"), sm.hline(sx - 7, sf - 21, 14, "#b89a54"), sm.line(sx, sf - 27, sx + 6, sf - 21.5, "#c8b06a")
    sm.set(sx - 2, sf - 20, "#1a2238"), sm.set(sx + 1, sf - 20, "#1a2238"), sm.hline(sx - 1, sf - 18, 3, "#ff8a3a")
    sm.hline(sx - 4, sf - 16, 8, "#e83a3a"), sm.vline(sx + 2, sf - 16, 5, "#c82a2a")
    sm.set(sx, sf - 13, "#1a2238"), sm.set(sx, sf - 10, "#1a2238")
    sm.line(sx - 5, sf - 13, sx - 10, sf - 17, "#5a3a2a"), sm.line(sx + 5, sf - 13, sx + 10, sf - 18, "#5a3a2a")
    m.static(sm)

    cast = Cast(m, "n")
    # Bundled-up students: beanies, long coats.
    coats = [("#c8323a", "#f4f8ff"), ("#2a8a5a", "#e83a3a"), ("#e8b830", "#3a5ab0"), ("#f4f8ff", "#c8323a"), ("#3a6ad0", "#ffd34a")]
    for i, ((coat, hat), right, style) in enumerate(zip(coats[:4], [True, False, True, False, True], ["short", "long", "bob", "pony", "short"])):
        look = Look(skin=rng.choice(SKIN), hair=rng.choice(HAIR), hair_style=style, helmet=hat, shirt=coat, sleeves="long", pants=rng.choice(["#22304e", "#2a2a44"]), shoes="#3a2a2a", bag=rng.choice(["#b04a3a", "#222838", None]))
        cast.walker(look, rng.choice([14, 15]), 178, right, i / 4 + rng.uniform(0, 0.1), period=1.2, gap=60)
    # Two friends admiring the tree, one taking a photo.
    cast.stay(Look(skin=SKIN[3], hair=HAIR[0], hair_style="long", helmet="#e83a3a", shirt="#f4f8ff", sleeves="long", skirt="#c8323a", pants="#22304e", prop="phone"), 15, 222, 179, phone(), 6, 0)
    cast.stay(Look(skin=SKIN[1], hair=HAIR[1], helmet="#2a8a5a", shirt="#3a5ab0", sleeves="long", pants="#22263e"), 15, 213, 180, wave(), 1.6, 0.4)

    # Scooters in the slush, one bringing a little pine home.
    head = m.glow_def("#fff2b8", 0.7)
    tail = m.glow_def("#ff3b30", 0.6)
    lights = f'<circle cx="11" cy="-14" r="5" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3" fill="url(#{tail})"/>'
    pine = Canvas()
    pine.rect(-15, -12, 4, 3, "#8a4a3a")
    for i in range(14):
        half = 1 + (i % 5) * 1.1 + i * 0.12
        pine.hline(int(-13 - half), -27 + i, int(2 * half) + 1, "#1a6a48" if i % 5 else "#248a58")
    pine.set(-13, -28, "#ffe680"), pine.set(-15, -20, "#ff4a4a"), pine.set(-11, -16, "#ffd34a"), pine.set(-12, -23, "#4aa8ff")
    for i, (col, feet, right, dur, carry) in enumerate([("#c83a3a", 194, False, 24, True), ("#e8e8f4", 208, True, 19, False), ("#2a5ab0", 194, False, 27, False), ("#2a9a5a", 208, True, 23, False)]):
        bk, fr = scooter(col)
        rid = Look(skin=rng.choice(SKIN), helmet=rng.choice(["#f4f4fa", "#c83a3a", "#ffd34a"]), shirt=rng.choice(["#3a5ab0", "#c8323a", "#e8e8f4"]), sleeves="long", pants="#22263e")
        people = ([f'<use href="#{cast.raw("pine", pine)}"/>'] if carry else []) + [f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rid, 15, ride())}"/></g>']
        cast.vehicle(cast.raw(f"sb{col}", bk), people, cast.raw(f"sf{col}", fr), feet, right, dur, i / 4 + rng.uniform(0, 0.15), gap=120, glow=lights)

    # Snow, three depths, falling over everything.
    for size, count, dur, sway, op in [(1, 170, 26, 9, 0.65), (1, 120, 17, 6, 0.9), (2, 60, 11, 4.5, 1)]:
        c = Canvas()
        for _ in range(count):
            x, y = rng.randint(0, W - 1), rng.randint(0, H - 1)
            if size == 2 and W * 0.28 < x < W * 0.72 and y < 150 and rng.random() < 0.6:
                continue
            c.rect(x, y, size, 1, SNOW)
            if size == 2:
                c.set(x, y + 1, SNOW), c.set(x + 1, y - 1, SNOW_S)
        s.defs.append(f'<g id="sn{dur}">{c.svg()}</g>')
        m.add(f'<g opacity="{op}"><g {m.st("sw", sway, rng.uniform(0, sway))}><g {m.st("sn", dur, rng.uniform(0, dur))}><use href="#sn{dur}"/><use href="#sn{dur}" y="216"/></g></g></g>')

    return write(s, "noel", "snow over UIT at Christmas")


if __name__ == "__main__":
    print(build() // 1024, "KB")
