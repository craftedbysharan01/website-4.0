#!/usr/bin/env python3
"""Render the shared Platform backdrop: a dusk valley seen from a moving train.

Layered ridges under a slate-to-ember sky, with horizontal motion blur that
grows toward the foreground and a fine film grain. Deterministic (fixed seed).
Usage: python3 tools/make_landscape.py  ->  assets/platform/landscape.jpg (+ -m.jpg)
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter1d
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
W, H = 2880, 1620
rng = np.random.default_rng(7)


def lerp(a, b, t):
    return a + (b - a) * t


def hexc(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float) / 255


def fbm1d(n, octaves=7, base=3.0, rough=.55):
    x = np.linspace(0, 1, n)
    out = np.zeros(n)
    amp, freq = 1.0, base
    for _ in range(octaves):
        knots = rng.standard_normal(int(freq) + 3)
        xs = np.linspace(0, 1, len(knots))
        out += amp * np.interp(x, xs, knots)
        amp *= rough
        freq *= 2.1
    return out / np.abs(out).max()


y = np.linspace(0, 1, H)[:, None]
x = np.linspace(0, 1, W)[None, :]
img = np.zeros((H, W, 3))

# sky: deep slate at the top, a thin warm band at the horizon
horizon = .615
stops = [(0, '#1b2430'), (.30, '#2c3a49'), (.47, '#4a5560'), (.55, '#8a6a5a'), (.595, '#d0703f'), (.615, '#e48a52')]
sky = np.zeros((H, 3))
yy = y[:, 0]
for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
    m = (yy >= p0) & (yy <= p1)
    t = ((yy[m] - p0) / (p1 - p0))[:, None]
    sky[m] = lerp(hexc(c0), hexc(c1), t)
sky[yy > stops[-1][0]] = hexc(stops[-1][1])
img[:] = sky[:, None, :]
# glow, off-centre to the right
gx, gy = .64, horizon
d = np.sqrt(((x - gx) * 1.0) ** 2 + ((y - gy) * 3.2) ** 2)
glow = np.exp(-(d / .30) ** 2)[..., None]
img = img + glow * (hexc('#f3a468') - img) * .65

# ridges, far to near
ridges = [
    (.600, .085, '#5d6573', 1.0, 2.0),
    (.618, .070, '#40464f', 1.1, 2.6),
    (.640, .055, '#2b2e33', 1.3, 3.5),
    (.668, .035, '#24241e', 1.8, 6.0),
]
for base, amp, col, rough, blur in ridges:
    prof = base - amp * (fbm1d(W, base=2.5 * rough) * .5 + .5)
    prof = gaussian_filter(prof, 6)
    mask = (y > prof[None, :]).astype(float)
    mask = gaussian_filter(mask, (1.2, blur))
    c = hexc(col)
    # aerial haze: a touch of the sky colour near the ridge line
    haze = np.clip(1 - (y - prof[None, :]) / .05, 0, 1)[..., None] * .25
    layer = lerp(c, hexc('#8a7a72'), haze)
    img = img * (1 - mask[..., None]) + layer * mask[..., None]

# foreground valley floor: warm grass streaks
fg = (y > .685).astype(float)
fg = gaussian_filter(fg, (6, 0))
noise = rng.random((H, W))
streak = uniform_filter1d(gaussian_filter(noise, (2.5, 1)), size=260, axis=1)
streak = (streak - streak.min()) / (streak.max() - streak.min())
band = np.clip((y - .685) / .315, 0, 1)
base_col = lerp(hexc('#2a2a20'), hexc('#6f5d3a'), np.clip(streak * 1.6 - .35, 0, 1)[..., None])
dark = uniform_filter1d(gaussian_filter(rng.random((H, W)), (5, 3)), size=420, axis=1)
dark = np.clip((dark - dark.mean()) * 30, 0, 1)[..., None]
base_col = lerp(base_col, hexc('#191a15'), dark * .6)
base_col = lerp(base_col, hexc('#1e1d18'), (band ** 1.6)[..., None] * .55)
warm = np.exp(-((x - gx) / .35) ** 2) * np.exp(-((y - .70) / .08) ** 2)
base_col = base_col + warm[..., None] * (hexc('#c88d58') - base_col) * .35
img = img * (1 - fg[..., None]) + base_col * fg[..., None]

# motion blur: none in the sky, more toward the bottom
out = img.copy()
for lo, hi, k in [(.60, .67, 14), (.67, .74, 80), (.72, .84, 180), (.84, 1.0, 340)]:
    r0, r1 = int(lo * H), int(hi * H)
    out[r0:r1] = uniform_filter1d(img[r0:r1], size=k, axis=1, mode='reflect')
# feather the band edges
img = gaussian_filter(out, (3, 0, 0))

# vignette and grain
v = 1 - .35 * (((x - .5) * 1.2) ** 2 + ((y - .5) * 1.0) ** 2)
img = img * v[..., None]
grain = gaussian_filter(rng.standard_normal((H, W)), .6)[..., None] * .022
img = np.clip(img + grain, 0, 1)

im = Image.fromarray((img * 255).astype(np.uint8))
dst = ROOT / 'assets' / 'platform'
dst.mkdir(parents=True, exist_ok=True)
im.resize((2400, 1350), Image.LANCZOS).save(dst / 'landscape.jpg', quality=78, optimize=True, progressive=True)
im.resize((1200, 675), Image.LANCZOS).save(dst / 'landscape-m.jpg', quality=76, optimize=True, progressive=True)
print('saved', dst)
