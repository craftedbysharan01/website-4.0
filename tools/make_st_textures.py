"""Startups-only background textures (Partha: each audience page gets its own calm Platform-overview-style fields, no orange
or red, never another page's images). Same recipe as tools/make_ent_textures.py, but flipped sources, new seeds and a
fresher palette set (mint, aqua, periwinkle, ocean, fern, ice, dusk), written to assets/startups/bg/."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT/'src/ent-photos'; OUT = ROOT/'assets/startups/bg'
P = {
 'mint':  ['#06110d', '#2f6b5c', '#cfeee0'], 'aqua':  ['#04101a', '#22607a', '#c3e6ef'],
 'peri':  ['#0a0b18', '#4a55a0', '#cdd3fa'], 'ocean': ['#040914', '#1f4f7e', '#a9cdee'],
 'fern':  ['#070d08', '#3f6646', '#d0e3c6'], 'ice':   ['#080b10', '#4f6478', '#e2e9f0'],
 'dusk':  ['#0b0a14', '#3d3f6e', '#bfc3e8'], 'ink':   ['#05070b', '#18202e', '#4f5d78'],
}
JOBS = [
 ('hero','zhd0z2','ink',41), ('week','i09oer','aqua',42),
 ('qa','z430n1','mint',43), ('sre','dur7fl','ocean',44), ('sec','6zdqsi','peri',45), ('plat','9ktfa4','fern',46),
 ('soc','z3m3iy','dusk',47), ('story','1ikrhi','aqua',48), ('plan','i09oer','ice',49), ('close','z430n1','peri',50),
]
def hx(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def make(name, src, pal, seed, W=2000, H=1125):
    g = Image.open(SRC/f'{src}.jpg').convert('L').transpose(Image.FLIP_TOP_BOTTOM)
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
for j in JOBS: make(*j); print('st bg', j[0])
