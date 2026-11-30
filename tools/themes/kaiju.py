import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *  # noqa: E401,E402,E702,F403

import math
import random


def monster() -> tuple[Canvas, list[tuple[int, int]], set]:
    """An original colossus: a hunched bulk with a broad horned head and a crest of
    plates down the back. Returns the body, the plate tips and the body's pixels."""
    c = Canvas()
    body, belly, rim = "#061319", "#0d2630", "#3a8696"
    # Torso rising from behind the halls, shoulders hunched to the right.
    c.poly([(2, 150), (6, 96), (20, 62), (44, 44), (70, 46), (88, 62), (98, 92), (104, 150)], body)
    # Neck and head, turned towards the tower.
    c.poly([(50, 50), (56, 28), (72, 16), (92, 16), (106, 24), (112, 34), (104, 42), (88, 46), (78, 58)], body)
    c.poly([(92, 34), (114, 34), (116, 40), (100, 46), (86, 44)], body)  # lower jaw
    # Brow horns.
    c.poly([(70, 18), (64, 4), (76, 14)], body)
    c.poly([(82, 16), (80, 2), (88, 14)], body)
    # The near arm, hanging with claws.
    c.poly([(84, 70), (104, 78), (112, 100), (108, 118), (100, 118), (98, 102), (86, 92)], body)
    for k in range(3):
        c.poly([(100 + k * 4, 117), (101 + k * 4, 125), (103 + k * 4, 117)], rim)
    # Belly plates and rim light from the tower side.
    for y in range(74, 150, 7):
        w = 12 + (y - 74) // 5
        c.hline(92 - w + (y - 74) // 10, y, w, belly)
        c.hline(94 - w + (y - 74) // 10, y + 1, w - 4, belly)
    pts = set(c.px)
    for x, y in pts:
        if (x + 1, y) not in pts and y > 20:
            c.set(x, y, rim)
    # Teeth.
    for x in range(96, 114, 3):
        c.set(x, 40, "#9adfe8")
    # Dorsal plates up the back.
    tips = []
    spine = [(8, 108, 9), (12, 90, 11), (20, 72, 12), (32, 56, 12), (46, 42, 10), (56, 30, 7)]
    for x, y, h in spine:
        c.poly([(x - 4, y + 4), (x - 5, y - h), (x + 5, y + 2)], "#12556a")
        c.poly([(x - 3, y + 2), (x - 4, y - h + 3), (x + 2, y + 1)], "#2ab8d8")
        c.set(x - 4, y - h + 1, "#9af0ff")
        tips.append((x - 3, y - h // 2))
    return c, tips, pts


def chopper(body: str, dark: str) -> tuple[Canvas, Canvas, Canvas]:
    c = Canvas()
    c.rect(0, 2, 9, 4, body)
    c.rect(2, 1, 5, 1, body)
    c.hline(9, 3, 8, dark)
    c.vline(16, 1, 3, dark)
    c.rect(1, 3, 3, 2, "#9adfe8")
    c.hline(1, 7, 7, dark)
    c.vline(4, 0, 1, dark)
    a, b = Canvas(), Canvas()
    a.hline(-4, 0, 17, "#c8d8dc")
    b.hline(2, 0, 5, "#c8d8dc")
    return c, a, b


def build() -> int:
    rng = random.Random(54)
    s = Scene(seed=54, bg="#040d12", shade="#010507", roll="#7aeaff")
    m = Motion(s)
    s.style(
        ".beam{transform-box:fill-box;transform-origin:50% 100%;animation:beam ease-in-out infinite alternate}@keyframes beam{from{transform:rotate(var(--a,-50deg))}to{transform:rotate(var(--b,-12deg))}}",
        ".breath{animation:breath 7s ease-in-out infinite alternate}@keyframes breath{from{transform:translateY(0)}to{transform:translateY(-2px)}}",
        ".sir{animation:sir 1s steps(1) infinite}@keyframes sir{50%{opacity:0}}",
        ".bolt{animation:bolt 19s linear infinite}@keyframes bolt{0%,91%{opacity:0}92%{opacity:.5}93%{opacity:0}94%{opacity:.32}97%,100%{opacity:0}}",
        ".heli{animation:heli ease-in-out infinite alternate}@keyframes heli{from{transform:translate(0,0)}to{transform:translate(var(--hx,-60px),var(--hy,8px))}}",
        ".tail{transform-box:fill-box;transform-origin:0 100%;animation:tail 5s ease-in-out infinite alternate}@keyframes tail{from{transform:rotate(-8deg)}to{transform:rotate(10deg)}}",
        ".shim{animation:shim ease-in-out infinite alternate}@keyframes shim{from{opacity:.15}to{opacity:.7}}",
    )

    sky = Canvas()
    sky.grad(0, 0, W, 172, [(0, "#040d12"), (50, "#08202a"), (100, "#0e3540"), (140, "#175058"), (170, "#2a6a68")])
    m.static(sky)
    m.add('<rect class="bolt" width="384" height="172" fill="#bff4ff"/>')

    for _ in range(14):
        c = Canvas()
        c.set(rng.randint(120, W - 1), rng.randint(2, 40), rng.choice(["#cfeef4", "#8fd0dc"]))
        m.wrap("tw", c.svg(), rng.uniform(3, 8), rng.uniform(0, 8))

    # Storm decks.
    far = Canvas(wrap=True)
    for i in range(6):
        cloud(far, int(i * 64 + rng.uniform(0, 30)), rng.randint(20, 44), rng.randint(40, 70), rng, "#16404a", "#0f2e38", "#0a2028", h=9)
    m.scroll(far, 300, rng.uniform(0, 300), opacity=0.9)

    # Searchlights from the ground, behind the buildings.
    for x, a, b, dur in [(250, -38, 4, 13), (352, -46, -8, 17), (176, 6, 40, 15)]:
        m.add(f'<path {m.st("beam", dur, rng.uniform(0, 10), f"--a:{a}deg;--b:{b}deg")} fill="#bff4ff" opacity=".1" d="M{x - 1} 166h2l12 -150h-26z"/>')

    # Backlight: the haze behind the creature glows, so it reads as a silhouette.
    m.glow(56, 84, 120, "#2a9ab0", "br", 8, 0, peak=0.5)
    m.glow(100, 30, 46, "#3ad8ff", "br", 5, 2, peak=0.3)

    # Far tail lifting out of the lake haze.
    tail = Canvas()
    tail.poly([(214, 162), (222, 142), (234, 128), (250, 122), (258, 126), (246, 130), (238, 140), (232, 162)], "#061319")
    for k, (tx, ty) in enumerate([(226, 138), (236, 127), (247, 121)]):
        tail.poly([(tx - 2, ty + 2), (tx - 3, ty - 5), (tx + 3, ty + 1)], "#2ab8d8")
    m.add(f'<g class="tail">{tail.svg()}</g>')

    # The creature.
    mon, tips, _ = monster()
    plates = "".join(f'<circle {m.st("br", 3.4, i * 0.45)} cx="{x}" cy="{y}" r="9" fill="url(#{m.glow_def("#3ad8ff", 0.75)})"/>' for i, (x, y) in enumerate(tips))
    eye = Canvas()
    eye.rect(96, 26, 3, 2, "#eaffff")
    eye.set(95, 27, "#3ad8ff")
    throat = f'<circle {m.st("br", 5, 1)} cx="104" cy="40" r="10" fill="url(#{m.glow_def("#3ad8ff", 0.5)})"/>'
    eyeg = f'<circle {m.st("br", 2.6, 0)} cx="97" cy="27" r="6" fill="url(#{m.glow_def("#bff4ff", 0.8)})"/>'
    m.add(f'<g class="breath">{plates}{mon.svg()}{throat}{eyeg}{eye.svg()}</g>')

    # Far trees and the campus.
    ft = Canvas()
    for x in range(0, W, 7):
        ft.ellipse(x + rng.uniform(-2, 2), 158 + rng.uniform(-2, 2), rng.uniform(5, 8), rng.uniform(4, 6), "#0b2a2e")
    ft.rect(0, 158, W, 14, "#0b2a2e")
    m.static(ft)

    win = lambda r: r.choice(["#ffd27a", "#17333c", "#17333c", "#f6c060", "#17333c"])  # noqa: E731
    bld = Canvas()
    wins = hall(bld, 18, 136, 86, 30, "#5f8c94", "#3d646c", "#a85a4a", "#7a3e38", win, rng, dome=("#2a8a8a", "#5ac8c0"))
    wins += hall(bld, 120, 144, 92, 24, "#547f88", "#365a62", "#9a5246", "#703834", win, rng, dome=("#267c7e", "#4ab4ae"))
    panes = tower_e(bld, 292, 76, 172, "#1e7088", "#0e3c50", "#2a8098", "#8fb4ba", "#587e86", "#b4d4d8", lit=0.3, rng=rng)
    m.static(bld)
    for wx, wy, ww, wh in wins:
        if rng.random() < 0.2:
            c = Canvas()
            c.rect(wx, wy, ww, wh, "#17333c")
            m.wrap("off", c.svg(), rng.uniform(8, 20), rng.uniform(0, 20))
    m.glow(326, 66, 9, "#ff3a2a", "br", 1.2, 0, peak=0.95)
    bc = Canvas()
    bc.rect(325, 65, 3, 3, "#ff6a5a")
    m.static(bc)
    glint(m, panes, 18, 5)

    # Mist round the legs and over the lawn.
    mist = Canvas(wrap=True)
    for i in range(9):
        streak(mist, int(i * 43 + rng.uniform(0, 20)), rng.randint(148, 164), rng.randint(30, 60), "#6aa8ac", "#4a8a90")
    m.scroll(mist, 140, rng.uniform(0, 100), right=True, opacity=0.35)

    # Helicopters.
    hb, ra, rb = chopper("#22404a", "#0c1c22")
    hsvg = hb.svg() + f'<g class="la" style="animation-duration:.16s">{ra.svg()}</g><g class="lb" style="animation-duration:.16s;animation-delay:-.08s">{rb.svg()}</g>'
    blink = '<rect class="sir" x="16" y="1" width="1" height="1" fill="#ff4a3a"/>'
    for x, y, hx, hy, dur, flip in [(210, 52, -70, 10, 16, False), (236, 26, 90, 14, 22, True)]:
        inner = f'<g transform="translate({x + (17 if flip else 0)} {y}){" scale(-1 1)" if flip else ""}">{hsvg}{blink}<path fill="#bff4ff" opacity=".12" d="M1 5l-26 34h14z"/></g>'
        m.add(f'<g {m.st("heli", dur, rng.uniform(0, 10), f"--hx:{hx}px;--hy:{hy}px")}><g {m.st("bob", 1.4, 0)}>{inner}</g></g>')

    # Trees and palms thrashing in the wind.
    trees = Canvas()
    crowns = []
    for cx in range(112, 290, 22):
        crowns.append(canopy(trees, cx + rng.uniform(-3, 3), 167 + rng.uniform(-2, 2), rng.uniform(7, 10), rng, "#082428", "#0f3a3c", "#1c5a54"))
    m.static(trees)
    for pts in crowns:
        rustle(m, pts, rng, "#3a8a7a", dur=(1.5, 3), share=0.07)
    for px, base, h, lean in [(110, 172, 34, -0.3), (232, 171, 40, 0.3), (274, 172, 44, -0.2)]:
        a, b = Canvas(), Canvas()
        palm(a, px, base, h, lean, "#3a5a5a", "#243c40", "#0c2e30", "#1e5a50", sway=-0.12)
        palm(b, px, base, h, lean, "#3a5a5a", "#243c40", "#0c2e30", "#1e5a50", sway=0.1)
        m.xfade(a, b, rng.uniform(1.6, 2.4), rng.uniform(0, 2))

    # Sidewalk, lamps, wet road.
    g = Canvas()
    g.rect(0, 172, W, 8, "#2a5058")
    g.hline(0, 172, W, "#417078")
    g.grad(0, 180, W, H, [(180, "#12303a"), (216, "#081c24")], step=6)
    for x in range(0, W, 24):
        g.hline(x, 197, 12, "#3a6870")
    lamps = [40, 136, 232, 328]
    for lx in lamps:
        g.vline(lx, 152, 20, "#0a1c20")
        g.hline(lx - 1, 151, 4, "#0a1c20")
        g.rect(lx + 2, 151, 2, 2, "#ffe6a0")
    m.static(g)
    for lx in lamps:
        m.glow(lx + 3, 152, 9, "#ffd27a", "br", rng.uniform(2, 4), rng.uniform(0, 4), peak=0.55)
        ref = Canvas()
        for y in range(182, 214, 2):
            ref.hline(lx + 2 + rng.randint(-1, 1), y, rng.randint(1, 3), "#8a8460")
        m.wrap("shim", ref.svg(), rng.uniform(1.8, 3.2), rng.uniform(0, 3))

    # Sirens: a patrol car parked on the kerb, lights far off.
    car = Canvas()
    car.rect(262, 174, 20, 5, "#dfe9ec")
    car.rect(266, 170, 11, 4, "#b4c8cc")
    car.rect(267, 171, 4, 3, "#17333c")
    car.rect(272, 171, 4, 3, "#17333c")
    car.hline(262, 177, 20, "#2a5ab0")
    car.rect(265, 179, 4, 2, "#06101a")
    car.rect(276, 179, 4, 2, "#06101a")
    m.static(car)
    for x, y, col, d in [(270, 169, "#ff3a2a", 0), (274, 169, "#3a7aff", 0.5), (150, 160, "#ff3a2a", 0.3), (156, 160, "#3a7aff", 0.8), (228, 163, "#3a7aff", 0.1)]:
        r = 8 if y > 165 else 4
        m.add(f'<circle class="sir" style="animation-delay:-{d}s" cx="{x}" cy="{y}" r="{r}" fill="url(#{m.glow_def(col, 0.85)})"/>')
        px = Canvas()
        px.rect(x - 1, y, 2, 1, col)
        m.add(f'<g class="sir" style="animation-delay:-{d}s">{px.svg()}</g>')

    cast = Cast(m, "k")
    # Students running for it; one has stopped to film.
    def student(**kw) -> Look:
        base = dict(skin=rng.choice(SKIN), hair=rng.choice(HAIR), shirt=rng.choice(["#eef2fa", "#dfe6f5"]), pants="#22263e", bag=rng.choice(["#2f5fb0", "#b04a3a", "#222838"]))
        base.update(kw)
        return Look(**base)

    for look, hh, ph in [(student(), 15, 0.1), (student(hair_style="pony", shirt="#f4c4d4"), 14, 0.42), (student(hair_style="long"), 14, 0.47), (student(shirt="#ffd34a", bag=None), 15, 0.78)]:
        cast.walker(look, hh, 178, True, ph, period=0.5, stride=1.05, gap=40, arms=None)
    film = student(prop="phone", bag="#222838", shirt="#e86a5a")
    cast.stay(film, 15, 122, 179, [Pose(arms=(120 + (2 if i == 3 else 0), -4), elbows=(40, 10), lean=-2, blink=i == 5) for i in range(6)], 3, 0, facing=-1)
    m.add(f'<circle class="sir" style="animation-duration:2s" cx="115" cy="162" r="3" fill="url(#{m.glow_def("#ff3a2a", 0.9)})"/>')

    # Everyone on wheels is leaving, rightwards.
    head = m.glow_def("#fff2b8", 0.7)
    tailg = m.glow_def("#ff3b30", 0.6)
    lights = f'<circle cx="11" cy="-14" r="5" fill="url(#{head})"/><circle cx="-13" cy="-8.5" r="3" fill="url(#{tailg})"/>'
    bikes = []
    for col in ["#e8e8f4", "#c83a3a", "#2a5ab0"]:
        bk, fr = scooter(col)
        bikes.append((cast.raw(f"sb{col}", bk), cast.raw(f"sf{col}", fr)))
    riders = [Look(skin=SKIN[i % 4], helmet=h, shirt=t, sleeves="long", pants="#22263e") for i, (h, t) in enumerate([("#c83a3a", "#3a5ab0"), ("#f4f4fa", "#eef2fa"), ("#ffd34a", "#2a2f50")])]
    pas = Look(skin=SKIN[0], helmet="#e86aa0", hair_style="long", shirt="#ffffff", pants="#2a3050", bag="#b04a3a")
    for feet, n, speed in [(193, 4, (9, 12)), (209, 5, (7, 10))]:
        for i in range(n):
            bk, fr = rng.choice(bikes)
            people = []
            if rng.random() < 0.5:
                people.append(f'<g transform="translate(-8 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(pas, 15, ride(arms=25, elbows=50))}"/></g>')
            people.append(f'<g transform="translate(-3 {seat_feet(15, -13):.1f})"><use href="#{cast.sid(rng.choice(riders), 15, ride())}"/></g>')
            cast.vehicle(bk, people, fr, feet, True, rng.uniform(*speed), i / n + rng.uniform(0, 0.5 / n), gap=rng.choice([0, 60]), glow=lights)

    bus = Canvas()
    bx = -52
    bus.rect(bx, 180, 46, 14, "#f2b830")
    bus.hline(bx, 180, 46, "#ffd860")
    bus.rect(bx, 190, 46, 2, "#c88a20")
    for k in range(6):
        bus.rect(bx + 3 + k * 7, 182, 5, 5, "#ffe8a8" if k % 2 else "#fff2c4")
    bus.rect(bx + 44, 182, 2, 8, "#fff2b8")
    for wx in (bx + 6, bx + 34):
        bus.rect(wx, 193, 5, 3, "#06101a")
    m.keyframed(f'<circle cx="{bx + 46}" cy="187" r="9" fill="url(#{head})"/>' + bus.svg(), "0%{transform:translateX(0)}40%,100%{transform:translateX(470px)}", 40, 12)

    # Rain slanting across, and ash-bright motes rising near the creature.
    for _ in range(26):
        x, y = rng.randint(-20, W), rng.randint(-10, 150)
        m.wrap("fall", f'<path stroke="#9ad8e0" opacity=".45" d="M{x} {y}l-2 5"/>', rng.uniform(0.7, 1.2), rng.uniform(0, 2), f"--d:{rng.randint(50, 70)}px;--dx:-{rng.randint(18, 26)}px")
    for _ in range(10):
        c = Canvas()
        c.set(rng.randint(4, 110), rng.randint(60, 150), rng.choice(["#7aeaff", "#3ad8ff"]))
        m.wrap("rise", c.svg(), rng.uniform(6, 11), rng.uniform(0, 11), f"--d:-{rng.randint(30, 60)}px;--dx:{rng.randint(-8, 12)}px")

    return write(s, "kaiju", "a colossus rising behind the UIT halls")


if __name__ == "__main__":
    print(build() // 1024, "KB")
