"""The night the profile is set in: its colours, dusk sky, Mount Sahand and the city. Standard library only, because the
live skyline (.github/scripts/profile_stats.py) draws with it in CI, where nothing is installed."""
import random
from car import glow, num

INK, PAPER = "#070B1D", "#F7EBDA"
AMBER, PALE, COOL, RED = "#FFBE62", "#FFE7B8", "#A9C8FF", "#FF4B33"
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"

SKY = ((0, "#060A1E"), (.26, "#111A47"), (.50, "#3A2F6E"), (.68, "#8D4271"), (.82, "#E06A55"), (.93, "#FFAE66"), (1, "#FFC98A"))


def n(v):
    return num(v)


def svg(w, h, title, desc, body, defs="", css="", r=18):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" role="img" aria-labelledby="t d">'
            f'<title id="t">{title}</title><desc id="d">{desc}</desc><style>{css}{STILL}</style>'
            f'<defs><clipPath id="frame"><rect width="{w}" height="{h}" rx="{r}"/></clipPath>{defs}</defs>'
            f'<g clip-path="url(#frame)">{body}</g></svg>')


def vgrad(gid, y0, y1, stops):
    return (f'<linearGradient id="{gid}" x1="0" y1="{y0}" x2="0" y2="{y1}" gradientUnits="userSpaceOnUse">'
            + "".join(f'<stop offset="{o}" stop-color="{c[0] if isinstance(c, tuple) else c}"' +
                      (f' stop-opacity="{c[1]}"' if isinstance(c, tuple) else "") + "/>" for o, c in stops) + "</linearGradient>")


