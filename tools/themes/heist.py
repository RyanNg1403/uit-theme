import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import random

RED, RED_D = "#d42a34", "#8e1a26"
MASK = "#f2f0ea"


def crew(**kw) -> Look:
    """A red jumpsuit with the hood up and a blank white mask."""
    base = dict(skin=MASK, hair=RED_D, hair_style="short", shirt=RED, sleeves="long", pants=RED, shoes="#1a1a22")
    base.update(kw)
    return Look(**base)


def van() -> Canvas:
    c = Canvas()
    body, dark, lite = "#46507e", "#1c2238", "#6470a4"
    c.rect(0, -17, 40, 13, body)
    c.poly([(40, -17), (46, -12), (48, -4), (40, -4)], body)
    c.hline(0, -17, 41, lite)
    c.rect(0, -6, 48, 2, dark)
    c.rect(41, -14, 4, 5, "#7fb6d8")  # windscreen
    c.rect(32, -14, 7, 5, "#5a8ab0")  # cab window
    c.rect(34, -13, 3, 4, "#10141f")  # driver
    c.vline(30, -16, 11, dark)
    c.vline(15, -16, 11, dark)
    c.rect(18, -10, 3, 1, lite)
    for wx in (6, 36):
        c.ellipse(wx + 2.5, -2.5, 3.2, 3.2, "#0a0c14")
        c.rect(wx + 2, -3, 1, 1, "#6a7088")
    return c


