"""What needs lettering: towers built from letters, and neon signs. Everything else about the night is in night.py."""
import random
from PIL import Image, ImageDraw, ImageFont
import lettering as L
from night import *


class Towers:
    """Letters built as towers: a face, a lit western edge, a shaded side, and windows that fit inside the strokes."""

    def __init__(self, word, cap, cx, base, tracking=.02, face="BigShoulders-900", seed=5, pitch=(14, 18), pane=(6.4, 9.4), margin=3.2):
        self.size = cap / L.cap(face, 1)
        self.g, self.w = L.glyphs(face, word, self.size, cx, base, anchor="middle", tracking=tracking)
        self.x0, self.base, self.top, self.cap = cx - self.w / 2, base, base - cap, cap
        rng, k = random.Random(seed), 3
        fnt = ImageFont.truetype(f"{L.DIR}/{face}.ttf", round(self.size * k))
        pad = 40
        self.lit, self.off = [], []
        for (d, gx, adv), ch in zip(self.g, word):
            im = Image.new("L", (int((adv + 2 * pad) * k), int((cap + 2 * pad) * k)), 0)
            ImageDraw.Draw(im).text((pad * k, (pad + cap) * k), ch, font=fnt, fill=255, anchor="ls")
            px = im.load()
            box = im.getbbox()
            left = box[0] / k
            inside = lambda x, y: 0 <= x * k < im.width and 0 <= y * k < im.height and px[int(x * k), int(y * k)] > 200
            rows = int((cap - 14) // pitch[1])
            mood = [rng.uniform(.18, .72) for _ in range(rows + 1)]
            for r in range(rows + 1):
                y = pad + 10 + r * pitch[1]
                c, x = 0, left + 7.5
                while x < box[2] / k:
                    a, b, m = x - margin, x + pane[0] + margin, margin
                    if all(inside(u, v) for u in (a, (a + b) / 2, b) for v in (y - m, y + pane[1] / 2, y + pane[1] + m)):
                        cell = (gx - pad + x, self.top - pad + y, *pane)
                        (self.lit if rng.random() < mood[r] else self.off).append(cell)
                    x += pitch[0]
                    c += 1
        self.rng = rng

    def face(self):
        return "".join(d for d, _, _ in self.g)

    def draw(self, skip=lambda x, y: False, groups=7):
        f = self.face()
        lit = [c for c in self.lit if not skip(c[0], c[1])]
        off = [c for c in self.off if not skip(c[0], c[1])]
        self.rng.shuffle(lit)
        o = [f'<path d="{f}" fill="#2B2459" transform="translate(9 0)"/><path d="{f}" fill="#241F50" transform="translate(5 0)"/>'
             f'<path d="{f}" fill="#FF9A6B" transform="translate(-2.6 0)"/><path d="{f}" fill="url(#tw)"/>',
             f'<path d="{rects(off)}" fill="#1D2450"/>']
        blink, lit = lit[:18], lit[18:]
        for i in range(groups):
            part = lit[i::groups]
            col = (AMBER, AMBER, PALE, AMBER, "#FFD28A", PALE, COOL)[i % 7]
            o.append(f'<path class="on" style="animation-delay:{.25 + i * .22:.2f}s" d="{rects(part)}" fill="{col}"/>')
        for i in range(3):
            o.append(f'<path class="bk" style="animation-delay:-{i * 3.7:.1f}s" d="{rects(blink[i::3])}" fill="{AMBER}"/>')
        return "".join(o)


def neon(word, size, cx, y, face="BarlowCondensed-700", tracking=.16, color=RED, core="#FFF1E2", cls="neon", bad=None):
    """A neon sign: glow in stacked strokes (no blur filter, so it repaints cheaply)."""
    g, w = L.glyphs(face, word, size, cx, y, anchor="middle", tracking=tracking)
    o = []
    for i, (d, _, _) in enumerate(g):
        c = ' class="flick"' if i == bad else ""
        o.append(f'<g{c}><path d="{d}" stroke="{color}" stroke-opacity=".10" stroke-width="{n(size * .36)}" stroke-linejoin="round"/>'
                 f'<path d="{d}" stroke="{color}" stroke-opacity=".20" stroke-width="{n(size * .2)}" stroke-linejoin="round"/>'
                 f'<path d="{d}" stroke="{color}" stroke-opacity=".85" stroke-width="{n(size * .075)}" stroke-linejoin="round"/><path d="{d}" fill="{core}"/></g>')
    return f'<g class="{cls}">' + "".join(o) + "</g>", w
