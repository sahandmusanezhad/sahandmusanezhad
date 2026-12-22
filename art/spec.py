"""The toolbox as a blueprint: the banner's car, half painted and half x-ray, with the tools each part stands for."""
import json
import os
from world import *
import car as C

W, H = 1280, 690
SC, CX, GY = .93, 226, 474                          # the car's scale, its left edge, and the ground line
LINE = "#A9C1FF"
LOGOS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos.json")))

# part, its tools, where the callout sits, and the point on the car it names (car space)
PARTS = (
    ("Bodywork", ("TypeScript", "Next.js", "React", "Tailwind CSS"), (548, 74), (330, 6), (0, 1)),
    ("Engine", ("Python", "NumPy", "pandas", "scikit-learn", "TensorFlow"), (884, 74), (622, 104), (0, 1)),
    ("Chassis", ("Docker", "Kubernetes", "Traefik", "Nginx", "Linux", "Vercel"), (56, 578), (330, 197), (0, -1)),
    ("Gearbox", ("FastAPI", "SQLAlchemy", "PostgreSQL", "Redis"), (560, 578), (520, 158), (0, -1)),
    ("Sensors", ("Playwright", "GitHub Actions"), (944, 578), (872, 160), (0, -1)),
)


def at(x, y):
    return CX + x * SC, GY - (232 - y) * SC


def wire():
    """The car as a draughtsman sees it: outline, glass, and what is under the skin. Car space."""
    o = [f'<g stroke="{LINE}" stroke-linecap="round" stroke-linejoin="round"><g stroke-width="2.6"><path d="{C.BODY}"/><path d="{C.GLASS}"/>'
         '<path d="M304 82C296 120 300 164 314 204M534 82C548 118 546 164 532 204M322 14L304 80" stroke-width="1.8"/></g>']
    for cx, cy in C.WHEELS:
        o.append(f'<g transform="translate({cx} {cy})"><circle r="70" stroke-width="2.4"/><circle r="54" stroke-width="1.8"/><circle r="35" stroke-width="1.4" stroke-dasharray="3 4"/><circle r="12" stroke-width="1.8"/>'
                 + "".join(f'<path d="M-3.600 -12L-5 -52M3.600 -12L5 -52" stroke-width="1.5" transform="rotate({i * 36})"/>' for i in range(10))
                 + '<path d="M-92 0H92M0 -92V92" stroke-width="1.2" stroke-dasharray="16 5 3 5" stroke-opacity=".75"/></g>')
    # engine, belts and radiator
    o.append('<g stroke-width="2"><path d="M572 112H668L676 160H580Z" fill="#A9C1FF" fill-opacity=".14"/><path d="M566 112L572 96H664L672 112Z" fill="#A9C1FF" fill-opacity=".22"/>'
             + "".join(f'<path d="M{580 + i * 22} 96V86C{580 + i * 22} 80 {594 + i * 22} 80 {594 + i * 22} 86V96M{582 + i * 22} 120V150"/>' for i in range(4)) +
             '<circle cx="688" cy="122" r="11"/><circle cx="686" cy="150" r="7"/><path d="M677 122L679 150M699 122L693 150"/>'
             '<path d="M812 118H828V188H812Z"/><path d="M812 126H828M812 134H828M812 142H828M812 150H828M812 158H828M812 166H828M812 174H828M812 182H828" stroke-width="1.2"/><path d="M700 116C740 108 780 112 812 124" stroke-width="1.5"/>'
             # gearbox, shaft, differential
             '<path d="M572 118L552 122L536 134L452 142V172L536 176L560 170L580 160Z" fill="#A9C1FF" fill-opacity=".18"/><path d="M536 134V176M512 137V175M488 139V174M466 141V173" stroke-width="1.4"/><path d="M500 137L494 112" /><circle cx="493" cy="108" r="5"/>'
             '<path d="M452 152H210M452 162H210"/><circle cx="186" cy="157" r="25" fill="#A9C1FF" fill-opacity=".18"/>'
             # tank, exhaust, springs
             '<path d="M226 104H286C292 104 296 108 296 114V140H222C216 128 216 112 226 104Z"/><path d="M596 170C560 186 540 186 520 186H70C54 186 46 190 30 190M598 178C566 194 540 194 520 194H72" stroke-width="1.5"/>'
             '<path d="M734 88L752 96L730 102L750 110L728 116L748 124L726 130L744 138M214 84L232 92L210 98L230 106L208 112L228 120L206 126L224 134" stroke-width="1.7"/>'
             # seat and steering wheel
             '<path d="M326 86C318 70 334 64 342 74C350 100 356 126 372 140L420 134C432 134 434 148 424 150L356 164C342 162 332 128 326 86Z" fill="#A9C1FF" fill-opacity=".10"/><path d="M448 66L472 112M460 90L506 104"/></g></g>')
    return "".join(o)


