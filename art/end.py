"""The last shot: the coupe from behind, driving off towards Mount Sahand."""
import random
from world import *

W, H = 1280, 440
VX, VY = 900, 236                                   # where the road vanishes
T, N = 1.7, 1.75                                    # each lamp grows by N every T seconds
HALF = "M0 8C36 6 70 8 92 14C112 20 124 32 134 50L160 92C190 92 214 98 226 114C238 132 243 158 242 184C241 214 238 238 230 254L206 268H0Z"


def rear(u="r"):
    """The coupe from behind, centred on x=0, tyres on y=300."""
    def both(s):
        return s + f'<g transform="scale(-1 1)">{s}</g>'
    o = [both('<path d="M168 200H236V284C236 294 230 300 220 300H184C174 300 168 294 168 284Z" fill="#030409"/><path d="M178 262V296M190 262V298M202 262V298M214 262V297M226 262V292" stroke="#161A30" stroke-width="2.4"/>'),
         both(f'<path d="{HALF}" fill="url(#{u}p)"/>'),
         '<path d="M-84 24C-56 18 56 18 84 24C98 27 106 34 112 46L132 84C60 96 -60 96 -132 84L-112 46C-106 34 -98 27 -84 24Z" fill="url(#rw)"/>'
         '<path d="M-50 20L-88 90H-60L-24 19Z" fill="#B59BE8" fill-opacity=".12"/><g fill="#05070F"><path d="M-98 90C-98 74 -88 68 -76 66C-79 58 -80 50 -77 44C-79 38 -76 31 -70 29C-62 24 -48 24 -42 30C-37 34 -37 40 -39 45C-36 52 -38 60 -42 66C-28 68 -20 74 -20 92Z"/></g>',
         # deck, spoiler and the light bar that runs its width
         both('<path d="M0 98C60 98 118 94 152 88L170 94C190 95 208 101 220 114L212 124C140 134 60 137 0 137Z" fill="#C2242C" fill-opacity=".55"/><path d="M0 135C80 135 160 131 224 118" stroke="#FFB08C" stroke-opacity=".9" stroke-width="2.4"/>'
              '<path d="M159 92C190 92 214 98 226 114C237 131 242 156 242 180" stroke="#FFC59A" stroke-width="2.8" stroke-linecap="round"/><path d="M0 7C36 5 70 7 92 13C112 19 124 31 134 49L159 91" stroke="#FFD9B4" stroke-width="2.6"/>'
              '<path d="M0 148C90 148 170 145 230 136C234 144 236 154 236 164C170 172 90 175 0 175Z" fill="#14040A"/><path d="M0 155C90 155 168 152 229 143C231 148 232 154 232 158C168 165 90 168 0 168Z" fill="#FF3B2C"/><path d="M0 159C90 159 168 156 230 149" stroke="#FFD2C4" stroke-width="2.6"/>'),
         # valance, diffuser, pipes, plate
         both('<path d="M0 226C70 226 150 222 236 212C235 230 233 244 230 254L206 268H0Z" fill="#07050C"/><path d="M34 236V266M68 235V265M102 233V264" stroke="#2A0F18" stroke-width="3"/><circle cx="150" cy="246" r="13" fill="#14161F" stroke="#A8B0CC" stroke-width="3"/><circle cx="184" cy="244" r="13" fill="#14161F" stroke="#A8B0CC" stroke-width="3"/>'),
         '<rect x="-98" y="180" width="196" height="50" rx="6" fill="#F6EEDF"/><rect x="-94" y="184" width="188" height="42" rx="3.500" stroke="#23243A" stroke-width="2.200"/>' + L.text("BarlowCondensed-700", "EMAIL ME", 40, 1, 219, fill="#15162A", anchor="middle", tracking=.08),
         both(f'<path d="M160 90C166 78 184 74 198 78C207 81 209 91 203 97L174 101C165 100 159 97 160 90Z" fill="#7C1120"/><circle cx="196" cy="156" r="120" fill="url(#{u}g)" class="brk"/>'),
         f'<ellipse cx="0" cy="158" rx="400" ry="26" fill="url(#{u}g)" fill-opacity=".55"/>']
    return "".join(o)


