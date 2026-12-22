"""The car, side on, driving right: a long-hood fastback. Local space 890 x 232, tyres on y=232. Standard library only."""

BODY = ("M14 78C26 79 38 86 58 85C96 82 136 68 176 52C218 34 262 14 312 7C340 3 372 2 396 5C420 8 440 16 458 27L548 78"
        "C590 80 622 74 660 72C704 70 752 77 792 92C826 104 850 118 864 134C874 146 878 160 876 174C874 188 866 197 850 200L776 203"
        "A81 81 0 1 0 636 203L256 206A81 81 0 1 0 116 203L62 201C40 198 26 186 20 166C12 140 8 108 10 90Z")
GLASS = ("M534 79L450 31C434 22 416 16 394 14C368 11 342 12 316 16C276 23 240 38 206 55L186 65C204 73 226 78 252 79Z")
WHEELS = ((186, 162), (706, 162))
SOFT = ((0, 1), (.12, .72), (.25, .44), (.42, .2), (.62, .07), (.82, .015), (1, 0))


def num(v, nd=1):
    """A coordinate, as short as it can be written."""
    s = f"{v:.{nd}f}"
    s = s.rstrip("0").rstrip(".") if "." in s else s
    return "0" if s in ("-0", "") else s


def glow(gid, color, peak=1.0, core=None):
    """A radial falloff that eases to nothing, so no disc edge shows."""
    st = "".join(f'<stop offset="{o}" stop-color="{core if core and o == 0 else color}" stop-opacity="{a * peak:.3f}"/>' for o, a in SOFT)
    return f'<radialGradient id="{gid}">{st}</radialGradient>'


def wheel(cx, cy, u, cls="spin"):
    sp = "".join(f'<use href="#{u}sp" transform="rotate({i * 36})"/>' for i in range(10))
    return (f'<g transform="translate({cx} {cy})"><circle r="70" fill="#04050B"/><circle r="66.5" stroke="#20263F" stroke-width="1.6"/>'
            f'<circle r="55" fill="#080A15"/><circle r="35" fill="#1D2238"/><circle r="35" stroke="#3B4363" stroke-width="2" stroke-dasharray="2.5 4.5"/>'
            f'<path d="M24 -33A41 41 0 0 1 41 -6L30 -5A30 30 0 0 0 17 -25Z" fill="#E8942E"/>'
            f'<g class="{cls}">{sp}<circle r="12" fill="#5B6485"/><circle r="5" fill="#10142A"/></g>'
            f'<circle r="53" stroke="url(#{u}lip)" stroke-width="4.2"/>'
            f'<path d="M-49 -48A68.5 68.5 0 0 1 49 -48" stroke="#FFB27A" stroke-opacity=".28" stroke-width="2"/></g>')


def defs(u="c"):
    return f'''<linearGradient id="{u}body" x1="0" y1="4" x2="0" y2="206" gradientUnits="userSpaceOnUse">
<stop offset="0" stop-color="#5E0C1A"/><stop offset=".34" stop-color="#8E1322"/><stop offset=".44" stop-color="#D5302F"/><stop offset=".49" stop-color="#F2604A"/>
<stop offset=".525" stop-color="#B71C28"/><stop offset=".66" stop-color="#7A101E"/><stop offset=".86" stop-color="#3A0813"/><stop offset="1" stop-color="#1B040C"/></linearGradient>
<linearGradient id="{u}glass" x1="190" y1="10" x2="540" y2="84" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#3A2F66"/><stop offset=".4" stop-color="#161D45"/><stop offset="1" stop-color="#0A0F26"/></linearGradient>
<linearGradient id="{u}rim" x1="10" y1="0" x2="870" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFB27A" stop-opacity=".5"/><stop offset=".3" stop-color="#FFDDB4"/><stop offset=".5" stop-color="#FFF0DA"/><stop offset=".72" stop-color="#FFD0A0" stop-opacity=".75"/><stop offset="1" stop-color="#FFB27A" stop-opacity="0"/></linearGradient>
<linearGradient id="{u}belt" x1="30" y1="0" x2="850" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFD0B0" stop-opacity="0"/><stop offset=".22" stop-color="#FFD9BF" stop-opacity=".75"/><stop offset=".6" stop-color="#FFEBDD" stop-opacity=".95"/><stop offset="1" stop-color="#FFD0B0" stop-opacity="0"/></linearGradient>
<linearGradient id="{u}low" x1="250" y1="0" x2="640" y2="0" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FF7E55" stop-opacity="0"/><stop offset=".5" stop-color="#FF8E62" stop-opacity=".42"/><stop offset="1" stop-color="#FF7E55" stop-opacity="0"/></linearGradient>
<linearGradient id="{u}lip" x1="-40" y1="-50" x2="40" y2="50" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFE3C4"/><stop offset=".4" stop-color="#8D97BC"/><stop offset="1" stop-color="#3C4566"/></linearGradient>
<linearGradient id="{u}spk" x1="0" y1="-50" x2="0" y2="-8" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#AEB8D8"/><stop offset="1" stop-color="#5C6688"/></linearGradient>
<g id="{u}sp"><path d="M-3.6 -8L-5.5 -52H5.5L3.6 -8Z" fill="url(#{u}spk)"/><path d="M-3.6 -8L-5.5 -52H-2.4L-1 -8Z" fill="#fff" fill-opacity=".4"/></g>
{glow(u + "tg", "#FF3527", .85, "#FF6A50")}{glow(u + "hg", "#FFEFCB", .95, "#FFFFFF")}{glow(u + "bm", "#FFE9BC", .62)}
<clipPath id="{u}cb"><path d="{BODY}"/></clipPath><clipPath id="{u}cg"><path d="{GLASS}"/></clipPath>'''