def logo(name, x, y, size):
    box, d = LOGOS[name]
    return f'<path transform="translate({n(x)} {n(y)}) scale({size / box:.4f})" d="{d}" fill="{PAPER}"/>'


def build():
    d = [f'<radialGradient id="bp" cx="640" cy="330" r="820" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#1D3585"/><stop offset=".55" stop-color="#14245F"/><stop offset="1" stop-color="#0B1539"/></radialGradient>',
         '<pattern id="g1" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" stroke="#A9C1FF" stroke-opacity=".10"/></pattern><pattern id="g2" width="130" height="130" patternUnits="userSpaceOnUse"><path d="M130 0H0V130" stroke="#A9C1FF" stroke-opacity=".20" stroke-width="1.2"/></pattern>',
         glow("scan", "#FFD79A", .8), C.defs(), '<clipPath id="paint"><rect x="-1200" y="-80" width="1640" height="420"/></clipPath>']
    # the clip rides on .scan and the car inside it rides on .hold, which undoes the movement: only the edge between paint and x-ray travels
    css = [CSS, ".scan,.hold{animation:scan 11s cubic-bezier(.5,0,.5,1) infinite alternate}.hold{animation-name:hold}"
                "@keyframes scan{0%,12%{transform:translateX(-270px)}88%,100%{transform:translateX(500px)}}@keyframes hold{0%,12%{transform:translateX(270px)}88%,100%{transform:translateX(-500px)}}"]
    o = [f'<rect width="{W}" height="{H}" fill="url(#bp)"/><rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>'
         f'<rect x="20" y="20" width="{W - 40}" height="{H - 40}" rx="6" stroke="{LINE}" stroke-opacity=".5" stroke-width="1.6"/>']
    o.append(L.text("BigShoulders-900", "Under", 100, 54, 128, fill=PAPER) + L.text("BigShoulders-900", "the hood", 100, 54, 222, fill=PAPER))
    o.append(f'<path d="M60 {GY}H{W - 60}" stroke="{LINE}" stroke-opacity=".7" stroke-width="2"/><path d="' + "".join(f"M{x} {GY}l-12 14" for x in range(84, W - 60, 24)) + f'" stroke="{LINE}" stroke-opacity=".35" stroke-width="1.4"/>')
    o.append(f'<g transform="translate({CX} {n(GY - 232 * SC)}) scale({SC})">{wire()}<g class="scan" clip-path="url(#paint)"><g class="hold"><path d="{C.BODY}" fill="#14245F"/>{C.car(beam=False, sweep=False, spin="")}</g></g>'
             f'<g class="scan"><ellipse cx="440" cy="118" rx="60" ry="190" fill="url(#scan)" fill-opacity=".55"/><path d="M440 -16V262" stroke="#FFE9C4" stroke-width="3"/><path d="M430 -16H450M430 262H450" stroke="#FFE9C4" stroke-width="3" stroke-linecap="round"/></g></g>')
    for i, (part, tools, (x, y), point, (_, down)) in enumerate(PARTS):
        px, py = at(*point)
        o.append(f'<g class="on" style="animation-delay:{.3 + i * .18:.2f}s">' + L.text("BarlowCondensed-700", part, 40, x, y + 6, fill=AMBER, tracking=.01))
        for k, t in enumerate(tools):
            o.append(logo(t, x + k * 64, y + 24, 44))
        lx = x + 22
        y0 = y + 84 if down > 0 else y - 40
        mid = py - abs(px - lx) if down > 0 else py + abs(px - lx)
        mid = max(y0, mid) if down > 0 else min(y0, mid)
        run = abs(mid - py)
        kx = px - (run if px > lx else -run)
        o.append(f'<path d="M{n(lx)} {n(y0)}V{n(mid)}' + (f"H{n(kx)}" if abs(kx - lx) > 1 else "") + f'L{n(px)} {n(py)}" stroke="{AMBER}" stroke-width="2.2" stroke-linejoin="round"/><circle cx="{n(px)}" cy="{n(py)}" r="10" stroke="{AMBER}" stroke-width="2.2"/><circle cx="{n(px)}" cy="{n(py)}" r="4.500" fill="{PALE}"/></g>')
    return svg(W, H, "Under the hood", "Blueprint of the red coupe, painted at the back and drawn as an x-ray at the front, with its parts labelled by the tools they stand for. "
               + " ".join(f"{p}: {', '.join(t)}." for p, t, *_ in PARTS), "".join(o), "".join(d), "".join(css))
