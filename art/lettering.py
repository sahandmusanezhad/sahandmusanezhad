"""Text to SVG outlines. An SVG shown through <img> cannot load a font, so every word is drawn as paths."""
import os
from functools import lru_cache
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from car import num

DIR = os.environ.get("ART_FONTS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"))


@lru_cache(None)
def font(name):
    path = os.path.join(DIR, name + ".ttf")
    face = hb.Face(hb.Blob.from_file_path(path))
    f = hb.Font(face)
    return f, face.upem, getattr(TTFont(path, lazy=True)["OS/2"], "sCapHeight", 0) or 700


def cap(name, size):
    _, upem, c = font(name)
    return size * c / upem


def shape(name, text, features=None):
    f, _, _ = font(name)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": True, **(features or {})})
    return list(zip(buf.glyph_infos, buf.glyph_positions))


def width(name, text, size, tracking=0.0, features=None):
    _, upem, _ = font(name)
    g = shape(name, text, features)
    return sum(p.x_advance for _, p in g) * size / upem + tracking * size * max(len(g) - 1, 0)


def glyphs(name, text, size, x=0, y=0, anchor="start", tracking=0.0, features=None, nd=1):
    f, upem, _ = font(name)
    w = width(name, text, size, tracking, features)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    k, out = size / upem, []
    for info, pos in shape(name, text, features):
        pen = SVGPathPen(None, ntos=lambda v: num(v, nd))
        f.draw_glyph_with_pen(info.codepoint, TransformPen(pen, (k, 0, 0, -k, x + pos.x_offset * k, y - pos.y_offset * k)))
        out.append((pen.getCommands(), x, pos.x_advance * k))
        x += pos.x_advance * k + tracking * size
    return out, w


def outline(name, text, size, x=0, y=0, **kw):
    g, w = glyphs(name, text, size, x, y, **kw)
    return "".join(d for d, _, _ in g), w


def text(name, s, size, x, y, fill="#fff", extra="", **kw):
    return f'<path d="{outline(name, s, size, x, y, **kw)[0]}" fill="{fill}"{extra}/>'
