"""Homepage hero background options (Dec 15, Partha asked for 10+ new hero looks). Same calm grainy recipe as the
audience pages (tools/make_dv_textures.py) with new seeds and palettes, so no other page's image is reused. Output assets/hero/."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT/'src/ent-photos'; OUT = ROOT/'assets/hero'
P = {
 'sage':    ['#0b120d', '#4f6b58', '#c9dccd'],
 'lagoon':  ['#02090f', '#16485a', '#9fd3dc'],
 'graphite':['#060607', '#2a2c31', '#8a8f99'],
 'iris':    ['#0a0b1c', '#4b4f9a', '#cfd2fa'],
 'harbor':  ['#06101a', '#3b5d7d', '#c3d6e8'],
}
JOBS = [('sage','zhd0z2','sage',81), ('lagoon','1ikrhi','lagoon',82), ('graphite','i09oer','graphite',83),
        ('iris','z3m3iy','iris',84), ('harbor','6zdqsi','harbor',85)]
def hx(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def make(name, src, pal, seed, W=2400, H=1500):
    g = Image.open(SRC/f'{src}.jpg').convert('L')
    rng = np.random.default_rng(seed)
    if seed % 2: g = g.transpose(Image.FLIP_LEFT_RIGHT)
    sm = g.resize((90, 10), Image.BILINEAR).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(34))
    a = np.asarray(sm, float)/255
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.65*a + 0.35*(0.5+0.5*np.sin(xx/W*2.2 + yy/H*1.6 + seed*1.7))
    a = (a-a.min())/(a.max()-a.min()+1e-6); a = np.clip(a**1.35, 0, 1)
    s, m, h = (hx(c) for c in P[pal])
    lo = a[..., None] < .5; t = np.where(lo, a[..., None]*2, (a[..., None]-.5)*2)
    rgb = np.where(lo, s+(m-s)*t, m+(h-m)*t) + rng.normal(0, 9, (H, W, 3))
    Image.fromarray(np.clip(rgb, 0, 255).astype('uint8')).save(OUT/f'{name}.jpg', quality=80, optimize=True, progressive=True)
for j in JOBS: make(*j); print('hero bg', j[0])
