"""Abstract grain colour fields for page heroes (wonderful.ai-style).
Takes each page photo, smears it into soft horizontal streaks, maps it onto a
three-stop palette and adds film grain. Output: assets/img/tx-<name>.jpg (+ -m)."""
import sys, numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAL = {  # shadow, mid, highlight
 'platform':              ['#0b1016', '#3d5a78', '#e8b98a'],
 'workflows-and-agents':  ['#0d0b17', '#4b3f8f', '#c9b8ff'],
 'context-studio':        ['#07110f', '#2f6159', '#cfe3cf'],
 'harness':               ['#0f0c0b', '#6b3b26', '#f0b48a'],
 'idp':                   ['#060b16', '#26508f', '#b9d3f5'],
 'governance':            ['#0b0f0c', '#495a4c', '#d8d3c2'],
 'delivery-intelligence': ['#120b0c', '#7a3f45', '#f1c2a6'],
 'integrations':          ['#0a0d14', '#3b4f73', '#d6c7f0'],
 'solutions':             ['#0b0d10', '#4a5664', '#e7d2b3'],
 'workflows':             ['#0c0b10', '#5b4a6e', '#e9c9a8'],
 'compare':               ['#100c09', '#6e5132', '#efd6ad'],
 'why-revolte':           ['#0a0c12', '#41557a', '#f0c49a'],
}
def hx(c): return np.array([int(c[i:i+2],16) for i in (1,3,5)],float)
def make(name, seed, W=2400, H=1350):
    src = Image.open(ROOT/'assets/img'/f'{name}.jpg').convert('L')
    rng = np.random.default_rng(seed)
    # smear: tiny in x, taller in y, then stretched back -> long horizontal streaks
    sm = src.resize((10, 90), Image.BILINEAR).resize((W, H), Image.BICUBIC)
    sm = sm.filter(ImageFilter.GaussianBlur(28))
    a = np.asarray(sm, float)/255
    # gentle diagonal drift so it reads as motion, not bands
    yy, xx = np.mgrid[0:H, 0:W]
    a = 0.75*a + 0.25*(0.5+0.5*np.sin(xx/W*2.4 + yy/H*3.1 + seed))
    a = (a - a.min())/(a.max()-a.min()+1e-6)
    a = np.clip(a**1.15, 0, 1)
    s, m, h = (hx(c) for c in PAL[name])
    lo = a[...,None] < .5
    t = np.where(lo, a[...,None]*2, (a[...,None]-.5)*2)
    rgb = np.where(lo, s + (m-s)*t, m + (h-m)*t)
    rgb += rng.normal(0, 9, rgb.shape)            # film grain
    img = Image.fromarray(np.clip(rgb,0,255).astype('uint8'))
    img.save(ROOT/'assets/img'/f'tx-{name}.jpg', quality=84, optimize=True, progressive=True)
    img.resize((1000, 562), Image.LANCZOS).save(ROOT/'assets/img'/f'tx-{name}-m.jpg', quality=82, optimize=True)
for i, n in enumerate(PAL):
    make(n, i+3); print('tx', n)
