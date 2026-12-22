import random
from world import *
import car as C

W, H = 1280, 640
HORIZON, DECK, GROUND = 442, 470, 598          # city's feet, the elevated road's parapet, where the tyres stand
T, GAP = 2.6, 800                              # a street lamp every GAP px, every T seconds
SC, CX = .62, 128                              # the car's scale and left edge


def text_credit():
    """The credit line, set the way a film sets one."""
    o, y = [], 574
    for i, line in enumerate(("Python", "Data engineering", "Machine learning")):
        o.append(L.text("BarlowCondensed-600", line, 30, W - 44, y + i * 34 - 34, fill=PAPER, anchor="end", tracking=.01))
    return "".join(o)


def build():
    rng = random.Random(21)
    t = Towers("SAHAND", 286, W / 2 - 4, HORIZON, seed=8)
    sign, sw = neon("MUSANEZHAD", 62, W / 2, 424, tracking=.17, bad=6)
    sx0, sx1 = W / 2 - sw / 2, W / 2 + sw / 2
    skip = lambda x, y: y > 362 and sx0 - 22 < x < sx1 + 16

    d = [vgrad("sky", 0, HORIZON + 10, SKY),
         vgrad("tw", t.top, HORIZON, ((0, "#0B1030"), (.7, "#0A0E28"), (1, "#151238"))),
         vgrad("road", DECK + 26, H, ((0, "#2A2348"), (.12, "#191937"), (.5, "#0C0E22"), (1, "#05060F"))),
         vgrad("par", DECK, DECK + 30, ((0, "#5A4468"), (.14, "#2A2750"), (1, "#0E1129"))),
         vgrad("wet", DECK + 28, H - 20, ((0, ("#FFAE66", .5)), (.4, ("#E06A55", .16)), (1, ("#E06A55", 0)))),
         vgrad("mir", 0, 120, ((0, ("#fff", .34)), (1, ("#fff", 0)))),
         glow("halo", "#FFB266", .8, "#FFE3B0"), glow("pool", "#FFB266", .42), glow("sun", "#FFB066", .75), glow("bea", "#FF4030", .9),
         C.defs()]
    css = [CSS, C.CSS,
           f".lamps{{animation:go {T}s linear infinite}}@keyframes go{{to{{transform:translateX(-{GAP}px)}}}}",
           f".sweep{{animation:sw {T}s linear infinite}}@keyframes sw{{to{{transform:translateX(-{GAP / SC:.0f}px)}}}}",
           ".near{animation:nr .62s linear infinite}@keyframes nr{to{transform:translateX(-260px)}}",
           ".wall{animation:wl .78s linear infinite}@keyframes wl{to{transform:translateX(-240px)}}",
           ".enter{animation:en 2.4s cubic-bezier(.12,.75,.2,1) both}@keyframes en{from{transform:translateX(-820px)}}"]

    o = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', stars(rng, W, 190, 64)]
    o.append('<path d="M1172 58A21 21 0 1 0 1192 86A17 17 0 0 1 1172 58Z" fill="#FFF0D8"/>')
    o.append(f'<ellipse cx="560" cy="{HORIZON - 150}" rx="620" ry="300" fill="url(#sun)"/>')
    o.append(mountain(650, 44, HORIZON + 6))
    o.append(skyline(rng, -8, W + 20, HORIZON + 6, 26, 128, fill="#4B3A74", light=("#FFD9A0", .5), lit=.2))
    o.append(f'<path d="M0 {HORIZON + 2}H{W}V{DECK + 6}H0Z" fill="#0A0C24"/><path d="M0 {HORIZON + 2}H{W}" stroke="#FF9A6B" stroke-opacity=".35" stroke-width="2"/>')
    # antennas and their aviation lights
    ant = [(t.g[2][1] + 34, 30), (t.g[4][1] + 26, 22), (t.g[5][1] + 60, 34), (t.g[1][1] + 88, 20)]
    for i, (x, h) in enumerate(ant):
        o.append(f'<path d="M{n(x)} {n(t.top + 2)}v-{h}M{n(x - 4)} {n(t.top - h * .45)}h8" stroke="#0B1030" stroke-width="2"/>')
        o.append(f'<g class="bea" style="animation-delay:-{i * .7:.1f}s"><circle cx="{n(x)}" cy="{n(t.top - h)}" r="16" fill="url(#bea)"/><circle cx="{n(x)}" cy="{n(t.top - h)}" r="2.4" fill="#FF7A66"/></g>')
    o.append(t.draw(skip))
    # the building that carries the sign
    bx0, bx1 = sx0 - 34, sx1 + 28
    o.append(f'<path d="M{n(bx0)} {DECK + 4}V436H{n(bx1)}V{DECK + 4}Z" fill="#050817"/>')
    o.append('<path d="' + "".join(f"M{n(x)} 438V372" for x in [bx0 + 12 + i * (bx1 - bx0 - 24) / 9 for i in range(10)]) + f'M{n(bx0 + 6)} 376H{n(bx1 - 6)}M{n(bx0 + 6)} 430H{n(bx1 - 6)}" stroke="#0A0D22" stroke-width="2.6"/>')
    o.append(sign)
    # low roofs in front of everything
    o.append(skyline(rng, -6, bx0 - 6, DECK + 6, 14, 58, 26, 64, fill="#050817", light=(AMBER, .85), lit=.13, win=(4, 5.4, 9.5, 11)))
    o.append(skyline(rng, bx1 + 4, W + 10, DECK + 6, 14, 58, 26, 64, fill="#050817", light=(AMBER, .85), lit=.13, win=(4, 5.4, 9.5, 11)))
    # road
    o.append(f'<rect y="{DECK + 28}" width="{W}" height="{H}" fill="url(#road)"/>')
    streak = random.Random(4)
    o.append('<g fill="url(#wet)">' + "".join(f'<rect x="{n(x)}" y="{DECK + 28}" width="{n(streak.uniform(3, 20))}" height="{n(streak.uniform(40, 120))}" fill-opacity="{streak.uniform(.12, .5):.2f}"/>'
                                                for x in [streak.uniform(0, W) for _ in range(46)]) + "</g>")
    # lamps, their light on the road, and the parapet sliding past
    lamp = []
    for i in range(3):
        x = 420 + i * GAP
        lamp.append(f'<path d="M{x} {DECK + 6}V262C{x} 236 {x - 12} 226 {x - 40} 224" stroke="#0A0D24" stroke-width="6" stroke-linecap="round"/>'
                    f'<path d="M{x - 2.5} {DECK}V262C{x - 2} 240 {x - 14} 229 {x - 40} 227" stroke="#FFB27A" stroke-opacity=".55" stroke-width="1.4"/>'
                    f'<path d="M{x - 74} 226C{x - 70} 218 {x - 44} 217 {x - 36} 222L{x - 38} 228Z" fill="#0A0D24"/><ellipse cx="{x - 57}" cy="228" rx="15" ry="3.4" fill="#FFF3D2"/>'
                    f'<circle cx="{x - 57}" cy="230" r="86" fill="url(#halo)"/><ellipse cx="{x - 57}" cy="{GROUND - 46}" rx="270" ry="34" fill="url(#pool)"/>')
    o.append(f'<g class="lamps">{"".join(lamp)}</g>')
    o.append(f'<rect y="{DECK}" width="{W}" height="30" fill="url(#par)"/><path d="M0 {DECK + .8}H{W}" stroke="#FFC48F" stroke-opacity=".7" stroke-width="1.6"/>')
    o.append('<g class="wall">' + "".join(f'<path d="M{i * 120} {DECK + 2}v28" stroke="#080A1C" stroke-width="2.4"/><rect x="{i * 120 + 54}" y="{DECK + 11}" width="13" height="5" rx="1" fill="#FF9A4A"/>' for i in range(14)) + "</g>")
    # the car's mirror image on the wet road, then the car
    y = GROUND - 232 * SC
    o.append(f'<mask id="mm" maskUnits="userSpaceOnUse" x="0" y="{GROUND}" width="{W}" height="120"><g transform="translate(0 {GROUND})"><rect width="{W}" height="120" fill="url(#mir)"/></g></mask>')
    o.append(f'<g class="enter"><g mask="url(#mm)"><g transform="translate({CX} {GROUND + 232 * SC - 4}) scale({SC} -{SC})"><path d="{C.BODY}" fill="#B71C28"/><path d="{C.GLASS}" fill="#10163A"/>'
             + "".join(f'<circle cx="{a}" cy="{b}" r="72" fill="#04050B"/><circle cx="{a}" cy="{b}" r="50" fill="#4A5478"/>' for a, b in C.WHEELS) + "</g></g>"
             f'<ellipse cx="{n(CX + 446 * SC)}" cy="{GROUND - 1}" rx="{n(440 * SC)}" ry="9" fill="#020309" fill-opacity=".9"/>'
             f'<g class="bob"><g transform="translate({CX} {n(y)}) scale({SC})">{C.car(sweep=True)}</g></g></g>')
    # nearest lane line
    o.append('<g class="near">' + "".join(f'<path d="M{i * 260 - 20} 626h136l-9 7h-136z" fill="#F7EBDA" fill-opacity=".62"/>' for i in range(7)) + "</g>")
    o.append(text_credit())
    s = svg(W, H, "Sahand Musanezhad", "A city at dusk whose towers spell SAHAND, with a rooftop neon sign reading MUSANEZHAD and snow-topped Mount Sahand behind. "
            "A red coupe drives past on the wet road in front, street lamps sliding over it.", "".join(o), "".join(d), "".join(css))
    return s
