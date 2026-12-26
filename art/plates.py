"""Three number plates: the links under the banner. Drawn at twice the size they are shown at."""
from world import *

H = 108
ICONS = dict(
    play='<path d="M-13 -19L20 0L-13 19Z" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>',
    home='<path d="M-22 -1L0 -21L22 -1" stroke="#fff" stroke-width="6.500" stroke-linecap="round" stroke-linejoin="round"/><path d="M-15 1V20H-5V8H5V20H15V1L0 -12Z" fill="#fff" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>',
    mail='<rect x="-23" y="-16" width="46" height="33" rx="5" fill="#fff"/><path d="M-20 -11L0 5L20 -11" stroke="#2447C8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
)


def plate(text, icon, title, delay):
    size = 66
    tw = L.width("BarlowCondensed-700", text, size, tracking=.055)
    w = round(82 + 34 + tw + 40)
    d = (vgrad("pf", 6, H - 6, ((0, "#FFFAF0"), (.5, "#F6EBD8"), (1, "#E3D3B8"))) + vgrad("bl", 6, H - 6, ((0, "#3A62EA"), (1, "#1C38A6")))
         + '<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<clipPath id="in"><rect x="6" y="6" width="{w - 12}" height="{H - 12}" rx="13"/></clipPath>')
    css = f".sh{{animation:sh 6.500s ease-in-out {delay}s infinite}}@keyframes sh{{0%{{transform:none}}22%,100%{{transform:translateX({w + 220}px)}}}}"
    y = H / 2 + L.cap("BarlowCondensed-700", size) / 2
    o = (f'<rect x="1.500" y="1.500" width="{w - 3}" height="{H - 3}" rx="17" fill="#15162A" stroke="#5B628C" stroke-width="1.500"/><rect x="6" y="6" width="{w - 12}" height="{H - 12}" rx="13" fill="url(#pf)"/>'
         f'<g clip-path="url(#in)"><rect x="6" y="6" width="76" height="{H - 12}" fill="url(#bl)"/><g class="sh"><path d="M-170 0H-60L-110 {H}H-220Z" fill="url(#sh)"/></g></g>'
         f'<rect x="12" y="12" width="{w - 24}" height="{H - 24}" rx="8.500" stroke="#15162A" stroke-width="2.600"/>'
         f'<g transform="translate(47 {H / 2})">{ICONS[icon]}</g>'
         + L.text("BarlowCondensed-700", text, size, 116, y + 2, fill="#FFFFFF", tracking=.055) + L.text("BarlowCondensed-700", text, size, 116, y, fill="#15162A", tracking=.055))
    return svg(w, H, title, title, o, d, css, r=18)


PLATES = {"plate-caro": ("CARO LIVE DEMO", "play", "CARO live demo", 1.2), "plate-sorinflow": ("SORINFLOW DEMO", "home", "SorinFlow demo", 1.6), "plate-email": ("EMAIL ME", "mail", "Email me", 2.0)}
