"""Contact hero colour field, same recipe as tools/make_textures.py (smeared photo, 3-stop palette, film grain),
with its own palette. Output: assets/img/tx-contact.jpg (+ -m)."""
import numpy as np
from PIL import Image, ImageFilter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
PAL=['#070b1c','#2a46b8','#b9c8ff']  # shadow, mid, highlight
def hx(c): return np.array([int(c[i:i+2],16) for i in (1,3,5)],float)
W,H,seed=2400,1350,17
src=Image.open(ROOT/'assets/img/workflows-and-agents.jpg').convert('L').transpose(Image.FLIP_LEFT_RIGHT)
rng=np.random.default_rng(seed)
sm=src.resize((10,90),Image.BILINEAR).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(28))
a=np.asarray(sm,float)/255
yy,xx=np.mgrid[0:H,0:W]
a=0.75*a+0.25*(0.5+0.5*np.sin(xx/W*2.4+yy/H*3.1+seed))
a=(a-a.min())/(a.max()-a.min()+1e-6);a=np.clip(a**1.15,0,1)
s,m,h=(hx(c) for c in PAL)
lo=a[...,None]<.5;t=np.where(lo,a[...,None]*2,(a[...,None]-.5)*2)
rgb=np.where(lo,s+(m-s)*t,m+(h-m)*t)+rng.normal(0,9,(H,W,3))
img=Image.fromarray(np.clip(rgb,0,255).astype('uint8'))
img.save(ROOT/'assets/img/tx-contact.jpg',quality=84,optimize=True,progressive=True)
img.resize((1000,562),Image.LANCZOS).save(ROOT/'assets/img/tx-contact-m.jpg',quality=82,optimize=True)
print('tx-contact')
