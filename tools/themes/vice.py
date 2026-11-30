"""Vice Campus: UIT in a Miami-sunset key. Palms, neon, a low sun, fast cars."""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

import math
import random


def sports_car(body: str, glass: str = "#2a1a4a", roof: bool = True) -> Canvas:
    """A low wedge facing right, wheels on y 0, about 36px long."""
    c = Canvas()
    dark, light = mix(body, "#12061e", 0.45), mix(body, "#ffffff", 0.5)
    c.poly([(-18, -7), (-15, -10), (-4, -10), (6, -10), (13, -8), (18, -7), (18, -2), (-18, -2)], body)
    c.hline(-17, -3, 35, dark)
    c.hline(-14, -10, 20, light)
    c.hline(7, -8, 9, light)
    if roof:
        c.poly([(-9, -10), (-5, -14), (3, -14), (8, -10)], body)
        c.poly([(-7, -10), (-4, -13), (2, -13), (6, -10)], glass)
        c.hline(-4, -14, 7, light)
        c.vline(-1, -13, 3, body)
        c.set(3, -12, mix(glass, "#ffffff", 0.6))
        c.set(4, -11, mix(glass, "#ffffff", 0.6))
    else:
        # Open top: a raked windscreen, the seat backs, the driver.
        c.line(5, -10, 2, -14, mix(glass, "#ffffff", 0.55))
        c.line(6, -10, 3, -14, glass)
        c.rect(-9, -12, 3, 2, "#3a1a2a")
        c.rect(-3, -12, 2, 2, "#3a1a2a")
        c.rect(-2, -15, 3, 3, "#e0a982")
        c.hline(-3, -16, 4, "#1a1626")
        c.set(-3, -15, "#1a1626")
        c.rect(-3, -12, 4, 2, "#ffffff")
        c.hline(-6, -17, 2, "#ffd34a")
        c.rect(-8, -16, 3, 3, "#d39a74")
        c.hline(-9, -17, 4, "#ffd34a")
        c.vline(-9, -16, 4, "#ffd34a")
        c.rect(-9, -12, 4, 2, "#ff4a9a")
    c.rect(-18, -9, 2, 1, dark)  # spoiler lip
    c.rect(17, -7, 1, 2, "#fff2b8")
    c.rect(-18, -7, 1, 2, "#ff3b30")
    c.hline(-6, -6, 10, dark)
    for cx in (-11, 11):
        c.ellipse(cx + 0.5, -2.5, 3.4, 3.4, "#14101c")
        c.ellipse(cx + 0.5, -2.5, 1.8, 1.8, "#8a86a0")
        c.set(cx, -3, "#e8e4f4")
    return c


def flamingo(c: Canvas, x: int, y: int, down: bool, flip: bool = False) -> None:
    """Standing on one leg, feet on y; `down` dips the head to preen."""
    f = -1 if flip else 1
    pink, hot, deep = "#ff8ab8", "#ff5a9a", "#d83a7a"
    c.vline(x, y - 6, 7, deep)
    c.set(x + f, y - 5, deep)
    c.set(x + 2 * f, y - 6, deep)
    c.ellipse(x + 0.5, y - 8.5, 3.6, 2.4, pink)
    c.hline(x - 2, y - 7, 5, hot)
    c.set(x - 3 * f, y - 8, hot)
    c.set(x - 4 * f, y - 7, deep)
    if down:
        c.set(x + 3 * f, y - 10, pink)
        c.set(x + 4 * f, y - 11, pink)
        c.set(x + 5 * f, y - 11, pink)
        c.set(x + 5 * f, y - 10, pink)
        c.set(x + 4 * f, y - 9, pink)
        c.set(x + 3 * f, y - 8, "#fff0f6")
        c.set(x + 2 * f, y - 8, "#1a1020")
    else:
        for i in range(5):
            c.set(x + 3 * f + (f if 0 < i < 4 else 0), y - 10 - i, pink)
        c.set(x + 4 * f, y - 15, pink)
        c.set(x + 5 * f, y - 15, "#fff0f6")
        c.set(x + 6 * f, y - 14, "#1a1020")


