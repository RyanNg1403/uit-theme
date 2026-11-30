import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

WOOD, WOOD_D, WOOD_L, INK = "#b47a48", "#8a5630", "#d49a62", "#3a2416"


def outline(c: Canvas, col: str = INK) -> Canvas:
    pts = set(c.px)
    for x, y in pts:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in pts:
                c.px.setdefault((x + dx, y + dy), col)
    return c


def mesa(c: Canvas, x0: int, x1: int, top: int, base: int, rng: random.Random, face: str, shade: str, cap: str) -> None:
    """A flat-topped butte with stepped sides and strata."""
    for y in range(top, base):
        t = (y - top) / (base - top)
        inset = round((1 - t) ** 2 * 10) + (3 if int(t * 5) % 2 else 0)
        for x in range(x0 + inset, x1 - inset):
            col = cap if y < top + 3 else (shade if x > x1 - inset - (x1 - x0) * 0.3 else face)
            if (y - top) % 9 == 5:
                col = shade
            c.set(x, y, col)
    for _ in range(12):
        x = rng.randint(x0 + 12, x1 - 12)
        c.vline(x, top + rng.randint(4, 14), rng.randint(6, 20), shade)


def saguaro(c: Canvas, x: int, base: int, h: int, arms=((-1, 0.45, 0.3), (1, 0.6, 0.35))) -> None:
    g, gl, gd = "#4f9a6a", "#86c88a", "#2f6a4a"
    c.rect(x - 2, base - h, 5, h, g)
    c.vline(x - 1, base - h + 1, h - 1, gl)
    c.vline(x + 2, base - h + 1, h - 1, gd)
    c.hline(x - 1, base - h - 1, 3, g)
    for d, at, ln in arms:
        ay = base - round(h * at)
        for k in range(1, 6):
            c.rect(x + d * (2 + k) - (0 if d > 0 else 0), ay, 1, 3, g)
        ax = x + d * 7
        c.rect(ax - 1, ay - round(h * ln), 3, round(h * ln) + 3, g)
        c.vline(ax - 1, ay - round(h * ln) + 1, round(h * ln), gl)
        c.hline(ax, ay - round(h * ln) - 1, 1, g)
    c.set(x, base - h - 2, "#f08aa0")


