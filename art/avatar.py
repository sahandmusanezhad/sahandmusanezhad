"""The profile picture: the portrait at dusk, in front of Mount Sahand. Drawn to survive GitHub's circle and 20-pixel sizes."""
import random
from night import *
import sahand as M

S = 1000


def build():
    d = [vgrad("sky", -40, 860, SKY), glow("sun", "#FFB066", 1), M.defs()]
    o = [f'<rect width="{S}" height="{S}" fill="url(#sky)"/>', stars(random.Random(2), S, 260, 40), f'<ellipse cx="860" cy="640" rx="620" ry="460" fill="url(#sun)"/>',
         mountain(190, 300, 1060, half=980, nx=48, nz=11, seed=3), f'<g transform="translate(131 92) scale(1.23)">{M.portrait()}</g>']
    return svg(S, S, "Sahand", "Portrait of Sahand at dusk in front of Mount Sahand.", "".join(o), "".join(d), "", r=0)