def rects(cells):
    """Many small rectangles as one path."""
    return "".join(f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z" for x, y, w, h in cells)


def stars(rng, w, h, count):
    pts = [(rng.uniform(0, w), rng.uniform(0, h) ** 1.0, rng.choice((.7, .9, 1.1, 1.5))) for _ in range(count)]
    o = ['<g fill="#fff">'] + [f'<circle cx="{n(x)}" cy="{n(y)}" r="{r}" fill-opacity="{n(.85 - y / h * .6)[:4]}"' +
                               (f' class="tw" style="animation-delay:-{n(rng.uniform(0, 5))}s"' if i % 6 == 0 else "") + "/>" for i, (x, y, r) in enumerate(pts)]
    return "".join(o) + "</g>"


def _mix(a, b, t):
    t = max(0.0, min(1.0, t))
    pa, pb = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return tuple(x + (y - x) * t for x, y in zip(pa, pb))


def _hex(c, q=6):
    return "#" + "".join(f"{max(0, min(255, int(round(v / q) * q))):02X}" for v in c)


def mountain(cx, top, base, half=800, nx=58, nz=13, seed=3, haze="#E58C74"):
    """Mount Sahand as faceted terrain: a broad snow-topped massif lit from the west (the left)."""
    rng = random.Random(seed)
    peaks = ((0, 1.0, .60), (-.20, .80, .34), (.19, .875, .30), (.44, .64, .40), (-.46, .60, .42), (.76, .34, .30), (-.80, .33, .28))
    def ridge(u):
        return max(h * max(0.0, 1 - abs(u - c) / w) ** .92 for c, h, w in peaks) * .9 + .10 * max(0.0, 1 - abs(u) ** 1.7)
    xs = [-1 + 2 * i / nx for i in range(nx + 1)]
    H = []
    for j in range(nz + 1):
        z = j / nz
        row = []
        for i, u in enumerate(xs):
            edge = max(0.0, 1 - abs(u) ** 6)
            r = ridge(u) * edge * (1 + (0 if abs(u) < .012 else rng.uniform(-.055, .035)))
            spur = (abs(((u * 9.5 + z * 1.2) % 2) - 1) - .5) * .20 + (abs(((u * 21 - z * 2.1) % 2) - 1) - .5) * .09
            h = r * (1 - z) ** 1.12 + spur * r * (z * (1 - z) * 4) ** .8 + rng.uniform(-.028, .028) * r * (0 if j == nz else 1)
            row.append(max(0.0, h) if j < nz else 0.0)
        H.append(row)
    peak = max(max(r) for r in H)
    ht = base - top
    jit = [[(rng.uniform(-.32, .32) if 0 < i < nx and 0 < j < nz else 0) for i in range(nx + 1)] for j in range(nz + 1)]
    def pt(i, j):
        return cx + (xs[i] + jit[j][i] * 2 / nx) * half, base - H[j][i] / peak * ht
    faces = {}
    lx, ly, lz = -.74, .42, .52
    for j in range(nz):
        for i in range(nx):
            for tri in (((i, j), (i + 1, j), (i, j + 1)), ((i + 1, j), (i + 1, j + 1), (i, j + 1))):
                P3 = [(xs[a] * 2.6, H[b][a] / peak * 1.5, b / nz * 1.7) for a, b in tri]
                ux, uy, uz = (P3[1][k] - P3[0][k] for k in range(3))
                vx, vy, vz = (P3[2][k] - P3[0][k] for k in range(3))
                nxv, nyv, nzv = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
                if nyv < 0:
                    nxv, nyv, nzv = -nxv, -nyv, -nzv
                m = (nxv * nxv + nyv * nyv + nzv * nzv) ** .5 or 1
                t = max(0.0, (nxv * lx + nyv * ly + nzv * lz) / m)
                t = max(0.0, min(1.0, (t - .18) / .62))
                h = sum(H[b][a] for a, b in tri) / 3 / peak
                pts = [pt(a, b) for a, b in tri]
                area = abs((pts[1][0] - pts[0][0]) * (pts[2][1] - pts[0][1]) - (pts[2][0] - pts[0][0]) * (pts[1][1] - pts[0][1])) / 2
                # bare rock in the shade below the snowline, but never as a splinter lost in the snow
                snow = h > .47 + .10 * (abs(((xs[i] * 13) % 2) - 1) - .5) and not (t < .12 and h < .60) or h > .40 and area < 90
                col = _mix("#8179C4", "#FFE0CC", t) if snow else _mix("#37306C", "#B5627C", t)
                hz = max(0.0, 1 - h * 1.75) ** 1.25 * .78
                col = tuple(c + (q - c) * hz for c, q in zip(col, _mix(haze, haze, 0)))
                if max(y for _, y in pts) - min(y for _, y in pts) + max(x for x, _ in pts) - min(x for x, _ in pts) < 2:
                    continue
                faces.setdefault(_hex(col, 10), []).append("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + "Z")
    outline = "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in [pt(i, 0) for i in range(nx + 1)]) + f"L{cx + half} {base}L{cx - half} {base}Z"
    # a hairline in each facet's own colour closes the seams between neighbours
    return (f'<path d="{outline}" fill="#6A4A82"/>' + "".join(f'<path d="{"".join(v)}" fill="{c}" stroke="{c}" stroke-width=".7" stroke-linejoin="round"/>' for c, v in faces.items()))


def skyline(rng, x0, x1, base, lo, hi, wmin=16, wmax=44, fill="#342E66", lit=.22, light=("#FFC98A", .55), gap=0, win=(2.6, 3.6, 6.4, 8.2)):
    """A row of plain buildings with a scatter of lit windows: (silhouettes, window cells)."""
    d, cells, x = [], [], x0
    while x < x1:
        w = rng.uniform(wmin, wmax)
        h = lo + (hi - lo) * rng.random() ** 1.7
        d.append(f"M{n(x)} {n(base)}V{n(base - h)}H{n(x + w)}V{n(base)}Z")
        if rng.random() < .22 and w > 18:
            d.append(f"M{n(x + w * .3)} {n(base - h)}v-{n(rng.uniform(5, 14))}h{n(w * .28)}V{n(base - h)}Z")
        ww, wh, px, py = win
        cols = int((w - 5) // px)
        for r in range(int((h - 6) // py)):
            for c in range(cols):
                if rng.random() < lit:
                    cells.append((x + 3.5 + c * px, base - h + 6 + r * py, ww, wh))
        x += w + gap
    return f'<path d="{"".join(d)}" fill="{fill}"/><path d="{rects(cells)}" fill="{light[0]}" fill-opacity="{light[1]}"/>'


CSS = (".tw{animation:tw 4.5s ease-in-out infinite}@keyframes tw{50%{opacity:.25}}"
       ".on{animation:on .5s ease-out both}@keyframes on{from{opacity:0}}"
       ".bk{animation:bk 11s steps(1) infinite}@keyframes bk{0%,100%{opacity:1}38%{opacity:.08}71%{opacity:1}}"
       ".neon{animation:neon 1.5s steps(1) .9s both}@keyframes neon{0%{opacity:.12}18%{opacity:1}24%{opacity:.2}38%{opacity:1}44%{opacity:.35}52%{opacity:1}}"
       ".flick{animation:flick 9s steps(1) 4s infinite}@keyframes flick{0%,100%{opacity:1}91%{opacity:.3}92.500%{opacity:1}94%{opacity:.45}95%{opacity:1}}"
       ".bea{animation:bea 2.2s ease-in-out infinite}@keyframes bea{0%,55%,100%{opacity:.15}20%{opacity:1}}")