def storefront(c: Canvas, x: int, w: int, base: int, sign_h: int, awning: tuple[str, str], door_x: int) -> None:
    """A wooden false front, porch awning and posts across the foot of a hall."""
    top = base - 20
    # False-front parapet with a blank sign board.
    c.rect(x + 6, top - sign_h, w - 12, sign_h, WOOD)
    c.hline(x + 6, top - sign_h, w - 12, WOOD_L)
    c.rect(x + 4, top - sign_h - 2, w - 8, 2, WOOD_D)
    c.rect(x + 14, top - sign_h + 3, w - 28, sign_h - 6, "#f2e2b8")
    c.hline(x + 14, top - 4, w - 28, "#c8b488")
    mx, my = x + w // 2, top - sign_h + sign_h // 2
    for k in range(3):
        c.hline(mx - 2 + k, my - 2 + k, 5 - 2 * k, "#c8442e"), c.hline(mx - 2 + k, my + 2 - k, 5 - 2 * k, "#c8442e")
    c.hline(mx - 14, my, 8, "#8a5630"), c.hline(mx + 7, my, 8, "#8a5630")
    # Plank wall.
    c.rect(x, top, w, 20, WOOD)
    for xx in range(x, x + w, 4):
        c.vline(xx, top, 20, WOOD_D)
    # Windows with turquoise shutters.
    for wx in (x + 8, x + w - 20):
        if abs(wx - door_x) > 12:
            c.rect(wx, top + 8, 12, 8, "#3a5a66")
            c.rect(wx + 1, top + 9, 4, 6, "#ffe6a8")
            c.rect(wx - 2, top + 8, 2, 8, "#3aa8a0"), c.rect(wx + 12, top + 8, 2, 8, "#3aa8a0")
    # Doorway (the swinging doors are animated on top).
    c.rect(door_x, top + 6, 12, 14, "#2a1a14")
    # Awning in stripes, posts.
    for i, xx in enumerate(range(x - 2, x + w + 2, 4)):
        c.rect(xx, top, 4, 5, awning[i % 2])
    c.hline(x - 2, top + 5, w + 4, WOOD_D)
    for xx in range(x, x + w + 1, (w) // 4):
        c.vline(min(xx, x + w - 1), top + 6, 16, WOOD_D)


def horse(tail: int, head: int) -> Canvas:
    """A chestnut horse standing, facing left, hooves on y=0; about 34 long."""
    c = Canvas()
    b, bl, bd, mane = "#9a5a2e", "#c07a42", "#6e3c1c", "#2e1c14"
    for x, col in ((-8, bd), (9, bd)):
        c.rect(x, -11, 2, 11, col)
    c.ellipse(1, -16, 13, 6, b)
    c.ellipse(0, -19, 10, 2.4, bl)
    for x in (-11, 6):
        c.rect(x, -12, 2, 12, b)
        c.rect(x, -5, 2, 1, bl)
        c.rect(x - 1, -1, 3, 1, mane)
    # Neck and head.
    c.poly([(-9, -20), (-17, -30 + head), (-12, -31 + head), (-4, -19)], b)
    c.poly([(-17, -31 + head), (-25, -25 + head), (-23, -22 + head), (-14, -26 + head)], b)
    c.poly([(-25, -25 + head), (-27, -22 + head), (-23, -21 + head)], bd)
    c.poly([(-13, -32 + head), (-12, -35 + head), (-10, -31 + head)], b)
    # Saddle and blanket.
    c.rect(-3, -23, 9, 3, "#3aa8a0")
    c.rect(-2, -25, 7, 3, "#5a3420")
    outline(c)
    # Mane, tail, eye.
    c.line(-10, -31 + head, -5, -21, mane)
    c.line(-11, -30 + head, -6, -21, mane)
    for i in range(12):
        c.set(14 + i * 0.25 + tail * i / 6, -18 + i, mane)
        c.set(15 + i * 0.25 + tail * i / 6, -18 + i, mane)
    c.set(-19, -28 + head, "#1a1010")
    c.line(-24, -23 + head, -10, -22, "#3a2416")  # rein to the rail
    return c


def tumbleweed(rot: int) -> Canvas:
    c = Canvas()
    rnd = random.Random(5)
    for i in range(34):
        a = rnd.uniform(0, math.tau) + rot * math.pi / 4
        r = rnd.uniform(1.5, 6)
        b = a + rnd.uniform(0.8, 2.2)
        c.line(math.cos(a) * r, -6 + math.sin(a) * r, math.cos(b) * 6, -6 + math.sin(b) * 6, rnd.choice(["#a8824a", "#c8a468", "#7a5a30"]))
    return c


def hat(c: Canvas, x: float, top: int, crown: str, band: str, facing: int) -> None:
    c.rect(x - 2, top - 3, 5, 3, crown)
    c.hline(x - 2, top - 1, 5, band)
    c.hline(x - 5 + facing, top, 10, crown)
    c.set(x - 5 + facing, top - 1, crown), c.set(x + 4 + facing, top - 1, crown)


def build() -> int:
    rng = random.Random(83)
    s = Scene(seed=83, bg="#f6e2b0", shade="#f2dfb4", roll="#ffffff", scan_opacity=0.08)
    m = Motion(s)
    s.style(
        ".spin{animation:spin 2.4s steps(16) infinite;transform-box:fill-box;transform-origin:50% 50%}@keyframes spin{to{transform:rotate(360deg)}}",
        ".roll8{animation:spin 1.6s steps(8) infinite;transform-box:fill-box;transform-origin:50% 50%}",
        ".heat{animation:heat 3s ease-in-out infinite alternate}@keyframes heat{from{transform:translateX(-3px);opacity:.25}to{transform:translateX(3px);opacity:.5}}",
        ".circle{animation:circle linear infinite}@keyframes circle{0%{transform:translate(0,0)}25%{transform:translate(26px,-8px)}50%{transform:translate(52px,0)}75%{transform:translate(26px,8px)}100%{transform:translate(0,0)}}",
        ".puff{animation:puff ease-out infinite}@keyframes puff{0%{transform:translate(0,0) scale(.4);opacity:0}15%{opacity:.7}100%{transform:translate(14px,-7px) scale(1.5);opacity:0}}.puff{transform-box:fill-box;transform-origin:50% 100%}",
        ".door{animation:door 11s ease-in-out infinite}@keyframes door{0%,78%,100%{opacity:0}82%,92%{opacity:1}}",
        ".twitch{animation:twitch 6s steps(1) infinite}@keyframes twitch{0%,88%{transform:translateY(0)}90%,94%{transform:translateY(-1px)}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#8cd0cc"), (45, "#b6e0d0"), (95, "#eeeac0"), (140, "#fbdc9c"), (168, "#f8c486")])
    m.static(sky)
    # High-noon sun on the right, pulsing with the heat.
    m.glow(250, 26, 46, "#fff6c8", "br", 5, 0, peak=0.9)
    sun = Canvas()
    sun.ellipse(250, 26, 9, 9, "#fffbe6")
    m.static(sun)
    sky_clouds(m, rng, 3, (30, 60), (14, 24), ("#ffffff", "#fbf2dc", "#ecd8b0"), 480, opacity=0.8)

    # Vultures wheeling over the left butte and beside the tower.
    for vx, vy, dur, n in ((30, 34, 16, 2), (318, 24, 21, 1)):
        for k in range(n):
            a, b = Canvas(), Canvas()
            x, y = vx + k * 14, vy + k * 7
            for cv, wing in ((a, -2), (b, 1)):
                cv.hline(x - 1, y, 3, "#3a2a26")
                cv.line(x - 1, y, x - 6, y + wing, "#3a2a26")
                cv.line(x + 1, y, x + 6, y + wing, "#3a2a26")
                cv.set(x, y + 1, "#c84a3a")
            m.add(f'<g {m.st("circle", dur + k * 3, k * 5.5)}><g class="la" style="animation-duration:1.6s">{a.svg()}</g><g class="lb" style="animation-duration:1.6s;animation-delay:-.8s">{b.svg()}</g></g>')

    # Buttes and mesas at the sides, low dunes between.
    far = Canvas()
    mesa(far, -10, 74, 96, 172, rng, "#d88a5a", "#b86a44", "#eaa878")
    mesa(far, 80, 118, 128, 172, rng, "#dc9462", "#be744c", "#eeb080")
    mesa(far, 250, 400, 116, 172, rng, "#d88a5a", "#b86a44", "#eaa878")
    for x in range(100, 270, 10):
        far.ellipse(x + rng.uniform(-3, 3), 170, rng.uniform(10, 16), rng.uniform(4, 8), "#e8b078")
    m.static(far)
    m.add('<g class="heat" fill="#fff6dc"><rect x="100" y="150" width="170" height="1"/><rect x="120" y="155" width="130" height="1"/><rect x="90" y="161" width="190" height="1"/></g>')

    # The halls refaced as a saloon and a general store, domes still showing; Tower E with
    # a water tank and a wind pump on the roof.
    win = lambda r: r.choice(["#5a7a80", "#ffe6a8", "#5a7a80"])  # noqa: E731
    bld = Canvas()
    hall(bld, 16, 138, 86, 34, "#e6c494", "#c49a68", "#b8562e", "#8e3e20", win, rng, dome=("#3aa8a0", "#8adcd0"))
    hall(bld, 128, 144, 82, 28, "#ecd0a2", "#c8a070", "#a84e2a", "#823a1e", win, rng, dome=("#3aa8a0", "#8adcd0"))
    storefront(bld, 16, 86, 172, 12, ("#c8442e", "#f6ead0"), 52)
    storefront(bld, 128, 82, 172, 10, ("#3aa8a0", "#f6ead0"), 164)
    panes = tower_e(bld, 292, 70, 172, "#8ed8d0", "#3a9aa0", "#b0e6de", "#ecd4a8", "#c4a276", "#fbf0d8")
    # Clock on the service slab.
    bld.ellipse(299.5, 84.5, 5, 5, "#fbf0d8")
    bld.ellipse(299.5, 84.5, 4, 4, "#fffbe6")
    bld.vline(299, 81, 4, INK), bld.hline(299, 84, 3, INK)
    # Water tank on stilts.
    for xx in (312, 318, 325, 331):
        bld.vline(xx, 55, 11, WOOD_D)
    bld.line(312, 65, 331, 56, WOOD_D)
    bld.rect(310, 40, 24, 15, WOOD)
    for xx in range(310, 334, 3):
        bld.vline(xx, 40, 15, WOOD_D)
    bld.hline(310, 44, 24, "#5a4a44"), bld.hline(310, 51, 24, "#5a4a44")
    bld.poly([(308, 40), (322, 33), (336, 40)], "#8e3e20")
    # Wind pump tower.
    for k in range(22):
        bld.set(350 - k * 0.14, 64 - k, WOOD_D)
        bld.set(356 + k * 0.14, 64 - k, WOOD_D)
    for y in (48, 56, 62):
        bld.hline(348, y, 10, WOOD_D)
    bld.poly([(356, 42), (366, 39), (366, 45)], "#c8442e")  # vane
    m.static(bld)
    glint(m, panes, 20, 5)
    blades = "".join(f'<path d="M353 42L{353 + 9 * math.cos(a):.1f} {42 + 9 * math.sin(a):.1f}L{353 + 9 * math.cos(a + 0.34):.1f} {42 + 9 * math.sin(a + 0.34):.1f}z"/>' for a in [i * math.tau / 8 for i in range(8)])
    m.add(f'<g class="spin" fill="#f6ead0" stroke="#8a5630" stroke-width=".4"><circle cx="353" cy="42" r="9.5" fill="none" stroke="none"/>{blades}</g><rect x="352" y="41" width="2" height="2" fill="#3a2416"/>')

    # Swinging saloon doors, now and then pushed open.
    for dx in (52, 164):
        shut, opened = Canvas(), Canvas()
        for cv, wds in ((shut, (5, 5)), (opened, (2, 2))):
            cv.rect(dx + 1, 162, wds[0], 7, WOOD_L)
            cv.rect(dx + 11 - wds[1], 162, wds[1], 7, WOOD_L)
            cv.hline(dx + 1, 164, wds[0], WOOD_D), cv.hline(dx + 11 - wds[1], 164, wds[1], WOOD_D)
        m.static(shut)
        dark = Canvas()
        dark.rect(dx + 1, 162, 10, 7, "#2a1a14")
        m.add(f'<g class="door" style="animation-delay:-{dx / 20:.1f}s">{dark.svg()}{opened.svg()}</g>')

    # Boardwalk and the dusty street.
    g = Canvas()
    g.rect(0, 172, W, 7, "#c89460")
    g.hline(0, 172, W, "#e2b47c")
    g.hline(0, 178, W, WOOD_D)
    for x in range(0, W, 9):
        g.vline(x, 173, 5, "#a87444")
    g.grad(0, 179, W, H, [(179, "#f0cf94"), (198, "#e6bd80"), (216, "#d8a868")], step=5)
    for _ in range(46):
        g.hline(rng.randint(0, W - 6), rng.randint(183, 214), rng.randint(2, 7), rng.choice(["#d2a468", "#f8dcA8".lower(), "#c4925a"]))
    for x in range(0, W, 3):  # wagon ruts
        g.set(x, 204 + round(1.5 * math.sin(x / 40)), "#c4925a")
        g.set(x, 209 + round(1.5 * math.sin(x / 40 + 1)), "#c4925a")
    # Barrels, crates and a trough on the boardwalk.
    for bx in (8, 108, 216):
        g.rect(bx, 163, 7, 9, WOOD_D)
        g.vline(bx + 1, 163, 9, WOOD_L)
        g.hline(bx, 165, 7, "#5a4a44"), g.hline(bx, 169, 7, "#5a4a44")
    g.rect(118, 166, 7, 6, "#d49a62"), g.hline(118, 166, 7, WOOD_D), g.vline(121, 166, 6, WOOD_D)
    # Hitching rail.
    g.hline(226, 172, 52, WOOD_D)
    g.hline(226, 171, 52, WOOD_L)
    for xx in (227, 252, 276):
        g.rect(xx, 171, 2, 10, WOOD_D)
    g.rect(280, 175, 12, 5, "#7a5a44")
    g.hline(281, 176, 10, "#6ac0d0")
    cact = Canvas()
    saguaro(cact, 116, 172, 30)
    saguaro(cact, 286, 172, 22, arms=((1, 0.5, 0.3),))
    saguaro(cact, 378, 182, 26)
    saguaro(cact, 5, 214, 30, arms=((1, 0.5, 0.35),))
    for x, y in ((140, 213), (330, 214), (364, 212), (60, 214)):
        for k in range(-3, 4):
            cact.line(x, y, x + k * 2, y - 5 + abs(k), "#7a9a5a" if k % 2 else "#a8b46a")
    g.merge(cact)
    m.static(g)

    cast = Cast(m, "w")
    # A horse and a scooter hitched side by side at the rail.
    for hx, hd in ((246, 0),):
        a, b = horse(0, 0), horse(2, 1)
        m.add(f'<g transform="translate({hx} 188)"><ellipse cx="0" cy="0" rx="15" ry="1.6" fill="#b88a50" opacity=".6"/><g {m.st("xa", 3.6, 0)}>{a.svg(clip=False)}</g><g {m.st("xb", 3.6, 0)}>{b.svg(clip=False)}</g></g>')
    bk, fr = scooter("#3aa8a0")
    m.add(f'<g transform="translate(272 187) scale(-1 1)"><ellipse cx="0" cy="0" rx="13" ry="1.4" fill="#b88a50" opacity=".6"/><use href="#{cast.raw("sb", bk)}"/><use href="#{cast.raw("sf", fr)}"/></g>')
    m.add('<path stroke="#3a2416" stroke-width=".6" d="M262 174L259 172"/>')

    # The duel: two figures at either end of the street, hands by their holsters.
    def gunslinger(x: int, facing: int, shirt: str, poncho: tuple[str, str], hatc: tuple[str, str], skin: str, delay: float) -> None:
        feet, h = 204, 19
        look = Look(skin=skin, hair=HAIR[1], shirt=shirt, sleeves="long", pants="#5a4634", shoes="#3a2416")
        poses = [Pose(arms=(16, -10), elbows=(34, 24), legs=(8, -8), blink=i == 5) for i in range(8)]
        poses[7] = Pose(arms=(24, -10), elbows=(50, 24), legs=(8, -8))
        m.add(f'<ellipse cx="{x}" cy="{feet}" rx="7" ry="1.4" fill="#b88a50" opacity=".7"/>')
        cast.stay(look, h, x, feet, poses, 5, delay, facing=facing)
        o = Canvas()
        top = feet - h
        px = x + facing * 0.5
        o.poly([(px - 4, top + 6), (px + 4, top + 6), (px + 6, top + 13), (px - 6, top + 13)], poncho[0])
        o.hline(px - 5, top + 10, 11, poncho[1])
        o.hline(px - 6, top + 12, 12, poncho[1])
        o.set(px - 6, top + 13, poncho[0]), o.set(px + 5, top + 13, poncho[0])
        hat(o, px, top + 1, hatc[0], hatc[1], facing)
        o.rect(px - facing * 4 - 1, top + 12, 2, 3, "#2a1a14")  # holster
        m.add(o.svg())

    gunslinger(34, 1, "#e6dcc4", ("#c8442e", "#f2c04a"), ("#5a3a22", "#c8442e"), SKIN[1], 0)
    gunslinger(338, -1, "#3a3a44", ("#3aa8a0", "#f6ead0"), ("#2a2226", "#c8c8d0"), SKIN[3], 2.3)

    # The sheriff leaning by a porch post, a shopkeeper in the doorway, a passer-by.
    sheriff = Look(skin=SKIN[2], hair=HAIR[3], shirt="#8a6a4a", sleeves="long", pants="#3a4a5a", shoes="#3a2416")
    cast.stay(sheriff, 17, 100, 178, [Pose(arms=(30, 30), elbows=(100, 100), lean=-3, legs=(10, -4), blink=i == 3) for i in range(6)], 6, 1, facing=1)
    so = Canvas()
    hat(so, 100, 162, "#d8c08a", "#5a3a22", 1)
    so.set(101, 169, "#ffd34a")
    m.add(so.svg())
    keeper = Look(skin=SKIN[0], hair=HAIR[0], hair_style="bob", shirt="#f6ead0", pants="#7a4a3a", skirt="#c8442e")
    cast.stay(keeper, 16, 148, 178, wave(), 1.6, 0, facing=1)
    drifter = Look(skin=SKIN[1], hair=HAIR[2], helmet="#b8905a", shirt="#c8442e", sleeves="long", pants="#4a5a7a", shoes="#3a2416", bag="#8a5630")
    cast.walker(drifter, 16, 190, True, 0.45, period=1.2, gap=120)
    rider = Look(skin=SKIN[3], hair=HAIR[0], helmet="#d8c08a", shirt="#f6ead0", sleeves="long", pants="#3a4a5a")
    sb2, sf2 = scooter("#c8442e")
    cast.vehicle(cast.raw("sb2", sb2), [f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rider, 15, ride())}"/></g>'], cast.raw("sf2", sf2), 213, False, 26, 0.3, gap=420)

    # Tumbleweeds rolling through, dust puffs, drifting grit.
    frames = "".join(f'<g style="opacity:0;animation:fr8 1.2s steps(1,end) infinite;animation-delay:{round(i * 0.15 - 1.2, 2)}s">{tumbleweed(i).svg(clip=False)}</g>' for i in range(8))
    s.style("@keyframes fr8{0%,12.5%{opacity:1}12.501%,100%{opacity:0}}@media (prefers-reduced-motion: reduce){.tw0{opacity:1!important}}")
    for y, dur, delay in ((197, 24, 3), (211, 31, 17)):
        m.add(f'<g transform="translate(-20 {y})">')
        m.keyframed(f'<g class="bob" style="animation-duration:.45s">{frames}</g>', "0%{transform:translateX(0)}70%,100%{transform:translateX(430px)}", dur, delay)
        m.add("</g>")
    for _ in range(9):
        x, y = rng.randint(10, W - 20), rng.randint(186, 212)
        m.add(f'<ellipse {m.st("puff", rng.uniform(4, 8), rng.uniform(0, 8))} cx="{x}" cy="{y}" rx="4" ry="2" fill="#f8e2b4"/>')
    for _ in range(10):
        c = Canvas()
        c.set(rng.randint(0, W), rng.randint(150, 210), "#fff2d0")
        m.wrap("mote", c.svg(), rng.uniform(7, 13), rng.uniform(0, 13), f"--d:-{rng.randint(6, 18)}px;--dx:{rng.randint(30, 60)}px")

    return write(s, "western", "high noon on the UIT main road, light")


if __name__ == "__main__":
    print(build() // 1024, "KB")
