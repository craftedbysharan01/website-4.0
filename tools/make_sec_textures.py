"""Security-only background textures (Partha: each audience page gets its own calm Platform-overview-style fields, no orange
or red, never another page's images). Same family as tools/make_ent_textures.py, but rotated sources, new seeds, a diagonal
drift and its own palette set (vault, pine, slate, cobalt, tide, ash, fjord, ink), written to assets/security/bg/."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT/'src/ent-photos'; OUT = ROOT/'assets/security/bg'; OUT.mkdir(parents=True, exist_ok=True)
P = {
 'vault':  ['#04080c', '#1f3a4d', '#a9c4d6'], 'pine':  ['#040a08', '#1d4a3c', '#a8d5c2'],
 'slate':  ['#07080b', '#39414f', '#c9d1dc'], 'cobalt': ['#040714', '#27408a', '#b9c8f2'],
 'tide':   ['#031012', '#1c5560', '#b4dfe2'], 'ash':   ['#090909', '#4a4d50', '#d9dcde'],
 'fjord':  ['#050b10', '#2b5068', '#c1d9e6'], 'ink':   ['#030507', '#121a24', '#3f4d63'],
}
JOBS = [
 ('where', 'z430n1', 'pine', 81), ('reach', '6zdqsi', 'cobalt', 82), ('do', 'i09oer', 'vault', 83),
 ('journey', 'dur7fl', 'tide', 84),
 ('wf1', '1ikrhi', 'fjord', 85), ('wf2', 'zhd0z2', 'pine', 86), ('wf3', '9ktfa4', 'slate', 87),
 ('wf4', 'z3m3iy', 'tide', 88), ('wf5', 'z430n1', 'cobalt', 89), ('wf6', '6zdqsi', 'ash', 90),
 ('close', 'i09oer', 'fjord', 91),
]
def hx(c): return np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def make(name, src, pal, seed, W=2000, H=1125):
    g = Image.open(SRC/f'{src}.jpg').convert('L').transpose(Image.ROTATE_90)
    rng = np.random.default_rng(seed)
    if seed % 2: g = g.transpose(Image.FLIP_TOP_BOTTOM)
    sm = g.resize((90, 10), Image.BILINEAR).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(34))
    a = np.asarray(sm, float)/255
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.66*a + 0.34*(0.5+0.5*np.sin(xx/W*2.6 + yy/H*1.7 + seed*1.9))
    a = (a-a.min())/(a.max()-a.min()+1e-6); a = np.clip(a**1.3, 0, 1)
    s, m, h = (hx(c) for c in P[pal])
    lo = a[..., None] < .5; t = np.where(lo, a[..., None]*2, (a[..., None]-.5)*2)
    rgb = np.where(lo, s+(m-s)*t, m+(h-m)*t) + rng.normal(0, 8, (H, W, 3))
    Image.fromarray(np.clip(rgb, 0, 255).astype('uint8')).save(OUT/f'{name}.jpg', quality=82, optimize=True, progressive=True)
for j in JOBS: make(*j); print('sec bg', j[0])