def build() -> int:
    rng = random.Random(86)
    s = Scene(seed=86, bg="#1e0a44", shade="#0e0424", roll="#ffb0d8")
    m = Motion(s)
    s.style(
        ".neon{animation:neon ease-in-out infinite alternate}@keyframes neon{0%{opacity:.45}60%{opacity:1}70%{opacity:.7}100%{opacity:1}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.8}}",
        ".swp{animation:swp 7s ease-in-out infinite alternate}@keyframes swp{from{transform:rotate(-20deg)}to{transform:rotate(16deg)}}",
    )
    HZ = 150  # the water's horizon

    sky = Canvas()
    sky.grad(0, 0, W, HZ, [(0, "#1e0a44"), (34, "#4a1470"), (66, "#8e2290"), (94, "#d83a8e"), (118, "#ff6a7e"), (136, "#ff9a5e"), (150, "#ffc86a")], step=7)
    m.static(sky)

    for _ in range(26):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 52), rng.choice(["#ffe6f6", "#ffffff", "#c8f4ff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # The sun: huge, low, cut by widening slits.
    sun = Canvas()
    scx, scy, sr = 192, 136, 31
    for y in range(scy - sr, HZ):
        t = (y - (scy - sr)) / (2 * sr)
        if t > 0.42 and (y - scy + 4) % 6 < (1 if t < 0.6 else 2 if t < 0.8 else 3):
            continue
        col = mix("#fff3a0", "#ff4a8e", min(1, t * 1.25))
        half = math.sqrt(max(0, sr * sr - (y + 0.5 - scy) ** 2))
        for x in range(math.ceil(scx - half), math.floor(scx + half)):
            sun.set(x, y, col)
    m.glow(scx, scy, 62, "#ff8a6a", "br", 11, 0, peak=0.5)
    m.static(sun)

    far = Canvas(wrap=True)
    for i in range(6):
        streak(far, int(i * 64 + rng.uniform(0, 30)), rng.randint(58, 92), rng.randint(26, 50), "#b02a8e", "#6a1a80")
    m.scroll(far, 380, rng.uniform(0, 300), opacity=0.85)
    near = Canvas(wrap=True)
    for i in range(5):
        streak(near, int(i * 77 + rng.uniform(0, 30)), rng.randint(100, 128), rng.randint(34, 60), "#ffd08a", "#ff5a8e")
    m.scroll(near, 240, rng.uniform(0, 200))
    flock(m, 70, [(0, 0), (5, 3), (10, -1), (15, 3)], "#3a1058", 80, 10)
    flock(m, 104, [(0, 0), (6, 2), (11, -2)], "#5a1460", 110, 60, right=True)

    # A far skyline across the water, then the water itself.
    city = Canvas()
    x = 96
    while x < 292:
        w, h = rng.randint(5, 11), rng.randint(4, 15)
        if abs(x - 192) > 34:
            city.rect(x, HZ - h, w, h, "#7a2280")
            for _ in range(h * w // 14):
                city.set(rng.randint(x + 1, x + w - 2), rng.randint(HZ - h + 1, HZ - 2), "#ffd08a")
        x += w + rng.randint(0, 3)
    m.static(city)
    water = Canvas()
    water.grad(0, HZ, W, 173, [(HZ, "#ff8a7a"), (158, "#c8468e"), (173, "#5a1e84")], step=5)
    for y in range(HZ, 172):
        k = max(2, 26 - (y - HZ))
        if y % 2 == 0:
            water.hline(scx - k // 2 + rng.randint(-2, 2), y, k, "#ffd98a")
    m.static(water)
    for _ in range(26):
        c = Canvas()
        y = rng.randint(HZ + 1, 171)
        c.hline(rng.randint(96, 290), y, rng.randint(2, 6), "#ffe6b0" if y < 160 else "#ff9ac8")
        m.wrap("shim", c.svg(), rng.uniform(1.6, 3.4), rng.uniform(0, 4))

    # A speedboat cutting across, wake behind.
    boat = Canvas()
    bx = W + 6
    boat.poly([(bx, 163), (bx + 14, 163), (bx + 12, 166), (bx + 3, 166)], "#fff4fa")
    boat.hline(bx + 2, 165, 11, "#3ad8c8")
    boat.rect(bx + 6, 161, 4, 2, "#2a1a4a")
    boat.set(bx + 8, 160, "#e0a982")
    boat.hline(bx + 14, 166, 9, "#fff4fa")
    boat.hline(bx + 20, 167, 12, "#ffc8e4")
    m.keyframed(boat.svg(clip=False), "0%{transform:translateX(0)}42%,100%{transform:translateX(-440px)}", 64, 12)

    # Shores under the buildings.
    shore = Canvas()
    shore.poly([(0, 160), (92, 160), (104, 166), (112, 173), (0, 173)], "#3a1466")
    shore.hline(0, 160, 93, "#7a2a90")
    shore.poly([(384, 160), (290, 160), (280, 166), (274, 173), (384, 173)], "#3a1466")
    shore.hline(290, 160, 94, "#7a2a90")
    m.static(shore)

    # The beach club (a domed hall) and Tower E as a pastel art-deco hotel.
    win = lambda r: r.choice(["#ffe08a", "#ffd0e8", "#7af0e0", "#8a3aa0", "#ffe08a"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 10, 136, 82, 30, "#ffc4dc", "#e07ab0", "#3acfc4", "#1e9aa0", win, rng, dome=("#ff7ab8", "#ffc0de"))
    bld.rect(10, 164, 82, 2, "#3acfc4")
    panes = tower_e(bld, 300, 62, 166, "#22c4c0", "#c03a94", "#f08ac0", "#ffd0e2", "#e88ab8", "#fff0f8", lit=0.3, rng=rng)
    # Deco crown: stepped fins over the pergola.
    for i, hh in enumerate((5, 9, 14, 9, 5)):
        bld.rect(326 + i * 5, 57 - hh, 4, hh, "#ffd0e2")
        bld.vline(329 + i * 5, 57 - hh, hh, "#e88ab8")
    bld.vline(338, 34, 9, "#fff0f8")
    m.static(bld)
    for wx, wy, ww, wh in wins + panes:
        if rng.random() < 0.14:
            c = Canvas()
            c.rect(wx, wy, ww, wh - (1 if (wx, wy, ww, wh) in panes else 0), "#8a3aa0")
            m.wrap("off", c.svg(), rng.uniform(26, 50), rng.uniform(0, 50))
    glint(m, panes, 20, 6)
    # Neon: strips up the hotel's edges and crown, a ring on the club's eaves.
    neon = [
        ('<path stroke="#ff4aa8" d="M313.5 63v103M362.5 63v103"/>', (338, 110, 46, "#ff4aa8"), 3.6),
        ('<path stroke="#4af4e4" d="M314 61.5h62M326 56.5h24M338.5 34v9"/>', (340, 54, 26, "#4af4e4"), 5.2),
        ('<path stroke="#4af4e4" d="M7 136.5h88M10 165.5h82"/>', (50, 150, 44, "#4af4e4"), 4.4),
        ('<path stroke="#ff4aa8" d="M36 126.5h30"/>', (51, 124, 18, "#ff4aa8"), 2.8),
    ]
    for path, (gx, gy, gr, gc), dur in neon:
        m.glow(gx, gy, gr, gc, "br", dur * 2, rng.uniform(0, 5), peak=0.22)
        m.wrap("neon", path, dur, rng.uniform(0, 5))
    m.glow(338.5, 33, 5, "#ff4a6a", "br", 2.6, 0, peak=0.95)

    # Palms, tall and leaning, swaying against the sun.
    for px, base, h, lean in [(100, 173, 58, 0.5), (118, 174, 44, -0.35), (270, 174, 50, 0.4), (288, 173, 62, -0.45), (4, 174, 50, 0.35), (380, 174, 46, -0.3)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#5a2a5a", "#3a1848", "#2a0e4a", "#5a1e78", sway=-0.05)
        palm(b, px, base, h, lean, "#5a2a5a", "#3a1848", "#2a0e4a", "#5a1e78", sway=0.05)
        m.xfade(a, b, rng.uniform(3.5, 5), rng.uniform(0, 4))
    hedge = Canvas()
    crowns = []
    for cx in list(range(20, 96, 16)) + list(range(306, 380, 16)):
        crowns.append(canopy(hedge, cx + rng.uniform(-2, 2), 170, rng.uniform(5, 7), rng, "#2a0e52", "#4a1a78", "#8a2a9a", blobs=4))
    m.static(hedge)
    for pts in crowns[::2]:
        rustle(m, pts, rng, "#ff6ab0", share=0.06)

    # The boulevard.
    ground = Canvas()
    ground.rect(0, 173, W, 7, "#c85a9e")
    ground.hline(0, 173, W, "#ffa0d0")
    ground.hline(0, 179, W, "#7a2a80")
    ground.grad(0, 180, W, H, [(180, "#3a1466"), (216, "#200a44")], step=6)
    for x in range(0, W, 26):
        ground.hline(x, 199, 13, "#ffd34a")
    lamps = [58, 146, 238, 326]
    for lx in lamps:
        ground.vline(lx, 152, 21, "#2a0e4a")
        ground.hline(lx - 2, 151, 5, "#2a0e4a")
        ground.rect(lx - 3, 152, 2, 1, "#ff9ad0")
        ground.rect(lx + 2, 152, 2, 1, "#ff9ad0")
    m.static(ground)
    for lx in lamps:
        m.glow(lx, 153, 9, "#ff7ac0", "br", rng.uniform(5, 8), rng.uniform(0, 8), peak=0.6)
        ref = Canvas()
        for y in range(182, 214, 2):
            ref.hline(lx - 1 + rng.randint(-1, 1), y, rng.randint(1, 3), "#d85aa8")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))
    for gx, col in ((338, "#4af4e4"), (50, "#ff4aa8")):
        ref = Canvas()
        for y in range(182, 198, 2):
            ref.hline(gx + rng.randint(-14, 10), y, rng.randint(3, 9), col)
        m.wrap("shim", f'<g opacity=".5">{ref.svg()}</g>', rng.uniform(2.4, 3.6), rng.uniform(0, 3))

    # Flamingos in the shallows, preening now and then.
    for fx, fy, flip, per, d in [(126, 173, False, 9, 0), (136, 174, True, 13, 4), (254, 174, True, 11, 7), (146, 173, False, 16, 2)]:
        up, dn = Canvas(), Canvas()
        flamingo(up, fx, fy, False, flip)
        flamingo(dn, fx, fy, True, flip)
        m.frames([up.svg(), up.svg(), dn.svg(), up.svg()], per, d)

    # The police helicopter: rotor spinning, searchlight sweeping.
    heli = Canvas()
    heli.ellipse(0, 0, 6.5, 3.4, "#241046")
    heli.hline(-5, 1, 10, "#f4f0ff")
    heli.rect(-6, -1, 3, 2, "#6ae8f4")
    heli.hline(5, -1, 11, "#241046")
    heli.vline(15, -4, 4, "#241046")
    heli.hline(-5, 5, 9, "#5a3a80")
    heli.set(-3, 4, "#5a3a80")
    heli.set(2, 4, "#5a3a80")
    heli.vline(0, -5, 2, "#5a3a80")
    ra, rb = Canvas(), Canvas()
    ra.hline(-11, -6, 23, "#d8c8f4")
    rb.hline(-4, -6, 9, "#d8c8f4")
    ra.set(15, -5, "#d8c8f4"), rb.vline(15, -6, 4, "#d8c8f4")
    lamp = m.glow_def("#ff3b4a", 0.95)
    beam = m.glow_def("#fff2c0", 0.8)
    body = (
        '<g class="swp"><path fill="#fff2c0" opacity=".16" d="M-1 4L-17 86h34L1 4z"/><path fill="#fff2c0" opacity=".12" d="M-1 4L-8 86h16L1 4z"/></g>'
        + heli.svg(clip=False)
        + f'<g class="la" style="animation-duration:.24s">{ra.svg(clip=False)}</g><g class="lb" style="animation-duration:.24s;animation-delay:-.12s">{rb.svg(clip=False)}</g>'
        + f'<circle class="la" style="animation-duration:1.2s" cx="5" cy="3" r="3" fill="url(#{lamp})"/><circle cx="0" cy="4" r="3" fill="url(#{beam})"/>'
    )
    m.keyframed(f'<g transform="translate(410 30)"><g class="bob" style="animation-duration:1.6s">{body}</g></g>', "0%{transform:translate(0,0)}25%{transform:translate(-240px,10px)}50%,100%{transform:translate(-470px,-4px)}", 72, 6)

    cast = Cast(m, "v")
    looks = [
        (Look(skin=SKIN[0], hair=HAIR[0], shirt="#ff4a9a", pants="#f4f0ff", shoes="#f4f0ff"), 15, True, 0.1, {}),
        (Look(skin=SKIN[2], hair="#ffd34a", hair_style="long", shirt="#3ad8c8", skirt="#ffd34a", pants=SKIN[2], shoes="#ff4a9a"), 14, False, 0.38, {}),
        (Look(skin=SKIN[3], hair=HAIR[1], hair_style="bob", shirt="#ffd34a", pants="#3a2a8a", prop="phone"), 15, True, 0.62, {"arms": (38, -4), "elbows": (98, 10)}),
        (Look(skin=SKIN[1], hair=HAIR[2], shirt="#f4f0ff", pants="#ff7a4a", shoes="#f4f0ff"), 15, False, 0.85, {}),
    ]
    for look, hh, right, ph, kw in looks:
        cast.walker(look, hh, 178, right, ph, gap=70, **kw)

    # Cars cruising: lights ahead, tail glow behind, neon under the sills.
    head = m.glow_def("#fff2b8", 0.75)
    tail = m.glow_def("#ff3b30", 0.6)
    for key, car, feet, right, dur, ph, under in [
        ("conv", sports_car("#ff4a9a", roof=False), 194, False, 17, 0.2, "#4af4e4"),
        ("teal", sports_car("#28cfc4"), 194, False, 13, 0.7, "#ff4aa8"),
        ("white", sports_car("#f4f0ff", glass="#3a1a5a"), 211, True, 11, 0.45, "#ff4aa8"),
        ("gold", sports_car("#ffb83a", roof=False), 211, True, 19, 0.9, "#4af4e4"),
    ]:
        lights = (
            f'<ellipse cx="0" cy="0" rx="17" ry="2.5" fill="url(#{m.glow_def(under, 0.6)})"/>'
            f'<circle cx="19" cy="-6" r="6" fill="url(#{head})"/><circle cx="-19" cy="-6" r="3.5" fill="url(#{tail})"/>'
        )
        cast.vehicle(cast.raw(key, car), [], None, feet, right, dur, ph, gap=rng.randint(120, 260), glow=lights)

    return write(s, "vice", "UIT as a neon sunset boulevard")


if __name__ == "__main__":
    print(build() // 1024, "KB")
