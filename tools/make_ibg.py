"""Homepage Integrations card colour options (v692, Partha asked for a new set). Same recipe as make_textures.py."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAL = {
 'clay':    ['#120a08', '#8a4a32', '#f2c3a4'],
 'plum':    ['#100a10', '#5e3358', '#e6bfd8'],
 'teal':    ['#061010', '#1f5a5c', '#bfe3de'],
 'gold':    ['#0d0c07', '#6b5a24', '#f0d896'],
 'moss':    ['#080d09', '#3d5f3f', '#cfe0b8'],
 'mauve':   ['#0d0b0f', '#5a4d5f', '#d8c8d6'],
 'emerald': ['#04100b', '#1d6a4c', '#b8ecd0'],
}
def hx(c): return np.array([int(c[i:i+2],16) for i in (1,3,5)],float)
def make(name, seed, W=2000, H=900):
    src = Image.open(ROOT/'assets/img/integrations.jpg').convert('L')
    rng = np.random.default_rng(seed)
    sm = src.resize((10, 90), Image.BILINEAR).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(28))
    a = np.asarray(sm, float)/255
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.75*a + 0.25*(0.5+0.5*np.sin(xx/W*2.4 + yy/H*3.1 + seed))
    a = (a - a.min())/(a.max()-a.min()+1e-6); a = np.clip(a**1.15, 0, 1)
    s, m, h = (hx(c) for c in PAL[name])
    lo = a[...,None] < .5
    t = np.where(lo, a[...,None]*2, (a[...,None]-.5)*2)
    rgb = np.where(lo, s + (m-s)*t, m + (h-m)*t) + rng.normal(0, 9, (H, W, 3))
    Image.fromarray(np.clip(rgb,0,255).astype('uint8')).save(ROOT/'assets/home'/f'ibg-{name}.jpg', quality=84, optimize=True, progressive=True)
for i, n in enumerate(PAL): make(n, i+11); print(n)
