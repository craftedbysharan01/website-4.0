"""Developers-only background textures (Partha: each audience page gets its own calm Platform-overview-style fields, no orange
or red, never another page's images). Same recipe as tools/make_ent_textures.py, but transposed sources, new seeds and a
its own palette set (jade, lagoon, iris, harbor, moss, frost, lilac, night), written to assets/developers/bg/."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT/'src/ent-photos'; OUT = ROOT/'assets/developers/bg'
P = {
 'jade':   ['#050f0d', '#24584f', '#bfe3d6'], 'lagoon': ['#03101a', '#1b5a6e', '#b6e2ea'],
 'iris':   ['#08091a', '#3e4a8f', '#c6cdf6'], 'harbor': ['#050a12', '#2a4a6a', '#b9cde2'],
 'moss':   ['#080d07', '#4b6340', '#d6e2c4'], 'frost':  ['#070a0e', '#46596b', '#dde6ee'],
 'lilac':  ['#0b0a13', '#4d4874', '#d4d0ec'], 'night':  ['#040609', '#141b27', '#465269'],
}
JOBS = [
 ('term','9ktfa4','night',61), ('pr','1ikrhi','lagoon',62),
 ('v1','dur7fl','jade',63), ('v2','z3m3iy','iris',64), ('v3','zhd0z2','moss',65),
 ('setup','6zdqsi','harbor',66), ('studio','i09oer','frost',67), ('quick','z430n1','lilac',68), ('close','9ktfa4','lagoon',69),
]
def hx(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def make(name, src, pal, seed, W=2000, H=1125):
    g = Image.open(SRC/f'{src}.jpg').convert('L').transpose(Image.TRANSPOSE)
    rng = np.random.default_rng(seed)
    if seed % 2: g = g.transpose(Image.FLIP_LEFT_RIGHT)
    sm = g.resize((12, 80), Image.BILINEAR).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(28))
    a = np.asarray(sm, float)/255
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.7*a + 0.3*(0.5+0.5*np.sin(xx/W*1.9 - yy/H*2.8 + seed*2.3))
    a = (a-a.min())/(a.max()-a.min()+1e-6); a = np.clip(a**1.25, 0, 1)
    s, m, h = (hx(c) for c in P[pal])
    lo = a[..., None] < .5; t = np.where(lo, a[..., None]*2, (a[..., None]-.5)*2)
    rgb = np.where(lo, s+(m-s)*t, m+(h-m)*t) + rng.normal(0, 8, (H, W, 3))
    Image.fromarray(np.clip(rgb, 0, 255).astype('uint8')).save(OUT/f'{name}.jpg', quality=82, optimize=True, progressive=True)
for j in JOBS: make(*j); print('dv bg', j[0])