def driver():
    """The driver in silhouette: the quiff, the glasses, the beard."""
    return ('<g fill="#060916"><path d="M330 84C330 68 342 62 358 60L372 58C386 58 398 64 404 74L410 84Z"/>'
            '<path d="M358 62C356 54 356 46 359 41C354 36 355 28 363 25C373 20 390 20 398 25C403 28 404 33 402 37C405 40 406 44 406 47L410 52L406 54L407 59C406 64 399 66 391 65L386 64L383 68L362 67Z"/></g>'
            '<path d="M386 41.500H405V48H389Z" stroke="#A9B2E0" stroke-opacity=".85" stroke-width="1.6"/>'
            '<path d="M410 82C420 72 432 66 446 64" stroke="#060916" stroke-width="8" stroke-linecap="round"/><path d="M443 50L456 80" stroke="#060916" stroke-width="5" stroke-linecap="round"/>')


def car(u="c", beam=True, sweep=True, spin="spin"):
    o = []
    if beam:
        o.append(f'<ellipse cx="930" cy="146" rx="640" ry="62" fill="url(#{u}bm)"/><ellipse cx="1130" cy="226" rx="300" ry="20" fill="url(#{u}bm)"/>')
    for cx, cy in WHEELS:
        o.append(f'<path d="M{cx - 69} {cy + 44}A82 82 0 1 1 {cx + 69} {cy + 44}Z" fill="#030409"/>')     # the arch, down to the sill
    o.append(f'<path d="{BODY}" fill="url(#{u}body)"/><g clip-path="url(#{u}cb)">'
             # roof, pillars and the fastback fall into shadow against the glow behind them
             '<path d="M40 88C96 84 140 68 180 50C222 32 264 13 312 7C342 3 374 2 398 5C424 9 446 20 462 29L556 82L548 92C440 88 300 86 200 88C140 90 80 96 40 96Z" fill="#23050F" fill-opacity=".72"/>'
             # hood: long, soft sky
             '<path d="M552 80C592 82 626 76 662 74C708 72 754 80 800 97C760 92 716 86 672 88C632 90 596 98 560 97Z" fill="#FFA183" fill-opacity=".5"/>'
             # under the shoulder it turns away from the light
             '<path d="M8 138C150 126 330 132 520 130C660 128 780 134 880 150V210H8Z" fill="#14030B" fill-opacity=".48"/>'
             # what the road throws back along the lower flank
             f'<path d="M262 178C370 166 520 166 632 176L634 186C520 180 380 182 262 192Z" fill="url(#{u}low)"/>'
             '<path d="M0 197H890V210H0Z" fill="#05040A"/>'
             + ('<g class="sweep"><path d="M-150 0H-20L-80 210H-210Z" fill="#FFD79A" fill-opacity=".30"/><path d="M-10 0H16L-44 210H-70Z" fill="#FFE8C4" fill-opacity=".28"/></g>' if sweep else "") +
             '</g>')
    # shoulder line, and the crease rising from the rear arch
    o.append(f'<g clip-path="url(#{u}cb)"><path d="M36 106C160 98 330 98 520 99C650 100 760 110 836 128" stroke="url(#{u}belt)" stroke-width="2.6"/>'
             '<path d="M262 158C380 146 520 144 628 150" stroke="#FF8468" stroke-opacity=".5" stroke-width="1.8"/></g>')
    o.append(f'<path d="{GLASS}" fill="url(#{u}glass)"/><g clip-path="url(#{u}cg)">{driver()}'
             '<path d="M286 0L226 90H300L362 0Z" fill="#B59BE8" fill-opacity=".15"/><path d="M380 0L320 90H336L396 0Z" fill="#B59BE8" fill-opacity=".14"/></g>'
             '<path d="M322 14L304 80" stroke="#10040C" stroke-width="9"/><path d="M186 65C204 73 226 78 252 79L534 79" stroke="#10040C" stroke-width="3.5"/>')
    # door, handle, vent, arch flares
    o.append('<path d="M304 82C296 120 300 164 314 204M534 82C548 118 546 164 532 204" stroke="#1F040C" stroke-opacity=".9" stroke-width="2"/>'
             '<path d="M326 114H360" stroke="#1F040C" stroke-width="5" stroke-linecap="round"/><path d="M327 112H359" stroke="#FFB59A" stroke-opacity=".7" stroke-width="1.5" stroke-linecap="round"/>'
             '<path d="M566 128L612 124L604 142L572 146Z" fill="#0B0309"/><path d="M566 128L612 124" stroke="#FF9A80" stroke-opacity=".6" stroke-width="1.6"/>'
             '<path d="M116 203A81 81 0 1 1 256 206M636 203A81 81 0 1 1 776 203" stroke="#FF8468" stroke-opacity=".6" stroke-width="2.4"/>')
    # mirror
    o.append('<path d="M500 74C499 64 508 59 520 60C532 61 538 68 536 77L514 82Z" fill="#7C1120"/><path d="M503 68C506 62 512 60 521 61" stroke="#FFD9B8" stroke-width="2" stroke-linecap="round"/>')
    # lights
    o.append('<path d="M786 106C820 112 848 124 868 143C852 144 828 139 808 130C797 125 789 116 786 106Z" fill="#07080F"/><path d="M838 166C852 165 866 166 875 168C874 180 868 190 856 192L832 190Z" fill="#06060D"/><path d="M836 178H873" stroke="#5B1420" stroke-width="2"/>'
             '<path d="M798 112C828 118 850 128 864 141C844 139 824 134 810 127Z" fill="#EAF1FF"/><path d="M798 112C828 118 850 128 864 141" stroke="#fff" stroke-width="2.2"/>'
             '<path d="M10 94C24 98 44 100 66 99L62 110C42 111 24 110 11 106Z" fill="#2C0408"/><path d="M12 97C26 101 44 103 62 102L60 107C42 108 26 107 12 104Z" fill="#FF6A55"/>')
    # rim light from the horizon behind it: a soft wide pass and a bright thin one
    top = "M16 78C28 80 40 86 58 85C96 82 136 68 176 52C218 34 262 14 312 7C340 3 372 2 396 5C420 8 440 16 458 27L548 78C590 80 622 74 660 72C704 70 752 77 792 92"
    o.append(f'<path d="{top}" stroke="url(#{u}rim)" stroke-opacity=".28" stroke-width="8" stroke-linecap="round"/><path d="{top}" stroke="url(#{u}rim)" stroke-width="2.6" stroke-linecap="round"/>')
    for cx, cy in WHEELS:
        o.append(wheel(cx, cy, u, spin))
    o.append(f'<ellipse cx="14" cy="101" rx="150" ry="120" fill="url(#{u}tg)"/><circle cx="866" cy="138" r="104" fill="url(#{u}hg)"/>')
    return "".join(o)


CSS = (".spin{animation:spin .5s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
       ".bob{animation:bob 1.1s ease-in-out infinite alternate}@keyframes bob{to{transform:translateY(-2.5px)}}")
