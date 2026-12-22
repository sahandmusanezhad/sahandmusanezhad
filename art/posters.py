import random
from world import *
from car import glow

W, H = 640, 800
GUTTER = 13


def half(side, *scene):
    """One of a pair shown side by side at width 50%: the gap between them is drawn in, so no space or percentage has to make it."""
    s, x = svg(W, H, *scene), 0 if side == "left" else -GUTTER
    return s.replace(f'width="{W}" height="{H}" viewBox="0 0 {W} {H}"', f'width="{W + GUTTER}" height="{H}" viewBox="{x} 0 {W + GUTTER} {H}"', 1)


def copy(lines, x, y, size=33, lead=40, fill=PAPER, face="BarlowCondensed-600"):
    return "".join(L.text(face, s, size, x, y + i * lead, fill=fill, tracking=.004) for i, s in enumerate(lines))


# ------------------------------------------------------------------ the car from the front (right half; mirrored)
HALF = "M0 6C40 4 78 6 100 12C122 18 134 30 142 46L170 96C196 94 218 104 230 124C240 142 246 170 244 196C243 224 240 246 232 262L206 274H0Z"


def front(u="f"):
    """Head-on, centred on x=0, tyres on y=300."""
    def both(s):
        return s + f'<g transform="scale(-1 1)">{s}</g>'
    o = [both('<path d="M172 200H236V284C236 294 230 300 220 300H188C178 300 172 294 172 284Z" fill="#030409"/><path d="M180 262V290M190 262V296M202 262V298M214 262V297M226 262V292" stroke="#14182C" stroke-width="2.4"/>')]
    o.append(both(f'<path d="{HALF}" fill="url(#{u}p)"/>'))
    # roof and windscreen
    o.append(both('<path d="M0 6C40 4 78 6 100 12C122 18 134 30 142 46L172 100L150 104L120 40C114 28 104 22 88 19C60 15 30 14 0 14Z" fill="#1C040C"/>'))
    o.append('<path d="M-88 20C-60 15 60 15 88 20C104 23 113 29 119 41L148 102C60 114 -60 114 -148 102L-119 41C-113 29 -104 23 -88 20Z" fill="url(#fwind)"/>'
             '<g fill="#05070F"><path d="M42 110C42 92 52 86 65 83C62 76 61 66 63 59C60 54 60 46 66 42C70 36 80 32 92 31C98 33 103 38 103 44C104 50 103 55 101 59C103 66 102 76 99 83C112 86 122 92 122 106Z"/></g><path d="M68 65H80V71H69ZM85 65H97L96 71H85Z" stroke="#A9B2E0" stroke-opacity=".8" stroke-width="1.4"/>'
             '<path d="M-60 16L-104 106H-70L-30 15Z" fill="#B59BE8" fill-opacity=".12"/><path d="M-14 15L-46 109H-34L-4 15Z" fill="#B59BE8" fill-opacity=".10"/>')
    # hood: bulge, creases, and the tunnel's lamps running over it
    o.append(f'<g clip-path="url(#{u}h)"><path d="M-172 96C-60 112 60 112 172 96L214 120C196 150 130 176 0 176C-130 176 -196 150 -214 120Z" fill="url(#{u}hd)"/>'
             '<g class="run"><path d="M-300 60H300L330 84H-330Z" fill="#FFD0A0" fill-opacity=".34"/><path d="M-300 -30H300L330 -6H-330Z" fill="#FFD0A0" fill-opacity=".34"/></g></g>')
    o.append(both('<path d="M34 108C42 130 48 152 50 176" stroke="#2A0610" stroke-width="3"/><path d="M37 108C45 130 51 152 53 176" stroke="#FF9A7C" stroke-opacity=".8" stroke-width="1.6"/>'
                  '<path d="M168 97C196 95 217 105 229 125C238 141 244 168 243 194" stroke="#FFC59A" stroke-width="3" stroke-linecap="round"/><path d="M0 5C40 3 78 5 100 11C122 17 134 29 142 45L169 95" stroke="#FFD9B4" stroke-width="2.6"/>'
                  '<path d="M150 103C170 112 186 126 194 142" stroke="#FF9A7C" stroke-opacity=".7" stroke-width="2"/>'))
    # nose edge, lamps, mouth, splitter
    o.append(both('<path d="M0 178C70 178 126 170 160 152" stroke="#FFB08C" stroke-opacity=".85" stroke-width="2.2"/><path d="M124 178C150 170 190 150 224 140C230 150 232 162 230 172C200 186 150 190 128 188Z" fill="#06070F"/>'
                  '<g class="beam"><path d="M136 179C160 172 192 156 221 148C224 154 225 160 224 165C198 176 160 183 138 184Z" fill="#F2F6FF"/><path d="M136 179C160 172 192 156 221 148" stroke="#fff" stroke-width="3"/></g>'
                  '<path d="M150 206C176 204 206 200 228 194C232 214 230 232 224 246L168 248Z" fill="#08050D"/><path d="M158 218H230M162 232H228" stroke="#4A1220" stroke-width="2"/>'))
    o.append('<path d="M-134 204C-60 212 60 212 134 204L116 250C60 258 -60 258 -116 250Z" fill="#07050C"/><path d="M-130 216C-60 223 60 223 130 216M-125 228C-60 234 60 234 125 228M-120 240C-60 246 60 246 120 240" stroke="#33111C" stroke-width="2"/>'
             '<path d="M-232 262C-120 278 120 278 232 262L222 276H-222Z" fill="#030308"/><path d="M-226 264C-120 280 120 280 226 264" stroke="#FF8A5C" stroke-opacity=".55" stroke-width="2"/>'
             '<rect x="-62" y="212" width="124" height="33" rx="4" fill="#F4EDE0"/><rect x="-59" y="215" width="118" height="27" rx="2.5" stroke="#23243A" stroke-width="1.6"/>'
             + L.text("BarlowCondensed-700", "CARO", 27, 1, 238, fill="#15162A", anchor="middle", tracking=.16))
    o.append(both('<path d="M160 92L176 82L186 92L168 99Z" fill="#4A0B17"/><path d="M172 84C176 72 192 67 206 71C215 74 217 85 210 92L182 96C174 95 170 91 172 84Z" fill="#8E1524"/><path d="M174 81C178 72 192 69 205 72" stroke="#FFD0A8" stroke-width="2"/>'))
    o.append(both(f'<g class="beam"><circle cx="182" cy="166" r="150" fill="url(#{u}g)"/><ellipse cx="182" cy="166" rx="330" ry="10" fill="url(#{u}g)" fill-opacity=".55"/></g>'))
    return "".join(o)


