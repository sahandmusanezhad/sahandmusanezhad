"""Outlines of the two faces the live skyline writes with, so CI needs no fonts: glyphs.json = {face: {char: [advance, path]}} at size 100."""
import json
import lettering as L

CHARS = {"BigShoulders-900": "0123456789,.", "BarlowCondensed-600": "".join(map(chr, range(32, 127)))}


def build():
    out = {}
    for face, chars in CHARS.items():
        out[face] = {c: [round(L.width(face, c, 100, features={"kern": False}), 1), L.outline(face, c, 100)[0]] for c in chars}
        out[face]["cap"] = round(L.cap(face, 100), 1)
    return out


def dump():
    return json.dumps(build(), separators=(",", ":"), sort_keys=True) + "\n"
