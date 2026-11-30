import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random

MAG, CYAN, AMBER = "#ff3aa8", "#3ae0f0", "#ffb84a"
INK = "#0c0618"


def truss(c: Canvas, x: int, y: int, w: int, h: int, col: str, dark: str) -> None:
    """A box truss: two chords and a zigzag web between them."""
    if w >= h:
        c.hline(x, y, w, col)
        c.hline(x, y + h - 1, w, dark)
        for i in range(0, w, h - 1):
            for k in range(h):
                c.set(x + i + (k if (i // (h - 1)) % 2 == 0 else h - 1 - k), y + k, col)
    else:
        c.vline(x, y, h, col)
        c.vline(x + w - 1, y, h, dark)
        for i in range(0, h, w - 1):
            for k in range(w):
                c.set(x + k, y + i + (k if (i // (w - 1)) % 2 == 0 else w - 1 - k), col)


def beam(m: Motion, x: int, y: int, ang: float, spread: float, ln: int, col: str, peak: float, swing: float, dur: float, delay: float) -> None:
    """A moving-head beam: a thin cone from the lamp, fading out, swinging about it."""
    gid = f"bm{len(m.s.defs)}"
    m.s.defs.append(
        f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{ln}"><stop offset="0" stop-color="{col}" stop-opacity="{peak}"/>'
        f'<stop offset=".5" stop-color="{col}" stop-opacity="{round(peak * 0.35, 3)}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
    )
    a0, a1 = math.radians(ang - spread), math.radians(ang + spread)
    p0 = (round(x + math.cos(a0) * ln), round(y + math.sin(a0) * ln))
    p1 = (round(x + math.cos(a1) * ln), round(y + math.sin(a1) * ln))
    name = m._name("bm")
    m.s.style(f"@keyframes {name}{{from{{transform:rotate({-swing}deg)}}to{{transform:rotate({swing}deg)}}}}")
    m.add(
        f'<path style="transform-origin:{x}px {y}px;animation:{name} {dur}s ease-in-out infinite alternate;animation-delay:-{delay}s" '
        f'fill="url(#{gid})" d="M{x} {y}L{p0[0]} {p0[1]}L{p1[0]} {p1[1]}z"/>'
    )


def build() -> int:
    rng = random.Random(31)
    s = Scene(seed=31, bg="#0a0518", shade="#04020c", roll="#e8c8ff")
    m = Motion(s)

    sky = Canvas()
    sky.grad(0, 0, W, 174, [(0, "#0a0518"), (60, "#150a2e"), (110, "#261044"), (150, "#42165a"), (172, "#5c1c66")])
    m.static(sky)
    for i in range(30):
        c = Canvas()
        c.set(rng.randint(0, W - 1), rng.randint(2, 80), rng.choice(["#fff6dc", "#d6c8ff", "#ffffff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Far campus: trees, Tower E with its windows lit.
    far = Canvas()
    for x in range(0, W, 7):
        far.ellipse(x + rng.uniform(-2, 2), 160 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#1c0c34")
    far.rect(0, 160, W, 14, "#1c0c34")
    m.static(far)
    bld = Canvas()
    panes = tower_e(bld, 18, 82, 174, "#3a3a8a", "#1c1648", "#4a4a9a", "#8a7ab8", "#5a4a8a", "#a898d0", lit=0.4, rng=rng)
    hall(bld, 104, 150, 62, 24, "#7a6aa8", "#54447c", "#8a4a6a", "#643052", lambda r: r.choice(["#ffd27a", "#f6b860", "#4a3a78"]), rng, dome=("#2a7a8a", "#4aa8b0"))
    m.static(bld)
    for wx, wy, ww, wh in panes:
        if rng.random() < 0.18:
            c = Canvas()
            c.rect(wx, wy, ww, wh - 1, "#2a2468")
            m.wrap("off", c.svg(), rng.uniform(20, 40), rng.uniform(0, 40))
    m.glow(52, 72, 5, "#ff4a3a", "br", 3.2, 0, peak=0.95)
    glint(m, panes, 9, 2)

    # Beams from the stage roof: bright near the stage, faint by the time they reach the centre.
    lamps = [(262, 100), (286, 98), (312, 98), (338, 98), (362, 98), (380, 100)]
    spec = [(-150, MAG, 140), (-128, CYAN, 190), (-108, AMBER, 150), (-84, MAG, 150), (-64, CYAN, 140), (-40, AMBER, 90)]
    for (lx, ly), (ang, col, ln) in zip(lamps, spec):
        beam(m, lx, ly, ang, 3.2, ln, col, 0.5, rng.uniform(8, 14), rng.uniform(4, 7), rng.uniform(0, 6))
    # Two sky-tracers from the mixing tower.
    beam(m, 172, 140, -118, 2.4, 130, "#c8a0ff", 0.32, 12, 6.5, 1)
    beam(m, 180, 140, -64, 2.4, 110, "#c8a0ff", 0.26, 10, 5.2, 3)

    # Haze drifting through the light.
    for ys, dur, op, cols in (((118, 150), 150, 0.5, ("#6a2a7a", "#4a1c62")), ((140, 168), 90, 0.55, ("#a03a90", "#6a2a7a"))):
        haze = Canvas(wrap=True)
        for i in range(6):
            streak(haze, int(i * 64 + rng.uniform(0, 30)), rng.randint(*ys), rng.randint(40, 80), *cols)
        m.scroll(haze, dur, rng.uniform(0, dur), opacity=op)

    # The stage: roof truss on two towers, LED wall, speaker stacks.
    st = Canvas()
    st.rect(250, 104, 134, 60, "#120a26")
    truss(st, 246, 92, 138, 7, "#8a84a8", "#4a4668")
    truss(st, 250, 99, 6, 67, "#8a84a8", "#4a4668")
    truss(st, 378, 99, 6, 67, "#8a84a8", "#4a4668")
    st.rect(244, 162, 140, 12, "#1c1230")
    st.hline(244, 162, 140, "#6a5a8a")
    for x in range(248, 384, 8):
        st.vline(x, 164, 10, "#2a1c44")
    for sx in (258, 368):  # line arrays
        for k in range(6):
            st.rect(sx + (k // 3), 104 + k * 5, 7, 4, "#201634")
            st.hline(sx + (k // 3), 104 + k * 5, 7, "#4a3e68")
    for lx, ly in lamps:
        st.rect(lx - 2, ly, 4, 3, "#2a2440")
        st.hline(lx - 1, ly + 3, 2, "#ffffff")
    m.static(st)
    # LED wall: blocks of colour trading places.
    wx0, wy0, cw, chh = 270, 108, 12, 9
    for frame_cols, cls in (((MAG, "#8a2ad8", CYAN, "#2a1a6a", AMBER), "xa"), ((CYAN, "#2a1a6a", MAG, AMBER, "#8a2ad8"), "xb")):
        c = Canvas()
        for r in range(5):
            for k in range(8):
                d = abs(k - 3.5) + abs(r - 2) * 1.2 + (0 if cls == "xa" else 1.4)
                c.rect(wx0 + k * cw, wy0 + r * chh, cw, chh, frame_cols[int(d) % 5])
        m.wrap(cls, c.svg(), 2.6, 0)
    grid = Canvas()
    for k in range(9):
        grid.vline(wx0 + k * cw, wy0, 45, "#120a26")
    for r in range(6):
        grid.hline(wx0, wy0 + r * chh, 97, "#120a26")
    m.static(grid)
    m.glow(318, 130, 70, MAG, "br", 2.6, 0, peak=0.3)
    m.glow(318, 150, 60, CYAN, "br", 3.4, 1, peak=0.22)
    for i, (lx, ly) in enumerate(lamps):
        m.glow(lx, ly + 3, 6, [MAG, CYAN, AMBER][i % 3], "tw", rng.uniform(0.6, 1.4), rng.uniform(0, 2), peak=0.95)

    # Mixing tower in the crowd.
    mix_t = Canvas()
    mix_t.rect(160, 146, 32, 4, "#2a2040")
    mix_t.poly([(156, 146), (176, 136), (196, 146)], "#3a2c58")
    mix_t.hline(158, 146, 36, "#6a5a8a")
    for x in (160, 191):
        mix_t.vline(x, 146, 30, "#4a3e68")
    truss(mix_t, 160, 158, 32, 5, "#4a3e68", "#2a2040")
    mix_t.rect(166, 151, 20, 6, "#140c28")
    for k in range(6):
        mix_t.set(168 + k * 3, 153, [CYAN, MAG, AMBER, "#5aff8a"][k % 4])
    m.static(mix_t)
    desk = Canvas()
    for k in range(6):
        desk.set(169 + k * 3, 154, [AMBER, "#5aff8a", CYAN, MAG][k % 4])
    m.wrap("tw", desk.svg(), 0.8, 0)

    # The band.
    cast = Cast(m, "c")
    singer = Look(skin=SKIN[3], hair="#f4e8ff", hair_style="long", shirt="#fff2f8", pants="#1a1030", shoes="#ffffff")
    cast.stay(singer, 17, 318, 163, cheer(), 0.9, 0, facing=0)
    gtr = Look(skin=SKIN[1], hair=HAIR[0], shirt="#1a1030", pants="#2a2040", prop="folder", extra={"folder": "#e84a3a"})
    strum = [Pose(arms=(40, 30), elbows=(70 + (12 if i % 2 else 0), 60), lean=-1 if i % 2 else 1) for i in range(4)]
    cast.stay(gtr, 16, 290, 163, strum, 0.6, 0, facing=1)
    bass = Look(skin=SKIN[0], hair=HAIR[3], hair_style="pony", shirt="#3a2a6a", pants="#1a1030", prop="folder", extra={"folder": "#f4f0e8"})
    cast.stay(bass, 16, 348, 163, strum, 0.75, 0.2, facing=-1)

    # The field and the crowd from behind.
    ground = Canvas()
    ground.grad(0, 174, W, H, [(174, "#2a1244"), (196, "#180a2c"), (216, "#0e0620")], step=5)
    m.static(ground)
    crowd = Canvas()
    armsA, armsB = Canvas(), Canvas()
    sticks: list[tuple[int, int]] = []
    rows = [(177, 2.0, 6), (183, 2.5, 7), (190, 3.1, 9), (199, 3.8, 11)]
    for ri, (y, r, step) in enumerate(rows):
        body = mix(INK, "#4a2070", 0.8 - ri * 0.24)
        rim = mix(body, MAG if ri % 2 else CYAN, 0.6)
        x = -rng.randint(0, step)
        while x < W + step:
            hx = x + rng.uniform(-1, 1)
            hy = y + rng.uniform(-1.2, 1.2)
            crowd.ellipse(hx, hy, r, r * 1.05, body)
            crowd.rect(hx - r - 1, hy + r * 0.8, int(2 * r + 3), 40, body)
            side = 1 if hx < 250 else -1  # lit from the stage
            for yy in range(int(hy - r - 1), int(hy + r) + 1):
                for xx in range(int(hx - r - 1), int(hx + r) + 2):
                    dx, dy = xx + 0.5 - hx, yy + 0.5 - hy
                    if dx * dx + dy * dy <= r * r and (dx * side - dy * 0.5) > r * 0.45:
                        crowd.set(xx, yy, rim)
            crowd.hline(hx + (1 if side > 0 else -r - 1), hy + r * 0.8 + 1, int(r) + 1, mix(body, rim, 0.3))
            if rng.random() < 0.5:
                sgn = rng.choice([-1, 1])
                ax = hx + sgn * (r + 1)
                ln = r * 2.2 + rng.uniform(0, 2)
                for canvas, tilt in ((armsA, -0.25), (armsB, 0.25)):
                    for k in range(int(ln)):
                        canvas.set(ax + tilt * k * sgn, hy + r - k, body)
                        if r > 2.5:
                            canvas.set(ax + tilt * k * sgn + 1, hy + r - k, body)
                if rng.random() < 0.8:
                    sticks.append((round(ax), round(hy + r - ln - 1)))
            x += step + rng.uniform(-1, 1.5)
    m.static(crowd)
    m.xfade(armsA, armsB, 1.4, 0)
    # Lightsticks: a sea of dots in two colours, twinkling and swaying in groups.
    extra = [(rng.randint(0, W - 1), rng.randint(172, 196)) for _ in range(90)]
    groups = [Canvas() for _ in range(10)]
    for i, (x, y) in enumerate(sticks + extra):
        g = groups[rng.randrange(10)]
        col = [MAG, CYAN][i % 2] if rng.random() < 0.86 else "#fff6dc"
        g.set(x, y, col)
        if rng.random() < 0.35:
            g.set(x, y + 1, mix(col, INK, 0.4))
    for g in groups:
        m.wrap("sw", f'<g {m.st("tw", rng.uniform(0.9, 2.4), rng.uniform(0, 3))}>{g.svg()}</g>', rng.uniform(1.2, 2.2), rng.uniform(0, 2))

    # A few fans up close, arms in the air.
    for x, hh, look in [
        (40, 40, Look(skin=SKIN[1], hair=HAIR[0], hair_style="long", shirt="#2a1650", pants="#140a26")),
        (118, 36, Look(skin=SKIN[3], hair=HAIR[1], shirt="#3a1a5a", pants="#140a26")),
        (230, 38, Look(skin=SKIN[1], hair=HAIR[0], hair_style="long", shirt="#2a1650", pants="#140a26")),
    ]:
        cast.stay(look, hh, x, 216 + hh * 9 // 20, cheer(), rng.uniform(1.0, 1.4), rng.uniform(0, 2), facing=2)

    # Confetti over the stage, balloons drifting up on the left.
    for i in range(26):
        c = Canvas()
        c.set(rng.randint(236, 383), rng.randint(96, 130), rng.choice([MAG, CYAN, AMBER, "#ffffff"]))
        m.wrap("fall", f'<g {m.st("sw", rng.uniform(1.6, 3), rng.uniform(0, 3))}>{c.svg()}</g>', rng.uniform(6, 11), rng.uniform(0, 11), f"--d:{rng.randint(40, 70)}px;--dx:{rng.randint(-16, 6)}px")
    for i, col in enumerate([MAG, CYAN, AMBER, "#c8a0ff"]):
        c = Canvas()
        bx, by = rng.randint(96, 150), 168
        c.ellipse(bx, by, 3.5, 4.4, col)
        c.rect(bx - 2, by - 3, 1, 2, mix(col, "#ffffff", 0.6))
        c.set(bx, by + 5, mix(col, INK, 0.3))
        for k in range(7):
            c.set(bx + (k // 2) % 2, by + 6 + k, "#8a7aa8")
        m.wrap("rise", f'<g {m.st("sw", rng.uniform(2.4, 4), rng.uniform(0, 3))}>{c.svg()}</g>', rng.uniform(22, 34), i * 7 + rng.uniform(0, 4), f"--d:-{rng.randint(110, 150)}px;--dx:{rng.randint(-30, 10)}px")

    return write(s, "concert", "a festival night on the UIT sports field")


if __name__ == "__main__":
    print(build() // 1024, "KB")