def build():
    rng = random.Random(12)
    d = [vgrad("sky", -60, VY + 6, SKY), glow("sun", "#FFB066", .85), glow("halo", "#FFB266", .8, "#FFE3B0"), glow("rg", "#FF3527", .9, "#FF7A60"), glow("pool", "#FFB266", .5),
         vgrad("road", VY, H, ((0, "#4A3352"), (.16, "#262044"), (.55, "#10122A"), (1, "#070817"))), vgrad("land", VY, H, ((0, "#2C2148"), (.4, "#10122B"), (1, "#060714"))),
         vgrad("rp", 0, 268, ((0, "#6A0F1E"), (.34, "#A81C28"), (.47, "#E8483E"), (.6, "#8E1522"), (.82, "#4A0A17"), (1, "#1E040C"))), vgrad("rw", 18, 96, ((0, "#5A3F74"), (.5, "#1B1D45"), (1, "#0A0D22"))),
         '<linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#070B1D" stop-opacity=".72"/><stop offset=".34" stop-color="#070B1D" stop-opacity=".5"/><stop offset=".56" stop-color="#070B1D" stop-opacity="0"/></linearGradient>']
    css = [CSS, f".fwd{{transform-origin:{VX}px {VY}px;animation:fwd {T}s linear infinite}}@keyframes fwd{{to{{transform:scale({N})}}}}",
           ".ride{animation:rd 1.2s ease-in-out infinite alternate}@keyframes rd{to{transform:translateY(-2.5px)}}",
           ".brk{animation:brk 5s ease-in-out infinite}@keyframes brk{0%,100%{opacity:.72}50%{opacity:1}}"]
    o = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', stars(rng, W, 120, 54), f'<ellipse cx="{VX}" cy="{VY - 10}" rx="560" ry="200" fill="url(#sun)"/>',
         mountain(VX - 10, 62, VY + 3, half=560, nx=40, nz=9, seed=5), f'<rect y="{VY}" width="{W}" height="{H - VY}" fill="url(#land)"/>',
         f'<path d="M{VX - 7} {VY}H{VX + 7}L{VX + 640} {H}H{VX - 640}Z" fill="url(#road)"/><path d="M{VX - 7} {VY}L{VX - 640} {H}M{VX + 7} {VY}L{VX + 640} {H}" stroke="{PAPER}" stroke-opacity=".35" stroke-width="2.4"/>']
    # lamps and lane dashes, each N times the size of the one beyond it, so one step of growth repeats for ever
    far = []
    for k in range(-1, 9):
        s = 1.9 / N ** k
        far.append(f'<path d="M{n(VX - 5 * s)} {n(VY + 74 * s)}L{n(VX - 8 * s)} {n(VY + 116 * s)}H{n(VX + 8 * s)}L{n(VX + 5 * s)} {n(VY + 74 * s)}Z" fill="{PAPER}" fill-opacity=".6"/>')
        for side in (-1, 1):
            x, foot, top = VX + side * 330 * s, VY + 92 * s, VY - 150 * s
            lx = x - side * 62 * s
            far.append(f'<path d="M{n(x)} {n(foot)}V{n(top + 16 * s)}Q{n(x)} {n(top)} {n(x - side * 18 * s)} {n(top)}H{n(lx)}" stroke="#0A0D24" stroke-width="{n(max(1, 6 * s))}" stroke-linecap="round"/>'
                       f'<ellipse cx="{n(lx)}" cy="{n(foot + 4 * s)}" rx="{n(130 * s)}" ry="{n(16 * s)}" fill="url(#pool)"/><circle cx="{n(lx)}" cy="{n(top + 2 * s)}" r="{n(54 * s)}" fill="url(#halo)"/><ellipse cx="{n(lx)}" cy="{n(top + 2 * s)}" rx="{n(13 * s)}" ry="{n(max(.8, 3.4 * s))}" fill="#FFF3D2"/>')
    o.append(f'<g class="fwd">{"".join(far)}</g>')
    sc, gy = .6, 420
    o.append(f'<rect width="{W}" height="{H}" fill="url(#fd)"/><ellipse cx="{VX}" cy="{gy + 4}" rx="170" ry="26" fill="url(#rg)" fill-opacity=".55"/><ellipse cx="{VX}" cy="{gy}" rx="152" ry="8" fill="#020309" fill-opacity=".9"/>'
             f'<g class="ride"><g transform="translate({VX} {n(gy - 300 * sc)}) scale({sc})">{rear()}</g></g>')
    for i, line in enumerate(("Got messy", "data? Let\u2019s", "clean it up.")):
        o.append(L.text("BigShoulders-800", line, 102, 60, 140 + i * 110, fill=PAPER, tracking=.003))
    return svg(W, H, "Got messy data? Let\u2019s clean it up.", "The red coupe seen from behind, driving down a lamp-lit road towards Mount Sahand at dusk, its number plate reading EMAIL ME. "
               "Beside it: Got messy data? Let\u2019s clean it up.", "".join(o), "".join(d), "".join(css))
