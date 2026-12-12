#!/usr/bin/env python3
"""Compare hero card background: the Platform landscape photo, motion blurred, darker at the top for the headline, with a warm
glow at the bottom centre behind the dock, and film grain. Writes assets/img/cmp-dock.jpg
and cmp-dock-m.jpg (phone crop). Re-run to regenerate."""
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageEnhance
import numpy as np
ROOT=__file__.rsplit('/tools/',1)[0]
def make(w,h,out,gy,gr):
    # Partha (Dec 12): no landscape streaks; a smooth, heavily blurred gradient field in the Platform photo's colours.
    src=Image.open(ROOT+'/assets/img/platform.jpg').convert('RGB').resize((240,int(240*h/w)),Image.LANCZOS)
    src=src.filter(ImageFilter.GaussianBlur(26)).resize((w,h),Image.BICUBIC).filter(ImageFilter.GaussianBlur(w/40))
    src=ImageEnhance.Color(src).enhance(1.5)
    a=np.asarray(src).astype(np.float32)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    top=np.clip(1-(yy/(h*.7)),0,1)**1.1                      # deeper at the top, where the headline sits
    a=a*(1.02-top*.6)[...,None]
    glow=np.exp(-(((xx-w/2)/(w*gr))**2+((yy-h*gy)/(h*.34))**2))
    L=np.clip(glow*.62,0,1)[...,None]
    a=255-(255-a)*(1-L*np.array([1,.95,.88]))                 # warm white glow behind the dock (screen)
    g=np.random.default_rng(7).normal(0,6,(h,w,1));a=a+g
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out,quality=86,optimize=True,progressive=True)
make(2400,1400,ROOT+'/assets/img/cmp-dock.jpg',.8,.32)
make(900,1500,ROOT+'/assets/img/cmp-dock-m.jpg',.82,.55)
