#!/usr/bin/env python3
"""Compare hero card background: the Platform landscape photo, motion blurred, darker at the top for the headline, with a warm
glow at the bottom centre behind the dock, and film grain. Writes assets/img/cmp-dock.jpg
and cmp-dock-m.jpg (phone crop). Re-run to regenerate."""
from PIL import Image, ImageFilter, ImageDraw, ImageChops, ImageEnhance
import numpy as np
ROOT=__file__.rsplit('/tools/',1)[0]
def make(w,h,out,blobs,grain=9):
    # Partha (Dec 12, three reference images): a bright, soft colour field with film grain, no photo and no streaks.
    # Blobs are (x, y, radius, hex) in 0..1 units; colours blend by gaussian weight.
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx/=w;yy/=h;asp=w/h
    num=np.zeros((h,w,3),np.float32);den=np.zeros((h,w,1),np.float32)
    for x,y,r,c in blobs:
        col=np.array([int(c[i:i+2],16) for i in (1,3,5)],np.float32)
        wt=np.exp(-(((xx-x)*asp)**2+(yy-y)**2)/(2*r*r))[...,None]
        num+=wt*col;den+=wt
    a=num/np.maximum(den,1e-6)
    a=a+np.random.default_rng(7).normal(0,grain,(h,w,1))
    Image.fromarray(a.clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.4)).save(out,quality=88,optimize=True,progressive=True)
# One colour family, like the dock reference: deeper at the top and edges, a lighter secondary tone lifting towards
# the dock, and a near-white glow right behind it.
DEEP,SKY,TEAL,MINT,LIGHT='#2f6fb5','#4a93d6','#57a9b8','#9fd3cf','#f2fbf6'
make(2400,1300,ROOT+'/assets/img/cmp-dock.jpg',[(.1,.05,.36,DEEP),(.5,.0,.32,SKY),(.92,.08,.36,DEEP),(.05,.7,.3,SKY),(.95,.7,.3,TEAL),(.3,.62,.24,TEAL),(.7,.6,.24,MINT),(.5,.8,.2,LIGHT),(.5,1.02,.26,MINT)],grain=8)
make(900,1500,ROOT+'/assets/img/cmp-dock-m.jpg',[(.2,.02,.3,DEEP),(.85,.1,.3,SKY),(.1,.45,.28,SKY),(.9,.5,.28,TEAL),(.5,.78,.2,LIGHT),(.1,.95,.26,MINT),(.9,.95,.26,TEAL)],grain=8)