def build() -> int:
    rng = random.Random(77)
    s = Scene(seed=77, bg="#050816", shade="#020309", roll="#ffb0b0")
    m = Motion(s)
    s.style(
        ".cone{transform-box:fill-box;transform-origin:0 50%;animation:cone ease-in-out infinite alternate}@keyframes cone{from{transform:rotate(-9deg)}to{transform:rotate(7deg)}}",
        ".blk{animation:blk 1s steps(1) infinite}@keyframes blk{50%{opacity:0}}",
        ".lz{animation:lz 6s steps(1) infinite}@keyframes lz{0%,58%{opacity:.85}60%,100%{opacity:.12}}",
        ".alarm{animation:alarm 23s linear infinite}@keyframes alarm{0%,86%{opacity:0}87%{opacity:.16}89%{opacity:0}91%{opacity:.13}93%{opacity:0}95%{opacity:.1}97%,100%{opacity:0}}",
        ".rap{animation:rap ease-in-out infinite alternate}@keyframes rap{from{transform:translateY(0)}to{transform:translateY(var(--d,34px))}}",
        ".rope{transform-box:fill-box;transform-origin:50% 0;animation:rope 14s ease-in-out infinite alternate}@keyframes rope{from{transform:scaleY(.16)}to{transform:scaleY(1)}}",
        ".bag{animation:bagd 14s ease-in-out infinite alternate}@keyframes bagd{from{transform:translateY(0)}to{transform:translateY(42px)}}",
        ".pan{transform-box:fill-box;transform-origin:100% 0;animation:pan 9s ease-in-out infinite alternate}@keyframes pan{from{transform:rotate(-14deg)}to{transform:rotate(22deg)}}",
        ".puff{animation:puff linear infinite}@keyframes puff{0%{transform:translate(0,0) scale(.5);opacity:0}15%{opacity:.5}100%{transform:translate(-12px,-9px) scale(1.6);opacity:0}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#050816"), (60, "#0a1030"), (120, "#141c4a"), (160, "#222a5e")])
    m.static(sky)
    for _ in range(40):
        c = Canvas()
        x, y = rng.randint(0, W - 1), rng.randint(2, 96)
        c.set(x, y, rng.choice(["#eef2ff", "#b8c4f0", "#ffffff"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # A big moon, upper left.
    m.glow(58, 40, 44, "#cfd8ff", "br", 9, 0, peak=0.35)
    moon = Canvas()
    moon.ellipse(58, 40, 19, 19, "#e8ecfa")
    for cx, cy, r in [(50, 34, 4), (64, 46, 5), (62, 30, 2.5), (48, 48, 3), (70, 38, 2)]:
        moon.ellipse(cx, cy, r, r, "#c4cae6")
    m.static(moon)

    far = Canvas(wrap=True)
    for i in range(6):
        streak(far, int(i * 64 + rng.uniform(0, 30)), rng.randint(60, 110), rng.randint(26, 54), "#2a3270", "#1c2356")
    m.scroll(far, 380, rng.uniform(0, 300), opacity=0.8)

    # Far skyline and trees.
    ft = Canvas()
    for x in range(0, W, 7):
        ft.ellipse(x + rng.uniform(-2, 2), 158 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#0c1234")
    ft.rect(0, 158, W, 14, "#0c1234")
    m.static(ft)

    # The campus asleep: nearly every window dark.
    win = lambda r: r.choice(["#1a2250"] * 6 + ["#ffd27a"])  # noqa: E731
    bld = Canvas()
    hall(bld, 14, 136, 86, 30, "#4a5490", "#333c70", "#7a4050", "#582c3c", win, rng, dome=("#2a6a8a", "#4a9ab8"))
    hall(bld, 118, 146, 84, 22, "#434c86", "#2e3668", "#703a4a", "#502838", win, rng, dome=("#266080", "#4490ae"))
    panes = tower_e(bld, 292, 76, 172, "#1c3a78", "#101e4c", "#2a4a8a", "#6a74b0", "#454e88", "#8a94c8", lit=0.1, rng=rng)
    # The exam office: one lit room, the safe inside.
    vx, vy = 325, 131
    bld.rect(vx, vy, 17, 11, "#ffd98a")
    bld.rect(vx + 5, vy + 2, 8, 8, "#8a6a2a")
    bld.rect(vx + 6, vy + 3, 6, 6, "#e8b84a")
    bld.rect(vx + 8, vy + 5, 2, 2, "#5a4010")
    bld.set(vx + 11, vy + 6, "#fff2c4")
    bld.rect(vx + 1, vy + 6, 3, 5, "#3a2a1a")  # papers stacked
    bld.hline(vx + 1, vy + 6, 3, "#fffaf0")
    m.static(bld)
    m.glow(vx + 9, vy + 6, 16, "#ffd27a", "br", 4, 0, peak=0.6)
    glint(m, panes, 26, 4)

    # Alarm beacon on the roof.
    m.glow(326, 66, 9, "#ff3a2a", "blk", 1.2, 0, peak=0.9)
    bc = Canvas()
    bc.rect(325, 65, 3, 3, "#ff6a5a")
    m.static(bc)

    cast = Cast(m, "h")

    # Two of the crew rappelling down the glass.
    rope_col = "#c8c0a8"
    for i, (rx, y0, d, dur) in enumerate([(318, 96, 30, 11), (344, 84, 24, 8)]):
        rope = Canvas()
        rope.vline(rx, 71, y0 + d - 71 - 8, rope_col)
        m.static(rope)
        poses = [Pose(arms=(18, 18), elbows=(-150, -150), legs=(24 if k % 2 else 4, 4 if k % 2 else 24), knees=(40 if k % 2 else 12, 12 if k % 2 else 40)) for k in range(4)]
        fig = cast.place(crew(), 14, rx, y0 + 6, poses, 1.6, i * 0.5, facing=0)
        m.add(f'<g {m.st("rap", dur, i * 3, f"--d:{d}px")}>{fig}</g>')

    # One on the roof lowering a duffel bag down the service slab.
    cast.stay(crew(), 12, 303, 82, [Pose(arms=(60, 40), elbows=(30, 40), lean=6), Pose(arms=(66, 46), elbows=(26, 36), lean=7)], 2.4, 0, facing=-1)
    m.add(f'<rect class="rope" x="297" y="80" width="1" height="50" fill="{rope_col}"/>')
    bag = Canvas()
    bag.rect(294, 86, 7, 5, "#2a2a36")
    bag.hline(295, 85, 5, "#3a3a4a")
    bag.rect(296, 87, 3, 1, "#fffaf0")
    m.add(f'<g class="bag">{bag.svg()}</g>')

    # Trees and palms.
    trees = Canvas()
    crowns = []
    for cx in (108, 206, 226, 284):
        crowns.append(canopy(trees, cx + rng.uniform(-2, 2), 166 + rng.uniform(-2, 2), rng.uniform(8, 10), rng, "#0a1638", "#12224c", "#1e3466"))
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#3a5490", share=0.05)
    for px, base, h, lean in [(6, 172, 40, 0.3), (270, 172, 42, -0.25), (378, 172, 36, -0.3)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#39406e", "#252a52", "#0e1840", "#243a72", sway=-0.05)
        palm(b, px, base, h, lean, "#39406e", "#252a52", "#0e1840", "#243a72", sway=0.05)
        m.xfade(a, b, rng.uniform(4, 6), rng.uniform(0, 4))

    # Plaza, kerb and road.
    g = Canvas()
    g.rect(0, 172, W, 9, "#2c3364")
    g.hline(0, 172, W, "#454d86")
    for x in range(0, W, 16):
        g.vline(x + 5, 173, 8, "#262c5a")
    g.grad(0, 181, W, H, [(181, "#141a40"), (216, "#090c24")], step=6)
    for x in range(0, W, 24):
        g.hline(x, 198, 12, "#343c70")
    lamps = [48, 148, 250]
    for lx in lamps:
        g.vline(lx, 150, 22, "#0a0e26")
        g.hline(lx - 1, 149, 4, "#0a0e26")
        g.rect(lx + 2, 149, 2, 2, "#cfd8ff")
    # Laser posts.
    posts = [(108, 152), (136, 160), (166, 150), (198, 161), (230, 151), (262, 159)]
    for px, py in posts:
        g.vline(px, py, 172 - py, "#555e98")
        g.set(px, py, "#ff5a5a")
    m.static(g)
    for lx in lamps:
        m.glow(lx + 3, 150, 8, "#b8c8ff", "br", rng.uniform(4, 7), rng.uniform(0, 6), peak=0.45)

    # Laser tripwires between the posts, blinking in sequence.
    lz = m.glow_def("#ff2a3a", 0.5)
    k = 0
    for i in range(len(posts) - 1):
        for j in (i + 1, i + 2):
            if j >= len(posts):
                continue
            (ax, ay), (bx, by) = posts[i], posts[j]
            lo = 170 if (k % 3 == 1) else by + 1.5
            m.add(f'<path class="lz" style="animation-delay:-{k * 0.66:.2f}s" stroke="#ff3a48" d="M{ax + 1} {ay + 1.5}L{bx} {lo}"/>')
            k += 1
    for px, py in posts:
        m.add(f'<circle {m.st("br", 2, rng.uniform(0, 2))} cx="{px + 0.5}" cy="{py + 0.5}" r="3" fill="url(#{lz})"/>')

    # CCTV on a pole, panning.
    cam = Canvas()
    cam.vline(286, 146, 26, "#555e98")
    cam.hline(280, 146, 7, "#555e98")
    m.static(cam)
    body = Canvas()
    body.rect(274, 147, 7, 3, "#c8cce0")
    body.rect(273, 148, 1, 2, "#1a1e36")
    m.add(f'<g class="pan">{body.svg()}<path fill="#ff5a5a" opacity=".08" d="M274 149l-40 22h22z"/></g>')
    led = Canvas()
    led.set(280, 147, "#ff3a2a")
    m.add(f'<g class="blk" style="animation-duration:1.6s">{led.svg()}</g>')

    # Getaway van idling at the kerb, hazards blinking.
    vx0 = 180
    m.add(f'<g transform="translate({vx0} 197)"><g {m.st("bob", 0.35, 0)}>{van().svg(clip=False)}</g></g>')
    hz = m.glow_def("#ffa62a", 0.85)
    for hx in (vx0 + 1, vx0 + 47):
        px = Canvas()
        px.rect(hx - 1, 188, 2, 2, "#ffb84a")
        m.add(f'<g class="blk">{px.svg()}<circle cx="{hx}" cy="189" r="5" fill="url(#{hz})"/></g>')
    m.add(f'<circle {m.st("br", 3, 0)} cx="{vx0 + 50}" cy="190" r="7" fill="url(#{m.glow_def("#fff2b8", 0.5)})"/>')
    sm = m.glow_def("#aab0d0", 0.6)
    for i in range(3):
        m.add(f'<g transform="translate({vx0 - 2} 193)"><circle {m.st("puff", 2.4, i * 0.8)} r="3" fill="url(#{sm})" style="transform-box:fill-box;transform-origin:50% 50%"/></g>')

    # Guards on patrol, torch beams sweeping ahead of them.
    guard = Look(skin=SKIN[1], hair="#14121e", cap="#1a2040", shirt="#3a4a8a", sleeves="long", pants="#141830", shoes="#0a0a12")
    guard2 = Look(skin=SKIN[3], hair="#2a1e1a", cap="#1a2040", shirt="#3a4a8a", sleeves="long", pants="#141830", shoes="#0a0a12")
    torch = m.glow_def("#fff2b8", 0.8)

    def beam(sign: int) -> str:
        d = f"M{4 * sign} -8l{46 * sign} -9v24z"
        return f'<g {m.st("cone", 3.2, rng.uniform(0, 3))}><path fill="#fff2b8" opacity=".16" d="{d}"/></g><circle cx="{4 * sign}" cy="-8" r="3" fill="url(#{torch})"/>'

    cast.walker(guard, 15, 180, True, 0.15, period=1.3, gap=120, arms=(62, -8), elbows=(20, 10), lead=beam(1))
    cast.walker(guard2, 15, 180, False, 0.6, period=1.4, gap=160, arms=(62, -8), elbows=(20, 10), lead=beam(-1))

    # The runner crossing the road with the bag, exam papers coming loose behind.
    papers = ""
    for i in range(7):
        px, py = -6 - i * 7 - rng.randint(0, 3), -10 + rng.randint(-4, 3)
        w = rng.choice([2, 3])
        papers += f'<g {m.st("fall", rng.uniform(1.6, 2.6), rng.uniform(0, 2.6), f"--d:{rng.randint(8, 14)}px;--dx:-{rng.randint(4, 10)}px")}><rect x="{px}" y="{py}" width="{w}" height="2" fill="#fffaf0"/></g>'
    cast.walker(crew(bag="#2a2a36"), 16, 210, True, 0.35, period=0.52, stride=1.05, gap=260, arms=None, lead=papers)

    # A few sheets drifting across the plaza.
    for _ in range(8):
        c = Canvas()
        c.rect(rng.randint(100, 290), rng.randint(140, 168), 2, 1, "#fffaf0")
        m.wrap("mote", c.svg(), rng.uniform(7, 12), rng.uniform(0, 12), f"--d:-{rng.randint(6, 20)}px;--dx:{rng.randint(14, 34)}px")

    # The alarm washing everything red now and then.
    m.add('<rect class="alarm" width="384" height="216" fill="#ff2a3a"/>')

    return write(s, "heist", "the exam heist at Tower E")


if __name__ == "__main__":
    print(build() // 1024, "KB")
