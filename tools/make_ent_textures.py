"""Enterprise-only background textures (v537, Partha: 'Platform overview page has perfect background images', nothing harsh,
no orange or red). Same recipe as tools/make_textures.py (the Platform overview cards): smear a photo into soft streaks,
map it onto a calm three-stop palette, add film grain. Sources are Enterprise's own generated landscapes in
src/ent-photos/, so none of these images exist anywhere else on the site."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT/'src/ent-photos'; OUT = ROOT/'assets/ent/bg'
P = {  # calm palettes: shadow, mid, highlight
 'violet': ['#0c0a16', '#463c86', '#c2b4f6'], 'teal': ['#06100e', '#2b5a53', '#c6dccb'],
 'deep':   ['#050a14', '#234a86', '#b4cdf0'], 'sage': ['#0a0e0b', '#4d5f4f', '#d5dccb'],
 'slate':  ['#0a0c10', '#465262', '#d9dbe2'], 'lilac': ['#0b0b14', '#4a4a7a', '#d3cdf0'],
 'moss':   ['#080d0a', '#3c5747', '#c9d8c4'], 'steel': ['#070b12', '#33506f', '#c5d5e6'],
 'night':  ['#06070b', '#1d2433', '#5d6b85'],
}
JOBS = [  # file, source, palette, seed
 ('how','z3m3iy','deep',11), ('win0','6zdqsi','violet',12), ('win1','z430n1','teal',13), ('win2','dur7fl','steel',14),
 ('win3','9ktfa4','sage',15), ('win4','6zdqsi','lilac',16), ('win5','z3m3iy','moss',17), ('win6','zhd0z2','slate',18),
 ('story1','z430n1','teal',19), ('story2','dur7fl','violet',20), ('story3','9ktfa4','steel',21), ('di','zhd0z2','lilac',22),
 ('dep1','z3m3iy','deep',23), ('dep2','6zdqsi','teal',24), ('dep3','z430n1','violet',25), ('dep4','i09oer','sage',26),
 ('res1','i09oer','moss',27), ('res2','zhd0z2','steel',28), ('res3','dur7fl','teal',29), ('price','i09oer','sage',30),
 ('close','z3m3iy','violet',31), ('gv1','6zdqsi','steel',32), ('gv2','z430n1','lilac',33), ('hero','zhd0z2','night',34),
]
def hx(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def make(name, src, pal, seed, W=2000, H=1125):
    g = Image.open(SRC/f'{src}.jpg').convert('L')
    rng = np.random.default_rng(seed)
    if seed % 2: g = g.transpose(Image.FLIP_LEFT_RIGHT)
    sm = g.resize((10, 90), Image.BILINEAR).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(26))
    a = np.asarray(sm, float)/255
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.72*a + 0.28*(0.5+0.5*np.sin(xx/W*2.2 + yy/H*3.3 + seed*1.7))
    a = (a-a.min())/(a.max()-a.min()+1e-6); a = np.clip(a**1.2, 0, 1)
    s, m, h = (hx(c) for c in P[pal])
    lo = a[..., None] < .5; t = np.where(lo, a[..., None]*2, (a[..., None]-.5)*2)
    rgb = np.where(lo, s+(m-s)*t, m+(h-m)*t) + rng.normal(0, 8, (H, W, 3))
    Image.fromarray(np.clip(rgb, 0, 255).astype('uint8')).save(OUT/f'{name}.jpg', quality=82, optimize=True, progressive=True)
for j in JOBS: make(*j); print('ent bg', j[0])