def front_defs(u="f"):
    from car import glow
    return (vgrad(u + "p", 0, 274, ((0, "#7E1322"), (.36, "#C4242C"), (.5, "#E8483E"), (.62, "#A01826"), (.82, "#4E0A18"), (1, "#1E040C"))) +
            vgrad(u + "hd", 96, 178, ((0, "#6A0F1E"), (.55, "#B81F2A"), (1, "#F05A48"))) + vgrad("fwind", 14, 112, ((0, "#241C46"), (1, "#080B1E"))) +
            glow(u + "g", "#FFEBC6", .95, "#FFFFFF") + f'<clipPath id="{u}h"><path d="M-172 96C-60 112 60 112 172 96L214 120C196 150 130 176 0 176C-130 176 -196 150 -214 120Z"/></clipPath>')


def caro():
    vx, vy = 320, 512                                     # where the tunnel vanishes, behind the car
    T, N = 1.5, 1.62                                      # lamps shrink by N towards it every T seconds
    d = [vgrad("bg", 0, H, ((0, "#14050F"), (.45, "#2C0A18"), (.64, "#5A1420"), (.72, "#1C0A16"), (1, "#07040B"))), front_defs(),
         vgrad("flr", 640, H, ((0, "#2A0D1A"), (1, "#050308"))), glow("vp", "#FF9A5A", .9, "#FFE0B0"), glow("rf", "#D8322F", .55), glow("lg", "#FFB45E", .5),
         vgrad("fade", 0, 420, ((0, ("#14050F", 1)), (.72, ("#14050F", .92)), (1, ("#14050F", 0))))]
    css = [CSS, f".tun{{transform-origin:{vx}px {vy}px;animation:tun {T}s linear infinite}}@keyframes tun{{to{{transform:scale({1 / N:.4f})}}}}",
           f".run{{animation:run {T}s linear infinite}}@keyframes run{{from{{transform:translateY(90px)}}to{{transform:translateY(0)}}}}",
           ".beam{animation:beam 1.6s steps(1) .5s both}@keyframes beam{0%{opacity:.05}30%{opacity:.9}38%{opacity:.1}58%{opacity:1}}",
           ".ride{animation:rd 1.3s ease-in-out infinite alternate}@keyframes rd{to{transform:translateY(-3px)}}"]
    o = [f'<rect width="{W}" height="{H}" fill="url(#bg)"/>']
    ribs = []
    for k in range(-1, 8):
        s = 2.9 / N ** k
        w = 330 * s
        ribs.append(f'<path d="M{n(vx - w)} {n(vy + 118 * s)}V{n(vy - 60 * s)}A{n(w)} {n(w * .92)} 0 0 1 {n(vx + w)} {n(vy - 60 * s)}V{n(vy + 118 * s)}" stroke="#7A2230" stroke-opacity="{max(.12, .5 - .05 * k):.2f}" stroke-width="{n(max(.8, 7 * s))}"/>')
        for side in (-1, 1):
            x, y, lw, lh = vx + side * w * .955, vy - 92 * s, 15 * s, 46 * s
            ribs.append(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(66 * s)}" ry="{n(74 * s)}" fill="url(#lg)"/><rect x="{n(x - lw / 2)}" y="{n(y - lh / 2)}" width="{n(lw)}" height="{n(lh)}" rx="{n(lw / 2)}" fill="#FFDDA0"/>')
    o.append(f'<g class="tun">{"".join(ribs)}</g><circle cx="{vx}" cy="{vy}" r="210" fill="url(#vp)"/>')
    o.append(f'<path d="M0 {H}V690L{vx - 60} {vy + 60}H{vx + 60}L{W} 690V{H}Z" fill="url(#flr)"/>')
    o.append(f'<rect width="{W}" height="420" fill="url(#fade)"/>')
    gy = 742
    o.append(f'<ellipse cx="320" cy="{gy + 22}" rx="300" ry="46" fill="url(#rf)"/>' + "".join(f'<ellipse cx="{320 + sx * 196}" cy="{gy + 30}" rx="26" ry="70" fill="url(#fg)" fill-opacity=".5"/>' for sx in (-1, 1)))
    o.append(f'<ellipse cx="320" cy="{gy}" rx="280" ry="15" fill="#020206"/><g class="ride"><g transform="translate(320 {gy - 300 * 1.08:.0f}) scale(1.08)">{front()}</g></g>')
    o.append(L.text("BigShoulders-900", "CARO", 196 / L.cap("BigShoulders-900", 1), 40, 242, fill=PAPER, tracking=.0))
    o.append(copy(("What is that used car worth?", "CARO answers with evidence,", "or says why it can\u2019t."), 44, 300))
    return half("left", "CARO", "Poster: a red coupe seen head-on in a tunnel, headlights on, its plate reading CARO. What is that used car worth? CARO answers with evidence, or says why it can't.",
               "".join(o), "".join(d), "".join(css))


# ------------------------------------------------------------------ SorinFlow: a facade, every lit window a home on the market
def window(x, y, scene, i, ww=112, wh=88, lit=True, rail=False, tone=0):
    inner = ("url(#in0)", "url(#in1)", "url(#in2)")[tone]
    o = [f'<g transform="translate({x} {y})">']
    if lit:
        o.append(f'<ellipse cx="{ww / 2}" cy="{wh + 6}" rx="98" ry="54" fill="url(#spill)"/>')
    o.append(f'<rect x="-6" y="-6" width="{ww + 12}" height="{wh + 12}" fill="#0B1130"/><rect width="{ww}" height="{wh}" fill="#141B40"/><path d="M0 0H46L10 {wh}H0Z" fill="#2B3569" fill-opacity=".5"/>')
    if lit:
        o.append(f'<g class="on" style="animation-delay:{.3 + i * .24:.2f}s"><rect width="{ww}" height="{wh}" fill="{inner}"/><g clip-path="url(#pane)">{scene}</g></g>')
    o.append(f'<path d="M{ww / 2} 0V{wh}" stroke="#0B1130" stroke-width="4"/><path d="M-10 {wh + 6}H{ww + 10}" stroke="#4C5A9C" stroke-width="5"/><path d="M-10 {wh + 9.500}H{ww + 10}" stroke="#0A0F2A" stroke-width="3"/>')
    if rail:
        o.append(f'<path d="M-10 {wh - 30}H{ww + 10}" stroke="#080C22" stroke-width="4"/><path d="' + "".join(f"M{-8 + k * 10.7:.0f} {wh - 30}V{wh + 4}" for k in range(13)) + '" stroke="#080C22" stroke-width="2.4"/>')
    return "".join(o) + "</g>"


D, D2 = "#2A1226", "#5A2B30"
SCENES = dict(
    reader=f'<path d="M84 88V34" stroke="{D}" stroke-width="3"/><path d="M70 36L78 18H92L100 36Z" fill="#FFF3CE"/><path d="M10 88V58C10 50 16 46 24 46H44C52 46 56 50 56 58V88Z" fill="{D2}"/><circle cx="36" cy="36" r="10" fill="{D}"/><path d="M22 88C20 62 26 50 37 49C48 50 54 60 56 74L70 70L72 78L52 86V88Z" fill="{D}"/><path d="M58 66L74 60L78 74L62 80Z" fill="#FFF3CE"/>',
    cat=f'<path d="M0 0H16C18 30 12 60 4 88H0ZM112 0H96C94 30 100 60 108 88H112Z" fill="#C4552F"/><path d="M34 88C30 70 36 58 46 54C44 48 45 42 46 38L52 43H60L66 38C67 42 68 48 66 54C76 60 78 74 76 88Z" fill="{D}"/><g class="tail2"><path d="M74 84C92 86 96 70 88 60" stroke="{D}" stroke-width="6" stroke-linecap="round"/></g>',
    plant=f'<path d="M30 88L34 64H58L62 88Z" fill="{D2}"/><path d="M46 66C44 46 30 40 20 42C26 52 36 58 46 66C40 42 48 28 44 16C58 24 54 46 48 66C54 48 70 42 80 46C74 56 60 60 46 66Z" fill="{D}"/><path d="M88 0V20" stroke="{D}" stroke-width="2"/><path d="M78 20H98L94 32H82Z" fill="#FFF3CE"/>',
    tv='<rect x="58" y="34" width="46" height="30" rx="2" fill="#101533"/><rect class="tvs" x="61" y="37" width="40" height="24" fill="#CFE0FF"/><path d="M4 88V62H50V88Z" fill="#131A44"/><circle cx="20" cy="52" r="9" fill="#0B1030"/><circle cx="38" cy="55" r="8" fill="#0B1030"/><path d="M8 66C10 58 30 58 32 68L46 66V72H8Z" fill="#0B1030"/>',
    talk=f'<circle cx="32" cy="34" r="10" fill="{D}"/><path d="M16 88C16 62 22 48 33 47C44 48 48 62 48 88Z" fill="{D}"/><path d="M46 60L58 50" stroke="{D}" stroke-width="6" stroke-linecap="round"/><circle cx="80" cy="30" r="10" fill="{D2}"/><path d="M64 88C64 60 70 44 80 43C91 44 97 60 97 88Z" fill="{D2}"/><path d="M71 25C74 16 90 18 91 32L92 46C86 40 84 30 71 25Z" fill="{D}"/>',
    boxes=f'<path d="M10 88V56H46V88ZM22 56V32H50V56ZM56 88V64H84V88Z" fill="{D2}"/><path d="M28 56V88M36 32V56M70 64V88" stroke="#FFC873" stroke-opacity=".55" stroke-width="3"/><path d="M92 0V16" stroke="{D}" stroke-width="2"/><circle cx="92" cy="21" r="6" fill="#FFF7DC"/>',
    cook=f'<path d="M0 62H112V88H0Z" fill="{D2}"/><path d="M78 0V16" stroke="{D}" stroke-width="2"/><path d="M64 26C64 18 92 18 92 26Z" fill="{D}"/><circle cx="34" cy="26" r="9" fill="{D}"/><path d="M18 66C18 46 24 38 34 37C45 38 50 46 51 52L70 54V60L48 60L50 66Z" fill="{D}"/><path d="M68 54H94V62H70Z" fill="{D}"/><path class="steam" d="M76 50C72 44 80 42 76 34M86 50C82 44 90 42 86 34" stroke="#FFF3CE" stroke-width="2.4" stroke-linecap="round"/>',
    shelf=f'<path d="M8 10H60V88H8Z" fill="{D2}"/><path d="M8 34H60M8 60H60" stroke="{D}" stroke-width="3"/><path d="M13 16V33M19 14V33M26 18V33M40 15V33M47 19L51 33M14 42V59M22 39V59M44 41V59M52 44V59M16 66V87M30 68V87M37 65V87" stroke="#FFC873" stroke-width="4"/><path d="M84 88V46" stroke="{D}" stroke-width="3"/><path d="M72 48L78 30H92L98 48Z" fill="#FFF3CE"/>',
    blinds="".join(f'<path d="M0 {4 + k * 8}H112" stroke="#8A3F2C" stroke-width="4"/>' for k in range(7)) + f'<path d="M66 88C66 74 72 68 80 67C90 68 94 76 94 88Z" fill="{D}"/>',
    desk=f'<path d="M6 66H106V72H6Z" fill="{D}"/><path d="M14 72V88M98 72V88" stroke="{D}" stroke-width="4"/><rect x="58" y="40" width="36" height="24" rx="2" fill="{D}"/><rect x="61" y="43" width="30" height="18" fill="#DDEBFF"/><circle cx="32" cy="32" r="10" fill="{D}"/><path d="M22 26C22 18 30 14 40 18L44 24Z" fill="{D}"/><path d="M14 66C14 50 22 43 32 42C44 43 48 54 58 60V66Z" fill="{D}"/>',
)


def sorin():
    from car import defs as cdefs, car, CSS as CCSS
    base = 850                                            # the coupe is parked at the kerb, cropped by the poster's edge
    d = [vgrad("wall", 0, H, ((0, "#1B2550"), (.5, "#18204A"), (1, "#0D1230"))),
         '<radialGradient id="in0" cx=".7" cy=".3" r=".9"><stop offset="0" stop-color="#FFE2A0"/><stop offset=".55" stop-color="#FFB357"/><stop offset="1" stop-color="#D86B3A"/></radialGradient>'
         '<radialGradient id="in1" cx=".3" cy=".3" r=".9"><stop offset="0" stop-color="#FFEDC4"/><stop offset=".6" stop-color="#FFC675"/><stop offset="1" stop-color="#E2874A"/></radialGradient>'
         '<radialGradient id="in2" cx=".75" cy=".5" r=".9"><stop offset="0" stop-color="#9CC0FF"/><stop offset=".6" stop-color="#4865B8"/><stop offset="1" stop-color="#27326E"/></radialGradient>'
         '<clipPath id="pane"><rect width="112" height="88"/></clipPath>',
         glow("spill", "#FFB45E", .34), vgrad("street", 700, H, ((0, ("#070A1C", 0)), (.6, ("#070A1C", .8)), (1, "#04050E"))), cdefs()]
    css = [CSS, ".tail2{transform-origin:76px 84px;animation:tl 3.4s ease-in-out infinite alternate}@keyframes tl{to{transform:rotate(-16deg)}}"
                ".tvs{animation:tv 3.1s steps(1) infinite}@keyframes tv{0%{opacity:1}20%{opacity:.72}34%{opacity:.95}58%{opacity:.6}76%{opacity:1}}"
                ".steam{animation:st 2.6s ease-in-out infinite}@keyframes st{0%{opacity:0;transform:translateY(5px)}50%{opacity:.9}100%{opacity:0;transform:translateY(-7px)}}"]
    o = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    # panel joints, and a drainpipe
    o.append('<path d="' + "".join(f"M0 {y}H{W}" for y in range(28, 800, 56)) + '" stroke="#0E1534" stroke-width="1.6"/><path d="' + "".join(f"M{x + (28 if k % 2 else 0)} {28 + k * 56}v56" for k in range(14) for x in range(-10, 660, 94)) + '" stroke="#0E1534" stroke-width="1.2" stroke-opacity=".7"/>')
    o.append('<path d="M620 0V800" stroke="#0A0F2A" stroke-width="13"/><path d="M616 0V800" stroke="#46549A" stroke-opacity=".6" stroke-width="2"/>' + "".join(f'<path d="M610 {y}h20" stroke="#0A0F2A" stroke-width="6"/>' for y in (120, 330, 540, 750)))
    cap = 122
    sz = cap / L.cap("BigShoulders-900", 1)
    o.append(L.text("BigShoulders-900", "SORIN", sz, 40, 166, fill=PAPER, tracking=.0) + L.text("BigShoulders-900", "FLOW", sz, 40, 304, fill=PAPER, tracking=.0))
    o.append(copy(("Collects property listings,", "cleans them, and turns them", "into leads an agent can work."), 44, 356))
    grid = [("reader", 0, 0), ("tv", 2, 1), ("cat", 1, 0), (None, 0, 0),
            ("cook", 1, 0), (None, 0, 0), ("desk", 0, 1), ("plant", 0, 0),
            ("talk", 0, 0), ("shelf", 1, 0), ("boxes", 0, 1), ("blinds", 0, 0)]
    order = [3, 7, 1, 0, 5, 0, 2, 8, 4, 9, 6, 10]
    for i, (sc, tone, rail) in enumerate(grid):
        x, y = 42 + (i % 4) * 143, 474 + (i // 4) * 122
        o.append(window(x, y, SCENES.get(sc, ""), order[i], lit=sc is not None, rail=bool(rail), tone=tone))
    o.append(f'<rect y="690" width="{W}" height="110" fill="url(#street)"/>')
    o.append(f'<g transform="translate(46 {base - 232 * .64:.0f}) scale(.64)">{car(beam=False, sweep=False, spin="")}</g>')
    return half("right", "SorinFlow", "Poster: an apartment facade at night, its windows lit one by one with small scenes of people at home, a red coupe parked in front. "
               "SorinFlow collects property listings, cleans them, and turns them into leads an agent can work.", "".join(o), "".join(d), "".join(css))
