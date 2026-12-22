import random
from world import *
import car as C
import sahand as M

W, H = 1280, 560
T = 2.6                                             # one street lamp every T seconds, as in the hero


def bokeh(gid, color):
    """A point of light through an open lens: an even disc, a shade brighter at its rim."""
    return (f'<radialGradient id="{gid}"><stop offset="0" stop-color="{color}" stop-opacity=".50"/><stop offset=".78" stop-color="{color}" stop-opacity=".62"/>'
            f'<stop offset=".93" stop-color="{color}" stop-opacity=".78"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def build():
    rng = random.Random(9)
    d = [vgrad("night", 0, H, ((0, "#0A0F2A"), (.55, "#141840"), (1, "#241B45"))),
         bokeh("b0", "#FFB45E"), bokeh("b1", "#FFDFA8"), bokeh("b2", "#FF5B45"), bokeh("b3", "#7FA6FF"), glow("dashlight", "#FF9A54", .5), glow("pass", "#FFD9A0", .9),
         vgrad("hood", 488, H, ((0, "#7A1424"), (.35, "#4A0B18"), (1, "#16040B"))),
         '<linearGradient id="shade" x1="0" x2="1"><stop offset="0" stop-color="#070B1D" stop-opacity=".82"/><stop offset=".46" stop-color="#070B1D" stop-opacity=".55"/><stop offset=".64" stop-color="#070B1D" stop-opacity="0"/></linearGradient>',
         M.defs(), f'<clipPath id="glass"><path d="M64 0H{W - 64}L{W + 30} 470C{W * .75:.0f} 508 {W * .25:.0f} 508 -30 470Z"/></clipPath>']
    css = [CSS, M.CSS,
           f".lamp{{animation:lp {T}s ease-in-out infinite}}@keyframes lp{{0%,100%{{opacity:.62}}46%{{opacity:1}}}}",
           f".flare{{animation:fl {T}s linear infinite}}@keyframes fl{{0%,18%{{transform:translateX(0)}}72%,100%{{transform:translateX(-560px)}}}}",
           f".up{{animation:up {T}s linear infinite}}@keyframes up{{from{{transform:translate(120px,330px) scale(.6)}}to{{transform:translate(-150px,-420px) scale(1.25)}}}}",
           ".ride{animation:rd 1.3s ease-in-out infinite alternate}@keyframes rd{to{transform:translateY(-3px)}}",
           ".dr{animation:dr 16s ease-in-out infinite alternate}@keyframes dr{to{transform:translateX(-46px)}}"]
    o = [f'<rect width="{W}" height="{H}" fill="url(#night)"/>']
    # the avenue behind the car, out of focus: two rows of lamps falling away, windows and tail lights between
    bok = []
    for i in range(9):
        k = (i / 8) ** 1.6
        r = 44 - 34 * k
        for side in (-1, 1):
            bok.append((640 + side * (640 - 560 * k) + rng.uniform(-8, 8), 70 + 128 * k + rng.uniform(-8, 8), r, 0 if side < 0 else 1, .62))
    for _ in range(54):
        x = rng.uniform(20, W - 20)
        bok.append((x, rng.gauss(236, 44), rng.uniform(6, 26) * (.5 + abs(x - 640) / 900), rng.choice((0, 0, 1, 2, 2, 3)), rng.uniform(.28, .62)))
    o.append('<g class="dr">' + "".join(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="url(#b{c})" fill-opacity="{op:.2f}"/>' for x, y, r, c, op in bok) + "</g>")
    # seats
    o.append('<path d="M770 560C764 430 770 330 800 262C812 226 840 208 900 204H1000C1060 208 1088 226 1100 262C1130 330 1136 430 1130 560Z" fill="#0B0D20"/><path d="M856 210C850 160 868 138 900 134H1000C1032 138 1050 160 1044 210Z" fill="#0E1126"/>'
             '<path d="M1100 262C1130 330 1136 430 1130 560" stroke="#FFB27A" stroke-opacity=".4" stroke-width="2.5"/>'
             '<path d="M130 560C126 440 132 350 156 290C168 256 196 242 244 240H340C390 242 416 256 428 290C452 350 458 440 454 560Z" fill="#0B0D20" fill-opacity=".75"/>')
    # the driver
    o.append(f'<g class="ride"><g transform="translate(724 2) scale(.752)">{M.portrait()}</g></g>')
    # the wheel, low in the frame, lit by the dials
    o.append('<ellipse cx="952" cy="520" rx="300" ry="90" fill="url(#dashlight)" fill-opacity=".55"/><path d="M700 640A258 258 0 0 1 1204 640" stroke="#04050D" stroke-width="27"/><path d="M700 640A258 258 0 0 1 1204 640" stroke="#1C1F3C" stroke-width="19"/>'
             '<path d="M716 585A258 258 0 0 1 1188 585" stroke="#FFB27A" stroke-opacity=".5" stroke-width="2.4" transform="translate(0 -8)"/>')
    # glass: passing lamps climb it, and it holds the city's reflection
    o.append(f'<g clip-path="url(#glass)"><g class="up"><ellipse cx="700" cy="250" rx="190" ry="70" fill="url(#pass)" fill-opacity=".20" transform="rotate(-24 700 250)"/></g>'
             '<path d="M330 0L120 480H250L470 0Z" fill="#9FB4FF" fill-opacity=".05"/><path d="M520 0L300 496H336L560 0Z" fill="#9FB4FF" fill-opacity=".05"/></g>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#shade)"/>')
    # frame: roof, pillars, mirror, dash
    o.append(f'<path d="M0 0H{W}V26C{W * .7:.0f} 8 {W * .3:.0f} 8 0 26Z" fill="#04050D"/><path d="M0 26C{W * .3:.0f} 8 {W * .7:.0f} 8 {W} 26" stroke="#FFB27A" stroke-opacity=".28" stroke-width="2"/>'
             f'<path d="M{W} 0V{H}H{W - 6}C{W - 26} 380 {W - 60} 150 {W - 96} 0Z" fill="#04050D"/><path d="M{W - 96} 0C{W - 60} 150 {W - 26} 380 {W - 6} {H}" stroke="#FFC48F" stroke-opacity=".55" stroke-width="2.6"/>'
             f'<path d="M0 0V{H}H6C26 380 60 150 96 0Z" fill="#04050D"/>')
    # hood, wipers and mirror: it is the car from the banner
    o.append(f'<path d="M0 {H}V518C220 492 420 484 640 484C860 484 1060 492 {W} 518V{H}Z" fill="url(#hood)"/><path d="M0 518C220 492 420 484 640 484C860 484 1060 492 {W} 518" stroke="#FFC48F" stroke-opacity=".75" stroke-width="2.4"/>'
             f'<path d="M0 534C240 508 440 500 640 500C840 500 1040 508 {W} 534L{W} 540C1040 516 840 508 640 508C440 508 240 516 0 540Z" fill="#FF7A62" fill-opacity=".45"/>'
             '<path d="M150 500L520 474M700 474L1070 490" stroke="#030409" stroke-width="6" stroke-linecap="round"/>'
             '<path d="M640 8V26" stroke="#04050D" stroke-width="12"/><path d="M556 26H724C732 26 737 31 735 39L728 62C726 69 720 73 712 73H568C560 73 554 69 552 62L545 39C543 31 548 26 556 26Z" fill="#04050D"/>'
             '<path d="M560 32H720C726 32 729 35 728 40L722 60C720 65 716 67 711 67H569C564 67 560 65 558 60L552 40C551 35 554 32 560 32Z" fill="#1A1D42"/><circle cx="604" cy="53" r="6" fill="url(#b2)"/><circle cx="622" cy="53" r="6" fill="url(#b2)"/><circle cx="668" cy="48" r="9" fill="url(#b0)"/><circle cx="694" cy="52" r="6" fill="url(#b1)"/>')
    # the line
    y, size = 196, 94
    for line in ("I turn messy", "marketplaces", "into honest data."):
        o.append(L.text("BigShoulders-800", line, size, 120, y, fill=PAPER, tracking=.005))
        y += 92
    return svg(W, H, "Sahand at the wheel", "Sahand Musanezhad driving at night, seen through the windscreen: swept-up hair, dark rectangular glasses, moustache and chin beard, sage tee. "
               "Beside the portrait, the line: I turn messy marketplaces into honest data.", "".join(o), "".join(d), "".join(css))
